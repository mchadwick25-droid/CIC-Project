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
 *                      people whose briefs are approved for recording.
 *   --person-voice-id <id>  Required for a paid person run, and used for every person
 *                      row in it. Never read from the environment. A person run
 *                      takes no --voice-id.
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
 *   --per-paragraph    One request per paragraph, joined into one file (see
 *                      "Per-paragraph recording" below). Every --people run uses it.
 *
 * Per-paragraph recording: one request over a whole brief flattens the voice
 * after about four minutes (Mark, 2026-11-28). In this mode each paragraph
 * (split on blank lines, as align_tree_narration.py splits them) is its own
 * request, carrying ElevenLabs' continuity fields: previous_text and next_text
 * (the neighbouring paragraphs, respelled, without audio tags) and
 * previous_request_ids (the last three request-id headers; not on eleven_v3,
 * which the request-stitching guide excludes). Segments are requested as
 * pcm_44100 when the account tier allows it (Pro or above), else the highest
 * MP3 it allows. Each segment keeps about 50 ms of its own lead-in and enough
 * of its own trailing room tone that the gap between paragraphs is
 * JOIN_PAUSE_SECONDS; neighbours meet in a 20 ms equal-power crossfade inside
 * that room tone, never in digital silence. The joined brief is encoded once
 * with ffmpeg at --output-format, and its join times are written to
 * <id>.joins.json beside the MP3 for check_narration_joins.py.
 */
import { execFileSync } from 'child_process';
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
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
  const opts = { dryRun: false, only: null, limit: null, charBudget: null, force: false, voiceId: null, model: null, approvedRun: null, charCap: null, people: false, personVoiceId: null, voiceSettings: null, outputFormat: null, openTag: null, closingTag: null, perParagraph: false };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--dry-run') opts.dryRun = true;
    else if (arg === '--force') opts.force = true;
    else if (arg === '--per-paragraph') opts.perParagraph = true;
    else if (arg === '--only') opts.only = argv[++i];
    else if (arg === '--voice-id') opts.voiceId = argv[++i];
    else if (arg === '--people') opts.people = true;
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
  if (opts.people) opts.perParagraph = true;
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

/** The pronunciation list: whole-word respellings and the paragraph pause tag. */
export function loadPronunciations(file = pronunciationsPath) {
  const data = JSON.parse(fs.readFileSync(file, 'utf-8'));
  if (!Array.isArray(data.entries)) throw new Error(`${file} needs an "entries" array.`);
  for (const e of data.entries) {
    if (!e.written || !e.say || !e.form) throw new Error(`${file}: every entry needs written, say and form: ${JSON.stringify(e)}`);
  }
  return { paragraphPause: data.paragraphPause || null, entries: data.entries };
}

const escapeRegExp = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/**
 * The audio script's text with each listed name replaced by its respelling.
 * A name matches as a whole word, in the exact case written (or in capitals,
 * which gets the respelling in capitals). A possessive keeps its ending:
 * "Origen's" becomes "OR-ih-jen's". The longest written form is tried first.
 */
