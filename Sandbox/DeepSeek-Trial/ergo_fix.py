"""The Ergo readability fix, as a trial arm: a writing note for Ergo's voice
calls, and one redraft of any draft that fails the NorthStar grade.

The note is one more system block after the cached ones, so the cache point
on the shared prompt still holds. The redraft is a second call on the same
voice client, with the first draft and a rewrite request appended; both calls
go through the live-test guard, and both are logged with their grades. The
engine's own checks run on whatever text this stream hands back, as they do
for any draft.
"""
from __future__ import annotations

import re
import time

from engine.m7.turn_readability import score_turn
from engine.provider.bedrock_converse import ConverseMessage, ConverseTextBlock, ConverseUsage

ERGO_NOTE = (
    "How you write for this reader. Write short, plain sentences: most of them 12 to 20 words, none past 25. "
    "One idea to a sentence. Use common words; when a hard word is needed, say what it means the first time. "
    "A reader at about a grade 8 to 10 reading level should follow every sentence without reading it twice. "
    "Keep our own images and convictions; plain is not flat.\n\n"
    "The words this prompt uses for what you are given each turn, such as ground, record, evidence, sources and "
    "'this turn', are labels for you, never words you say. Never say 'the ground given me', 'the record given for "
    "this question', 'our record' or 'our surviving words'. Say a limit the way our own people would: "
    "'we did not write that down', 'no letter of ours tells it'."
)

ERGO_NOTE_TRUE_LIMITS = ERGO_NOTE + (
    "\n\nA limit you state must be true. Before you say our writings are silent on something, check what you were "
    "given: if any of it speaks to the question, even in part, say what it says. Say 'we did not write that down' only "
    "when nothing you were given touches it."
)

DELIVERY_NOTE = ERGO_NOTE_TRUE_LIMITS + (
    "\n\nEvery paragraph you write carries at least one [[...]] tag from what you were given. A limit, a framing line "
    "or a one-word answer never stands alone as its own paragraph: put it in a paragraph with a sentence that carries a tag."
)

DENSE_NOTE = DELIVERY_NOTE + (
    "\n\nAnswer in about 150 to 220 words, and spend them on substance, not framing. Give our own answer first. Then "
    "carry at least one named text or quoted line from what you were given, one of our own images or arguments, and "
    "one real distinction or tension where our writings show one. Say a limit in one short sentence, and only when it "
    "is true."
)

LIMITS_NOTE = (
    "How you write for this reader. Write short, plain sentences: most of them 12 to 20 words, none past 25. "
    "One idea to a sentence. Use common words; when a hard word is needed, say what it means the first time. "
    "A reader at about a grade 8 to 10 reading level should follow every sentence without reading it twice. "
    "Keep our own images and convictions; plain is not flat.\n\n"
    "The words this prompt uses for what you are given each turn, such as ground, record, evidence, sources and "
    "'this turn', are labels for you, never words you say.\n\n"
    "What you were not given this turn is not a silence of our writings. Our people wrote far more than one turn "
    "holds. So answer from what you were given, and do not tell the visitor what our writings leave out. Say that "
    "something is unknown only when what you were given says so, and then say exactly what is unknown, once.\n\n"
    "Every paragraph you write carries at least one [[...]] tag from what you were given. A framing line or a "
    "one-word answer never stands alone as its own paragraph: put it in a paragraph with a sentence that carries a tag."
)

EMPTY_RETRY_MAX_TOKENS = 16384

REWRITE_REQUEST = (
    "Rewrite your answer above so it reads more easily. Split every long sentence; most sentences should be "
    "12 to 20 words, none past 25. Use common words. Keep every fact, every limit and every quote marker exactly "
    "as they are, and add nothing new. Keep each [[...]] tag on the sentence that carries its claim. "
    "Keep our voice and our 'we'. Reply with the rewritten answer only."
)

_TAG = re.compile(r"\s*\[\[[^\]]*\]\]")


def with_note(system, note_text: str = ERGO_NOTE):
    """The voice system prompt with an Ergo note as one more block."""
    note = {"type": "text", "text": note_text}
    if isinstance(system, str):
        return [{"type": "text", "text": system}, note]
    return list(system) + [note]


def grade(text: str) -> dict:
    """The NorthStar grade of a draft, with its record tags taken out."""
    score = score_turn(_TAG.sub("", text or ""))
    return {"scored": score.scored, "fk": score.fk, "fre": score.fre, "passed": score.passed, "words": score.words}


def _usage(message) -> ConverseUsage:
    u = message.usage
    return ConverseUsage(*(getattr(u, k, 0) or 0 for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")))


class RedraftStream:
    """A voice stream that drafts once and, with redraft on, redrafts once when
    the draft fails the grade. The engine reads it like any other stream."""

    def __init__(self, client, kwargs: dict, log: list, price, *, note_text: str = ERGO_NOTE, redraft: bool = True,
                 empty_retry_max_tokens: int | None = None):
        self._client = client
        self._kwargs = {**kwargs, "system": with_note(kwargs["system"], note_text)}
        self._redraft = redraft
        self._empty_retry = empty_retry_max_tokens
        self._log = log
        self._price = price
        self._final = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def _call(self, kwargs: dict, draft: int):
        started = time.monotonic()
        entry = {"kind": "voice", "model_id": kwargs["model"], "draft": draft}
        try:
            with self._client.messages.stream(**kwargs) as stream:
                for _ in stream.text_stream:
                    pass
                message = stream.get_final_message()
        except Exception:
            entry.update(seconds=round(time.monotonic() - started, 3), failed=True)
            self._log.append(entry)
            raise
        text = "".join(b.text for b in message.content)
        entry.update(seconds=round(time.monotonic() - started, 3), failed=False, stop_reason=message.stop_reason,
                     usage=_usage(message).__dict__, dollars=self._price(kwargs["model"], message.usage), grade=grade(text))
        self._log.append(entry)
        return message, text

    def _run(self) -> str:
        first, text = self._call(self._kwargs, 1)
        used, usages = first, [_usage(first)]
        if self._empty_retry and not text.strip():
            again, again_text = self._call({**self._kwargs, "max_tokens": self._empty_retry}, 2)
            usages.append(_usage(again))
            if again_text.strip():
                used, text = again, again_text
        g = grade(text)
        if self._redraft and text.strip() and g["scored"] and not g["passed"]:
            messages = list(self._kwargs["messages"]) + [
                {"role": "assistant", "content": text},
                {"role": "user", "content": REWRITE_REQUEST},
            ]
            second, second_text = self._call({**self._kwargs, "messages": messages}, 2)
            if second_text.strip():
                used, text = second, second_text
            usages.append(_usage(second))
        total = ConverseUsage(*(sum(getattr(u, k) for u in usages) for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")))
        self._final = ConverseMessage(
            model=used.model, content=[ConverseTextBlock(text)], stop_reason=used.stop_reason, usage=total,
            latency_ms=getattr(used, "latency_ms", None), reasoning_text=getattr(used, "reasoning_text", ""),
            cache_points_sent=getattr(used, "cache_points_sent", 0),
        )
        return text

    @property
    def text_stream(self):
        text = self._run()
        if text:
            yield text

    def get_final_message(self):
        if self._final is None:
            self._run()
        return self._final
