#!/usr/bin/env node
/**
 * Generate one-time ElevenLabs narration audio for each movement's own
 * story - Church Family Tree's narration step. Third-person historical
 * narration (never a Representative speaking in character - that's a
 * separate, already-built feature). One consistent narrator voice for most
 * movements, with distinct per-movement overrides for the ones that already
 * have a live built Representative - see tree-narration-voices.mjs. Atlas
 * narration only; live-conversation voice is untouched by this script.
 *
 * Text source, per movement (see `narrationTextFor`): a built world with a
 * compiled cic-website/data/worlds/<id>.json carrying `orientation.story`
 * (paragraph array, each grounded in a real record) uses that - the same
 * text the real Church Family Tree (atlas-v3.html) shows for built worlds,
 * and the more rigorous, more current text once a world's full build
 * lands. Every other movement uses world-census.json's own
 * `longDescription` - the only prose that exists for it, and what
 * atlas-v3.html itself shows for every non-built movement.
 * The built worlds in BRIEF_WORLD_IDS narrate their brief, the census
 * `longDescription`, like any tradition.
 *
 * Output: cft-website/audio/tree/<id>.mp3, one per movement that has a
 * longDescription, and a line for each in cft-website/audio/tree/manifest.json.
 * Idempotent - a movement whose manifest entry's text fingerprint matches the
 * text it narrates now is skipped unless --force; one whose text has changed
 * since its recording is stale and is re-voiced. A partial run (rate limit, a crashed
 * process, a paced multi-day batch) can always resume from where it left
 * off without re-spending on movements already narrated.
 *
 * Voice delivery: every call sends `defaultVoiceSettings` (see below) unless
 * a caller overrides it. Mark's own A/B listen-through (2026-09-29) found
 * the untuned voice default read as over-dramatic/preachy; these settings
 * are the converged fix - a --force re-run is how any already-narrated
 * movement picks them up.
 *
 * Usage:
 *   ELEVENLABS_API_KEY=... node Build/tools/generate_tree_narration.mjs --voice-id <id> --model <model_id> \
 *     --approved-run "<name>" --char-cap <n> [options]
 *
 * --voice-id is the default narrator used for every movement that has no
 * override in tree-narration-voices.mjs. --voice-id and --model are required
 * and are never read from the environment; a run prints the voice, model and
 * settings it actually sends, and one line per request with the credits
 * ElevenLabs charged.
 *
 * Options:
 *   --voice-id <id>    Required (except --dry-run). Default narrator voice.
 *   --model <id>       Required (except --dry-run). ElevenLabs model id.
 *   --dry-run          Report what would be generated; no API calls, no files written.
 *   --only <ids>       Generate (or dry-run) only these movements: one census id, or
 *                      several separated by commas.
 *   --people           A person run: plans person rows only (kind "person"), which
 *                      every other run leaves out. Combine with --only to name the
 *                      people whose briefs are approved for recording. Each brief is
 *                      recorded in one piece and checked minute by minute (see
 *                      "One-piece recording" below), unless --chunked is given.
 *   --person-voice-id <id>  Required for a paid person run, and used for every person
 *                      row in it. Never read from the environment. A person run
 *                      takes no --voice-id.
 *   --eras             An era run: plans the census eras that carry a brief (era-1, era-2, ...)
 *                      instead of movements. Each is recorded under its own key, era-<num>, in
 *                      the same manifest and folder, with the default narrator (--voice-id).
 *                      Combine with --only era-1 to name the briefs approved for recording.
 *   --voice-settings <json>  Required for every paid run: the delivery sent with
 *                      every request, as JSON with stability, similarity_boost and
 *                      style (numbers from 0 to 1) and use_speaker_boost (true or
 *                      false), and optionally speed (0.7 to 1.2). Never read from
 *                      the environment. A dry run shows defaultVoiceSettings.
 *   --output-format <f>  Required for every paid run: the ElevenLabs output
 *                      format, e.g. mp3_44100_64. A dry run shows mp3_44100_64.
 *   --open-tag <tag>   Person runs only: an audio tag such as [calmly], put before
 *                      the text in the request. Never in the census or on a page.
 *   --closing-tag <tag>  Person runs only: an audio tag such as [warmly], put before
 *                      the last sentence in the request. The manifest fingerprint
 *                      stays the census text's; the cap counts the tagged request.
 *                      A person run stops at its first failed request.
 *                      A person run also respells the names in
 *                      tree-narration-pronunciations.json and puts its pause tag between
 *                      paragraphs, in the request only.
 *   --limit <n>        Cap the number of NEW clips generated this run (already-narrated
 *                      movements don't count against it). Omit to run the whole batch.
 *   --char-budget <n>  Stop adding movements to this run once their combined
 *                      longDescription length would exceed n characters - for
 *                      splitting a batch across a metered quota (e.g. an
 *                      ElevenLabs plan with n characters left before renewal)
 *                      without guessing a movement count. Never starts a
 *                      movement that would push the running total over budget;
 *                      applied after --limit, so the tighter of the two binds.
 *   --force            Regenerate even for a movement that already has an audio file.
 *   --approved-run <name>  Required (except --dry-run). The name of the run Mark
 *                      approved after hearing its sample.
 *   --char-cap <n>     Required (except --dry-run). The approved character limit;
 *                      a run that plans more refuses to start.
 *   --chunked          Record the brief in chunks of about 1:30 to 2:00, broken
 *                      only at paragraph ends, joined into one file (see "Chunked
 *                      recording" below). Off by default.
 *   --retake-chunk <n> A chunked run only, with --only naming one brief: re-record
 *                      chunk n alone (1-based) and rebuild the brief from the other
 *                      chunks in the segment cache, which must match the brief's
 *                      current chunk text and settings. Implies --force; the cap
 *                      counts chunk n's attempts only.
 *
 * One-piece recording: a person run sends each brief as one request, so the
 * recording has no joins (Mark chose Alice, recorded this way, 2026-11-28). The
 * brief is requested as pcm_44100 when the account tier allows it (Pro or
 * above), else the highest MP3 it allows, and encoded once with ffmpeg at
 * --output-format. check_narration_chunk.py --per-minute measures every minute
 * of it against its voice's reference in tree-narration-voice-references.json.
 * If any minute fails, the whole brief is requested again with the same text
 * and settings, up to MAX_BRIEF_ATTEMPTS attempts in all, each counted against
 * --char-cap before it is sent; of the attempts that pass, the one whose worst
 * minute is closest to the reference is kept. With no passing attempt nothing
 * is written for the brief. A voice with no reference is measured and
 * reported, not gated.
 *
 * Chunked recording (--chunked): Sally Ford's voice flattened after about
 * three to four minutes of one request (Mark, 2026-11-28). In this mode consecutive paragraphs
 * (split on blank lines, as align_tree_narration.py splits them) are grouped
 * into chunks of about 1:30 to 2:00 at WORDS_PER_MINUTE, never splitting a
 * paragraph; a brief under about 2:30 stays one request. Each chunk is its own
 * request carrying ElevenLabs' continuity fields: previous_text and next_text
 * (the neighbouring chunks, respelled, without audio tags) and
 * previous_request_ids (up to three earlier request-id headers; not on
 * eleven_v3, which the request-stitching guide excludes). Segments are
 * requested as pcm_44100 when the account tier allows it (Pro or above), else
 * the highest MP3 it allows. Each segment keeps about 50 ms of its own lead-in
 * and enough of its own trailing room tone that the gap at each join is
 * JOIN_PAUSE_SECONDS; neighbours meet in a 20 ms equal-power crossfade inside
 * that room tone, never in digital silence. The joined brief is encoded once
 * with ffmpeg at --output-format, and its join times are written to
 * Build/tools/.narration-cache/<id>/<id>.joins.json for check_narration_joins.py.
 *
 * Chunk check: an ElevenLabs generation can drop at random into a quiet, low
 * register (Mark, 2026-11-28: Tertullian's middle chunk came back 11 dB quieter
 * and flat). Every chunk is measured by check_narration_chunk.py against its
 * voice's reference in tree-narration-voice-references.json. A chunk that fails
 * is requested again with the same text, settings and continuity fields, up to
 * MAX_CHUNK_ATTEMPTS attempts in all; of the attempts that pass, the one closest
 * to the reference is kept. A chunk with no passing attempt writes no file for
 * its brief. Each attempt's characters count against --char-cap before it is
 * requested. Before the joins, each kept chunk gets one linear gain that brings
 * its integrated loudness to LOUDNESS_TARGET_LUFS, held so its true peak stays
 * at or below TRUE_PEAK_CEILING_DBTP. A voice with no reference is measured and
 * reported, not gated.
 *
 * Loudness: every recording, chunked, one-piece, person or tradition, gets one
 * linear gain to LOUDNESS_TARGET_LUFS before its single encode, held so its true
 * peak stays at or below TRUE_PEAK_CEILING_DBTP. No dynamic loudness
 * normalization is applied. Every recording is therefore requested as PCM (or
 * the tier's highest MP3), and its level is measured as the output format reads
 * it (a trial encode, measured and deleted); the gained PCM is then encoded
 * once, and the delivered file is measured and printed.
 *
 * Segment cache: each kept chunk's PCM (16-bit mono at SEGMENT_SAMPLE_RATE, as
 * received, before its gain) is saved with its measures, text hash, settings
 * hash and request id in Build/tools/.narration-cache/<id>/ (gitignored), which
 * --retake-chunk reads.
 */
import { execFileSync, spawnSync } from 'child_process';
import crypto from 'crypto';
import fs from 'fs';
import os from 'os';
import path from 'path';
import { spellForSpeech } from './narration_speech.mjs';
import { fileURLToPath } from 'url';
import { voiceOverrides } from './tree-narration-voices.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..', '..');
const censusPath = path.join(rootDir, 'cic-website/data/world-census.json');
export const audioDir = path.join(rootDir, 'cft-website/audio/tree');
export const worldsDataDir = path.join(rootDir, 'cic-website/data/worlds');
export const manifestPath = path.join(audioDir, 'manifest.json');

const ELEVENLABS_TTS_URL = (voiceId) => `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`;

/**
 * The narration delivery Mark converged on after an A/B round against the
 * untuned voice default (2026-09-29): higher stability and similarity_boost
 * pulled down slightly to soften the character, aiming for a reflective,
 * considered read rather than the performed, over-dramatic default.
 */
/**
 * Narration is requested and stored as 64 kbps mono: speech needs no more, and
 * the audio folder is the bulk of the site's size.
 */
export const NARRATION_OUTPUT_FORMAT = 'mp3_44100_64';
export const NARRATION_BITRATE = '64k';

export const defaultVoiceSettings = { stability: 0.95, similarity_boost: 0.68, style: 0.0, use_speaker_boost: true };

