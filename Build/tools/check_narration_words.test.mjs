import { test } from 'node:test';
import assert from 'node:assert/strict';
import { compareWords, undoRespellings, expectedItems, actualTokens, checkScript } from './check_narration_words.mjs';
import { loadPronunciations } from './generate_tree_narration.mjs';

const ALICE = 'Xb7hH8MSUJpSbSDYk0k2';
const DANIEL = 'onwK4e9ZLuTAKqWW03F9';
const same = (a, s, opts) => assert.deepEqual(compareWords(a, s, opts), []);

test('identical words, whatever the punctuation, capitals and audio tags', () => {
  same('The bishop wrote, "Come."', 'the BISHOP wrote come');
  same('First.\n\nSecond.', 'First. [pause] Second.');
});

test('a dropped, added or changed word is reported with its place', () => {
  const dropped = compareWords('He taught a Christian teacher named Justin.', 'He taught a Christian teacher Justin.');
  assert.deepEqual(dropped.map((d) => [d.kind, d.expected]), [['missing', 'named']]);
  const added = compareWords('He taught Justin.', 'He taught young Justin.');
  assert.deepEqual(added.map((d) => [d.kind, d.actual]), [['extra', 'young']]);
  const changed = compareWords('a Christian teacher named Justin', 'a Christian teachen named Justin');
  assert.deepEqual(changed.map((d) => [d.kind, d.expected, d.actual]), [['changed', 'teacher', 'teachen']]);
  assert.match(changed[0].context, /teachen named/);
});

test('US and UK spelling of a word count as the same word', () => {
  same('They honor the defense of the center.', 'They honour the defence of the centre.');
  same('A neighbor, labor and rumors.', 'A neighbour, labour and rumours.');
  assert.equal(compareWords('They honor him.', 'They honour her.').length, 1);
});

test('names respelled from the table are accepted, and only for the voice that said them', () => {
  const entries = [
    { written: 'Eusebius', say: 'Yoosebius' },
    { written: 'Gaul', say: 'Gaul', voices: { [ALICE]: 'Gawl' } },
  ];
  same('Eusebius wrote of Gaul.', 'Yoosebius wrote of Gawl.', { entries, voiceId: ALICE });
  // Daniel says Gaul as written; "Gawl" from him is not a table respelling for his voice
  assert.equal(compareWords('Eusebius wrote of Gaul.', 'Yoosebius wrote of Gawl.', { entries, voiceId: DANIEL }).length, 1);
  assert.equal(undoRespellings('Yoosebius and YOOSEBIUS', entries), 'Eusebius and Eusebius');
  // a changed name that the table does not list is a difference
  assert.equal(compareWords('Eusebius wrote.', 'Yusebius wrote.', { entries }).length, 1);
});

test('numbers: any valid reading is accepted, a wrong or missing reading is not', () => {
  same('He died in 328.', 'He died in three twenty-eight.');
  same('Some 318 fathers came.', 'Some three hundred eighteen fathers came.');
  same('In 1713 and 200 men.', 'In seventeen thirteen and two hundred men.');
  assert.equal(compareWords('He died in 328.', 'He died in three twenty-nine.').length > 0, true);
  assert.equal(compareWords('He died in 328.', 'He died.').length > 0, true);
  same('On 14 September he left.', 'On the fourteenth of September he left.');
  same('The 5th century and the 300s.', 'The fifth century and the three hundreds.');
  same('From 325–381.', 'From three twenty-five to three eighty-one.');
  same('From 641-42.', 'From six forty-one to six forty-two.');
  same('1,200 men and 1.2 million.', 'one thousand two hundred men and one point two million.');
});

test('regnal numerals: "Leo the first" is accepted; an invented word after a name is not', () => {
  same('Pope Leo I wrote.', 'Pope Leo the first wrote.', { regnal: ['Leo'] });
  same('Then I went.', 'Then I went.', { regnal: ['Leo'] });
  assert.equal(compareWords('Pope Leo I wrote.', 'Pope Leo the second wrote.', { regnal: ['Leo'] }).length > 0, true);
});

test('a speech-to-text transcript can be compared with the approved text', () => {
  const d = compareWords('We believe he died in 253.', 'we believe he died in two fifty three');
  assert.deepEqual(d, []);
  assert.equal(actualTokens('[pause] Hello, world’s end.').join(' '), "hello world's end");
  assert.equal(expectedItems('In 253.').length, 2);
});

test('the live table and the number code leave every sentence with its words', () => {
  const pronunciations = loadPronunciations();
  const text = 'Eusebius of Caesarea wrote in 325 that Gaul and Toledo and Melitius met on 14 September; Leo I and 300 men came in the 5th century.';
  assert.deepEqual(checkScript(text, { voiceId: ALICE, pronunciations }), []);
  assert.deepEqual(checkScript(text, { voiceId: DANIEL, pronunciations }), []);
});

test('a long text of many numbers still aligns', () => {
  const text = Array.from({ length: 150 }, (_, i) => `In ${300 + i} he spoke.`).join(' ');
  assert.deepEqual(checkScript(text, { voiceId: DANIEL }), []);
});

test('transcript mode: digits for number words, apostrophes and names are tolerated; common words are not', () => {
  const lenient = { lenient: true };
  assert.deepEqual(compareWords('The letter opens with thirty-three names and some six hundred men.', 'the letter opens with 33 names and some 600 men', lenient), []);
  assert.deepEqual(compareWords('It was in seventeen thirteen and three oh five.', 'it was in 1713 and 305', lenient), []);
  assert.deepEqual(compareWords('The bishop’s letters and the worlds.', 'the bishops letters and the world’s', lenient), []);
  // a name the recogniser spells differently is listed as a name, not as a changed word
  const names = compareWords('Bishop Caecilian wrote to Silvester.', 'bishop caselian wrote to sylvester', lenient);
  assert.deepEqual(names.map((d) => d.kind), ['name', 'name']);
  // an ordinary word that changed is still a difference, and so is "teachen"
  const slip = compareWords('a Christian teacher named Justin', 'a christian teachen named justin', lenient);
  assert.deepEqual(slip.map((d) => [d.kind, d.expected, d.actual]), [['changed', 'teacher', 'teachen']]);
  // without lenient mode, digits are not accepted for words
  assert.equal(compareWords('thirty-three names', '33 names').length > 0, true);
});
