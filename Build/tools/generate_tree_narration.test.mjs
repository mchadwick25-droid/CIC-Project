import { test, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import path from 'path';
import fs from 'fs';
import os from 'os';
import { levelAndEncode, parseEbur128Summary, LOUDNESS_TARGET_LUFS, MAX_BRIEF_ATTEMPTS, recordWhole, wholeManifestEntry, describeGain, pickAttempt, closestAttempt, reserveChars, CharCapReached, loudnessGain, applyGain, assembleBrief, recordChunk, chunkTextHash, chunkSettingsHash, writeCachedChunk, readCachedChunk, retakeCacheStatus, cacheDirFor, joinsPathFor, loadVoiceReferences, MAX_CHUNK_ATTEMPTS, TRUE_PEAK_CEILING_DBTP, splitParagraphs, chunkParagraphs, chunkRequestsFor, continuityFields, segmentFormatForTier, requireFfmpeg, tailKeepSeconds, equalPowerCrossfade, trimSegment, joinSegments, soundBounds, frameLevelsDb, floatToPcm16, pcm16ToFloat, recordChunked, describeChunks, wordCount, speechSeconds, WORDS_PER_MINUTE, CHUNK_MAX_SECONDS, JOIN_PAUSE_SECONDS, JOIN_LEAD_SECONDS, JOIN_CROSSFADE_SECONDS, SEGMENT_SAMPLE_RATE } from './generate_tree_narration.mjs';
import { readsAudioTags, parseArgs, requireApprovedRun, requirePaidSettings, parseVoiceSettings, parseOutputFormat, parseAudioTag, requestTextFor, applyPronunciations, pronunciationsUsed, loadPronunciations, lastSentenceStart, onlyIds, planNarration, synthesize, synthesizeWithCost, audioPathFor, audioDir, resolveVoiceId, narrationTextFor, defaultVoiceSettings, narrationFingerprint, recordingMatchesText, hasOwnWorldStory, eraAudioId, eraRows } from './generate_tree_narration.mjs';

const tempDirs = [];
function tempDir(prefix) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  tempDirs.push(dir);
  return dir;
}
afterEach(() => {
  for (const dir of tempDirs.splice(0)) fs.rmSync(dir, { recursive: true, force: true });
});


function movement(id, overrides = {}) {
  return { id, name: id, longDescription: `The story of ${id}.`, ...overrides };
}

/** A manifest entry recorded from the movement's current text. */
function recorded(m) {
  return { file: `${m.id}.mp3`, text_sha256: narrationFingerprint(m.longDescription) };
}

test('parseArgs: defaults with no flags', () => {
  assert.deepEqual(parseArgs([]), { dryRun: false, only: null, limit: null, charBudget: null, force: false, voiceId: null, model: null, approvedRun: null, charCap: null, people: false, eras: false, personVoiceId: null, voiceSettings: null, outputFormat: null, openTag: null, closingTag: null, chunked: false, retakeChunk: null });
});

test('parseArgs: recognizes every flag', () => {
  assert.deepEqual(parseArgs(['--dry-run', '--only', 'alx', '--limit', '5', '--char-budget', '20000', '--force', '--voice-id', 'v1', '--model', 'm1', '--approved-run', 'tree batch 3', '--char-cap', '9000']), {
    dryRun: true,
    only: 'alx',
    limit: 5,
    charBudget: 20000,
    force: true,
    voiceId: 'v1',
    model: 'm1',
    approvedRun: 'tree batch 3',
    charCap: 9000,
    people: false,
    eras: false,
    personVoiceId: null,
    voiceSettings: null,
    outputFormat: null,
    openTag: null,
    closingTag: null,
    chunked: false,
    retakeChunk: null,
  });
  const p = parseArgs(['--output-format', 'mp3_44100_128', '--open-tag', '[calmly]', '--closing-tag', '[warmly]']);
  assert.equal(p.outputFormat, 'mp3_44100_128');
  assert.equal(p.openTag, '[calmly]');
  assert.equal(p.closingTag, '[warmly]');
  assert.deepEqual(parseArgs(['--people', '--person-voice-id', 'pv']).people, true);
  assert.deepEqual(parseArgs(['--people', '--person-voice-id', 'pv']).personVoiceId, 'pv');
  assert.equal(parseArgs(['--chunked']).chunked, true);
  assert.equal(parseArgs(['--people']).chunked, false, 'a person run records each brief in one piece unless --chunked');
  assert.equal(parseArgs(['--people', '--chunked']).chunked, true);
});

test('parseArgs: rejects an unrecognized argument', () => {
  assert.throws(() => parseArgs(['--bogus']), /unrecognized argument/);
});

test('parseArgs: rejects a negative or non-numeric --limit', () => {
  assert.throws(() => parseArgs(['--limit', '-1']), /--limit must be a non-negative integer/);
  assert.throws(() => parseArgs(['--limit', 'nope']), /--limit must be a non-negative integer/);
});

test('parseArgs: rejects a negative or non-numeric --char-budget', () => {
  assert.throws(() => parseArgs(['--char-budget', '-1']), /--char-budget must be a non-negative integer/);
  assert.throws(() => parseArgs(['--char-budget', 'nope']), /--char-budget must be a non-negative integer/);
});

test('audioPathFor: one file per movement id under cft-website/audio/tree', () => {
  assert.equal(audioPathFor('alx'), path.join(audioDir, 'alx.mp3'));
});

test('planNarration: skips a movement with no longDescription at all', () => {
  const movements = [movement('has-text'), movement('blank', { longDescription: '   ' }), movement('missing', { longDescription: undefined })];
  const { toGenerate, skippedNoText } = planNarration(movements, { only: null, force: false, limit: null });
  assert.deepEqual(toGenerate.map((m) => m.id), ['has-text']);
  assert.equal(skippedNoText, 2);
});

test('planNarration: skips a movement that is already in the manifest, unless --force', () => {
  const movements = [movement('narrated'), movement('not-yet')];
  const manifest = { narrated: recorded(movements[0]) };

  const withoutForce = planNarration(movements, { only: null, force: false, limit: null, manifest });
  assert.deepEqual(withoutForce.toGenerate.map((m) => m.id), ['not-yet']);
  assert.deepEqual(withoutForce.alreadyNarrated, ['narrated']);

  const withForce = planNarration(movements, { only: null, force: true, limit: null, manifest });
  assert.deepEqual(withForce.toGenerate.map((m) => m.id), ['narrated', 'not-yet']);
});

test('planNarration: a recording made from text that has since changed is stale and re-voiced', () => {
  const movements = [movement('current'), movement('edited'), movement('unfingerprinted'), movement('new')];
  const manifest = {
    current: recorded(movements[0]),
    edited: { file: 'edited.mp3', text_sha256: narrationFingerprint('The old text.') },
    unfingerprinted: { file: 'unfingerprinted.mp3' },
  };
  const { toGenerate, alreadyNarrated, stale } = planNarration(movements, { only: null, force: false, limit: null, manifest });
  assert.deepEqual(alreadyNarrated, ['current']);
  assert.deepEqual(stale, ['edited', 'unfingerprinted']);
  assert.deepEqual(toGenerate.map((m) => m.id), ['edited', 'unfingerprinted', 'new']);
});

test('planNarration: a built world with its own orientation.story is left out, as its tree page shows no tree recording', () => {
  const movements = [movement('built'), movement('unbuilt')];
  const { toGenerate, skippedBuiltWorld } = planNarration(movements, { only: null, force: true, limit: null, ownWorldStoryFn: (m) => m.id === 'built' });
  assert.deepEqual(skippedBuiltWorld, ['built']);
  assert.deepEqual(toGenerate.map((m) => m.id), ['unbuilt']);
});

test('planNarration: outside a person run, person rows are left out, even with --force or --only', () => {
  const movements = [movement('a-person', { kind: 'person' }), movement('a-church'), movement('a-movement', { kind: 'cross-church movement' })];
  const plain = planNarration(movements, { only: null, force: true, limit: null, ownWorldStoryFn: () => false });
  assert.deepEqual(plain.skippedPerson, ['a-person']);
  assert.deepEqual(plain.toGenerate.map((m) => m.id), ['a-church', 'a-movement']);
  const only = planNarration(movements, { only: 'a-person', force: true, limit: null, ownWorldStoryFn: () => false });
  assert.deepEqual(only.toGenerate, []);
});

test('planNarration: a person run plans person rows only, narrowed by a comma-separated --only', () => {
  const movements = [movement('p1', { kind: 'person' }), movement('a-church'), movement('p2', { kind: 'person' }), movement('p3', { kind: 'person' })];
  const all = planNarration(movements, { only: null, force: false, limit: null, people: true, ownWorldStoryFn: () => false });
  assert.deepEqual(all.toGenerate.map((m) => m.id), ['p1', 'p2', 'p3']);
  assert.deepEqual(all.skippedNotPerson, ['a-church']);
  assert.deepEqual(all.skippedPerson, []);
  const some = planNarration(movements, { only: 'p3, p1,a-church', force: false, limit: null, people: true, ownWorldStoryFn: () => false });
  assert.deepEqual(some.toGenerate.map((m) => m.id), ['p1', 'p3']);
});

test('planNarration: a person run skips a person already recorded from its current text', () => {
  const p1 = movement('p1', { kind: 'person' });
  const p2 = movement('p2', { kind: 'person' });
  const { toGenerate, alreadyNarrated } = planNarration([p1, p2], { only: 'p1,p2', force: false, limit: null, people: true, manifest: { p1: recorded(p1) }, ownWorldStoryFn: () => false });
  assert.deepEqual(toGenerate.map((m) => m.id), ['p2']);
  assert.deepEqual(alreadyNarrated, ['p1']);
});

test('onlyIds: one id, several ids, or none', () => {
  assert.equal(onlyIds(null), null);
  assert.deepEqual(onlyIds('a'), ['a']);
  assert.deepEqual(onlyIds('a, b,,c'), ['a', 'b', 'c']);
});

test('hasOwnWorldStory: true only for a data file with a non-empty orientation.story', () => {
  const m = movement('x');
  assert.equal(hasOwnWorldStory(m, { existsFn: () => false }), false);
  assert.equal(hasOwnWorldStory(m, { existsFn: () => true, readFn: () => JSON.stringify({ orientation: { story: [] } }) }), false);
  assert.equal(hasOwnWorldStory(m, { existsFn: () => true, readFn: () => JSON.stringify({ orientation: { story: [{ text: 'p' }] } }) }), true);
});

