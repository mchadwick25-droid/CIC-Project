import { test, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'fs';
import os from 'os';
import path from 'path';
import { parseArgs, splitParagraphs, worldPieces, treePieces, MAX_CHARS_PER_REQUEST } from './generate_world_narration.mjs';

const tempDirs = [];
function tempDir(prefix) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  tempDirs.push(dir);
  return dir;
}
afterEach(() => {
  for (const dir of tempDirs.splice(0)) fs.rmSync(dir, { recursive: true, force: true });
});


test('splitParagraphs: one part when it fits; balanced parts, in order, none over the limit', () => {
  assert.equal(splitParagraphs(['a'.repeat(100)]).length, 1);
  const paras = [594, 674, 649, 642, 475, 643, 800, 814].map((n) => 'x'.repeat(n));
  const parts = splitParagraphs(paras);
  assert.equal(parts.length, 2);
  assert.ok(parts.every((p) => p.length <= MAX_CHARS_PER_REQUEST));
  assert.equal(parts.join('\n\n'), paras.join('\n\n'));
});

test('worldPieces: story, documented-story tellings keyed by story id, and legacy only', () => {
  const compiled = { orientation: {
    story: [{ text: 'one' }, { text: 'two' }],
    documented_stories: [
      { story_id: 'w.story.a', telling: 'told a', tellable_as: 'short a', teaser: 'no' },
      { story_id: 'w.story.b', tellable_as: 'short b' },
      { story_id: 'w.story.c', telling: ' ' },
      { story_id: 'w.story.d', telling: 'first\n\nsecond' },
    ],
    legacy: [{ text: 'leg' }], voices: [{ bio: 'skip' }],
  } };
  const pieces = worldPieces(compiled);
  assert.deepEqual(pieces.map((p) => p.key), ['story', 'docstory-w.story.a', 'docstory-w.story.d', 'legacy']);
  assert.deepEqual(pieces[2].parts, ['first\n\nsecond']);
});

test('parseArgs: paid settings only from flags', () => {
  const o = parseArgs(['--world', 'w', '--voice-id', 'v', '--model', 'm', '--api-speed', '1.12', '--tempo', '1.15', '--settings-json', '{}']);
  assert.deepEqual([o.world, o.voiceId, o.model, o.apiSpeed, o.tempo], ['w', 'v', 'm', 1.12, 1.15]);
  assert.throws(() => parseArgs(['--bogus']), /unrecognized/);
});

test('parseArgs: --only lists the pieces to record', () => {
  assert.deepEqual(parseArgs(['--only', 'story, docstory-w.story.a']).only, ['story', 'docstory-w.story.a']);
  assert.equal(parseArgs([]).only, null);
});

test('parseArgs: --prefix is read from the command and defaults to empty', () => {
  assert.equal(parseArgs(['--prefix', '[tag] ']).prefix, '[tag] ');
  assert.equal(parseArgs([]).prefix, '');
});

test('narration is requested and stored at the same 64 kbps mono size', async () => {
  const { NARRATION_BITRATE, NARRATION_OUTPUT_FORMAT } = await import('./generate_tree_narration.mjs');
  assert.equal(NARRATION_OUTPUT_FORMAT, 'mp3_44100_64');
  assert.equal(NARRATION_BITRATE, '64k');
});

test('treePieces: reads the reviewed rewrite and refuses a missing or stale one', () => {
  const dir = tempDir('wn-tree-');
  fs.mkdirSync(path.join(dir, 'w'));
  const pieces = [{ key: 'story', parts: ['First old paragraph.\n\nSecond old paragraph.'] }];
  fs.writeFileSync(path.join(dir, 'w', 'story.orig.txt'), 'First old paragraph.\n\nSecond   old paragraph.\n');
  fs.writeFileSync(path.join(dir, 'w', 'story.txt'), 'New first.\n\nNew second.\n');
  const [p] = treePieces('w', pieces, dir);
  assert.equal(p.text, 'New first.\n\nNew second.');
  assert.deepEqual(p.parts, ['New first.\n\nNew second.']);
  assert.throws(() => treePieces('w', [{ key: 'story', parts: ['Changed source.'] }], dir), /stale/);
  assert.throws(() => treePieces('w', [{ key: 'legacy', parts: ['x'] }], dir), /no reviewed rewrite/);
  assert.equal(parseArgs(['--tree']).tree, true);
});