export function parseArgs(argv) {
  const opts = { dryRun: false, only: null, limit: null, charBudget: null, force: false, voiceId: null, model: null, approvedRun: null, charCap: null, people: false, eras: false, personVoiceId: null, voiceSettings: null, outputFormat: null, openTag: null, closingTag: null, chunked: false, retakeChunk: null };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--dry-run') opts.dryRun = true;
    else if (arg === '--force') opts.force = true;
    else if (arg === '--chunked') opts.chunked = true;
    else if (arg === '--retake-chunk') opts.retakeChunk = Number(argv[++i]);
    else if (arg === '--only') opts.only = argv[++i];
    else if (arg === '--voice-id') opts.voiceId = argv[++i];
    else if (arg === '--people') opts.people = true;
    else if (arg === '--eras') opts.eras = true;
    else if (arg === '--person-voice-id') opts.personVoiceId = argv[++i];
    else if (arg === '--voice-settings') opts.voiceSettings = parseVoiceSettings(argv[++i]);
    else if (arg === '--output-format') opts.outputFormat = parseOutputFormat(argv[++i]);
    else if (arg === '--open-tag') opts.openTag = parseAudioTag('--open-tag', argv[++i]);
    else if (arg === '--closing-tag') opts.closingTag = parseAudioTag('--closing-tag', argv[++i]);
    else if (arg === '--model') opts.model = argv[++i];
    else if (arg === '--limit') opts.limit = Number(argv[++i]);
    else if (arg === '--char-budget') opts.charBudget = Number(argv[++i]);
    else if (arg === '--approved-run') opts.approvedRun = argv[++i];
    else if (arg === '--char-cap') opts.charCap = Number(argv[++i]);
    else throw new Error(`unrecognized argument: ${arg}`);
  }
  if (opts.limit !== null && (!Number.isInteger(opts.limit) || opts.limit < 0)) {
    throw new Error(`--limit must be a non-negative integer, got ${opts.limit}`);
  }
  if (opts.charBudget !== null && (!Number.isInteger(opts.charBudget) || opts.charBudget < 0)) {
    throw new Error(`--char-budget must be a non-negative integer, got ${opts.charBudget}`);
  }
  if (opts.eras && opts.people) throw new Error('--eras and --people are separate runs.');
  if (opts.retakeChunk !== null) {
    if (!Number.isInteger(opts.retakeChunk) || opts.retakeChunk < 1) throw new Error(`--retake-chunk must be a chunk number from 1, got ${opts.retakeChunk}`);
    if (!opts.chunked) throw new Error('--retake-chunk needs a chunked run (--chunked).');
    if ((onlyIds(opts.only) || []).length !== 1) throw new Error('--retake-chunk needs --only naming exactly one brief.');
    opts.force = true;
  }
  return opts;
}

const VOICE_SETTING_KEYS = ['stability', 'similarity_boost', 'style', 'use_speaker_boost', 'speed'];

/**
 * The delivery a --voice-settings value names. stability, similarity_boost,
 * style and use_speaker_boost are all required; speed is optional. An unknown
 * key, a missing key or a value out of range refuses the run.
 */
export function parseVoiceSettings(value) {
  if (!value || value.startsWith('--')) throw new Error('--voice-settings needs a JSON object.');
  let parsed;
  try {
    parsed = JSON.parse(value);
  } catch {
    throw new Error(`--voice-settings is not valid JSON: ${value}`);
  }
  if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) throw new Error('--voice-settings must be a JSON object.');
  for (const key of Object.keys(parsed)) {
    if (!VOICE_SETTING_KEYS.includes(key)) throw new Error(`--voice-settings has an unknown key: ${key}`);
  }
  for (const key of ['stability', 'similarity_boost', 'style']) {
    const v = parsed[key];
    if (typeof v !== 'number' || !Number.isFinite(v) || v < 0 || v > 1) throw new Error(`--voice-settings ${key} must be a number from 0 to 1.`);
  }
  if (typeof parsed.use_speaker_boost !== 'boolean') throw new Error('--voice-settings use_speaker_boost must be true or false.');
  if ('speed' in parsed && (typeof parsed.speed !== 'number' || parsed.speed < 0.7 || parsed.speed > 1.2)) {
    throw new Error('--voice-settings speed must be a number from 0.7 to 1.2.');
  }
  return parsed;
}

/** An ElevenLabs mp3 output format such as mp3_44100_128. */
export function parseOutputFormat(value) {
  if (!value || !/^mp3_\d{5}_\d{2,3}$/.test(value)) throw new Error(`--output-format must look like mp3_44100_128, got ${value}`);
  return value;
}

/** An audio tag: one bracketed word or short phrase, such as [calmly]. */
export function parseAudioTag(flag, value) {
  if (!value || !/^\[[a-z][a-z ]{0,30}\]$/.test(value)) throw new Error(`${flag} must be a bracketed tag such as [calmly], got ${value}`);
  return value;
}