test('planNarration: --only narrows to a single movement by id', () => {
  const movements = [movement('a'), movement('b'), movement('c')];
  const { toGenerate } = planNarration(movements, { only: 'b', force: false, limit: null });
  assert.deepEqual(toGenerate.map((m) => m.id), ['b']);
});

test('planNarration: --char-budget stops before the running total would exceed it, in order', () => {
  const movements = [
    movement('a', { longDescription: 'x'.repeat(1000) }),
    movement('b', { longDescription: 'x'.repeat(1000) }),
    movement('c', { longDescription: 'x'.repeat(1000) }),
  ];
  const { toGenerate, skippedBudget } = planNarration(movements, {
    only: null,
    force: false,
    limit: null,
    charBudget: 2500,
  });
  assert.deepEqual(toGenerate.map((m) => m.id), ['a', 'b']);
  assert.equal(skippedBudget, 1);
});

test('planNarration: --char-budget does not skip ahead to a smaller movement that would fit', () => {
  const movements = [
    movement('big', { longDescription: 'x'.repeat(2000) }),
    movement('small', { longDescription: 'x'.repeat(100) }),
  ];
  const { toGenerate, skippedBudget } = planNarration(movements, {
    only: null,
    force: false,
    limit: null,
    charBudget: 1000,
  });
  assert.deepEqual(toGenerate, []);
  assert.equal(skippedBudget, 2);
});

test('planNarration: --char-budget combines with already-narrated and --limit filtering', () => {
  const movements = [
    movement('narrated', { longDescription: 'x'.repeat(1000) }),
    movement('a', { longDescription: 'x'.repeat(1000) }),
    movement('b', { longDescription: 'x'.repeat(1000) }),
  ];
  const manifest = { narrated: recorded(movements[0]) };
  const { toGenerate, alreadyNarrated, skippedBudget } = planNarration(movements, {
    only: null,
    force: false,
    limit: null,
    charBudget: 1000,
    manifest,
  });
  assert.deepEqual(alreadyNarrated, ['narrated']);
  assert.deepEqual(toGenerate.map((m) => m.id), ['a']);
  assert.equal(skippedBudget, 1);
});

test('planNarration: --limit caps only the NEW work, not what is already narrated', () => {
  const movements = [movement('a'), movement('b'), movement('c'), movement('d')];
  const manifest = { a: recorded(movements[0]) };
  const { toGenerate, alreadyNarrated } = planNarration(movements, { only: null, force: false, limit: 2, manifest });
  assert.deepEqual(alreadyNarrated, ['a']);
  assert.deepEqual(toGenerate.map((m) => m.id), ['b', 'c']);
});

test('narrationTextFor: falls back to longDescription when no worlds-data file exists', () => {
  const m = movement('unbuilt-movement');
  const text = narrationTextFor(m, { existsFn: () => false });
  assert.equal(text, m.longDescription);
});

test('narrationTextFor: uses a built world\'s orientation.story, joined, when the data file exists', () => {
  const m = movement('built-movement', { longDescription: 'The stale census summary.' });
  const fakeData = { orientation: { story: [{ text: 'Paragraph one.' }, { text: 'Paragraph two.' }] } };
  const text = narrationTextFor(m, {
    existsFn: () => true,
    readFn: () => JSON.stringify(fakeData),
  });
  assert.equal(text, 'Paragraph one.\n\nParagraph two.');
});

test('narrationTextFor: falls back to longDescription when the data file has no orientation.story', () => {
  const m = movement('data-without-story');
  const text = narrationTextFor(m, {
    existsFn: () => true,
    readFn: () => JSON.stringify({ orientation: { glossary: [] } }),
  });
  assert.equal(text, m.longDescription);
});

test('narrationTextFor: falls back to longDescription when orientation.story is an empty array', () => {
  const m = movement('data-with-empty-story');
  const text = narrationTextFor(m, {
    existsFn: () => true,
    readFn: () => JSON.stringify({ orientation: { story: [] } }),
  });
  assert.equal(text, m.longDescription);
});

test('planNarration: --char-budget uses the resolved narration text length, not always longDescription', () => {
  const movements = [movement('built-a', { longDescription: 'short' })];
  const textForFn = () => 'x'.repeat(500);
  const { toGenerate, skippedBudget } = planNarration(movements, {
    only: null,
    force: false,
    limit: null,
    charBudget: 400,
    textForFn,
  });
  assert.deepEqual(toGenerate, []);
  assert.equal(skippedBudget, 1);
});

test('synthesize: posts the text to the right voice endpoint and returns audio bytes', async () => {
  let capturedUrl, capturedInit;
  const fakeFetch = async (url, init) => {
    capturedUrl = url;
    capturedInit = init;
    return {
      ok: true,
      arrayBuffer: async () => new TextEncoder().encode('fake-mp3-bytes').buffer,
    };
  };

  const result = await synthesize('Once, in Antioch...', { apiKey: 'test-key', voiceId: 'voice-123', modelId: 'model-x', fetchImpl: fakeFetch });

  assert.equal(capturedUrl, 'https://api.elevenlabs.io/v1/text-to-speech/voice-123');
  assert.equal(capturedInit.headers['xi-api-key'], 'test-key');
  assert.equal(JSON.parse(capturedInit.body).text, 'Once, in Antioch...');
  assert.deepEqual(JSON.parse(capturedInit.body).voice_settings, defaultVoiceSettings);
  assert.equal(JSON.parse(capturedInit.body).model_id, 'model-x');
  assert.ok(Buffer.isBuffer(result));
  assert.equal(result.toString(), 'fake-mp3-bytes');
});

test('synthesize: an explicit voiceSettings overrides the default', async () => {
  let capturedInit;
  const fakeFetch = async (url, init) => {
    capturedInit = init;
    return { ok: true, arrayBuffer: async () => new ArrayBuffer(0) };
  };
  const custom = { stability: 0.1, similarity_boost: 0.5, style: 0.5, use_speaker_boost: false };

  await synthesize('text', { apiKey: 'k', voiceId: 'v', modelId: 'm', voiceSettings: custom, fetchImpl: fakeFetch });

  assert.deepEqual(JSON.parse(capturedInit.body).voice_settings, custom);
});

test('resolveVoiceId: falls back to the default narrator when a movement has no override', () => {
  const voiceMap = { 'has-override': 'voice-abc', 'blank-override': '' };
  assert.equal(resolveVoiceId('no-such-id', { voiceMap, defaultVoiceId: 'default-voice' }), 'default-voice');
  assert.equal(resolveVoiceId('blank-override', { voiceMap, defaultVoiceId: 'default-voice' }), 'default-voice');
});

test('resolveVoiceId: uses a movement\'s own override voice when one is set', () => {
  const voiceMap = { 'has-override': 'voice-abc' };
  assert.equal(resolveVoiceId('has-override', { voiceMap, defaultVoiceId: 'default-voice' }), 'voice-abc');
});

test('resolveVoiceId: trims whitespace-only overrides down to the fallback', () => {
  const voiceMap = { spacey: '   ' };
  assert.equal(resolveVoiceId('spacey', { voiceMap, defaultVoiceId: 'default-voice' }), 'default-voice');
});

test('synthesize: throws with the response detail when ElevenLabs rejects the request', async () => {
  const fakeFetch = async () => ({
    ok: false,
    status: 401,
    text: async () => 'invalid_api_key',
  });

  await assert.rejects(
    () => synthesize('text', { apiKey: 'bad-key', voiceId: 'v', modelId: 'm', fetchImpl: fakeFetch }),
    /ElevenLabs TTS failed \(401\): invalid_api_key/
  );
});

test('synthesize: refuses to run without a modelId', async () => {
  await assert.rejects(() => synthesize('t', { apiKey: 'k', voiceId: 'v', fetchImpl: async () => ({ ok: true }) }), /modelId is required/);
});

test('synthesizeWithCost: sends output_format and returns the character-cost header', async () => {
  let capturedUrl;
  const fakeFetch = async (url) => {
    capturedUrl = url;
    return { ok: true, headers: { get: (h) => (h === 'character-cost' ? '134' : null) }, arrayBuffer: async () => new ArrayBuffer(2) };
  };
  const { audio, cost } = await synthesizeWithCost('t', { apiKey: 'k', voiceId: 'v', modelId: 'm', outputFormat: 'mp3_44100_64', fetchImpl: fakeFetch });
  assert.equal(capturedUrl, 'https://api.elevenlabs.io/v1/text-to-speech/v?output_format=mp3_44100_64');
  assert.equal(cost, 134);
  assert.equal(audio.length, 2);
});

const PAID = { voiceSettings: { stability: 0.95, similarity_boost: 0.68, style: 0, use_speaker_boost: true }, outputFormat: 'mp3_44100_64' };

test('requirePaidSettings: refuses a missing voice or model, never reads the environment', () => {
  const saved = process.env.ELEVENLABS_VOICE_ID;
  process.env.ELEVENLABS_VOICE_ID = 'from-env';
  try {
    assert.throws(() => requirePaidSettings({ voiceId: null, model: 'm', ...PAID }), /--voice-id is required/);
    assert.throws(() => requirePaidSettings({ voiceId: 'v', model: null, ...PAID }), /--model is required/);
    assert.throws(() => requirePaidSettings({ voiceId: '--model', model: 'm', ...PAID }), /--voice-id is required/);
    requirePaidSettings({ voiceId: 'v', model: 'm', ...PAID });
  } finally {
    if (saved === undefined) delete process.env.ELEVENLABS_VOICE_ID; else process.env.ELEVENLABS_VOICE_ID = saved;
  }
});

const SETTINGS = { stability: 0.5, similarity_boost: 0.75, style: 0.2, use_speaker_boost: true };

test('parseVoiceSettings: accepts the four required keys and an optional speed', () => {
  assert.deepEqual(parseVoiceSettings(JSON.stringify(SETTINGS)), SETTINGS);
  assert.deepEqual(parseVoiceSettings(JSON.stringify({ ...SETTINGS, speed: 0.95 })), { ...SETTINGS, speed: 0.95 });
  assert.deepEqual(parseArgs(['--voice-settings', JSON.stringify(SETTINGS)]).voiceSettings, SETTINGS);
});

