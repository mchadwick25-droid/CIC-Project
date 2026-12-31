import { test } from 'node:test';
import assert from 'node:assert/strict';
import { cardPieces, paidSettingsOf, parseArgs } from './generate_card_narration.mjs';
import { requirePaidSettings } from './generate_tree_narration.mjs';

const census = {
  movements: [
    { id: 'a', status: 'Built & Live', entry: { representativeName: 'A', summary: 'One   idea.\n Two.' } },
    { id: 'b', status: 'Built & Live', entry: { representativeName: 'B' } },
    { id: 'c', status: 'Planned', entry: { representativeName: 'C', summary: 'Not built.' } },
  ],
};

test('cardPieces: one piece per built, live world with a summary, spacing collapsed', () => {
  assert.deepEqual(cardPieces(census), [{ key: 'a', text: 'One idea. Two.' }]);
});

test('paidSettingsOf: the card tool\'s own flags pass the shared paid-run check', () => {
  const opts = parseArgs(['--voice-id', 'v', '--model', 'm', '--output-format', 'mp3_44100_64', '--settings-json', '{"stability":0.5}']);
  assert.doesNotThrow(() => requirePaidSettings(paidSettingsOf(opts)));
  assert.throws(() => requirePaidSettings(paidSettingsOf(parseArgs(['--voice-id', 'v', '--model', 'm', '--output-format', 'f']))), /--voice-settings is required/);
});