/** Where the last sentence of a text starts: after the last sentence end that is followed by more text. */
export function lastSentenceStart(text) {
  const re = /[.!?]["\u201d\u2019']?\s+(?=\S)/g;
  let start = 0;
  let m;
  while ((m = re.exec(text)) !== null) start = m.index + m[0].length;
  return start;
}

export const pronunciationsPath = path.join(__dirname, 'tree-narration-pronunciations.json');

/**
 * How an entry came to be, and whether it is spoken.
 * ruled: Mark said it. settled: one standard English way, drafted under Mark's
 * documentary-narrator rule and spot-checked. contested: real variants, held
 * until Mark rules; a held entry is listed but never sent to the voice.
 */
export const PRONUNCIATION_TAGS = ['ruled', 'settled', 'contested'];
export const LIVE_PRONUNCIATION_TAGS = new Set(['ruled', 'settled']);

/**
 * The pronunciation list: whole-word respellings and the paragraph pause tag.
 * One table serves every voice. An entry may carry `voices`, a map of voice id
 * to a different respelling, for a name that sounds right in one voice and
 * wrong in another. `entries` is what is spoken; `held` is contested entries
 * waiting for a ruling.
 */
export function loadPronunciations(file = pronunciationsPath) {
  const data = JSON.parse(fs.readFileSync(file, 'utf-8'));
  if (!Array.isArray(data.entries)) throw new Error(`${file} needs an "entries" array.`);
  const seen = new Set();
  for (const e of data.entries) {
    if (!e.written || !e.say || !e.form) throw new Error(`${file}: every entry needs written, say and form: ${JSON.stringify(e)}`);
    if (e.tag !== undefined && !PRONUNCIATION_TAGS.includes(e.tag)) throw new Error(`${file}: tag must be one of ${PRONUNCIATION_TAGS.join(', ')}: ${JSON.stringify(e)}`);
    if (seen.has(e.written)) throw new Error(`${file}: "${e.written}" is listed twice.`);
    seen.add(e.written);
  }
  const live = (e) => LIVE_PRONUNCIATION_TAGS.has(e.tag || 'ruled');
  // A record marked voiceOnly is right in one voice only; its names may still carry a per-voice entry.
  const asWritten = (data.asWritten?.tested || []).filter((t) => !t.voiceOnly).flatMap((t) => t.names);
  for (const w of asWritten) if (seen.has(w)) throw new Error(`${file}: "${w}" is both tested as written and given a respelling.`);
  return { paragraphPause: data.paragraphPause || null, regnal: data.regnal || [], asWritten, entries: data.entries.filter(live), held: data.entries.filter((e) => !live(e)) };
}

const escapeRegExp = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/**
 * The audio script's text with each listed name replaced by its respelling.
 * A name matches as a whole word, in the exact case written (or in capitals,
 * which gets the respelling in capitals). A possessive keeps its ending:
 * "Origen's" becomes "OR-ih-jen's". The longest written form is tried first.
 */
export function applyPronunciations(text, entries, voiceId = null) {
  const byWritten = new Map();
  for (const e of entries) {
    const say = (voiceId && e.voices?.[voiceId]) || e.say;
    byWritten.set(e.written, say);
    byWritten.set(e.written.toUpperCase(), say.toUpperCase());
  }
  const forms = [...byWritten.keys()].sort((a, b) => b.length - a.length).map(escapeRegExp);
  if (forms.length === 0) return text;
  const re = new RegExp(`(?<![\\p{L}\\p{M}\\p{N}_])(?:${forms.join('|')})(?![\\p{L}\\p{M}\\p{N}_])`, 'gu');
  return text.replace(re, (m) => byWritten.get(m));
}

/** The respellings a text would receive: [written, said, count], for the run's printout. */
export function pronunciationsUsed(text, entries, voiceId = null) {
  const out = [];
  for (const e of entries) {
    const say = (voiceId && e.voices?.[voiceId]) || e.say;
    const count = (text.match(new RegExp(`(?<![\\p{L}\\p{M}\\p{N}_])(?:${escapeRegExp(e.written)}|${escapeRegExp(e.written.toUpperCase())})(?![\\p{L}\\p{M}\\p{N}_])`, 'gu')) || []).length;
    if (count > 0) out.push([e.written, say, count]);
  }
  return out;
}

/**
 * The models that read an audio tag such as "[pause]" as direction. Any other
 * model (Daniel's eleven_multilingual_v2) speaks the tag aloud, so it is sent
 * the respelled text with no tags at all.
 */
export const AUDIO_TAG_MODELS = new Set(['eleven_v3', 'eleven_v4']);
export const readsAudioTags = (model) => AUDIO_TAG_MODELS.has(model);

/**
 * The text sent to ElevenLabs: the narration text with its names respelled,
 * the closing tag before its last sentence, the pause tag after every
 * paragraph but the last, and the open tag before it all. Given a model that
 * does not read audio tags, only the respellings apply. With no options it is
 * the text itself.
 */
export function requestTextFor(text, { openTag = null, closingTag = null, pronunciations = null, model = null, voiceId = null } = {}) {
  let out = pronunciations ? applyPronunciations(spellForSpeech(text, { regnal: pronunciations.regnal }).text, pronunciations.entries, voiceId) : text;
  if (model && !readsAudioTags(model)) return out;
  if (closingTag) {
    const at = lastSentenceStart(out);
    out = `${out.slice(0, at)}${closingTag} ${out.slice(at)}`;
  }
  if (pronunciations?.paragraphPause) out = out.replace(/\n{2,}/g, `\n\n${pronunciations.paragraphPause}\n\n`);
  if (openTag) out = `${openTag} ${out}`;
  return out;
}

/**
 * Paid settings are never inherited from the environment: a run that does
 * not name its voice and model on the command refuses to start. A person run
 * names the person voice with --person-voice-id and no default narrator.
 */
export function requirePaidSettings({ voiceId, model, people = false, personVoiceId = null, voiceSettings = null, outputFormat = null, openTag = null, closingTag = null }) {
  if (people && (openTag || closingTag) && !readsAudioTags(model)) {
    throw new Error(`--open-tag and --closing-tag need a model that reads audio tags (${[...AUDIO_TAG_MODELS].join(', ')}); ${model} would speak them.`);
  }
  if (!people && (openTag || closingTag)) {
    throw new Error('--open-tag and --closing-tag need --people: other runs send no tags.');
  }
  if (!outputFormat) {
    throw new Error('--output-format is required for a paid run and is never read from the environment.');
  }
  if (!voiceSettings) {
    throw new Error('--voice-settings is required for a paid run and is never read from the environment.');
  }
  if (people && voiceId) {
    throw new Error('a person run takes --person-voice-id, not --voice-id.');
  }
  if (!people && personVoiceId) {
    throw new Error('--person-voice-id needs --people: only a person run records person rows.');
  }
  requireVoiceAndModel(people ? { voiceFlag: '--person-voice-id', voiceId: personVoiceId, model } : { voiceId, model });
}

/**
 * The paid settings every narration tool needs: a voice and a model, named on
 * the command and never read from the environment. Each tool checks its own
 * other flags (the tree tool above; the story and site tools their output format).
 */
export function requireVoiceAndModel({ voiceId, model, voiceFlag = '--voice-id' }) {
  for (const [flag, value] of [[voiceFlag, voiceId], ['--model', model]]) {
    if (!value || value.startsWith('--')) {
      throw new Error(`${flag} is required and is never read from the environment.`);
    }
  }
}

/** The ids an --only value names: one id, or several separated by commas. */
export function onlyIds(only) {
  if (!only) return null;
  return only.split(',').map((id) => id.trim()).filter(Boolean);
}

/**
 * A paid run names, on the command, the run Mark approved after hearing its
 * sample and that run's character cap (CLAUDE.md, "Usage/credit discipline"). Without
 * both, or when the run plans more characters than its cap, it refuses to
 * start: before the key is read and before any request is sent.
 */
export function requireApprovedRun({ approvedRun, charCap }, plannedChars) {
  if (!approvedRun || approvedRun.startsWith('--')) {
    throw new Error('--approved-run "<name>" is required: the name of the run Mark approved after hearing its sample.');
  }
  if (!Number.isInteger(charCap) || charCap <= 0) {
    throw new Error('--char-cap <n> is required: the approved character limit for this run, a whole number above 0.');
  }
  if (plannedChars > charCap) {
    throw new Error(`this run plans ${plannedChars} characters, over its --char-cap of ${charCap}. Narrow it with --only or --limit, or get a higher cap approved.`);
  }
}

/** The manifest and file key for an era's brief: era-<num>. No census movement id starts with "era-". */
export function eraAudioId(era) {
  return `era-${era.num}`;
}

/** The eras that carry a brief, shaped as narration rows keyed by eraAudioId, for a run with --eras. */
export function eraRows(census) {
  return (census.eras || [])
    .filter((e) => e.longDescription && e.longDescription.trim())
    .map((e) => ({ id: eraAudioId(e), name: e.title, kind: 'era', longDescription: e.longDescription }));
}

export function audioPathFor(movementId) {
  return path.join(audioDir, `${movementId}.mp3`);
}

export function readManifest(file = manifestPath) {
  return fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf-8')) : {};
}

/**
 * The text to narrate for a movement: a built world's own compiled
 * `orientation.story` (paragraph array, each grounded in a real record)
 * when one exists, else the census `longDescription`. `existsFn`/`readFn`
 * are injected so tests never touch the real, still-growing worlds-data
 * directory.
 */
export const BRIEF_WORLD_IDS = new Set(['alexandria-catechetical', 'syriac-edessa-nisibis', 'post-apostolic-house-church', 'desert-monasticism', 'latin-pastoral-congregational-christianity']);

export function narrationTextFor(movement, { dataDir = worldsDataDir, existsFn = fs.existsSync, readFn = fs.readFileSync } = {}) {
  if (BRIEF_WORLD_IDS.has(movement.id)) return movement.longDescription;
  const dataPath = path.join(dataDir, `${movement.id}.json`);
  if (existsFn(dataPath)) {
    const data = JSON.parse(readFn(dataPath, 'utf-8'));
    const story = data?.orientation?.story;
    if (Array.isArray(story) && story.length > 0) {
      return story.map((p) => p.text).join('\n\n');
    }
  }
  return movement.longDescription;
}

/**
 * True when a movement is a built world with its own compiled
 * orientation.story. Its story is recorded in its Representative's voice
 * (generate_world_narration.mjs) and its tree page shows no tree recording
 * (generate_tree_pages.mjs, hasNarration), so the tree narration plans none.
 */
export function hasOwnWorldStory(movement, { dataDir = worldsDataDir, existsFn = fs.existsSync, readFn = fs.readFileSync } = {}) {
  if (BRIEF_WORLD_IDS.has(movement.id)) return false;
  const dataPath = path.join(dataDir, `${movement.id}.json`);
  if (!existsFn(dataPath)) return false;
  const story = JSON.parse(readFn(dataPath, 'utf-8'))?.orientation?.story;
  return Array.isArray(story) && story.length > 0;
}

/** sha256 (hex) of the exact narration text, as UTF-8 - the fingerprint a recording stores. */
export function narrationFingerprint(text) {
  return crypto.createHash('sha256').update(text, 'utf8').digest('hex');
}

/**
 * True when a manifest entry's stored `text_sha256` equals the fingerprint of
 * the text the movement narrates now. A missing entry or missing fingerprint
 * is not current.
 */
export function recordingMatchesText(entry, text) {
  return Boolean(entry && entry.text_sha256 && typeof text === 'string' && entry.text_sha256 === narrationFingerprint(text));
}

/**
 * Person rows are recorded in their own voice, only in a person run (--people);
 * every other run leaves them out.
 *
 * Movements that need a narration clip generated this run, in stable
 * (declared) order - never a claim about which ones already have one,
 * only which ones this run should act on given the options passed.
 */
export function planNarration(movements, { only, force, limit, charBudget = null, people = false, manifest = {}, textForFn = narrationTextFor, ownWorldStoryFn = hasOwnWorldStory }) {
  const withText = movements.filter((m) => m.longDescription && m.longDescription.trim());
  const skippedNoText = movements.length - withText.length;
  const skippedBuiltWorld = withText.filter((m) => ownWorldStoryFn(m)).map((m) => m.id);
  const notBuilt = withText.filter((m) => !skippedBuiltWorld.includes(m.id));
  const skippedPerson = people ? [] : notBuilt.filter((m) => m.kind === 'person').map((m) => m.id);
  const skippedNotPerson = people ? notBuilt.filter((m) => m.kind !== 'person').map((m) => m.id) : [];
  let candidates = notBuilt.filter((m) => (people ? m.kind === 'person' : m.kind !== 'person'));

  const ids = onlyIds(only);
  if (ids) {
    candidates = candidates.filter((m) => ids.includes(m.id));
  }

  const alreadyNarrated = [];
  const stale = [];
  let toGenerate = candidates.filter((m) => {
    if (!manifest[m.id]) return true;
    if (!recordingMatchesText(manifest[m.id], textForFn(m))) {
      stale.push(m.id);
      return true;
    }
    if (!force) {
      alreadyNarrated.push(m.id);
      return false;
    }
    return true;
  });

  if (limit !== null) toGenerate = toGenerate.slice(0, limit);

  let skippedBudget = 0;
  if (charBudget !== null) {
    const withinBudget = [];
    let total = 0;
    for (const m of toGenerate) {
      const len = textForFn(m).length;
      if (total + len > charBudget) break;
      total += len;
      withinBudget.push(m);
    }
    skippedBudget = toGenerate.length - withinBudget.length;
    toGenerate = withinBudget;
  }

  return { toGenerate, alreadyNarrated, stale, skippedNoText, skippedBuiltWorld, skippedPerson, skippedNotPerson, skippedBudget };
}

/**
 * The voice id to narrate a given movement with: its own override from
 * tree-narration-voices.mjs when one has been chosen, else the default
 * narrator. `voiceMap` is injected so tests never depend on the real,
 * mostly-still-blank override file.
 */
export function resolveVoiceId(movementId, { voiceMap = voiceOverrides, defaultVoiceId }) {
  const override = voiceMap[movementId];
  return override && override.trim() ? override.trim() : defaultVoiceId;
}

/**
 * One ElevenLabs TTS call. `fetchImpl` is injected so tests never make a
 * real network call - production always passes the real global fetch.
 * `modelId` is required (never defaulted). `outputFormat`, when given, is
 * sent as ElevenLabs' `output_format` query parameter (e.g. mp3_44100_64).
 * Returns the audio and the credits ElevenLabs reports charging.
 */
export async function synthesizeWithCost(text, { apiKey, voiceId, modelId, outputFormat = null, voiceSettings = defaultVoiceSettings, continuity = null, fetchImpl = fetch }) {
  if (!modelId) throw new Error('synthesize: modelId is required');
  const url = ELEVENLABS_TTS_URL(voiceId) + (outputFormat ? `?output_format=${encodeURIComponent(outputFormat)}` : '');
  const response = await fetchImpl(url, {
    method: 'POST',
    headers: {
      'xi-api-key': apiKey,
      'Content-Type': 'application/json',
      Accept: !outputFormat || outputFormat.startsWith('mp3_') ? 'audio/mpeg' : '*/*',
    },
    body: JSON.stringify({
      text,
      model_id: modelId,
      voice_settings: voiceSettings,
      ...(continuity || {}),
    }),
    signal: AbortSignal.timeout(180000),
  });
  if (!response.ok) {
    const detail = await response.text().catch(() => '');
    throw new Error(`ElevenLabs TTS failed (${response.status}): ${detail.slice(0, 300)}`);
  }
  const arrayBuffer = await response.arrayBuffer();
  const cost = Number(response.headers?.get?.('character-cost') || 0);
  const requestId = response.headers?.get?.('request-id') || null;
  return { audio: Buffer.from(arrayBuffer), cost, requestId };
}

export async function synthesize(text, options) {
  return (await synthesizeWithCost(text, options)).audio;
}

/** A brief's paragraphs: split on blank lines, exactly as align_tree_narration.py's paragraphs() splits them. */
export function splitParagraphs(text) {
  return text.split('\n\n');
}

/**
 * Speaking rate used to size chunks: 148 words a minute, the rate measured on
 * the person voice's whole-brief recordings (Mark's chunking ruling, 2026-11-28).
 */
export const WORDS_PER_MINUTE = 148;
/** A chunk aims at 1:30 to 2:00 of speech; the target is the middle, 1:45. */
export const CHUNK_TARGET_SECONDS = 105;
/** A chunk may run to about 2:30 rather than split a paragraph; a brief under that is one request. */
export const CHUNK_MAX_SECONDS = 150;

export const wordCount = (text) => text.split(/\s+/).filter(Boolean).length;
export const speechSeconds = (words, wpm = WORDS_PER_MINUTE) => (words * 60) / wpm;

/**
 * Consecutive paragraphs grouped into chunks, broken only at paragraph
 * boundaries. A brief that fits in CHUNK_MAX_SECONDS is one chunk. Otherwise
 * the boundaries are the ones that keep every chunk at or under the maximum
 * (a single paragraph longer than that stands alone, never split) and put the
 * chunks nearest the target: the least total squared distance from
 * CHUNK_TARGET_SECONDS. Returns, per chunk, its first and last paragraph
 * index, its words and its estimated seconds.
 */
export function chunkParagraphs(paragraphs, { wpm = WORDS_PER_MINUTE, target = CHUNK_TARGET_SECONDS, max = CHUNK_MAX_SECONDS } = {}) {
  const words = paragraphs.map(wordCount);
  const n = words.length;
  const span = (i, j) => words.slice(i, j + 1).reduce((x, y) => x + y, 0);
  const chunk = (i, j) => ({ first: i, last: j, words: span(i, j), seconds: speechSeconds(span(i, j), wpm) });
  if (n === 0) return [];
  if (speechSeconds(span(0, n - 1), wpm) <= max) return [chunk(0, n - 1)];
  // best[i]: least cost of chunking paragraphs i..n-1, and where its first chunk ends.
  const best = new Array(n + 1).fill(null);
  best[n] = { cost: 0, end: null };
  for (let i = n - 1; i >= 0; i--) {
    for (let j = i; j < n; j++) {
      const secs = speechSeconds(span(i, j), wpm);
      if (secs > max && j > i) break;
      const cost = (secs - target) ** 2 + best[j + 1].cost;
      if (!best[i] || cost < best[i].cost) best[i] = { cost, end: j };
    }
  }
  const out = [];
  for (let i = 0; i < n; i = best[i].end + 1) out.push(chunk(i, best[i].end));
  return out;
}

/**
 * One request per chunk. Each chunk's text gets its respellings and tags as a
 * whole-brief request does (the pause tag between its own paragraphs, on a
 * model that reads tags); the open tag goes on the first chunk and the closing
 * tag before the last sentence of the last. previous_text and next_text are the
 * neighbouring chunks, respelled and without tags, so the voice reads each
 * chunk as part of the whole.
 */
export function chunkRequestsFor(text, { openTag = null, closingTag = null, pronunciations = null, model = null, voiceId = null } = {}) {
  const paras = splitParagraphs(text);
  const chunks = chunkParagraphs(paras);
  const raw = chunks.map((c) => paras.slice(c.first, c.last + 1).join('\n\n'));
  const context = (t) => (pronunciations ? applyPronunciations(spellForSpeech(t, { regnal: pronunciations.regnal }).text, pronunciations.entries, voiceId) : t);
  const last = chunks.length - 1;
  return chunks.map((c, i) => ({
    ...c,
    chars: raw[i].length,
    text: requestTextFor(raw[i], { openTag: i === 0 ? openTag : null, closingTag: i === last ? closingTag : null, pronunciations, model, voiceId }),
    previous_text: i > 0 ? context(raw[i - 1]) : null,
    next_text: i < last ? context(raw[i + 1]) : null,
  }));
}

/**
 * The continuity fields for one chunk request, as the ElevenLabs reference
 * for POST /v1/text-to-speech/{voice_id} documents them: previous_text and
 * next_text, and previous_request_ids ("A maximum of 3 request_ids can be
 * sent"). The request-stitching guide says stitching "is not available for the
 * eleven_v3 model", so that model gets the text fields only.
 */
export const MAX_PREVIOUS_REQUEST_IDS = 3;
export const STITCHING_UNAVAILABLE_MODELS = new Set(['eleven_v3']);
export function continuityFields(request, priorRequestIds, model) {
  const out = {};
  if (request.previous_text) out.previous_text = request.previous_text;
  if (request.next_text) out.next_text = request.next_text;
  const ids = priorRequestIds.filter(Boolean).slice(-MAX_PREVIOUS_REQUEST_IDS);
  if (ids.length > 0 && !STITCHING_UNAVAILABLE_MODELS.has(model)) out.previous_request_ids = ids;
  return out;
}

/**
 * The format each chunk segment is requested in, so the brief is encoded
 * only once, at the end. ElevenLabs: "PCM and WAV formats with 44.1kHz sample
 * rate requires you to be subscribed to Pro tier or above", and "MP3 with
 * 192kbps bitrate requires you to be subscribed to Creator tier or above".
 */
export const SEGMENT_SAMPLE_RATE = 44100;
const BELOW_PRO_TIERS = { free: 'mp3_44100_128', starter: 'mp3_44100_128', creator: 'mp3_44100_192' };
export function segmentFormatForTier(tier) {
  const fallback = BELOW_PRO_TIERS[String(tier || '').toLowerCase()];
  if (fallback) return { format: fallback, note: `account tier "${tier}" does not allow pcm_44100; segments fall back to ${fallback}, the highest MP3 it allows` };
  return { format: 'pcm_44100', note: `account tier "${tier}" allows pcm_44100` };
}

/** The account's subscription tier: a read of /v1/user/subscription, which generates no audio and costs nothing. */
export async function fetchSubscriptionTier({ apiKey, fetchImpl = fetch }) {
  const response = await fetchImpl('https://api.elevenlabs.io/v1/user/subscription', { headers: { 'xi-api-key': apiKey }, signal: AbortSignal.timeout(30000) });
  if (!response.ok) throw new Error(`ElevenLabs subscription lookup failed (${response.status})`);
  return (await response.json()).tier;
}

/** ffmpeg's version line; a missing ffmpeg stops the run before any request. */
export function requireFfmpeg(execImpl = execFileSync) {
  try {
    return String(execImpl('ffmpeg', ['-version'], { encoding: 'utf-8' })).split('\n')[0];
  } catch {
    throw new Error('ffmpeg is not installed: a chunked run joins and encodes its segments with ffmpeg, so it stops here.');
  }
}

/**
 * The pause between paragraphs, in seconds. Measured 2026-11-28 on the
 * whole-brief recording cft-website/audio/tree/tertullian-s-voice.mp3: its
 * paragraph starts were placed with align_tree_narration.py's faster-whisper
 * matching, and `ffmpeg -af silencedetect=noise=-48dB:d=0.25` (a sample-level
 * threshold that sits just above that recording's pause floor of about -60 to
 * -63 dBFS RMS) found the pause before each. Before about 140 s the three
 * paragraph pauses are 1.51, 0.85 and 1.04 s; the median is 1.04 s. After 140 s
 * that recording's floor rises to about -50 dBFS and no pause clears the
 * threshold, so those joins could not be measured.
 */
export const JOIN_PAUSE_SECONDS = 1.04;
/** The segment's own lead-in kept before its first sound. */
export const JOIN_LEAD_SECONDS = 0.05;
/** The equal-power crossfade where two segments meet, inside their room tone. */
export const JOIN_CROSSFADE_SECONDS = 0.02;
/** Frames quieter than this (RMS, 10 ms) are pause; the floor above is about -60 dBFS. */
export const SILENCE_THRESHOLD_DB = -48;
const FRAME_SECONDS = 0.01;
/** Sound must last this many frames to count as speech, so a lone tick does not end a pause. */
const MIN_SOUND_FRAMES = 3;

/**
 * Trailing room tone a segment keeps after its last sound, so that its tail,
 * the next segment's lead-in and the crossfade they share add up to the pause:
 * tail + lead - crossfade = pause.
 */
export function tailKeepSeconds(pause = JOIN_PAUSE_SECONDS, lead = JOIN_LEAD_SECONDS, crossfade = JOIN_CROSSFADE_SECONDS) {
  return pause - lead + crossfade;
}

/** 16-bit little-endian PCM to samples from -1 to 1, and back. */
export function pcm16ToFloat(buf) {
  const out = new Float32Array(Math.floor(buf.length / 2));
  for (let i = 0; i < out.length; i++) out[i] = buf.readInt16LE(i * 2) / 32768;
  return out;
}
export function floatToPcm16(samples) {
  const buf = Buffer.alloc(samples.length * 2);
  for (let i = 0; i < samples.length; i++) buf.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(samples[i] * 32768))), i * 2);
  return buf;
}