test('parseVoiceSettings: refuses a missing, unknown or out-of-range setting', () => {
  assert.throws(() => parseVoiceSettings(undefined), /needs a JSON object/);
  assert.throws(() => parseVoiceSettings('--model'), /needs a JSON object/);
  assert.throws(() => parseVoiceSettings('{bad'), /not valid JSON/);
  assert.throws(() => parseVoiceSettings('[1]'), /must be a JSON object/);
  assert.throws(() => parseVoiceSettings(JSON.stringify({ ...SETTINGS, tone: 1 })), /unknown key: tone/);
  for (const key of ['stability', 'similarity_boost', 'style']) {
    const missing = { ...SETTINGS };
    delete missing[key];
    assert.throws(() => parseVoiceSettings(JSON.stringify(missing)), new RegExp(`${key} must be a number`));
    assert.throws(() => parseVoiceSettings(JSON.stringify({ ...SETTINGS, [key]: 1.5 })), new RegExp(`${key} must be a number`));
  }
  assert.throws(() => parseVoiceSettings(JSON.stringify({ ...SETTINGS, use_speaker_boost: 'yes' })), /use_speaker_boost/);
  assert.throws(() => parseVoiceSettings(JSON.stringify({ stability: 0.5, similarity_boost: 0.5, style: 0 })), /use_speaker_boost/);
  assert.throws(() => parseVoiceSettings(JSON.stringify({ ...SETTINGS, speed: 2 })), /speed/);
});

test('synthesizeWithCost: sends the voice settings it is given', async () => {
  let body;
  const fetchImpl = async (url, init) => {
    body = JSON.parse(init.body);
    return { ok: true, arrayBuffer: async () => new ArrayBuffer(1), headers: { get: () => '7' } };
  };
  const { cost } = await synthesizeWithCost('t', { apiKey: 'k', voiceId: 'pv', modelId: 'm', voiceSettings: { ...SETTINGS, speed: 0.9 }, fetchImpl });
  assert.deepEqual(body.voice_settings, { ...SETTINGS, speed: 0.9 });
  assert.equal(cost, 7);
});

test('requirePaidSettings: a person run requires --person-voice-id, takes no --voice-id, never reads the environment', () => {
  const saved = process.env.ELEVENLABS_PERSON_VOICE_ID;
  process.env.ELEVENLABS_PERSON_VOICE_ID = 'from-env';
  try {
    const vs = SETTINGS;
    const fmt = 'mp3_44100_128';
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: null, model: 'm', voiceSettings: vs, outputFormat: fmt }), /--person-voice-id is required/);
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: '--model', model: 'm', voiceSettings: vs, outputFormat: fmt }), /--person-voice-id is required/);
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: 'pv', model: null, voiceSettings: vs, outputFormat: fmt }), /--model is required/);
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: 'pv', voiceId: 'v', model: 'm', voiceSettings: vs, outputFormat: fmt }), /not --voice-id/);
    assert.throws(() => requirePaidSettings({ people: false, personVoiceId: 'pv', voiceId: 'v', model: 'm', voiceSettings: vs, outputFormat: fmt }), /needs --people/);
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: 'pv', model: 'm', outputFormat: fmt }), /--voice-settings is required/);
    assert.throws(() => requirePaidSettings({ people: true, personVoiceId: 'pv', model: 'm', voiceSettings: vs }), /--output-format is required/);
    assert.throws(() => requirePaidSettings({ people: false, voiceId: 'v', model: 'm', voiceSettings: vs, outputFormat: fmt, openTag: '[calmly]' }), /need --people/);
    assert.throws(() => requirePaidSettings({ people: false, voiceId: 'v', model: 'm', outputFormat: fmt }), /--voice-settings is required/);
    assert.throws(() => requirePaidSettings({ people: false, voiceId: 'v', model: 'm', voiceSettings: vs }), /--output-format is required/);
    requirePaidSettings({ people: false, voiceId: 'v', model: 'm', voiceSettings: vs, outputFormat: fmt });
    requirePaidSettings({ people: true, personVoiceId: 'pv', model: 'm', voiceSettings: vs, outputFormat: fmt });
  } finally {
    if (saved === undefined) delete process.env.ELEVENLABS_PERSON_VOICE_ID; else process.env.ELEVENLABS_PERSON_VOICE_ID = saved;
  }
});

test('requireApprovedRun: refuses a run with no approved name or no cap', () => {
  assert.throws(() => requireApprovedRun({ approvedRun: null, charCap: 1000 }, 10), /--approved-run/);
  assert.throws(() => requireApprovedRun({ approvedRun: '', charCap: 1000 }, 10), /--approved-run/);
  assert.throws(() => requireApprovedRun({ approvedRun: '--char-cap', charCap: 1000 }, 10), /--approved-run/);
  for (const charCap of [null, 0, -5, 2.5, NaN]) {
    assert.throws(() => requireApprovedRun({ approvedRun: 'r', charCap }, 10), /--char-cap/);
  }
});

test('requireApprovedRun: refuses a run that plans more characters than its cap', () => {
  assert.throws(() => requireApprovedRun({ approvedRun: 'r', charCap: 100 }, 101), /plans 101 characters, over its --char-cap of 100/);
  requireApprovedRun({ approvedRun: 'r', charCap: 100 }, 100);
});

