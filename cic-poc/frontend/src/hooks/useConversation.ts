/**
 * Conversation state against engine/api. One world per session (spec O9:
 * multi-world "Table" sessions are a separate, later product) - a
 * participant who wants a different Representative starts a new session.
 *
 * sessionStorage (not localStorage), matching the old hook's own reasoning:
 * survive a reload of the same tab, not follow the participant to a new tab
 * or persist past the tab's lifetime.
 */
import { useCallback, useEffect, useRef, useState } from 'react';
import { ApiRequestError, createSession, getTranscript, isDuplicateMessage, sendMessage } from '../lib/api';
import { noteLimit, useDeeper } from '../lib/deeper';
import { clearStored, readStored, writeStored } from '../lib/sessionStore';
import type { FacilitatorTurn, TranscriptEntry, VoiceTurn } from '../types/conversation';
import type { StreamedSentence } from '../lib/streamedReply';

export interface ConversationTurn {
  speaker: 'participant' | 'facilitator' | string; // world_key for a voice turn
  text: string;
  kind?: FacilitatorTurn['kind'];
  note?: string;
  modernTerms?: FacilitatorTurn['modern_terms'];
  citations?: VoiceTurn['citations'];
  figuresUsed?: VoiceTurn['figures_used'];
  glosses?: VoiceTurn['glosses'];
  transparency?: VoiceTurn['transparency'];
}

// `entry.speaker === 'participant'` alone can't discriminate this union -
// VoiceTurn.speaker is a plain `string` (it's the world_key), which
// overlaps the 'participant' literal structurally and defeats TS's usual
// discriminated-union narrowing. `kind`/`citations` are each unique to one
// branch, so checking for those instead narrows cleanly.
export function toTurn(entry: TranscriptEntry): ConversationTurn {
  if ('kind' in entry) return { speaker: 'facilitator', text: entry.text, kind: entry.kind, modernTerms: entry.modern_terms };
  if ('citations' in entry) {
    return { speaker: entry.speaker, text: entry.text, citations: entry.citations, figuresUsed: entry.figures_used, glosses: entry.glosses, transparency: entry.transparency };
  }
  return { speaker: 'participant', text: entry.text };
}

// A message the server refuses as a duplicate was already received. When its
// turn finished after the reader left (a dropped stream), the reply is in the
// transcript; this returns the transcript when a reply follows `text`.
async function recordedReply(sessionId: string, sessionCode: string, text: string) {
  try {
    const transcript = await getTranscript(sessionId, sessionCode);
    const entries = transcript.transcript;
    const asked = entries.map((entry) => entry.speaker).lastIndexOf('participant');
    if (asked < 0 || entries[asked].text !== text || asked === entries.length - 1) return null;
    return { turns: entries.map(toTurn), closed: transcript.closed };
  } catch {
    return null;
  }
}

interface ConversationState {
  sessionId: string | null;
  sessionCode: string | null;
  worldKey: string | null;
  turns: ConversationTurn[];
  // The reply's sentences so far while the voice is still writing it, each
  // with its marks; replaced by the finished turn. Empty whenever nothing
  // is streaming.
  streamed: StreamedSentence[];
  closed: boolean;
  isLoading: boolean;
  error: string | null;
  // True when the honest remedy is starting fresh (restarted server,
  // closed session) - the screens render a begin-again button for these.
  errorRecoverable: boolean;
}

const initialState: ConversationState = {
  sessionId: null,
  sessionCode: null,
  worldKey: null,
  turns: [],
  streamed: [],
  closed: false,
  isLoading: false,
  error: null,
  errorRecoverable: false,
};