/** RMS level of each 10 ms frame, in dBFS. */
export function frameLevelsDb(samples, rate = SEGMENT_SAMPLE_RATE) {
  const w = Math.round(rate * FRAME_SECONDS);
  const n = Math.floor(samples.length / w);
  const out = new Float64Array(n);
  for (let f = 0; f < n; f++) {
    let sum = 0;
    for (let i = f * w; i < (f + 1) * w; i++) sum += samples[i] * samples[i];
    out[f] = 10 * Math.log10(sum / w + 1e-12);
  }
  return out;
}

/**
 * The pause threshold for one segment: SILENCE_THRESHOLD_DB, or 6 dB above the
 * segment's own floor (its 5th-percentile frame) when that floor is higher.
 */
export function silenceThresholdFor(levels) {
  if (levels.length === 0) return SILENCE_THRESHOLD_DB;
  const sorted = Array.from(levels).sort((a, b) => a - b);
  const floor = sorted[Math.floor(sorted.length * 0.05)];
  return Math.max(SILENCE_THRESHOLD_DB, floor + 6);
}

/** First and last sample of sound (MIN_SOUND_FRAMES frames or more above the threshold). */
export function soundBounds(samples, rate = SEGMENT_SAMPLE_RATE, threshold = null) {
  const levels = frameLevelsDb(samples, rate);
  const t = threshold ?? silenceThresholdFor(levels);
  const w = Math.round(rate * FRAME_SECONDS);
  const loud = Array.from(levels, (v) => v > t);
  const runStart = (f) => loud.slice(f, f + MIN_SOUND_FRAMES).length === MIN_SOUND_FRAMES && loud.slice(f, f + MIN_SOUND_FRAMES).every(Boolean);
  let first = -1;
  for (let f = 0; f < loud.length; f++) if (runStart(f)) { first = f; break; }
  if (first < 0) throw new Error('segment has no speech above its pause threshold');
  let last = first;
  for (let f = loud.length - MIN_SOUND_FRAMES; f >= 0; f--) if (runStart(f)) { last = f + MIN_SOUND_FRAMES - 1; break; }
  return { start: first * w, end: Math.min(samples.length, (last + 1) * w), threshold: t };
}

/**
 * a then b, overlapping by n samples in an equal-power crossfade: a fades by
 * cos and b rises by sin over the overlap, so uncorrelated room tone keeps
 * its level through the join.
 */
export function equalPowerCrossfade(a, b, n) {
  const k = Math.min(n, a.length, b.length);
  const out = new Float32Array(a.length + b.length - k);
  out.set(a.subarray(0, a.length - k), 0);
  for (let i = 0; i < k; i++) {
    const x = ((i + 0.5) / k) * (Math.PI / 2);
    out[a.length - k + i] = a[a.length - k + i] * Math.cos(x) + b[i] * Math.sin(x);
  }
  out.set(b.subarray(k), a.length);
  return out;
}