test('narrationFingerprint: sha256 of the UTF-8 text', () => {
  assert.equal(narrationFingerprint('abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
  assert.notEqual(narrationFingerprint('caf\u00e9'), narrationFingerprint('cafe'));
});

test('recordingMatchesText: match, mismatch and missing fingerprint', () => {
  const text = 'The story of x.';
  assert.equal(recordingMatchesText({ file: 'x.mp3', text_sha256: narrationFingerprint(text) }, text), true);
  assert.equal(recordingMatchesText({ file: 'x.mp3', text_sha256: narrationFingerprint(text) }, `${text} Edited.`), false);
  assert.equal(recordingMatchesText({ file: 'x.mp3' }, text), false);
  assert.equal(recordingMatchesText(undefined, text), false);
});

test('parseOutputFormat and parseAudioTag: accept the expected shapes only', () => {
  assert.equal(parseOutputFormat('mp3_44100_128'), 'mp3_44100_128');
  for (const bad of [undefined, '--model', 'mp3', 'pcm_44100', 'mp3_44100_128;x']) assert.throws(() => parseOutputFormat(bad), /--output-format/);
  assert.equal(parseAudioTag('--open-tag', '[calmly]'), '[calmly]');
  for (const bad of [undefined, 'calmly', '[Calmly]', '[calmly', '[a]b]', '--closing-tag']) assert.throws(() => parseAudioTag('--open-tag', bad), /--open-tag/);
});

test('requestTextFor: open tag first, closing tag before the last sentence, text otherwise unchanged', () => {
  const text = 'He came to Rome. He preached there.\n\nHe wrote, "the advance has no check." He died in 395.';
  assert.equal(requestTextFor(text), text);
  const sent = requestTextFor(text, { openTag: '[calmly]', closingTag: '[warmly]' });
  assert.equal(sent, '[calmly] He came to Rome. He preached there.\n\nHe wrote, "the advance has no check." [warmly] He died in 395.');
  assert.equal(sent.replace('[calmly] ', '').replace('[warmly] ', ''), text);
});

test('requestTextFor: a last sentence that ends in a quotation, or a one-sentence text', () => {
  assert.equal(requestTextFor('First. Then he wrote, "the advance has no check."', { closingTag: '[warmly]' }), 'First. [warmly] Then he wrote, "the advance has no check."');
  assert.equal(requestTextFor('Only one sentence.', { openTag: '[calmly]', closingTag: '[warmly]' }), '[calmly] [warmly] Only one sentence.');
  assert.equal(lastSentenceStart('One. "Two," he said. Three!'), 21);
});

test('synthesizeWithCost: returns the request-id header', async () => {
  const fetchImpl = async () => ({ ok: true, arrayBuffer: async () => new ArrayBuffer(1), headers: { get: (h) => ({ 'character-cost': '5', 'request-id': 'req123' })[h] } });
  const out = await synthesizeWithCost('t', { apiKey: 'k', voiceId: 'v', modelId: 'm', outputFormat: 'mp3_44100_128', fetchImpl });
  assert.equal(out.requestId, 'req123');
  assert.equal(out.cost, 5);
});

const SEVEN = [
  ['Origen', 'OR-ih-jen'], ['Eusebius', 'yoo-SEE-bee-us'], ['Hexapla', 'HEK-suh-pluh'], ['Rufinus', 'roo-FY-nus'],
  ['Caesarea', 'sess-uh-REE-uh'], ['Decius', 'DEE-shus'], ['Nazianzus', 'naz-ee-AN-zus'],
];
const sevenEntries = SEVEN.map(([written, say]) => ({ written, say, form: 'respelling' }));

test('pronunciation list: Eusebius and Caesarea in plain letters; the other five of the first seven are said as written', () => {
  const list = loadPronunciations();
  assert.deepEqual(list.entries.map((e) => [e.written, e.say]), [['Eusebius', 'Yoosebius'], ['Caesarea', 'Sesarea'], ['Gaul', 'Gaul'], ['Toledo', 'Tolaydo'], ['Melitius', 'Melishius'], ['Serugh', 'Seroog'], ['Baradaeus', 'Baradeeus'], ['Qenneshre', 'Ken Neshray'], ['quqoye', 'kukoyay']]);
  assert.ok(list.entries.every((e) => e.form === 'respelling' && !/[A-Z]{2,}|-/.test(e.say)), 'plain letters: no capitals, no hyphens');
  for (const n of ['Origen', 'Hexapla', 'Rufinus', 'Decius', 'Nazianzus']) assert.ok(list.asWritten.includes(n), n);
  assert.ok(list.paragraphPause);
});

test('applyPronunciations: whole words, possessives and "X of Y" forms', () => {
  const out = applyPronunciations("Origen's Hexapla. Basil of Caesarea; Gregory of Nazianzus. Decius, then Rufinus.", sevenEntries);
  assert.equal(out, "OR-ih-jen's HEK-suh-pluh. Basil of sess-uh-REE-uh; Gregory of naz-ee-AN-zus. DEE-shus, then roo-FY-nus.");
  assert.equal(applyPronunciations('Origen\u2019s work', sevenEntries), 'OR-ih-jen\u2019s work');
});

test('applyPronunciations: never inside a longer word, and case-aware', () => {
  assert.equal(applyPronunciations('Neocaesarea, Deciusx, Origenist, origen, Caesareans', sevenEntries), 'Neocaesarea, Deciusx, Origenist, origen, Caesareans');
  assert.equal(applyPronunciations('ORIGEN wrote', sevenEntries), 'OR-IH-JEN wrote');
});

test('requestTextFor: respells the audio script only, pauses between paragraphs, tags in place', () => {
  const pronunciations = { paragraphPause: '[pause]', entries: sevenEntries };
  const text = 'Origen taught. He left.\n\nIn Caesarea he died. Eusebius wrote it down.';
  const sent = requestTextFor(text, { openTag: '[calmly]', closingTag: '[warmly]', pronunciations });
  assert.equal(sent, '[calmly] OR-ih-jen taught. He left.\n\n[pause]\n\nIn sess-uh-REE-uh he died. [warmly] yoo-SEE-bee-us wrote it down.');
  assert.equal(requestTextFor(text), text);
  assert.equal(narrationFingerprint(text), narrationFingerprint('Origen taught. He left.\n\nIn Caesarea he died. Eusebius wrote it down.'));
});

test('requestTextFor: a one-sentence last paragraph still gets the closing tag on its own sentence', () => {
  const sent = requestTextFor('First one.\n\nLast one.', { closingTag: '[warmly]', pronunciations: { paragraphPause: '[pause]', entries: [] } });
  assert.equal(sent, 'First one.\n\n[pause]\n\n[warmly] Last one.');
});

test('requestTextFor: a model that does not read audio tags gets the respellings and no tags', () => {
  const pronunciations = { paragraphPause: '[pause]', entries: [{ written: 'Nicaea', say: 'nye-SEE-uh', form: 'place' }] };
  const text = 'Bishops met at Nicaea.\n\nThey wrote a creed.';
  const daniel = requestTextFor(text, { openTag: '[calmly]', closingTag: '[warmly]', pronunciations, model: 'eleven_multilingual_v2' });
  assert.equal(daniel, 'Bishops met at nye-SEE-uh.\n\nThey wrote a creed.');
  assert.ok(!daniel.includes('['));
  const neo = requestTextFor(text, { pronunciations, model: 'eleven_v4' });
  assert.equal(neo, 'Bishops met at nye-SEE-uh.\n\n[pause]\n\nThey wrote a creed.');
  assert.equal(readsAudioTags('eleven_v4'), true);
  assert.equal(readsAudioTags('eleven_multilingual_v2'), false);
});

test('requirePaidSettings: a person run refuses open or closing tags on a model that would speak them', () => {
  const base = { people: true, personVoiceId: 'v', model: 'eleven_multilingual_v2', voiceSettings: {}, outputFormat: 'mp3_44100_64' };
  assert.throws(() => requirePaidSettings({ ...base, openTag: '[calmly]' }), /would speak them/);
  assert.doesNotThrow(() => requirePaidSettings(base));
});

test('the built worlds that play their brief narrate their census brief and are not skipped', () => {
  const m = { id: 'alexandria-catechetical', longDescription: 'The brief.' };
  const story = () => JSON.stringify({ orientation: { story: [{ text: 'The world narration.' }] } });
  assert.equal(narrationTextFor(m, { existsFn: () => true, readFn: story }), 'The brief.');
  assert.equal(hasOwnWorldStory(m, { existsFn: () => true, readFn: story }), false);
  const other = { id: 'gallic-monastic-ascetic-christianity', longDescription: 'Old text.' };
  assert.equal(narrationTextFor(other, { existsFn: () => true, readFn: story }), 'The world narration.');
  assert.equal(hasOwnWorldStory(other, { existsFn: () => true, readFn: story }), true);
});

// ---- Chunked recording ----

const RATE = SEGMENT_SAMPLE_RATE;

/** A made-up segment: room tone at about -60 dBFS, a tone at about -20 dBFS, room tone again. */
function fakeSegment(lead, tone, tail, seed = 1) {
  let x = seed;
  const noise = () => { x = (x * 1103515245 + 12345) % 2147483648; return (x / 2147483648 - 0.5) * 0.0034; };
  const n = Math.round((lead + tone + tail) * RATE);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / RATE;
    out[i] = noise() + (t >= lead && t < lead + tone ? 0.3 * Math.sin(2 * Math.PI * 220 * t) : 0);
  }
  return out;
}

const words = (n, tag = 'w') => Array.from({ length: n }, (_, i) => `${tag}${i}`).join(' ');

test('splitParagraphs: splits on blank lines, as align_tree_narration.py does', () => {
  assert.deepEqual(splitParagraphs('One.\n\nTwo.\nStill two.\n\nThree.'), ['One.', 'Two.\nStill two.', 'Three.']);
});

test('chunkParagraphs: a brief under about 2:30 stays one request', () => {
  const paras = [words(100), words(100), words(150)];
  assert.ok(speechSeconds(350) <= CHUNK_MAX_SECONDS);
  assert.deepEqual(chunkParagraphs(paras).map((c) => [c.first, c.last]), [[0, 2]]);
});

test("chunkParagraphs: Tertullian's 811 words come out as 3 chunks with 2 joins, each under 2:30, breaking only between paragraphs", () => {
  const census = JSON.parse(fs.readFileSync(path.join(path.dirname(audioDir), '..', '..', 'cic-website/data/world-census.json'), 'utf-8'));
  const text = census.movements.find((m) => m.id === 'tertullian-s-voice').longDescription;
  assert.equal(wordCount(text), 811);
  const paras = splitParagraphs(text);
  const chunks = chunkParagraphs(paras);
  assert.equal(chunks.length, 3);
  assert.equal(chunks[0].first, 0);
  assert.equal(chunks.at(-1).last, paras.length - 1);
  for (let i = 1; i < chunks.length; i++) assert.equal(chunks[i].first, chunks[i - 1].last + 1, 'chunks are consecutive whole paragraphs');
  for (const c of chunks) assert.ok(c.seconds <= CHUNK_MAX_SECONDS, `chunk of ${c.seconds} s`);
  assert.equal(chunks.reduce((s, c) => s + c.words, 0), 811);
});

test('chunkParagraphs: picks the boundaries nearest 1:45 a chunk, and never splits a long paragraph', () => {
  // 7 paragraphs of 65 words (~26 s each): 455 words, so it must break; 4 + 3 paragraphs is nearest the target.
  const even = chunkParagraphs(Array.from({ length: 7 }, () => words(65)));
  assert.deepEqual(even.map((c) => c.last - c.first + 1).sort(), [3, 4]);
  // A 500-word paragraph (over 2:30 on its own) stands alone, whole.
  const long = chunkParagraphs([words(60), words(500), words(60)]);
  assert.ok(long.some((c) => c.first === 1 && c.last === 1 && c.words === 500));
  assert.equal(WORDS_PER_MINUTE, 148);
});

test('chunkRequestsFor: neighbours as context, tags on the first and last chunk only, respellings everywhere', () => {
  const p = (tag) => `${words(130, tag)}. Origen wrote.`;
  const text = [p('a'), p('b'), p('c'), p('d'), p('e'), p('f')].join('\n\n');
  const pronunciations = { paragraphPause: '[pause]', entries: [{ written: 'Origen', say: 'OR-ih-jen', form: 'respelling' }] };
  const reqs = chunkRequestsFor(text, { openTag: '[calmly]', closingTag: '[warmly]', pronunciations, model: 'eleven_v3' });
  assert.ok(reqs.length >= 2);
  assert.ok(reqs[0].text.startsWith('[calmly] '));
  assert.ok(!reqs.slice(1).some((r) => r.text.includes('[calmly]')));
  assert.ok(reqs.at(-1).text.includes('[warmly] OR-ih-jen wrote.'));
  assert.ok(!reqs.slice(0, -1).some((r) => r.text.includes('[warmly]')));
  assert.equal(reqs[0].previous_text, null);
  assert.equal(reqs.at(-1).next_text, null);
  const untag = (t) => t.replace(/\n\n\[pause\]\n\n/g, '\n\n').replace(/\[(calmly|warmly)\] /g, '');
  for (let i = 1; i < reqs.length; i++) {
    assert.ok(!reqs[i].previous_text.includes('['), 'context is untagged');
    assert.equal(reqs[i].previous_text, untag(reqs[i - 1].text), 'previous_text is the chunk before, respelled');
    assert.equal(reqs[i - 1].next_text, untag(reqs[i].text), 'next_text is the chunk after, respelled');
  }
});

test('continuityFields: previous_text, next_text and up to three previous_request_ids; none on eleven_v3', () => {
  const r = { previous_text: 'before', next_text: 'after' };
  assert.deepEqual(continuityFields(r, ['a', 'b', 'c', 'd'], 'eleven_multilingual_v2'), { previous_text: 'before', next_text: 'after', previous_request_ids: ['b', 'c', 'd'] });
  assert.deepEqual(continuityFields(r, ['a'], 'eleven_v3'), { previous_text: 'before', next_text: 'after' });
  assert.deepEqual(continuityFields({ previous_text: null, next_text: 'after' }, [], 'eleven_multilingual_v2'), { next_text: 'after' });
});

test('recordChunked: each request body carries its continuity fields and every other setting unchanged', async () => {
  const requests = [{ text: 'one', first: 0, last: 0, words: 1, seconds: 1, previous_text: null, next_text: 'two' }, { text: 'two', first: 1, last: 1, words: 1, seconds: 1, previous_text: 'one', next_text: 'three' }, { text: 'three', first: 2, last: 2, words: 1, seconds: 1, previous_text: 'two', next_text: null }];
  const bodies = [];
  const urls = [];
  let n = 0;
  const fetchImpl = async (url, init) => {
    urls.push(url);
    bodies.push(JSON.parse(init.body));
    n++;
    const pcm = floatToPcm16(fakeSegment(0.3, 1, 1.2, n));
    return { ok: true, arrayBuffer: async () => pcm.buffer.slice(pcm.byteOffset, pcm.byteOffset + pcm.length), headers: { get: (h) => ({ 'character-cost': '3', 'request-id': `req${n}` })[h] } };
  };
  const encoded = [];
  const execImpl = (cmd, args, o) => { encoded.push({ cmd, args, bytes: o.input.length }); return Buffer.alloc(0); };
  const settings = { stability: 0.95, similarity_boost: 0.68, style: 0, use_speaker_boost: true, speed: 1.04 };
  const out = await recordChunked({ id: 'x' }, { requests, apiKey: 'k', voiceId: 'pv', model: 'eleven_multilingual_v2', segmentFormat: 'pcm_44100', outputFormat: 'mp3_44100_64', voiceSettings: settings, outFile: '/nowhere.mp3', cacheRoot: tmpCache(), checkImpl: () => UNGATED, levelImpl: LEVEL, fetchImpl, execImpl, log: () => {} });
  assert.ok(urls.every((u) => u === 'https://api.elevenlabs.io/v1/text-to-speech/pv?output_format=pcm_44100'));
  assert.deepEqual(bodies[0], { text: 'one', model_id: 'eleven_multilingual_v2', voice_settings: settings, next_text: 'two' });
  assert.deepEqual(bodies[1], { text: 'two', model_id: 'eleven_multilingual_v2', voice_settings: settings, previous_text: 'one', next_text: 'three', previous_request_ids: ['req1'] });
  assert.deepEqual(bodies[2], { text: 'three', model_id: 'eleven_multilingual_v2', voice_settings: settings, previous_text: 'two', previous_request_ids: ['req1', 'req2'] });
  assert.deepEqual(out.requestIds, ['req1', 'req2', 'req3']);
  assert.equal(out.cost, 9);
  assert.equal(out.joins.length, 2);
  assert.equal(encoded.length, 1, 'encoded once');
  assert.deepEqual(encoded[0].args.slice(-5), ['-codec:a', 'libmp3lame', '-b:a', '64k', '/nowhere.mp3']);
  assert.ok(encoded[0].args.includes('64k') && encoded[0].args.includes('libmp3lame'));
});

test('segmentFormatForTier: pcm_44100 on Pro or above, else the highest MP3 the tier allows', () => {
  assert.equal(segmentFormatForTier('pro').format, 'pcm_44100');
  assert.equal(segmentFormatForTier('scale').format, 'pcm_44100');
  assert.equal(segmentFormatForTier('creator').format, 'mp3_44100_192');
  assert.equal(segmentFormatForTier('starter').format, 'mp3_44100_128');
  assert.match(segmentFormatForTier('free').note, /fall back to mp3_44100_128/);
});

test('requireFfmpeg: a missing ffmpeg stops the run', () => {
  assert.throws(() => requireFfmpeg(() => { throw new Error('ENOENT'); }), /ffmpeg is not installed/);
  assert.equal(requireFfmpeg(() => 'ffmpeg version 6.1\nmore'), 'ffmpeg version 6.1');
});

test('tailKeepSeconds: tail + lead - crossfade adds up to the pause', () => {
  assert.equal(JOIN_PAUSE_SECONDS, 1.04);
  assert.ok(Math.abs(tailKeepSeconds() + JOIN_LEAD_SECONDS - JOIN_CROSSFADE_SECONDS - JOIN_PAUSE_SECONDS) < 1e-12);
  assert.ok(Math.abs(tailKeepSeconds(1, 0.05, 0.02) - 0.97) < 1e-12);
});

test('equalPowerCrossfade: overlaps by n samples with cos/sin gains whose powers sum to 1', () => {
  const n = 882;
  const ones = new Float32Array(2000).fill(1);
  const zeros = new Float32Array(2000);
  const aOnly = equalPowerCrossfade(ones, zeros, n);
  const bOnly = equalPowerCrossfade(zeros, ones, n);
  assert.equal(aOnly.length, 4000 - n);
  for (let i = 0; i < n; i++) {
    const ga = aOnly[2000 - n + i];
    const gb = bOnly[2000 - n + i];
    assert.ok(Math.abs(ga * ga + gb * gb - 1) < 1e-5);
  }
  assert.ok(aOnly[2000 - n] > 0.99 && bOnly[2000 - 1] > 0.99, 'a starts at full, b ends at full');
});

test('trimSegment: about 50 ms of lead-in, the tail to the pause, and own room tone (never zeros) when the tail is short', () => {
  const long = fakeSegment(0.4, 1, 1.5);
  const t = trimSegment(long);
  assert.equal(t.soundStart, Math.round(RATE * JOIN_LEAD_SECONDS));
  assert.equal(t.samples.length - t.soundEnd, Math.round(RATE * tailKeepSeconds()));
  const short = fakeSegment(0.4, 1, 0.2);
  const s = trimSegment(short);
  assert.equal(s.samples.length - s.soundEnd, Math.round(RATE * tailKeepSeconds()));
  const ext = frameLevelsDb(s.samples.subarray(s.soundEnd));
  assert.ok(Math.min(...ext) > -70, `extension stays room tone, quietest frame ${Math.min(...ext)} dBFS`);
});

test('joinSegments: the quiet between the last sound and the next is the pause, met in the room tone', () => {
  const { samples, joins } = joinSegments([fakeSegment(0.4, 1, 1.5, 1), fakeSegment(0.3, 1.2, 0.3, 2), fakeSegment(0.2, 0.8, 1.2, 3)]);
  assert.equal(joins.length, 2);
  for (const j of joins) {
    assert.ok(Math.abs(j.pause_end - j.pause_start - JOIN_PAUSE_SECONDS) < 0.011, `gap ${j.pause_end - j.pause_start}`);
    assert.ok(j.at > j.pause_start && j.at < j.pause_end, 'the crossfade sits inside the pause');
  }
  assert.ok(soundBounds(samples).start > 0);
  assert.deepEqual(Array.from(pcm16ToFloat(floatToPcm16(Float32Array.from([0, 0.5, -0.5])))), [0, 0.5, -0.5]);
});

test('describeChunks: one line per chunk with its paragraphs, words and estimated times', () => {
  const lines = describeChunks([{ first: 0, last: 3, words: 296, seconds: 120, text: 'x'.repeat(10) }, { first: 4, last: 5, words: 148, seconds: 60, text: 'y' }]);
  assert.equal(lines[0], '    chunk 1/2: paragraphs 1-4, 296 words, ~2:00 (starts ~0:00), 10 chars sent');
  assert.equal(lines[1], '    chunk 2/2: paragraphs 5-6, 148 words, ~1:00 (starts ~2:00), 1 chars sent');
});

// ---- Chunk check, retakes, loudness match and segment cache (Mark, 2026-11-28) ----

const UNGATED = { lufs: -30, true_peak_dbtp: -8, f0_median_hz: 120, gated: false, pass: null, score: null, reasons: [] };
const report = (lufs, f0, { tp = -6, ref = { integrated_lufs: -25.2, median_f0_hz: 175.5 } } = {}) => {
  const dl = lufs - ref.integrated_lufs;
  const df = f0 - ref.median_f0_hz;
  const reasons = [];
  if (dl < -4) reasons.push('quiet');
  if (df < -0.1 * ref.median_f0_hz) reasons.push('low');
  return { lufs, true_peak_dbtp: tp, f0_median_hz: f0, gated: true, pass: reasons.length === 0, score: Math.abs(dl) / 4 + Math.abs(df) / (0.1 * ref.median_f0_hz), reasons };
};
const tmpCache = () => tempDir('narration-cache-test-');

/** A fetch that returns a fresh fake PCM segment per call and records each body. */
function fakeFetch() {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push(JSON.parse(init.body));
    const n = calls.length;
    const pcm = floatToPcm16(fakeSegment(0.3, 1, 1.2, n));
    return { ok: true, arrayBuffer: async () => pcm.buffer.slice(pcm.byteOffset, pcm.byteOffset + pcm.length), headers: { get: (h) => ({ 'character-cost': '10', 'request-id': `req${n}` })[h] } };
  };
  return { calls, fetchImpl };
}
const sequence = (...reports) => { let i = 0; return () => reports[i++]; };
const noEncode = () => Buffer.alloc(0);
const threeRequests = () => [
  { text: 'one one', first: 0, last: 0, words: 2, seconds: 1, previous_text: null, next_text: 'two two' },
  { text: 'two two', first: 1, last: 1, words: 2, seconds: 1, previous_text: 'one one', next_text: 'three' },
  { text: 'three', first: 2, last: 2, words: 1, seconds: 1, previous_text: 'two two', next_text: null },
];
const CHUNK_SETTINGS = { stability: 0.95, similarity_boost: 0.68, style: 0, use_speaker_boost: true, speed: 1.04 };
const REFS = { pv: { integrated_lufs: -25.2, median_f0_hz: 175.5 } };
/** Loudness measures for tests: the encoded level reads -24.0 LUFS, -3 dBTP; the delivered file -23.5 LUFS. */
const LEVEL = { measureEncoded: () => ({ lufs: -24, true_peak_dbtp: -3 }), measureFile: () => ({ lufs: -23.5, true_peak_dbtp: -2.5 }) };
const baseOpts = (over = {}) => ({ apiKey: 'k', voiceId: 'pv', model: 'eleven_multilingual_v2', segmentFormat: 'pcm_44100', outputFormat: 'mp3_44100_64', voiceSettings: CHUNK_SETTINGS, outFile: '/nowhere.mp3', execImpl: noEncode, levelImpl: LEVEL, log: () => {}, ...over });

