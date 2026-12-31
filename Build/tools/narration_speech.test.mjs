import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spellForSpeech, cardinal, ordinal, yearWords, romanToInt } from './narration_speech.mjs';
import { requestTextFor } from './generate_tree_narration.mjs';

const spell = (t, regnal = ['Leo', 'Gregory']) => spellForSpeech(t, { regnal }).text;

test('words: cardinals, ordinals and years as a narrator says them', () => {
  assert.equal(cardinal(114), 'one hundred fourteen');
  assert.equal(cardinal(1200), 'one thousand two hundred');
  assert.equal(ordinal(114), 'one hundred fourteenth');
  assert.equal(ordinal(21), 'twenty-first');
  assert.equal(ordinal(40), 'fortieth');
  assert.equal(ordinal(12), 'twelfth');
  for (const [n, w] of [[328, 'three twenty-eight'], [305, 'three oh five'], [200, 'two hundred'], [1713, 'seventeen thirteen'], [1905, 'nineteen oh five'], [1800, 'eighteen hundred'], [1000, 'one thousand'], [2009, 'two thousand nine'], [2024, 'twenty twenty-four']]) assert.equal(yearWords(n), w, String(n));
  assert.equal(romanToInt('XIV'), 14);
  assert.equal(romanToInt('IX'), 9);
});

test('years, and amounts when a plain noun follows', () => {
  assert.equal(spell('He died in 328, and Athanasius took his place.'), 'He died in three twenty-eight, and Athanasius took his place.');
  assert.equal(spell('By 200 the churches spread.'), 'By two hundred the churches spread.');
  assert.equal(spell('About 200 people met.'), 'About two hundred people met.');
  assert.equal(spell('In 1713, a press.'), 'In seventeen thirteen, a press.');
  assert.equal(spell('On 14 September 258 he died.'), 'On the fourteenth of September two fifty-eight he died.');
});

test('a year before a verb stays a year; only a counted noun makes an amount', () => {
  assert.equal(spell('In 412 adopted the creed, and in 381 gave way.'), 'In four twelve adopted the creed, and in three eighty-one gave way.');
  assert.equal(spell('Some 318 fathers and 300 men.'), 'Some three hundred eighteen fathers and three hundred men.');
});

test('ranges, decades, ordinals, thousands, decimals', () => {
  assert.equal(spell('From 325–381 and 641-42.'), 'From three twenty-five to three eighty-one and six forty-one to six forty-two.');
  assert.equal(spell('In the 300s and the 1840s.'), 'In the three hundreds and the eighteen forties.');
  assert.equal(spell('The 5th century, the 114th canon.'), 'The fifth century, the one hundred fourteenth canon.');
  assert.equal(spell('1,200 men and 1.2 million.'), 'one thousand two hundred men and one point two million.');
  assert.equal(spell('Epistle 38'), 'Epistle thirty-eight');
});

test('regnal numerals only after a regnal name; the pronoun I is left alone', () => {
  assert.equal(spell('Pope Leo I wrote. Gregory II met Leo III.'), 'Pope Leo the first wrote. Gregory the second met Leo the third.');
  assert.equal(spell('Then I went and Paul said I should.'), 'Then I went and Paul said I should.');
  assert.equal(spell('Pope John Paul II spoke.', ['Paul']), 'Pope John Paul the second spoke.');
});

test('words with digits inside, and numbers it cannot place, are left as written and reported', () => {
  const r = spellForSpeech('Codex P46 and 1234567 men.', { regnal: [] });
  assert.equal(r.text, 'Codex P46 and 1234567 men.');
  assert.deepEqual(r.unplaced, ['1234567']);
});

test('requestTextFor spells numbers for the voice and leaves the page text alone', () => {
  const text = 'Origen died in 253.';
  const pronunciations = { paragraphPause: null, regnal: [], entries: [{ written: 'Origen', say: 'OR-ih-jen', form: 'respelling' }] };
  assert.equal(requestTextFor(text, { pronunciations, model: 'eleven_multilingual_v2' }), 'OR-ih-jen died in two fifty-three.');
  assert.equal(text, 'Origen died in 253.');
  assert.equal(requestTextFor(text), text);
});