/**
 * A stretch of the segment's own room tone `want` samples long: its trailing
 * quiet (or, when that is too short, its quietest 100 ms), looped with
 * equal-power crossfades. Used only when a segment ends with less quiet than
 * the pause needs; never digital silence.
 */
export function roomToneFrom(samples, soundEnd, want, rate = SEGMENT_SAMPLE_RATE, crossfade = JOIN_CROSSFADE_SECONDS) {
  const xf = Math.round(rate * crossfade);
  let source = samples.subarray(soundEnd);
  if (source.length < 5 * xf) {
    const w = Math.round(rate * 0.1);
    let best = 0;
    let bestEnergy = Infinity;
    for (let s = 0; s + w <= samples.length; s += Math.round(rate * FRAME_SECONDS)) {
      let e = 0;
      for (let i = s; i < s + w; i++) e += samples[i] * samples[i];
      if (e < bestEnergy) { bestEnergy = e; best = s; }
    }
    source = samples.subarray(best, best + w);
  }
  let tone = Float32Array.from(source);
  while (tone.length < want + xf) tone = equalPowerCrossfade(tone, source, xf);
  return tone.subarray(0, want);
}

/**
 * A segment trimmed for joining: `lead` seconds of its own quiet before its
 * first sound (or what it has), and `tail` seconds after its last, extended
 * from its own room tone when it ends with less.
 */
export function trimSegment(samples, { rate = SEGMENT_SAMPLE_RATE, lead = JOIN_LEAD_SECONDS, tail = tailKeepSeconds(), crossfade = JOIN_CROSSFADE_SECONDS } = {}) {
  const { start, end, threshold } = soundBounds(samples, rate);
  const leadN = Math.round(rate * lead);
  const tailN = Math.round(rate * tail);
  const from = Math.max(0, start - leadN);
  const have = samples.length - end;
  let out;
  if (have >= tailN) {
    out = samples.slice(from, end + tailN);
  } else {
    const kept = samples.slice(from);
    const xf = Math.min(Math.round(rate * crossfade), have);
    const extension = roomToneFrom(samples, end, tailN - have + xf, rate, crossfade);
    out = equalPowerCrossfade(kept, extension, xf);
  }
  return { samples: out, soundStart: start - from, soundEnd: end - from, threshold };
}

/**
 * Chunk segments joined into one brief. Returns the samples and, for each
 * join, the time where the two segments meet (the middle of the crossfade),
 * the quiet between the last sound before it and the first sound after it,
 * and the pause threshold the two segments used.
 */
export function joinSegments(segments, { rate = SEGMENT_SAMPLE_RATE, pause = JOIN_PAUSE_SECONDS, lead = JOIN_LEAD_SECONDS, crossfade = JOIN_CROSSFADE_SECONDS } = {}) {
  const tail = tailKeepSeconds(pause, lead, crossfade);
  const trimmed = segments.map((s) => trimSegment(s, { rate, lead, tail, crossfade }));
  const xf = Math.round(rate * crossfade);
  let out = trimmed[0].samples;
  const joins = [];
  for (let k = 1; k < trimmed.length; k++) {
    const prev = trimmed[k - 1];
    const prevStart = out.length - prev.samples.length;
    const n = Math.min(xf, out.length, trimmed[k].samples.length);
    const at = out.length - n;
    joins.push({
      at: (at + n / 2) / rate,
      pause_start: (prevStart + prev.soundEnd) / rate,
      pause_end: (at + trimmed[k].soundStart) / rate,
      threshold_db: Math.max(prev.threshold, trimmed[k].threshold),
    });
    out = equalPowerCrossfade(out, trimmed[k].samples, n);
  }
  return { samples: out, joins };
}

/** Raw 16-bit mono samples of a segment: PCM as sent, or an MP3 decoded once by ffmpeg. */
export function segmentSamples(audio, format, execImpl = execFileSync) {
  if (format.startsWith('pcm_')) return pcm16ToFloat(audio);
  const raw = execImpl('ffmpeg', ['-v', 'error', '-f', 'mp3', '-i', 'pipe:0', '-f', 's16le', '-ac', '1', '-ar', String(SEGMENT_SAMPLE_RATE), 'pipe:1'], { input: audio, maxBuffer: 1 << 30 });
  return pcm16ToFloat(raw);
}

/** The joined brief, encoded once by ffmpeg at the output format (e.g. mp3_44100_64). */
export function encodeOnce(samples, outputFormat, outFile, execImpl = execFileSync) {
  const [, rate, kbps] = outputFormat.match(/^mp3_(\d+)_(\d+)$/);
  execImpl('ffmpeg', ['-v', 'error', '-y', '-f', 's16le', '-ar', String(SEGMENT_SAMPLE_RATE), '-ac', '1', '-i', 'pipe:0', '-ar', rate, '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', `${kbps}k`, outFile], { input: floatToPcm16(samples), maxBuffer: 1 << 30 });
}

export const narrationCacheDir = path.join(__dirname, '.narration-cache');

/** A brief's folder in the segment cache (gitignored): its kept chunks and its join sidecar. */
export function cacheDirFor(movementId, root = narrationCacheDir) {
  return path.join(root, movementId);
}

/** The join sidecar, read by check_narration_joins.py. It lives in the cache, never on the site. */
export function joinsPathFor(movementId, root = narrationCacheDir) {
  return path.join(cacheDirFor(movementId, root), `${movementId}.joins.json`);
}

const fmtTime = (secs) => `${Math.floor(secs / 60)}:${String(Math.round(secs % 60)).padStart(2, '0')}`;

/** One line per chunk: its paragraphs, words, estimated time and characters sent. */
export function describeChunks(requests) {
  let at = 0;
  return requests.map((r, i) => {
    const line = `    chunk ${i + 1}/${requests.length}: paragraphs ${r.first + 1}-${r.last + 1}, ${r.words} words, ~${fmtTime(r.seconds)} (starts ~${fmtTime(at)}), ${r.text.length} chars sent`;
    at += r.seconds;
    return line;
  });
}

export const voiceReferencesPath = path.join(__dirname, 'tree-narration-voice-references.json');
export const chunkCheckScript = path.join(__dirname, 'check_narration_chunk.py');
/** A failing chunk is requested again up to this many attempts in all. */
export const MAX_CHUNK_ATTEMPTS = 3;
/** A one-piece brief with a failing minute is requested again up to this many attempts in all. */
export const MAX_BRIEF_ATTEMPTS = 3;
/** The gain that brings a recording to the loudness target never lifts its true peak above this. */
export const TRUE_PEAK_CEILING_DBTP = -1;
/**
 * Every recording, person or tradition, is brought to this integrated loudness
 * (ffmpeg ebur128) by one linear gain before its single encode, so no recording
 * plays louder than another (Mark, 2026-11-28). It is Daniel's measured level:
 * his six tradition recordings read -23.2 to -23.7 LUFS.
 */
export const LOUDNESS_TARGET_LUFS = -23.5;

/** Voice id -> { integrated_lufs, median_f0_hz, measured_from }, as check_narration_chunk.py reads them. */
export function loadVoiceReferences(file = voiceReferencesPath) {
  return JSON.parse(fs.readFileSync(file, 'utf-8')).voices;
}

/** python3 with numpy and parselmouth; checked before any paid request, since every chunk or brief is measured. */
export function requireChunkCheck(spawnImpl = spawnSync) {
  const r = spawnImpl('python3', ['-c', 'import numpy, parselmouth'], { encoding: 'utf-8' });
  if (r.error || r.status !== 0) throw new Error('the chunk check needs python3 with numpy and praat-parselmouth (pip install praat-parselmouth), so the run stops here.');
}

/**
 * One chunk measured by check_narration_chunk.py: its samples written as 16-bit
 * PCM to a temporary file, the script's JSON report returned. With perMinute,
 * a whole brief judged minute by minute. Exit 0 is a pass or an ungated voice,
 * 1 a fail; anything else stops the run.
 */
export function checkChunkWithScript(samples, voiceId, { spawnImpl = spawnSync, perMinute = false } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'narration-chunk-'));
  const file = path.join(dir, 'chunk.pcm');
  try {
    fs.writeFileSync(file, floatToPcm16(samples));
    const r = spawnImpl('python3', [chunkCheckScript, file, '--voice-id', voiceId, '--rate', String(SEGMENT_SAMPLE_RATE), ...(perMinute ? ['--per-minute'] : [])], { encoding: 'utf-8' });
    if (r.error || (r.status !== 0 && r.status !== 1)) throw new Error(`check_narration_chunk.py failed (${r.status}): ${(r.stdout || '').trim()} ${(r.stderr || '').trim().slice(-300)}`);
    return JSON.parse(r.stdout);
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
}

/**
 * The attempt to keep: of those that pass (or are not gated), the one with the
 * lowest score, the sum of its loudness and F0 deviations each divided by its
 * threshold. Null when none passes.
 */
export function pickAttempt(attempts) {
  const ok = attempts.filter((a) => a.check.pass !== false);
  if (ok.length === 0) return null;
  return ok.reduce((best, a) => ((a.check.score ?? Infinity) < (best.check.score ?? Infinity) ? a : best));
}

/** The attempt closest to the reference, passing or not: what a failed chunk reports. */
export function closestAttempt(attempts) {
  return attempts.reduce((best, a) => ((a.check.score ?? Infinity) < (best.check.score ?? Infinity) ? a : best));
}

/** Raised when the next request would take the run past --char-cap; the run stops. */
export class CharCapReached extends Error {}

/** Counts a request's characters against the cap before it is sent. A null budget counts nothing. */
export function reserveChars(budget, chars, what) {
  if (!budget) return;
  if (budget.used + chars > budget.cap) {
    throw new CharCapReached(`${what} would send ${chars} characters, taking the run to ${budget.used + chars}, over its --char-cap of ${budget.cap}; stopped before the request.`);
  }
  budget.used += chars;
}

/**
 * The one linear gain that brings a chunk's integrated loudness to the
 * reference, lowered when needed so that its true peak (which scales with the
 * same gain) stays at or below the ceiling. No reference: no gain.
 */
export function loudnessGain({ lufs, truePeak, targetLufs, ceiling = TRUE_PEAK_CEILING_DBTP }) {
  if (targetLufs === null || targetLufs === undefined) return { gainDb: 0, linear: 1, clamped: false, matched: false };
  const want = targetLufs - lufs;
  const room = ceiling - truePeak;
  const gainDb = Math.min(want, room);
  return { gainDb, linear: 10 ** (gainDb / 20), clamped: room < want, matched: true };
}

const signedDb = (v) => `${v >= 0 ? '+' : ''}${v.toFixed(2)} dB`;
/**
 * The line a run prints for one recording's gain: the level measured, the gain
 * applied, and the result (as measured from the delivered file when given,
 * else as the arithmetic predicts).
 */