test('the voice references: Sally Ford at -25.2 LUFS and 175.5 Hz, with their source named in the JSON', () => {
  const refs = loadVoiceReferences();
  assert.equal(refs.kBag1HOZlaVBH7ICPE8x.integrated_lufs, -25.2);
  assert.equal(refs.kBag1HOZlaVBH7ICPE8x.median_f0_hz, 175.5);
  assert.match(refs.kBag1HOZlaVBH7ICPE8x.measured_from, /tertullian-s-voice/);
});

test('the voice references: Alice at -22.1 LUFS and 208 Hz, measured from the Tertullian take', () => {
  const alice = loadVoiceReferences().Xb7hH8MSUJpSbSDYk0k2;
  assert.equal(alice.name, 'Alice');
  assert.equal(alice.integrated_lufs, -22.1);
  assert.equal(alice.median_f0_hz, 208);
  assert.match(alice.measured_from, /tertullian-s-voice/);
});

test('recordChunk: a failing chunk is requested again with the same text, settings and continuity fields', async () => {
  const { calls, fetchImpl } = fakeFetch();
  const lines = [];
  const continuity = { previous_text: 'one one', next_text: 'three', previous_request_ids: ['r0'] };
  const got = await recordChunk(1, 3, threeRequests()[1], { ...baseOpts({ log: (l) => lines.push(l) }), continuity, fetchImpl, checkImpl: sequence(report(-36.7, 153), report(-25.0, 176)) });
  assert.equal(calls.length, 2);
  assert.deepEqual(calls[0], calls[1], 'the retake body is the same as the first');
  assert.deepEqual(calls[1], { text: 'two two', model_id: 'eleven_multilingual_v2', voice_settings: CHUNK_SETTINGS, ...continuity });
  assert.equal(got.kept.requestId, 'req2');
  assert.equal(got.cost, 20);
  assert.equal(lines.length, 2, 'one line per attempt');
  assert.match(lines[0], /chunk 2\/3 attempt 1\/3: LUFS -36\.7 F0 153\.0 Hz FAIL .* credits=10/);
  assert.match(lines[1], /chunk 2\/3 attempt 2\/3: LUFS -25\.0 F0 176\.0 Hz pass credits=10/);
});

