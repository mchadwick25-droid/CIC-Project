import { test } from 'node:test';
import assert from 'node:assert/strict';
import path from 'path';
import fs from 'fs';
import { splitParagraphs, chunkParagraphs, chunkRequestsFor, continuityFields, segmentFormatForTier, requireFfmpeg, tailKeepSeconds, equalPowerCrossfade, trimSegment, joinSegments, soundBounds, frameLevelsDb, floatToPcm16, pcm16ToFloat, recordChunked, describeChunks, wordCount, speechSeconds, WORDS_PER_MINUTE, CHUNK_MAX_SECONDS, JOIN_PAUSE_SECONDS, JOIN_LEAD_SECONDS, JOIN_CROSSFADE_SECONDS, SEGMENT_SAMPLE_RATE } from './generate_tree_narration.mjs';
import { readsAudioTags, parseArgs, requireApprovedRun, requirePaidSettings, parseVoiceSettings, parseOutputFormat, parseAudioTag, requestTextFor, applyPronunciations, loadPronunciations, lastSentenceStart, onlyIds, planNarration, synthesize, synthesizeWithCost, audioPathFor, audioDir, resolveVoiceId, narrationTextFor, defaultVoiceSettings, narrationFingerprint, recordingMatchesText, hasOwnWorldStory } from './generate_tree_narration.mjs';

function movement(id, overrides = {}) {
  return { id, name: id, longDescription: `The story of ${id}.`, ...overrides };
}

/** A manifest entry recorded from the movement's current text. */
function recorded(m) {
  return { file: `${m.id}.mp3`, text_sha256: narrationFingerprint(m.longDescription) };
}

test('parseArgs: defaults with no flags', () => {
  assert.deepEqual(parseArgs([]), { dryRun: false, only: null, limit: null, charBudget: null, force: false, voiceId: null, model: null, approvedRun: null, charCap: null, people: false, personVoiceId: null, voiceSettings: null, outputFormat: null, openTag: null, closingTag: null, chunked: false });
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
    personVoiceId: null,
    voiceSettings: null,
    outputFormat: null,
    openTag: null,
    closingTag: null,
    chunked: false,
  });
  const p = parseArgs(['--output-format', 'mp3_44100_128', '--open-tag', '[calmly]', '--closing-tag', '[warmly]']);
  assert.equal(p.outputFormat, 'mp3_44100_128');
  assert.equal(p.openTag, '[calmly]');
  assert.equal(p.closingTag, '[warmly]');
  assert.deepEqual(parseArgs(['--people', '--person-voice-id', 'pv']).people, true);
  assert.deepEqual(parseArgs(['--people', '--person-voice-id', 'pv']).personVoiceId, 'pv');
  assert.equal(parseArgs(['--chunked']).chunked, true);
  assert.equal(parseArgs(['--people']).chunked, true, 'every person run records in chunks');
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

test('pronunciation list: holds Mark\'s seven exactly, each a respelling', () => {
  const list = loadPronunciations();
  assert.deepEqual(list.entries.map((e) => [e.written, e.say]), SEVEN);
  assert.ok(list.entries.every((e) => e.form === 'respelling'));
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
  const other = { id: 'desert-monasticism', longDescription: 'Old text.' };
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
  const out = await recordChunked({ id: 'x' }, { requests, apiKey: 'k', voiceId: 'pv', model: 'eleven_multilingual_v2', segmentFormat: 'pcm_44100', outputFormat: 'mp3_44100_64', voiceSettings: settings, outFile: '/nowhere.mp3', fetchImpl, execImpl, log: () => {} });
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