export function describeGain(measured, gain, result = null, targetLufs = LOUDNESS_TARGET_LUFS) {
  const after = result || { lufs: measured.lufs + gain.gainDb, true_peak_dbtp: measured.true_peak_dbtp + gain.gainDb };
  return `measured ${fmtNum(measured.lufs)} LUFS, true peak ${fmtNum(measured.true_peak_dbtp)} dBTP; gain ${signedDb(gain.gainDb)} toward ${targetLufs} LUFS${gain.clamped ? ` (held to keep the true peak at or below ${TRUE_PEAK_CEILING_DBTP} dBTP)` : ''}; result ${fmtNum(after.lufs)} LUFS, true peak ${fmtNum(after.true_peak_dbtp)} dBTP`;
}

export function applyGain(samples, linear) {
  return linear === 1 ? samples : Float32Array.from(samples, (v) => v * linear);
}

/** Integrated loudness (LUFS) and true peak (dBTP) from ffmpeg ebur128's summary, as check_narration_chunk.py reads them. */
export function parseEbur128Summary(stderr) {
  const summary = stderr.slice(stderr.lastIndexOf('Summary:'));
  const i = summary.match(/I:\s+(-?[\d.]+|-inf) LUFS/);
  const tp = summary.match(/True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS/);
  if (!i || !tp) throw new Error('ffmpeg ebur128 printed no summary');
  return { lufs: Number(i[1]), true_peak_dbtp: Number(tp[1]) };
}

/** A file's integrated loudness and true peak, by ffmpeg ebur128. */
export function measureFileLoudness(file, spawnImpl = spawnSync) {
  const r = spawnImpl('ffmpeg', ['-nostdin', '-v', 'info', '-i', file, '-af', 'ebur128=peak=true', '-f', 'null', '-'], { encoding: 'utf-8', maxBuffer: 1 << 30 });
  if (r.error || r.status !== 0) throw new Error(`ffmpeg could not measure ${file}: ${(r.stderr || '').slice(-300)}`);
  return parseEbur128Summary(r.stderr);
}

/**
 * Samples' loudness and true peak as the delivered file will read: encoded at
 * the output format into a temporary file that is measured and deleted. The
 * MP3 encoder reads a little quieter than its PCM (Tertullian's Alice take:
 * -21.7 LUFS as PCM, -22.1 as 128 kbps MP3), so the gain is worked out from
 * the encoded level; the delivered file is still one encode of the PCM.
 */
export function measureEncodedLoudness(samples, outputFormat, { execImpl = execFileSync, spawnImpl = spawnSync } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'narration-level-'));
  try {
    const file = path.join(dir, 'level.mp3');
    encodeOnce(samples, outputFormat, file, execImpl);
    return measureFileLoudness(file, spawnImpl);
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
}

/**
 * One recording brought to LOUDNESS_TARGET_LUFS and encoded once: its level
 * measured as the output format reads it, one linear gain (held at the true
 * peak ceiling), the single encode of the gained PCM, and the delivered file
 * measured again. Returns the measures before and after and the gain.
 */
export function levelAndEncode(samples, outputFormat, outFile, { execImpl = execFileSync, measureEncoded = (x, f) => measureEncodedLoudness(x, f, { execImpl }), measureFile = measureFileLoudness } = {}) {
  const measured = measureEncoded(samples, outputFormat);
  const gain = loudnessGain({ lufs: measured.lufs, truePeak: measured.true_peak_dbtp, targetLufs: LOUDNESS_TARGET_LUFS });
  encodeOnce(applyGain(samples, gain.linear), outputFormat, outFile, execImpl);
  return { measured, gain, result: measureFile(outFile) };
}

const sha256 = (s) => crypto.createHash('sha256').update(s, 'utf8').digest('hex');
/** A chunk's text hash: its request text and the context it was read in. */
export const chunkTextHash = (r) => sha256(JSON.stringify({ text: r.text, previous_text: r.previous_text || null, next_text: r.next_text || null }));
/** A brief's settings hash: everything else that shapes a chunk's audio. */
export const chunkSettingsHash = ({ voiceId, model, voiceSettings, segmentFormat }) => sha256(JSON.stringify({ voiceId, model, voiceSettings, segmentFormat }));

const cachedChunkPaths = (dir, n) => ({ pcm: path.join(dir, `chunk-${n}.pcm`), meta: path.join(dir, `chunk-${n}.json`) });

/** Saves a kept chunk: its PCM before any gain, and its hashes, request id and measures. */
export function writeCachedChunk(dir, n, { samples, check, requestId, attempt, cost }, { textHash, settingsHash }) {
  fs.mkdirSync(dir, { recursive: true });
  const p = cachedChunkPaths(dir, n);
  fs.writeFileSync(p.pcm, floatToPcm16(samples));
  fs.writeFileSync(p.meta, JSON.stringify({ chunk: n, text_sha256: textHash, settings_sha256: settingsHash, request_id: requestId, attempt, credits: cost, sample_rate: SEGMENT_SAMPLE_RATE, lufs: check.lufs, true_peak_dbtp: check.true_peak_dbtp, f0_median_hz: check.f0_median_hz, pass: check.pass, score: check.score }, null, 1) + '\n');
}

/** A cached chunk whose hashes match, as { hit: true, samples, check, requestId }, else { hit: false, reason }. */
export function readCachedChunk(dir, n, { textHash, settingsHash }) {
  const p = cachedChunkPaths(dir, n);
  if (!fs.existsSync(p.meta) || !fs.existsSync(p.pcm)) return { hit: false, reason: 'not cached' };
  const meta = JSON.parse(fs.readFileSync(p.meta, 'utf-8'));
  if (meta.text_sha256 !== textHash) return { hit: false, reason: 'cached from different text' };
  if (meta.settings_sha256 !== settingsHash) return { hit: false, reason: 'cached with different settings' };
  return { hit: true, samples: pcm16ToFloat(fs.readFileSync(p.pcm)), requestId: meta.request_id, check: { lufs: meta.lufs, true_peak_dbtp: meta.true_peak_dbtp, f0_median_hz: meta.f0_median_hz, pass: meta.pass, score: meta.score } };
}

/** For a --retake-chunk run: whether every other chunk is cached with matching hashes. */
export function retakeCacheStatus(requests, retakeChunk, { dir, settingsHash }) {
  if (retakeChunk > requests.length) return { ok: false, rows: [], problem: `--retake-chunk ${retakeChunk}, but this brief has ${requests.length} chunk${requests.length === 1 ? '' : 's'}` };
  const rows = requests.map((r, i) => (i + 1 === retakeChunk ? { chunk: i + 1, retake: true } : { chunk: i + 1, ...readCachedChunk(dir, i + 1, { textHash: chunkTextHash(r), settingsHash }) }));
  const misses = rows.filter((row) => !row.retake && !row.hit);
  return { ok: misses.length === 0, rows, problem: misses.length ? misses.map((m) => `chunk ${m.chunk}: ${m.reason}`).join('; ') : null };
}

const fmtNum = (v, digits = 1) => (v === null || v === undefined ? 'n/a' : Number(v).toFixed(digits));
const verdictOf = (check) => (check.pass === null ? 'not gated (no reference)' : check.pass ? 'pass' : `FAIL (${check.reasons.join('; ')})`);

/**
 * One chunk, requested until it passes the check or MAX_CHUNK_ATTEMPTS have
 * been made, each with the same text, settings and continuity fields, each
 * counted against the cap before it is sent. Returns the kept attempt and the
 * credits spent; throws (with .cost) when no attempt passes.
 */
export async function recordChunk(index, total, r, { continuity, apiKey, voiceId, model, segmentFormat, voiceSettings, budget = null, fetchImpl = fetch, execImpl = execFileSync, checkImpl = checkChunkWithScript, log = console.log }) {
  const attempts = [];
  let cost = 0;
  for (let a = 1; a <= MAX_CHUNK_ATTEMPTS; a++) {
    try {
      reserveChars(budget, r.text.length, `chunk ${index + 1}/${total} attempt ${a}/${MAX_CHUNK_ATTEMPTS}`);
    } catch (err) {
      err.cost = cost;
      throw err;
    }
    const got = await synthesizeWithCost(r.text, { apiKey, voiceId, modelId: model, outputFormat: segmentFormat, voiceSettings, continuity, fetchImpl });
    cost += got.cost;
    const samples = segmentSamples(got.audio, segmentFormat, execImpl);
    const check = checkImpl(samples, voiceId);
    attempts.push({ attempt: a, samples, check, requestId: got.requestId, cost: got.cost });
    log(`    chunk ${index + 1}/${total} attempt ${a}/${MAX_CHUNK_ATTEMPTS}: LUFS ${fmtNum(check.lufs)} F0 ${fmtNum(check.f0_median_hz)} Hz ${verdictOf(check)} credits=${got.cost} chars=${r.text.length} continuity=${Object.keys(continuity).join(',') || '(none)'} request-id=${got.requestId}`);
    if (check.pass !== false) break;
  }
  const kept = pickAttempt(attempts);
  if (!kept) {
    const near = closestAttempt(attempts);
    const err = new Error(`chunk ${index + 1}/${total} failed the voice check on all ${attempts.length} attempts (closest: attempt ${near.attempt}, LUFS ${fmtNum(near.check.lufs)}, F0 ${fmtNum(near.check.f0_median_hz)} Hz); no file written.`);
    err.cost = cost;
    throw err;
  }
  return { kept, cost, attempts: attempts.length };
}

/**
 * Kept chunks joined into one brief: each gets its loudness-matching gain
 * first, then they are trimmed and crossfaded, and the joined brief is brought
 * to LOUDNESS_TARGET_LUFS as the output format reads it and encoded once.
 */
export function assembleBrief(chunks, { targetLufs, outputFormat, outFile, execImpl = execFileSync, levelImpl = {} }) {
  const gains = chunks.map((c) => loudnessGain({ lufs: c.check.lufs, truePeak: c.check.true_peak_dbtp, targetLufs }));
  const { samples, joins } = joinSegments(chunks.map((c, i) => applyGain(c.samples, gains[i].linear)));
  const level = levelAndEncode(samples, outputFormat, outFile, { execImpl, ...levelImpl });
  return { joins, gains, level, seconds: samples.length / SEGMENT_SAMPLE_RATE };
}

/**
 * Record one brief in chunks: each chunk requested with its continuity fields
 * and checked (recordChunk), kept chunks saved to the cache, then gain-matched,
 * joined and encoded once. With retakeChunk, only that chunk is requested and
 * the others come from the cache, which must match; a miss stops before any
 * request. Returns what the manifest and sidecar record.
 */
