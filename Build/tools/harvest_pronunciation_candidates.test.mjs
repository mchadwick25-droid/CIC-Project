import { test } from 'node:test';
import assert from 'node:assert/strict';
import { harvest } from './harvest_pronunciation_candidates.mjs';

const texts = [
  { source: 'a', text: 'The council met at Nicaea. Nicaea was loud. He said the church grew.\n\nIn Nicaea, Arius spoke. A bishop came.' },
  { source: 'b', text: 'Arius left. The council ended. They went to Origen, then Church history began.' },
  { source: 'c', text: 'Then he said that they met in a hall, and the end came.' },
];

test('harvest: counts names, drops sentence-initial ordinary words, ranks by count', () => {
  const rows = harvest(texts);
  const by = Object.fromEntries(rows.map((r) => [r.written, r]));
  assert.equal(by.Nicaea.count, 3);
  assert.equal(by.Nicaea.briefs, 1);
  assert.equal(by.Arius.briefs, 2);
  for (const w of ['The', 'He', 'In', 'A', 'They']) assert.equal(by[w], undefined, w);
  assert.equal(rows[0].written, 'Nicaea');
});

test('harvest: words already in the table are left out', () => {
  const rows = harvest(texts, new Set(['Nicaea']));
  assert.ok(!rows.some((r) => r.written === 'Nicaea'));
});