test('recordChunk: a passing first attempt is not retaken; an ungated voice is accepted at once', async () => {
  for (const check of [report(-25.5, 175), UNGATED]) {
    const { calls, fetchImpl } = fakeFetch();
    const got = await recordChunk(0, 1, threeRequests()[0], { ...baseOpts(), continuity: {}, fetchImpl, checkImpl: () => check });
    assert.equal(calls.length, 1);
    assert.equal(got.attempts, 1);
  }
});

test('recordChunk: three failing attempts write nothing and report the closest, with the credits spent', async () => {
  const { calls, fetchImpl } = fakeFetch();
  await assert.rejects(
    recordChunk(1, 3, threeRequests()[1], { ...baseOpts(), continuity: {}, fetchImpl, checkImpl: sequence(report(-36, 150), report(-31, 170), report(-35, 140)) }),
    (err) => /failed the voice check on all 3 attempts \(closest: attempt 2, LUFS -31\.0/.test(err.message) && err.cost === 30,
  );
  assert.equal(calls.length, MAX_CHUNK_ATTEMPTS);
});

test('pickAttempt: of the passing attempts, the one closest to the reference; never a failing one', () => {
  const a = (attempt, check) => ({ attempt, check });
  const attempts = [a(1, report(-31, 175)), a(2, report(-24.9, 176)), a(3, report(-26.5, 170))];
  assert.equal(pickAttempt(attempts).attempt, 2);
  // A failing attempt with a lower score than the only pass is still not kept.
  const louder = report(-19, 175.5); // passes, score 1.55
  const lowPitch = report(-25.2, 157); // fails on pitch, score 1.05
  assert.ok(lowPitch.score < louder.score && lowPitch.pass === false);
  assert.equal(pickAttempt([a(1, lowPitch), a(2, louder)]).attempt, 2);
  assert.equal(closestAttempt([a(1, lowPitch), a(2, louder)]).attempt, 1);
  assert.equal(pickAttempt([a(1, report(-36, 150)), a(2, lowPitch)]), null);
  assert.equal(pickAttempt([a(1, UNGATED)]).attempt, 1);
});

test('recordChunk: best of 3 keeps the passing attempt after two failures', async () => {
  const { calls, fetchImpl } = fakeFetch();
  const got = await recordChunk(0, 1, threeRequests()[0], { ...baseOpts(), continuity: {}, fetchImpl, checkImpl: sequence(report(-36, 150), report(-30, 140), report(-25.6, 174)) });
  assert.equal(calls.length, 3);
  assert.equal(got.kept.attempt, 3);
  assert.equal(got.kept.requestId, 'req3');
});

test('reserveChars: every attempt counts against --char-cap before it is sent', async () => {
  const budget = { cap: 20, used: 0 };
  reserveChars(budget, 7, 'a');
  reserveChars(budget, 7, 'b');
  assert.throws(() => reserveChars(budget, 7, 'c'), CharCapReached);
  assert.equal(budget.used, 14, 'a refused request is not counted');
  assert.doesNotThrow(() => reserveChars(null, 1e9, 'no budget'));
});

test('recordChunked: retakes count against the cap and the run stops before the request that would pass it', async () => {
  const { calls, fetchImpl } = fakeFetch();
  // 7 + 7 = 14 for chunks 1 and 2, then chunk 2 retaken twice: 21 would pass a cap of 20.
  const budget = { cap: 20, used: 0 };
  await assert.rejects(
    recordChunked({ id: 'capped' }, { ...baseOpts(), requests: threeRequests(), budget, cacheRoot: tmpCache(), fetchImpl, checkImpl: sequence(report(-25, 175), report(-36, 150), report(-36, 150)) }),
    (err) => err instanceof CharCapReached && /chunk 2\/3 attempt 2\/3 would send 7 characters, taking the run to 21, over its --char-cap of 20/.test(err.message) && err.cost === 20,
  );
  assert.equal(calls.length, 2, 'the third request was never sent');
  assert.equal(budget.used, 14);
});

test('loudnessGain: one gain to the reference, held so the true peak stays at or below -1 dBTP', () => {
  assert.equal(TRUE_PEAK_CEILING_DBTP, -1);
  const up = loudnessGain({ lufs: -27.2, truePeak: -8, targetLufs: -25.2 });
  assert.ok(Math.abs(up.gainDb - 2) < 1e-12 && !up.clamped);
  assert.ok(Math.abs(up.linear - 10 ** (2 / 20)) < 1e-12);
  const down = loudnessGain({ lufs: -24.8, truePeak: -5.8, targetLufs: -25.2 });
  assert.ok(Math.abs(down.gainDb + 0.4) < 1e-12);
  const held = loudnessGain({ lufs: -36.7, truePeak: -4, targetLufs: -25.2 });
  assert.ok(held.clamped);
  assert.ok(Math.abs(held.gainDb - 3) < 1e-12, 'held at ceiling - peak = -1 - (-4) = 3 dB, not 11.5');
  assert.ok(-4 + held.gainDb <= TRUE_PEAK_CEILING_DBTP + 1e-12);
  assert.deepEqual(loudnessGain({ lufs: -30, truePeak: -8, targetLufs: null }), { gainDb: 0, linear: 1, clamped: false, matched: false });
  const g = applyGain(Float32Array.from([0.5, -0.25]), 0.5);
  assert.deepEqual(Array.from(g), [0.25, -0.125]);
});

test('assembleBrief: each chunk gets its own gain before the joins, and the brief is encoded once', () => {
  const quiet = fakeSegment(0.3, 1, 1.2, 1).map((v) => v * 0.5);
  const loud = fakeSegment(0.3, 1, 1.2, 2);
  const encoded = [];
  const execImpl = (cmd, args, o) => { encoded.push(pcm16ToFloat(o.input)); return Buffer.alloc(0); };
  const out = assembleBrief([{ samples: quiet, check: { lufs: -31.2, true_peak_dbtp: -12 } }, { samples: loud, check: { lufs: -25.2, true_peak_dbtp: -6 } }], { targetLufs: -25.2, outputFormat: 'mp3_44100_64', outFile: '/nowhere.mp3', execImpl, levelImpl: { measureEncoded: () => ({ lufs: -25.2, true_peak_dbtp: -6 }), measureFile: () => ({ lufs: -23.5, true_peak_dbtp: -4.3 }) } });
  assert.equal(encoded.length, 1);
  assert.ok(Math.abs(out.gains[0].gainDb - 6) < 1e-12 && out.gains[1].gainDb === 0);
  const peak = (x, a, b) => Math.max(...Array.from(x.subarray(a, b), Math.abs));
  const j = Math.round(out.joins[0].at * RATE);
  const before = peak(encoded[0], 0, j);
  const after = peak(encoded[0], j, encoded[0].length);
  assert.ok(Math.abs(before / after - 10 ** (6 / 20) * 0.5) < 0.01, `the quiet chunk was lifted by 6 dB to match: ${before} vs ${after}`);
  assert.ok(Math.abs(out.level.gain.gainDb - 1.7) < 1e-12, 'then the joined brief, read at -25.2 LUFS as encoded, comes up 1.7 dB to -23.5');
});

test('the join sidecar lives in the segment cache, not on the site', () => {
  assert.equal(joinsPathFor('tertullian-s-voice'), path.join(cacheDirFor('tertullian-s-voice'), 'tertullian-s-voice.joins.json'));
  assert.ok(!joinsPathFor('x').includes('cft-website'));
  assert.match(cacheDirFor('x'), /Build\/tools\/\.narration-cache\/x$/);
});

test('recordChunked: each kept chunk is cached with its PCM, text hash, settings hash and request id', async () => {
  const root = tmpCache();
  const { fetchImpl } = fakeFetch();
  const reqs = threeRequests();
  await recordChunked({ id: 'b' }, { ...baseOpts(), requests: reqs, cacheRoot: root, fetchImpl, checkImpl: sequence(report(-25, 175), report(-36, 150), report(-25.3, 176), report(-25.1, 175)) });
  const dir = cacheDirFor('b', root);
  const settingsHash = chunkSettingsHash({ voiceId: 'pv', model: 'eleven_multilingual_v2', voiceSettings: CHUNK_SETTINGS, segmentFormat: 'pcm_44100' });
  const meta = JSON.parse(fs.readFileSync(path.join(dir, 'chunk-2.json'), 'utf-8'));
  assert.equal(meta.request_id, 'req3', 'the kept retake, not the failed attempt');
  assert.equal(meta.text_sha256, chunkTextHash(reqs[1]));
  assert.equal(meta.settings_sha256, settingsHash);
  assert.equal(meta.lufs, -25.3);
  const hit = readCachedChunk(dir, 2, { textHash: chunkTextHash(reqs[1]), settingsHash });
  assert.ok(hit.hit);
  assert.deepEqual(Array.from(hit.samples.subarray(0, 50)), Array.from(pcm16ToFloat(floatToPcm16(fakeSegment(0.3, 1, 1.2, 3))).subarray(0, 50)), 'the PCM as received, before any gain');
});

test('--retake-chunk: re-records only chunk n from a matching cache, and rebuilds the brief encoded once', async () => {
  const root = tmpCache();
  const reqs = threeRequests();
  const first = fakeFetch();
  await recordChunked({ id: 'b' }, { ...baseOpts(), requests: reqs, cacheRoot: root, fetchImpl: first.fetchImpl, checkImpl: () => report(-25, 175) });
  const again = fakeFetch();
  const encoded = [];
  const out = await recordChunked({ id: 'b' }, { ...baseOpts({ execImpl: (c, a, o) => { encoded.push(o.input.length); return Buffer.alloc(0); } }), requests: reqs, retakeChunk: 2, cacheRoot: root, budget: { cap: 7, used: 0 }, fetchImpl: again.fetchImpl, checkImpl: () => report(-25.2, 175.5) });
  assert.equal(again.calls.length, 1, 'only chunk 2 is requested');
  assert.deepEqual(again.calls[0], { text: 'two two', model_id: 'eleven_multilingual_v2', voice_settings: CHUNK_SETTINGS, previous_text: 'one one', next_text: 'three', previous_request_ids: ['req1'] });
  assert.deepEqual(out.requestIds, ['req1', 'req1', 'req3'], 'chunks 1 and 3 keep their cached ids; chunk 2 is the new request');
  assert.equal(encoded.length, 1);
  assert.equal(out.joins.length, 2);
});

test('--retake-chunk: a cache miss or a changed text or setting stops before any request', async () => {
  const root = tmpCache();
  const reqs = threeRequests();
  const settingsHash = chunkSettingsHash({ voiceId: 'pv', model: 'eleven_multilingual_v2', voiceSettings: CHUNK_SETTINGS, segmentFormat: 'pcm_44100' });
  const dir = cacheDirFor('b', root);
  assert.match(retakeCacheStatus(reqs, 2, { dir, settingsHash }).problem, /chunk 1: not cached; chunk 3: not cached/);
  const kept = { samples: fakeSegment(0.3, 1, 1.2, 1), check: report(-25, 175), requestId: 'old', attempt: 1, cost: 10 };
  writeCachedChunk(dir, 1, kept, { textHash: chunkTextHash(reqs[0]), settingsHash });
  writeCachedChunk(dir, 3, kept, { textHash: chunkTextHash({ ...reqs[2], text: 'changed' }), settingsHash });
  const status = retakeCacheStatus(reqs, 2, { dir, settingsHash });
  assert.equal(status.ok, false);
  assert.deepEqual(status.rows.map((r) => r.hit ?? 'retake'), [true, 'retake', false]);
  assert.match(status.problem, /chunk 3: cached from different text/);
  assert.match(retakeCacheStatus(reqs, 2, { dir, settingsHash: 'other' }).problem, /chunk 1: cached with different settings/);
  assert.match(retakeCacheStatus(reqs, 4, { dir, settingsHash }).problem, /this brief has 3 chunks/);
  const { calls, fetchImpl } = fakeFetch();
  await assert.rejects(recordChunked({ id: 'b' }, { ...baseOpts(), requests: reqs, retakeChunk: 2, cacheRoot: root, fetchImpl, checkImpl: () => report(-25, 175) }), /cannot rebuild b from the cache \(chunk 3: cached from different text\)/);
  assert.equal(calls.length, 0);
});

test('parseArgs: --retake-chunk needs a chunked run naming one brief, and implies --force', () => {
  const p = parseArgs(['--people', '--chunked', '--only', 'tertullian-s-voice', '--retake-chunk', '2']);
  assert.equal(p.retakeChunk, 2);
  assert.equal(p.force, true);
  assert.throws(() => parseArgs(['--people', '--chunked', '--only', 'a,b', '--retake-chunk', '2']), /exactly one brief/);
  assert.throws(() => parseArgs(['--only', 'a', '--retake-chunk', '2']), /needs a chunked run/);
  assert.throws(() => parseArgs(['--people', '--only', 'a', '--retake-chunk', '2']), /needs a chunked run/, 'a person run is one piece unless --chunked');
  assert.throws(() => parseArgs(['--people', '--chunked', '--only', 'a', '--retake-chunk', '0']), /chunk number from 1/);
});

// ---- One-piece recording and the loudness target (Mark, 2026-11-28) ----

const ALICE_REFS = { integrated_lufs: -22.1, median_f0_hz: 208 };
const minutes = (...rows) => {
  const ms = rows.map(([lufs, f0], i) => ({ minute: i + 1, start: i * 60, end: (i + 1) * 60, ...report(lufs, f0, { ref: ALICE_REFS }) }));
  const failing = ms.filter((m) => !m.pass);
  return { lufs: -21.7, true_peak_dbtp: -1.5, f0_median_hz: 208, gated: true, pass: failing.length === 0, score: Math.max(...ms.map((m) => m.score)), reasons: failing.map((m) => `minute ${m.minute}: ${m.reasons.join(', ')}`), minutes: ms };
};
const ENCODED_ALICE = { measureEncoded: () => ({ lufs: -22.1, true_peak_dbtp: -1.5 }), measureFile: () => ({ lufs: -23.5, true_peak_dbtp: -2.9 }) };
const wholeOpts = (over = {}) => ({ request: { text: 'the whole brief' }, apiKey: 'k', voiceId: 'pv', model: 'eleven_multilingual_v2', segmentFormat: 'pcm_44100', outputFormat: 'mp3_44100_128', voiceSettings: CHUNK_SETTINGS, outFile: '/nowhere.mp3', execImpl: noEncode, levelImpl: ENCODED_ALICE, log: () => {}, ...over });

test('LOUDNESS_TARGET_LUFS is Daniel\'s measured level, -23.5 LUFS', () => {
  assert.equal(LOUDNESS_TARGET_LUFS, -23.5);
  assert.equal(MAX_BRIEF_ATTEMPTS, 3);
});

test('loudnessGain to the target: the gain is the target minus the measured loudness, clamped at -1 dBTP true peak', () => {
  const alice = loudnessGain({ lufs: -22.1, truePeak: -1.5, targetLufs: LOUDNESS_TARGET_LUFS });
  assert.ok(Math.abs(alice.gainDb + 1.4) < 1e-12 && !alice.clamped, 'Alice comes down 1.4 dB');
  assert.ok(Math.abs(alice.linear - 10 ** (-1.4 / 20)) < 1e-12);
  const neo = loudnessGain({ lufs: -25.8, truePeak: -6, targetLufs: LOUDNESS_TARGET_LUFS });
  assert.ok(Math.abs(neo.gainDb - 2.3) < 1e-12 && !neo.clamped, 'a quieter take is lifted 2.3 dB');
  const tight = loudnessGain({ lufs: -26.5, truePeak: -2, targetLufs: LOUDNESS_TARGET_LUFS });
  assert.ok(tight.clamped, 'a 3 dB lift would put the peak at +1 dBTP');
  assert.ok(Math.abs(tight.gainDb - 1) < 1e-12, 'held to -1 - (-2) = 1 dB');
  assert.ok(-2 + tight.gainDb <= TRUE_PEAK_CEILING_DBTP + 1e-12);
  assert.equal(describeGain({ lufs: -26.5, true_peak_dbtp: -2 }, tight, null), 'measured -26.5 LUFS, true peak -2.0 dBTP; gain +1.00 dB toward -23.5 LUFS (held to keep the true peak at or below -1 dBTP); result -25.5 LUFS, true peak -1.0 dBTP');
});

test('recordWhole: one request for the whole brief, gained to the target and encoded once from the PCM', async () => {
  const { calls, fetchImpl } = fakeFetch();
  const encoded = [];
  const lines = [];
  const execImpl = (cmd, args, o) => { encoded.push({ args, samples: pcm16ToFloat(o.input) }); return Buffer.alloc(0); };
  const got = await recordWhole({ id: 'p' }, wholeOpts({ fetchImpl, execImpl, log: (l) => lines.push(l), checkImpl: () => minutes([-22, 210], [-22.3, 204]) }));
  assert.equal(calls.length, 1);
  assert.deepEqual(calls[0], { text: 'the whole brief', model_id: 'eleven_multilingual_v2', voice_settings: CHUNK_SETTINGS }, 'no continuity fields: there are no joins');
  assert.equal(encoded.length, 1, 'encoded once');
  assert.deepEqual(encoded[0].args.slice(-5), ['-codec:a', 'libmp3lame', '-b:a', '128k', '/nowhere.mp3']);
  assert.ok(Math.abs(got.gain.gainDb - (-23.5 - -22.1)) < 1e-12, 'the gain is worked out from the level as the output format reads it');
  const raw = pcm16ToFloat(floatToPcm16(fakeSegment(0.3, 1, 1.2, 1)));
  const peak = (x) => Math.max(...Array.from(x, Math.abs));
  assert.ok(Math.abs(peak(encoded[0].samples) / peak(raw) - got.gain.linear) < 0.01, 'the one linear gain is applied before the encode');
  assert.ok(lines.some((l) => /minute 2 1:00-2:00: LUFS -22\.3 F0 204\.0 Hz pass/.test(l)), 'each minute is printed');
  assert.ok(lines.some((l) => /as mp3_44100_128: measured -22\.1 LUFS, true peak -1\.5 dBTP; gain -1\.40 dB toward -23\.5 LUFS; result -23\.5 LUFS, true peak -2\.9 dBTP/.test(l)), 'the measured loudness, the gain and the measured result are printed');
});

test('recordWhole: a failing minute retakes the whole brief; the passing attempt is kept', async () => {
  const { calls, fetchImpl } = fakeFetch();
  const got = await recordWhole({ id: 'p' }, wholeOpts({ fetchImpl, checkImpl: sequence(minutes([-22, 208], [-37, 120]), minutes([-22.1, 208], [-22.2, 206])) }));
  assert.equal(calls.length, 2);
  assert.deepEqual(calls[0], calls[1], 'the retake is the same request');
  assert.equal(got.kept.requestId, 'req2');
  assert.equal(got.attempts, 2);
  assert.equal(got.cost, 20);
});

test('recordWhole: three failing attempts write nothing and report the credits spent; each counts against the cap', async () => {
  const { calls, fetchImpl } = fakeFetch();
  const encoded = [];
  const bad = () => minutes([-22, 208], [-30, 150]);
  await assert.rejects(
    recordWhole({ id: 'p' }, wholeOpts({ fetchImpl, execImpl: (c, a, o) => { encoded.push(o); return Buffer.alloc(0); }, checkImpl: bad })),
    (err) => /p failed the minute-by-minute voice check on all 3 attempts.*no file written/.test(err.message) && err.cost === 30,
  );
  assert.equal(calls.length, 3);
  assert.equal(encoded.length, 0, 'nothing encoded, nothing written');
  const capped = fakeFetch();
  const budget = { cap: 40, used: 0 };
  await assert.rejects(recordWhole({ id: 'p' }, wholeOpts({ fetchImpl: capped.fetchImpl, budget, checkImpl: bad })), (err) => err instanceof CharCapReached && err.cost === 20);
  assert.equal(capped.calls.length, 2, 'the third attempt (15 more characters, 45 > 40) was never sent');
  assert.equal(budget.used, 30);
});

test('wholeManifestEntry: voice, model, formats, settings, fingerprint, characters, credits and gain', () => {
  const text = 'One.\n\nTwo.';
  assert.deepEqual(wholeManifestEntry({ id: 'p', text, bytes: 9, voiceId: 'pv', model: 'm', outputFormat: 'mp3_44100_128', voiceSettings: CHUNK_SETTINGS, segmentFormat: 'pcm_44100', requestId: 'r', attempts: 1, credits: 2219, gainDb: -1.8049 }), {
    file: 'p.mp3', bytes: 9, chars: text.length, text_sha256: narrationFingerprint(text), voiceId: 'pv', model: 'm', outputFormat: 'mp3_44100_128', voiceSettings: CHUNK_SETTINGS, segmentFormat: 'pcm_44100', requestId: 'r', attempts: 1, credits: 2219, gainDb: -1.8, targetLufs: -23.5,
  });
});

test('levelAndEncode: measured as the output format reads it, one gain, one encode, the delivered file measured', () => {
  const encoded = [];
  const execImpl = (cmd, args, o) => { encoded.push(pcm16ToFloat(o.input)); return Buffer.alloc(0); };
  const x = Float32Array.from([0.5, -0.25, 0.1]);
  const out = levelAndEncode(x, 'mp3_44100_128', '/nowhere.mp3', { execImpl, measureEncoded: (s, f) => { assert.equal(f, 'mp3_44100_128'); return { lufs: -21.5, true_peak_dbtp: -1.2 }; }, measureFile: (f) => { assert.equal(f, '/nowhere.mp3'); return { lufs: -23.5, true_peak_dbtp: -3.2 }; } });
  assert.ok(Math.abs(out.gain.gainDb + 2) < 1e-12 && !out.gain.clamped);
  assert.equal(encoded.length, 1, 'the delivered file is one encode');
  assert.ok(Math.abs(encoded[0][0] - 0.5 * 10 ** (-2 / 20)) < 1e-4, 'of the PCM with the one linear gain');
  assert.deepEqual(out.result, { lufs: -23.5, true_peak_dbtp: -3.2 });
});

test('parseEbur128Summary: reads I and the true peak from the summary, not the running lines', () => {
  const stderr = '[Parsed_ebur128_0] t: 0.1 TARGET:-23 LUFS M:-20 S:-20 I: -19.0 LUFS\n[Parsed_ebur128_0] Summary:\n\n  Integrated loudness:\n    I:         -22.1 LUFS\n    Threshold: -32.4 LUFS\n\n  True peak:\n    Peak:       -1.5 dBFS\n';
  assert.deepEqual(parseEbur128Summary(stderr), { lufs: -22.1, true_peak_dbtp: -1.5 });
  assert.throws(() => parseEbur128Summary('nothing'), /no summary/);
});

test('eras: an era is keyed era-<num> and its brief is the row text', () => {
  const census = { eras: [{ num: 1, title: 'The Early Church Era', longDescription: 'One.\n\nTwo.' }, { num: 2, title: 'Second', longDescription: '  ' }, { num: 3, title: 'Third' }] };
  assert.equal(eraAudioId({ num: 1 }), 'era-1');
  const rows = eraRows(census);
  assert.deepEqual(rows, [{ id: 'era-1', name: 'The Early Church Era', kind: 'era', longDescription: 'One.\n\nTwo.' }]);
  assert.equal(narrationTextFor(rows[0], { existsFn: () => false }), 'One.\n\nTwo.');
  assert.equal(audioPathFor('era-1'), path.join(audioDir, 'era-1.mp3'));
});

test('eras: an era run plans the era row, skips a current recording, and re-voices a stale one', () => {
  const [row] = eraRows({ eras: [{ num: 1, title: 'E', longDescription: 'Brief text.' }] });
  assert.deepEqual(planNarration([row], { only: 'era-1', force: false, limit: null }).toGenerate.map((m) => m.id), ['era-1']);
  assert.equal(planNarration([row], { only: null, force: false, limit: null, manifest: { 'era-1': recorded(row) } }).alreadyNarrated[0], 'era-1');
  assert.deepEqual(planNarration([row], { only: null, force: false, limit: null, manifest: { 'era-1': { file: 'era-1.mp3', text_sha256: 'old' } } }).stale, ['era-1']);
});

test('eras: --eras is its own run and no census movement id can collide with an era key', () => {
  assert.equal(parseArgs(['--eras', '--only', 'era-1']).eras, true);
  assert.throws(() => parseArgs(['--eras', '--people']), /separate runs/);
  const census = JSON.parse(fs.readFileSync(new URL('../../cic-website/data/world-census.json', import.meta.url), 'utf-8'));
  assert.deepEqual(census.movements.map((m) => m.id).filter((id) => /^(era|river)-/.test(id)), []);
});

test('pronunciation list: every entry carries who set it and when; contested entries are held, not spoken', () => {
  const list = loadPronunciations();
  assert.ok(list.entries.every((e) => e.tag === 'ruled' && e.setBy === 'Mark' && e.date));
  assert.ok(list.held.every((e) => e.tag === 'contested' && e.setBy === 'Claude draft' && e.date), 'held entries are drafts waiting for a ruling');
  assert.ok(!list.entries.some((e) => list.held.some((h) => h.written === e.written)));
  const file = path.join(tempDir('pron-'), 'pronunciations.json');
  fs.writeFileSync(file, JSON.stringify({ entries: [
    { written: 'Athanasius', say: 'ath-uh-NAY-shus', form: 'respelling', tag: 'settled' },
    { written: 'Nicaea', say: 'nye-SEE-uh', form: 'respelling', tag: 'contested' },
  ] }));
  const got = loadPronunciations(file);
  assert.deepEqual(got.entries.map((e) => e.written), ['Athanasius']);
  assert.deepEqual(got.held.map((e) => e.written), ['Nicaea']);
  fs.writeFileSync(file, JSON.stringify({ entries: [{ written: 'A', say: 'a', form: 'respelling', tag: 'maybe' }] }));
  assert.throws(() => loadPronunciations(file), /tag must be one of/);
  fs.writeFileSync(file, JSON.stringify({ entries: [{ written: 'A', say: 'a', form: 'x' }, { written: 'A', say: 'b', form: 'x' }] }));
  assert.throws(() => loadPronunciations(file), /listed twice/);
});

test('names tested as written are listed, and none also has a respelling', () => {
  const list = loadPronunciations();
  assert.equal(list.asWritten.length, 427);
  assert.ok(!list.asWritten.includes('Gaul') && !list.asWritten.includes('Toledo'), 'names not yet right in both voices are not listed');
  assert.ok(['Edessa', 'Qona', "Sha'ad", 'Antioch'].every((n) => list.asWritten.includes(n)));
  const spoken = new Set([...list.entries, ...list.held].map((e) => e.written));
  assert.ok(list.asWritten.every((n) => !spoken.has(n)));
  const file = path.join(tempDir('pron-aw-'), 'pronunciations.json');
  fs.writeFileSync(file, JSON.stringify({ asWritten: { tested: [{ names: ['Nicaea'] }] }, entries: [{ written: 'Nicaea', say: 'x', form: 'respelling' }] }));
  assert.throws(() => loadPronunciations(file), /both tested as written/);
});

test('Gaul is respelled for Alice only; Toledo and Melitius for both voices', () => {
  const { entries } = loadPronunciations();
  const alice = 'Xb7hH8MSUJpSbSDYk0k2';
  const daniel = 'onwK4e9ZLuTAKqWW03F9';
  const t = 'Gaul, Toledo and Melitius.';
  assert.equal(applyPronunciations(t, entries, alice), 'Gawl, Tolaydo and Melishius.');
  assert.equal(applyPronunciations(t, entries, daniel), 'Gaul, Tolaydo and Melishius.');
});

test('applyPronunciations: a per-voice override applies only to that voice', () => {
  const entries = [{ written: 'Basil', say: 'BAZ-il', form: 'respelling', voices: { daniel: 'BAY-zil' } }];
  assert.equal(applyPronunciations('Basil wrote.', entries), 'BAZ-il wrote.');
  assert.equal(applyPronunciations('Basil wrote.', entries, 'alice'), 'BAZ-il wrote.');
  assert.equal(applyPronunciations('Basil wrote.', entries, 'daniel'), 'BAY-zil wrote.');
  assert.equal(requestTextFor('Basil wrote.', { pronunciations: { paragraphPause: null, entries }, voiceId: 'daniel' }), 'BAY-zil wrote.');
});

test('a tradition run sends the same respellings as a person run, and no tags', () => {
  const pronunciations = { paragraphPause: '[pause]', entries: sevenEntries };
  const text = 'Origen left Caesarea.\n\nRufinus translated him.';
  const daniel = requestTextFor(text, { pronunciations, model: 'eleven_multilingual_v2', voiceId: 'onwK4e9ZLuTAKqWW03F9' });
  assert.equal(daniel, 'OR-ih-jen left sess-uh-REE-uh.\n\nroo-FY-nus translated him.');
});

test('pronunciationsUsed: lists each respelling a text receives, with its count', () => {
  assert.deepEqual(pronunciationsUsed("Origen's pupil met Origen. Decius came.", sevenEntries), [['Origen', 'OR-ih-jen', 2], ['Decius', 'DEE-shus', 1]]);
  assert.deepEqual(pronunciationsUsed('Nothing here.', sevenEntries), []);
});