export function applyPronunciations(text, entries) {
  const byWritten = new Map();
  for (const e of entries) {
    byWritten.set(e.written, e.say);
    byWritten.set(e.written.toUpperCase(), e.say.toUpperCase());
  }
  const forms = [...byWritten.keys()].sort((a, b) => b.length - a.length).map(escapeRegExp);
  if (forms.length === 0) return text;
  const re = new RegExp(`(?<![\\p{L}\\p{M}\\p{N}_])(?:${forms.join('|')})(?![\\p{L}\\p{M}\\p{N}_])`, 'gu');
  return text.replace(re, (m) => byWritten.get(m));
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
export function requestTextFor(text, { openTag = null, closingTag = null, pronunciations = null, model = null } = {}) {
  let out = pronunciations ? applyPronunciations(text, pronunciations.entries) : text;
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
 * sample and that run's character cap (CLAUDE.md 3.2, paid bulk runs). Without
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
export const BRIEF_WORLD_IDS = new Set(['alexandria-catechetical', 'syriac-edessa-nisibis', 'post-apostolic-house-church', 'latin-pastoral-congregational-christianity']);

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
export async function synthesizeWithCost(text, { apiKey, voiceId, modelId, outputFormat = null, voiceSettings = defaultVoiceSettings, fetchImpl = fetch }) {
  if (!modelId) throw new Error('synthesize: modelId is required');
  const url = ELEVENLABS_TTS_URL(voiceId) + (outputFormat ? `?output_format=${encodeURIComponent(outputFormat)}` : '');
  const response = await fetchImpl(url, {
    method: 'POST',
    headers: {
      'xi-api-key': apiKey,
      'Content-Type': 'application/json',
      Accept: 'audio/mpeg',
    },
    body: JSON.stringify({
      text,
      model_id: modelId,
      voice_settings: voiceSettings,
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

async function run() {
  const opts = parseArgs(process.argv.slice(2));
  const census = JSON.parse(fs.readFileSync(censusPath, 'utf-8'));
  const manifest = readManifest();
  const { toGenerate, alreadyNarrated, stale, skippedNoText, skippedBuiltWorld, skippedPerson, skippedNotPerson, skippedBudget } = planNarration(census.movements, { ...opts, manifest });
  const totalChars = toGenerate.reduce((sum, m) => sum + narrationTextFor(m).length, 0);

  console.log(`=== Tree narration ${opts.dryRun ? '(dry run)' : ''} ===`);
  console.log(`${census.movements.length} movements total`);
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
  const tags = opts.people ? { openTag: opts.openTag, closingTag: opts.closingTag, pronunciations: loadPronunciations(), model: opts.model } : {};
  const requestChars = toGenerate.reduce((sum, m) => sum + requestTextFor(narrationTextFor(m), tags).length, 0);
  const settingsSent = opts.voiceSettings || defaultVoiceSettings;
  const voiceFor = (id) => (opts.people ? opts.personVoiceId : resolveVoiceId(id, { defaultVoiceId }));
  if (!opts.dryRun) {
    requirePaidSettings(opts);
    requireApprovedRun(opts, requestChars);
  }

  if (opts.dryRun) {
    toGenerate.forEach((m) => {
      const voiceId = voiceFor(m.id);
      const distinct = !opts.people && voiceId !== defaultVoiceId ? ' [distinct voice]' : '';
      const text = narrationTextFor(m);
      const source = text === m.longDescription ? '' : ' [orientation.story]';
      const why = stale.includes(m.id) ? ' [stale]' : manifest[m.id] ? ' [forced]' : ' [new]';
      const sent = requestTextFor(text, tags).length;
      console.log(`  would generate: ${m.id} (${text.length} chars${sent !== text.length ? `, ${sent} with tags` : ''})${why}${distinct}${source}`);
    });
    if (requestChars !== totalChars) console.log(`${requestChars} characters with tags`);
    return;
  }

  const apiKey = process.env.ELEVENLABS_API_KEY;
  if (!apiKey) throw new Error('ELEVENLABS_API_KEY is not set - see tools/generate_tree_narration.mjs\'s own usage note.');

  fs.mkdirSync(audioDir, { recursive: true });

  console.log('=== PAID RUN, settings as actually used ===');
  console.log(`approved run     : ${opts.approvedRun}   char cap: ${opts.charCap}`);
  if (opts.people) {
    console.log(`person voice id  : ${opts.personVoiceId}   (kind "person", every item)`);
  } else {
    console.log(`default voice id : ${defaultVoiceId}`);
  }
  console.log(`output format    : ${formatSent}`);
  console.log(`model            : ${opts.model}`);
  console.log(`settings         : ${JSON.stringify(settingsSent)}`);
  if (opts.people) console.log(`audio tags       : open ${opts.openTag || '(none)'}, before the last sentence ${opts.closingTag || '(none)'}, between paragraphs ${(readsAudioTags(opts.model) && tags.pronunciations.paragraphPause) || '(none)'}, ${tags.pronunciations.entries.length} respellings`);
  console.log(`items            : ${toGenerate.length}   characters: ${totalChars} text, ${requestChars} sent`);
  console.log('===========================================');

  let succeeded = 0;
  let credits = 0;
  const failed = [];
  for (const movement of toGenerate) {
    try {
      const voiceId = voiceFor(movement.id);
      const text = narrationTextFor(movement);
      const sent = requestTextFor(text, tags);
      const { audio, cost, requestId } = await synthesizeWithCost(sent, { apiKey, voiceId, modelId: opts.model, outputFormat: formatSent, voiceSettings: settingsSent });
      fs.writeFileSync(audioPathFor(movement.id), audio);
      const entry = { file: `${movement.id}.mp3`, bytes: audio.length, chars: text.length, text_sha256: narrationFingerprint(text), voiceId, model: opts.model, outputFormat: formatSent, voiceSettings: settingsSent };
      if (opts.people) Object.assign(entry, { charsSent: sent.length, openTag: opts.openTag, closingTag: opts.closingTag, requestId });
      manifest[movement.id] = entry;
      fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 1) + '\n');
      succeeded++;
      credits += cost;
      console.log(`  ok: ${movement.id} voice=${voiceId} model=${opts.model} format=${formatSent} settings=${JSON.stringify(settingsSent)} chars=${text.length} sent=${sent.length} cost=${cost} request-id=${requestId}`);
    } catch (err) {
      failed.push({ id: movement.id, error: err.message });
      console.log(`  FAILED: ${movement.id} - ${err.message}`);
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