export function useConversation() {
  const [state, setState] = useState<ConversationState>(initialState);
  // One client_msg_id per LOGICAL message: resending the same text after a
  // failure reuses the id, so the server's idempotency check can refuse
  // the duplicate instead of double-answering and double-spending. A reply
  // spends the id, so the next message, even the same words, gets a new one.
  const lastAttemptRef = useRef<{ text: string; id: string } | null>(null);
  // The question a limit turned away. The server keeps a refused message
  // under its id, so once a code is accepted the same question goes again
  // under a new one.
  const refusedRef = useRef<string | null>(null);
  const { codes } = useDeeper();
  const heldCodesRef = useRef(codes);

  const begin = useCallback(async (worldKey: string) => {
    refusedRef.current = null;
    setState((prev) => ({ ...prev, isLoading: true, error: null, errorRecoverable: false }));
    try {
      const { session_id, session_code } = await createSession(worldKey);
      writeStored({ sessionId: session_id, sessionCode: session_code, mode: 'interview', worldKey });
      // create_session already appends the Facilitator's door turn (its
      // first-ever line - engine/api/wiring.py) before this ever returns,
      // so one transcript fetch picks it up rather than starting the
      // screen with an empty transcript and no introduction.
      const transcript = await getTranscript(session_id, session_code);
      setState({
        sessionId: session_id,
        sessionCode: session_code,
        worldKey,
        turns: transcript.transcript.map(toTurn),
        streamed: [],
        closed: transcript.closed,
        isLoading: false,
        error: null,
        errorRecoverable: false,
      });
      return session_id;
    } catch (error) {
      const message = error instanceof ApiRequestError ? error.message : 'We couldn\'t reach the room just now. Check your connection, then try again.';
      const recoverable = !(error instanceof ApiRequestError) || error.recoverable;
      setState((prev) => ({ ...prev, isLoading: false, error: message, errorRecoverable: recoverable }));
      return null;
    }
  }, []);

  const deliver = useCallback(
    async (text: string, resend: boolean) => {
      const { sessionId, sessionCode } = state;
      if (!sessionId || !sessionCode) {
        setState((prev) => ({ ...prev, error: 'No active session' }));
        return false;
      }
      refusedRef.current = null;
      setState((prev) => ({ ...prev, isLoading: true, streamed: [], error: null, errorRecoverable: false, turns: resend ? prev.turns : [...prev.turns, { speaker: 'participant', text }] }));
      try {
        const attempt = !resend && lastAttemptRef.current?.text === text ? lastAttemptRef.current : { text, id: crypto.randomUUID() };
        lastAttemptRef.current = attempt;
        const result = await sendMessage(sessionId, sessionCode, text, attempt.id, (sentence) => setState((prev) => ({ ...prev, streamed: [...prev.streamed, sentence] })));
        if (lastAttemptRef.current === attempt) lastAttemptRef.current = null;
        if (result.limit_note) {
          refusedRef.current = text;
          noteLimit();
        }
        setState((prev) => {
          const appended: ConversationTurn[] = [];
          if (result.facilitator) appended.push({ speaker: 'facilitator', text: result.facilitator.text, kind: result.facilitator.kind, modernTerms: result.facilitator.modern_terms, note: result.limit_note?.text });
          if (result.voice) {
            appended.push({
              speaker: result.voice.speaker,
              text: result.voice.text,
              citations: result.voice.citations,
              figuresUsed: result.voice.figures_used,
              glosses: result.voice.glosses,
              transparency: result.voice.transparency,
            });
          }
          const closed = result.facilitator?.kind === 'close' || prev.closed;
          if (closed) clearStored();
          return { ...prev, isLoading: false, streamed: [], turns: [...prev.turns, ...appended], closed };
        });
        return true;
      } catch (error) {
        if (error instanceof ApiRequestError && isDuplicateMessage(error.status, error.detail)) {
          const recorded = await recordedReply(sessionId, sessionCode, text);
          if (recorded) {
            lastAttemptRef.current = null;
            if (recorded.closed) clearStored();
            setState((prev) => ({ ...prev, isLoading: false, streamed: [], turns: recorded.turns, closed: recorded.closed || prev.closed, error: null, errorRecoverable: false }));
            return true;
          }
        }
        const message = error instanceof ApiRequestError ? error.message : 'That message didn\'t go through - check your connection and try again.';
        const recoverable = error instanceof ApiRequestError && error.recoverable;
        setState((prev) => ({ ...prev, isLoading: false, streamed: [], error: message, errorRecoverable: recoverable }));
        return false;
      }
    },
    [state]
  );

  const send = useCallback((text: string) => deliver(text, false), [deliver]);

  useEffect(() => {
    const held = heldCodesRef.current;
    heldCodesRef.current = codes;
    const refused = refusedRef.current;
    if (refused === null || state.isLoading || !codes.some((code) => !held.includes(code))) return;
    void deliver(refused, true);
  }, [codes, state.isLoading, deliver]);

  const rehydrate = useCallback(async (): Promise<string | null> => {
    const stored = readStored();
    if (!stored || stored.mode !== 'interview' || !stored.worldKey) return null;
    try {
      const transcript = await getTranscript(stored.sessionId, stored.sessionCode);
      if (transcript.closed) {
        clearStored();
        return null;
      }
      setState({
        sessionId: stored.sessionId,
        sessionCode: stored.sessionCode,
        worldKey: stored.worldKey,
        turns: transcript.transcript.map(toTurn),
        streamed: [],
        closed: transcript.closed,
        isLoading: false,
        error: null,
        errorRecoverable: false,
      });
      return stored.worldKey;
    } catch {
      clearStored();
      return null;
    }
  }, []);

  const reset = useCallback(() => {
    refusedRef.current = null;
    clearStored();
    setState(initialState);
  }, []);

  return {
    sessionId: state.sessionId,
    sessionCode: state.sessionCode,
    worldKey: state.worldKey,
    turns: state.turns,
    streamed: state.streamed,
    closed: state.closed,
    isLoading: state.isLoading,
    error: state.error,
    errorRecoverable: state.errorRecoverable,
    begin,
    send,
    rehydrate,
    reset,
  };
}

export function hasStoredSession(): boolean {
  return readStored() !== null;
}