export async function recordChunked(movement, { requests, apiKey, voiceId, model, segmentFormat, outputFormat, voiceSettings, outFile, retakeChunk = null, budget = null, cacheRoot = narrationCacheDir, fetchImpl = fetch, execImpl = execFileSync, checkImpl = checkChunkWithScript, levelImpl = {}, log = console.log }) {
  const dir = cacheDirFor(movement.id, cacheRoot);
  const settingsHash = chunkSettingsHash({ voiceId, model, voiceSettings, segmentFormat });
  const targetLufs = LOUDNESS_TARGET_LUFS;
  let cached = null;
  if (retakeChunk !== null) {
    const status = retakeCacheStatus(requests, retakeChunk, { dir, settingsHash });
    if (!status.ok) throw new Error(`--retake-chunk ${retakeChunk} cannot rebuild ${movement.id} from the cache (${status.problem}); record the whole brief instead.`);
    cached = status.rows;
  }
  const requestIds = [];
  const kept = [];
  const attemptsPerChunk = [];
  let cost = 0;
  for (let i = 0; i < requests.length; i++) {
    const r = requests[i];
    if (cached && i + 1 !== retakeChunk) {
      kept.push(cached[i]);
      requestIds.push(cached[i].requestId);
      attemptsPerChunk.push(0);
      log(`    chunk ${i + 1}/${requests.length}: from the cache, LUFS ${fmtNum(cached[i].check.lufs)} F0 ${fmtNum(cached[i].check.f0_median_hz)} Hz request-id=${cached[i].requestId}`);
      continue;
    }
    const continuity = continuityFields(r, requestIds, model);
    let got;
    try {
      got = await recordChunk(i, requests.length, r, { continuity, apiKey, voiceId, model, segmentFormat, voiceSettings, budget, fetchImpl, execImpl, checkImpl, log });
    } catch (err) {
      err.cost = cost + (err.cost || 0);
      throw err;
    }
    cost += got.cost;
    kept.push(got.kept);
    requestIds.push(got.kept.requestId);
    attemptsPerChunk.push(got.attempts);
    writeCachedChunk(dir, i + 1, got.kept, { textHash: chunkTextHash(r), settingsHash });
  }
  const { joins, gains, level, seconds } = assembleBrief(kept, { targetLufs, outputFormat, outFile, execImpl, levelImpl });
  gains.forEach((g, i) => log(`    chunk ${i + 1}/${requests.length}: ${describeGain(kept[i].check, g)}`));
  log(`    ${movement.id} joined, as ${outputFormat}: ${describeGain(level.measured, level.gain, level.result)}`);
  const chunks = kept.map((k, i) => ({ chunk: i + 1, request_id: k.requestId, attempts: attemptsPerChunk[i], lufs: k.check.lufs, true_peak_dbtp: k.check.true_peak_dbtp, f0_median_hz: k.check.f0_median_hz, gain_db: Number(gains[i].gainDb.toFixed(3)) }));
  return { requestIds, cost, joins, seconds, chunks, targetLufs };
}

/** A whole brief measured minute by minute by check_narration_chunk.py --per-minute. */
export const checkBriefWithScript = (samples, voiceId, opts = {}) => checkChunkWithScript(samples, voiceId, { ...opts, perMinute: true });

/** One line per minute of a brief's check: its times, loudness, F0 and verdict. */
export function describeMinutes(check) {
  return (check.minutes || []).map((m) => `      minute ${m.minute} ${fmtTime(m.start)}-${fmtTime(m.end)}: LUFS ${fmtNum(m.lufs)} F0 ${fmtNum(m.f0_median_hz)} Hz ${verdictOf(m)}`);
}

/**
 * One brief in one request: requested until every minute passes the check or
 * MAX_BRIEF_ATTEMPTS have been made, each with the same text and settings and
 * each counted against the cap before it is sent. The kept attempt is encoded
 * once at the output format. Throws (with .cost) when no attempt passes, and
 * then writes nothing.
 */
export async function recordWhole(movement, { request, apiKey, voiceId, model, segmentFormat, outputFormat, voiceSettings, outFile, budget = null, fetchImpl = fetch, execImpl = execFileSync, checkImpl = checkBriefWithScript, levelImpl = {}, log = console.log }) {
  const attempts = [];
  let cost = 0;
  for (let a = 1; a <= MAX_BRIEF_ATTEMPTS; a++) {
    try {
      reserveChars(budget, request.text.length, `${movement.id} attempt ${a}/${MAX_BRIEF_ATTEMPTS}`);
    } catch (err) {
      err.cost = cost;
      throw err;
    }
    const got = await synthesizeWithCost(request.text, { apiKey, voiceId, modelId: model, outputFormat: segmentFormat, voiceSettings, fetchImpl });
    cost += got.cost;
    const samples = segmentSamples(got.audio, segmentFormat, execImpl);
    const check = checkImpl(samples, voiceId);
    attempts.push({ attempt: a, samples, check, requestId: got.requestId, cost: got.cost });
    log(`    ${movement.id} attempt ${a}/${MAX_BRIEF_ATTEMPTS}: ${fmtTime(samples.length / SEGMENT_SAMPLE_RATE)}, ${(check.minutes || []).length} minutes checked, ${verdictOf(check)} credits=${got.cost} chars=${request.text.length} request-id=${got.requestId}`);
    describeMinutes(check).forEach((line) => log(line));
    if (check.pass !== false) break;
  }
  const kept = pickAttempt(attempts);
  if (!kept) {
    const near = closestAttempt(attempts);
    const err = new Error(`${movement.id} failed the minute-by-minute voice check on all ${attempts.length} attempts (closest: attempt ${near.attempt}, ${near.check.reasons.join('; ')}); no file written.`);
    err.cost = cost;
    throw err;
  }
  const level = levelAndEncode(kept.samples, outputFormat, outFile, { execImpl, ...levelImpl });
  log(`    ${movement.id} kept attempt ${kept.attempt}, as ${outputFormat}: ${describeGain(level.measured, level.gain, level.result)}`);
  return { kept, cost, gain: level.gain, level, attempts: attempts.length, seconds: kept.samples.length / SEGMENT_SAMPLE_RATE };
}

/**
 * The manifest entry for a brief recorded in one piece: what it narrates (the
 * text's length and fingerprint), how (voice, model, output and request
 * formats, settings), and what it cost (the kept request's id, the attempts
 * made and the credits charged for all of them), with the loudness gain applied.
 */
export function wholeManifestEntry({ id, text, bytes, voiceId, model, outputFormat, voiceSettings, segmentFormat, requestId, attempts, credits, gainDb }) {
  return { file: `${id}.mp3`, bytes, chars: text.length, text_sha256: narrationFingerprint(text), voiceId, model, outputFormat, voiceSettings, segmentFormat, requestId, attempts, credits, gainDb: Number(gainDb.toFixed(2)), targetLufs: LOUDNESS_TARGET_LUFS };
}

async function run() {
  const opts = parseArgs(process.argv.slice(2));
  const census = JSON.parse(fs.readFileSync(censusPath, 'utf-8'));
  const manifest = readManifest();
  const rows = opts.eras ? eraRows(census) : census.movements;
  const { toGenerate, alreadyNarrated, stale, skippedNoText, skippedBuiltWorld, skippedPerson, skippedNotPerson, skippedBudget } = planNarration(rows, { ...opts, manifest });
  const totalChars = toGenerate.reduce((sum, m) => sum + narrationTextFor(m).length, 0);

  console.log(`=== Tree narration ${opts.dryRun ? '(dry run)' : ''} ===`);
  console.log(`${rows.length} ${opts.eras ? 'eras' : 'movements'} total`);
  console.log(`${skippedNoText} skipped - no longDescription to narrate`);
  console.log(`${skippedBuiltWorld.length} skipped - built world with its own orientation.story, recorded in its Representative's voice`);
  if (opts.people) {
    console.log(`${skippedNotPerson.length} skipped - not a person row (person run)`);
  } else {
    console.log(`${skippedPerson.length} skipped - person, recorded only in a person run (--people)`);
  }
  console.log(`${alreadyNarrated.length} already narrated and current (use --force to regenerate)`);
  console.log(`${stale.length} stale - recorded from text that has since changed, re-voiced this run`);
  console.log(`${toGenerate.length} to generate this run${opts.limit !== null ? ` (--limit ${opts.limit})` : ''}, ${totalChars} characters total`);
  if (opts.charBudget !== null) {
    console.log(`${skippedBudget} left for a later run - would exceed the ${opts.charBudget}-character budget`);
  }

  if (toGenerate.length === 0) {
    console.log('\nNothing to do.');
    return;
  }

  const defaultVoiceId = opts.voiceId;
  const formatSent = opts.outputFormat || NARRATION_OUTPUT_FORMAT;
  // One table serves every voice: every run, person or tradition, respells its names.
  const pronunciations = loadPronunciations();
  const voiceFor = (id) => (opts.people ? opts.personVoiceId : resolveVoiceId(id, { defaultVoiceId }));
  const tagsFor = (id) => ({ openTag: opts.people ? opts.openTag : null, closingTag: opts.people ? opts.closingTag : null, pronunciations, model: opts.model, voiceId: voiceFor(id) });
  // Each item's requests: its chunks in a chunked run, else the whole brief as one.
  const requestsFor = new Map(toGenerate.map((m) => {
    const text = narrationTextFor(m);
    return [m.id, opts.chunked ? chunkRequestsFor(text, tagsFor(m.id)) : [{ text: requestTextFor(text, tagsFor(m.id)) }]];
  }));
  const printTextChanges = () => {
    console.log(`respellings      : ${pronunciations.entries.length} live, ${pronunciations.held.length} held for a ruling`);
    for (const m of toGenerate) {
      const used = pronunciationsUsed(narrationTextFor(m), pronunciations.entries, voiceFor(m.id));
      console.log(`  ${m.id}: ${used.length ? used.map(([w, say, n]) => `${w} -> ${say} x${n}`).join(', ') : '(none)'}`);
    }
    {
      const kinds = {};
      const left = [];
      for (const m of toGenerate) {
        const r = spellForSpeech(narrationTextFor(m), { regnal: pronunciations.regnal });
        for (const c of r.changes) kinds[c.kind] = (kinds[c.kind] || 0) + 1;
        left.push(...r.unplaced);
      }
      console.log(`spoken numbers  : ${Object.entries(kinds).map(([k, n]) => `${k} ${n}`).join(', ') || '(none)'}${left.length ? `; left as written: ${[...new Set(left)].join(', ')}` : ''}`);
    }
  };
  // A retake sends chunk n alone; the others come from the cache.
  const sentRequestsFor = (id) => (opts.retakeChunk !== null ? requestsFor.get(id).slice(opts.retakeChunk - 1, opts.retakeChunk) : requestsFor.get(id));
  const allRequests = toGenerate.flatMap((m) => sentRequestsFor(m.id));
  const requestChars = allRequests.reduce((sum, r) => sum + r.text.length, 0);
  const contextChars = allRequests.reduce((sum, r) => sum + (r.previous_text || '').length + (r.next_text || '').length, 0);
  const settingsSent = opts.voiceSettings || defaultVoiceSettings;
  if (opts.retakeChunk !== null && opts.retakeChunk > requestsFor.get(toGenerate[0].id).length) {
    throw new Error(`--retake-chunk ${opts.retakeChunk}, but ${toGenerate[0].id} has ${requestsFor.get(toGenerate[0].id).length} chunks.`);
  }
  const voiceReferences = loadVoiceReferences();
  const unit = opts.chunked ? 'chunk' : 'brief';
  const attemptsCap = opts.chunked ? MAX_CHUNK_ATTEMPTS : MAX_BRIEF_ATTEMPTS;
  const how = opts.chunked ? 'each chunk' : 'each brief, minute by minute,';
  const gainLine = `one linear gain to ${LOUDNESS_TARGET_LUFS} LUFS (ffmpeg ebur128, as ${formatSent} reads it) before the single encode, true peak at or below ${TRUE_PEAK_CEILING_DBTP} dBTP, no dynamic normalization`;
  const checkLine = (voiceId) => {
    if (!voiceId) return `voice not named on this command; the paid run checks ${how} against its voice's reference (on file: ${Object.entries(voiceReferences).map(([id, r]) => `${id} ${r.name}, ${r.integrated_lufs} LUFS, ${r.median_f0_hz} Hz`).join('; ') || 'none'}), up to ${attemptsCap} attempts a ${unit}, every attempt counted against --char-cap; ${gainLine}`;
    const ref = voiceReferences[voiceId];
    return ref
      ? `${how} checked against ${voiceId} ${ref.name} (${ref.integrated_lufs} LUFS, median F0 ${ref.median_f0_hz} Hz): fails more than 4 dB quieter or 10% lower; up to ${attemptsCap} attempts a ${unit}, every attempt counted against --char-cap; ${gainLine}`
      : `no voice reference for ${voiceId}: ${how} measured and reported, not gated; ${gainLine}`;
  };
  if (!opts.dryRun) {
    requirePaidSettings(opts);
    requireApprovedRun(opts, requestChars);
  }

  if (opts.dryRun) {
    printTextChanges();
    toGenerate.forEach((m) => {
      const voiceId = voiceFor(m.id);
      const distinct = !opts.people && voiceId !== defaultVoiceId ? ' [distinct voice]' : '';
      const text = narrationTextFor(m);
      const source = text === m.longDescription ? '' : ' [orientation.story]';
      const why = stale.includes(m.id) ? ' [stale]' : manifest[m.id] ? ' [forced]' : ' [new]';
      const reqs = requestsFor.get(m.id);
      const sent = reqs.reduce((sum, r) => sum + r.text.length, 0);
      console.log(`  would generate: ${m.id} (${text.length} chars${sent !== text.length ? `, ${sent} sent` : ''}, ${reqs.length} request${reqs.length === 1 ? '' : 's'})${why}${distinct}${source}`);
      if (opts.retakeChunk !== null) {
        const status = retakeCacheStatus(reqs, opts.retakeChunk, { dir: cacheDirFor(m.id), settingsHash: chunkSettingsHash({ voiceId, model: opts.model, voiceSettings: settingsSent, segmentFormat: 'pcm_44100' }) });
        console.log(`    retake chunk ${opts.retakeChunk} only; cache (as for pcm_44100 segments): ${status.rows.map((row) => `chunk ${row.chunk} ${row.retake ? 'retake' : row.hit ? 'hit' : `miss (${row.reason})`}`).join(', ')}`);
      }
      if (opts.chunked) {
        console.log(`    ${wordCount(text)} words, ~${fmtTime(speechSeconds(wordCount(text)))} at ${WORDS_PER_MINUTE} words a minute, ${splitParagraphs(text).length} paragraphs, ${reqs.length - 1} join${reqs.length === 2 ? '' : 's'}`);
        describeChunks(reqs).forEach((line) => console.log(line));
      }
    });
    console.log(`${allRequests.length} requests, ${requestChars} characters sent as text, one attempt each${opts.chunked ? ` (plus ${contextChars} characters of previous_text/next_text context)` : ''}`);
    [...new Set(toGenerate.map((m) => voiceFor(m.id)))].forEach((v) => console.log(`${unit} check: ${checkLine(v)}`));
    console.log(opts.chunked
      ? `chunk segments: pcm_44100 if the account tier allows it, chosen at run time; joined with a ${JOIN_PAUSE_SECONDS} s pause and a ${JOIN_CROSSFADE_SECONDS * 1000} ms crossfade, encoded once as ${formatSent}`
      : `one request a brief, no joins: pcm_44100 if the account tier allows it, chosen at run time; encoded once as ${formatSent}`);
    return;
  }

  const ffmpegVersion = requireFfmpeg();
  requireChunkCheck();
  const apiKey = process.env.ELEVENLABS_API_KEY;
  if (!apiKey) throw new Error('ELEVENLABS_API_KEY is not set - see tools/generate_tree_narration.mjs\'s own usage note.');
  const segment = segmentFormatForTier(await fetchSubscriptionTier({ apiKey }));

  fs.mkdirSync(audioDir, { recursive: true });

  console.log('=== PAID RUN, settings as actually used ===');
  console.log(`approved run     : ${opts.approvedRun}   char cap: ${opts.charCap} (checked against the ${requestChars} characters planned as text, one attempt a ${unit}; each retake is counted before it is sent)`);
  if (opts.people) {
    console.log(`person voice id  : ${opts.personVoiceId}   (kind "person", every item)`);
  } else {
    console.log(`default voice id : ${defaultVoiceId}`);
  }
  console.log(`output format    : ${formatSent}, encoded once by ${ffmpegVersion}`);
  console.log(`${opts.chunked ? 'segment' : 'request'} format   : ${segment.format} (${segment.note})`);
  console.log(`model            : ${opts.model}`);
  console.log(`settings         : ${JSON.stringify(settingsSent)}`);
  if (opts.people) console.log(`audio tags       : open ${opts.openTag || '(none)'}, before the last sentence ${opts.closingTag || '(none)'}, between paragraphs ${(readsAudioTags(opts.model) && pronunciations.paragraphPause) || '(none)'}`);
  printTextChanges();
  console.log(`recording        : ${opts.chunked ? `chunked; joins ${JOIN_PAUSE_SECONDS} s pause, ${JOIN_LEAD_SECONDS * 1000} ms lead-in, ${JOIN_CROSSFADE_SECONDS * 1000} ms equal-power crossfade` : 'one request a brief, no joins'}`);
  console.log(`loudness         : ${gainLine}`);
  [...new Set(toGenerate.map((m) => voiceFor(m.id)))].forEach((v) => console.log(`${unit} check      : ${checkLine(v)}`));
  if (opts.retakeChunk !== null) console.log(`retake           : chunk ${opts.retakeChunk} only, the others from ${path.relative(rootDir, cacheDirFor(toGenerate[0].id))}`);
  console.log(`items            : ${toGenerate.length}   requests: ${allRequests.length}   characters: ${totalChars} text, ${requestChars} sent${opts.chunked ? `, ${contextChars} context` : ''}`);
  toGenerate.forEach((m) => {
    if (opts.chunked) describeChunks(sentRequestsFor(m.id)).forEach((line) => console.log(`  ${m.id}${line}`));
  });
  console.log('===========================================');

  let succeeded = 0;
  let credits = 0;
  const failed = [];
  const budget = { cap: opts.charCap, used: 0 };
  for (const movement of toGenerate) {
    try {
      const voiceId = voiceFor(movement.id);
      const text = narrationTextFor(movement);
      const reqs = requestsFor.get(movement.id);
      const sentChars = sentRequestsFor(movement.id).reduce((sum, r) => sum + r.text.length, 0);
      const outFile = audioPathFor(movement.id);
      let entry;
      let cost;
      let requestNote;
      if (opts.chunked) {
        const done = await recordChunked(movement, { requests: reqs, apiKey, voiceId, model: opts.model, segmentFormat: segment.format, outputFormat: formatSent, voiceSettings: settingsSent, outFile, retakeChunk: opts.retakeChunk, budget });
        cost = done.cost;
        entry = { file: `${movement.id}.mp3`, bytes: fs.statSync(outFile).size, chars: text.length, text_sha256: narrationFingerprint(text), voiceId, model: opts.model, outputFormat: formatSent, voiceSettings: settingsSent, segmentFormat: segment.format, chunks: reqs.length, requestIds: done.requestIds };
        fs.writeFileSync(joinsPathFor(movement.id), JSON.stringify({ file: `${movement.id}.mp3`, text_sha256: entry.text_sha256, sample_rate: SEGMENT_SAMPLE_RATE, pause_target: JOIN_PAUSE_SECONDS, crossfade: JOIN_CROSSFADE_SECONDS, seconds: done.seconds, target_lufs: done.targetLufs, chunks: done.chunks, joins: done.joins }, null, 1) + '\n');
        requestNote = `requests=${reqs.length} request-ids=${done.requestIds.join(',')}`;
      } else {
        const done = await recordWhole(movement, { request: reqs[0], apiKey, voiceId, model: opts.model, segmentFormat: segment.format, outputFormat: formatSent, voiceSettings: settingsSent, outFile, budget });
        cost = done.cost;
        entry = wholeManifestEntry({ id: movement.id, text, bytes: fs.statSync(outFile).size, voiceId, model: opts.model, outputFormat: formatSent, voiceSettings: settingsSent, segmentFormat: segment.format, requestId: done.kept.requestId, attempts: done.attempts, credits: done.cost, gainDb: done.gain.gainDb });
        requestNote = `attempts=${done.attempts} request-id=${done.kept.requestId}`;
      }
      if (opts.people) Object.assign(entry, { charsSent: sentChars, openTag: opts.openTag, closingTag: opts.closingTag });
      manifest[movement.id] = entry;
      fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 1) + '\n');
      succeeded++;
      credits += cost;
      console.log(`  ok: ${movement.id} voice=${voiceId} model=${opts.model} format=${formatSent} settings=${JSON.stringify(settingsSent)} chars=${text.length} sent=${sentChars} cost=${cost} ${requestNote}`);
    } catch (err) {
      failed.push({ id: movement.id, error: err.message });
      credits += err.cost || 0;
      console.log(`  FAILED: ${movement.id} - ${err.message}${err.cost ? ` (credits spent on it: ${err.cost})` : ''}`);
      if (err instanceof CharCapReached) {
        console.log('  run stopped: the next request would pass --char-cap.');
        break;
      }
      if (opts.people) {
        console.log('  person run stopped at its first failure: check GET /v1/history before any retry.');
        break;
      }
    }
  }

  console.log(`\n${succeeded}/${toGenerate.length} generated. credits charged (character-cost headers): ${credits}`);
  if (failed.length > 0) {
    console.log(`${failed.length} failed - re-run (this script skips what already succeeded) to retry just these:`);
    failed.forEach(({ id, error }) => console.log(`  - ${id}: ${error}`));
    process.exitCode = 1;
  }
}

if (import.meta.url === `file://${process.argv[1]}`) {
  run().catch((err) => {
    console.error(err.message);
    process.exitCode = 1;
  });
}
