#!/usr/bin/env node
/**
 * Does an audio script say the same words as the approved text?
 *
 * The rule (Recording_Settings.md, "What the tool does to the text first"):
 * the audio may change how a word is said, never which words are said. This
 * check finds every difference that is not one of the permitted ones:
 *   - a name respelled from the pronunciation table (undone before comparing);
 *   - a number said as words (any valid reading of that number is accepted:
 *     the year reading or the amount reading, "the fourteenth of September",
 *     "Leo the first");
 *   - US and UK spelling of the same word;
 *   - punctuation, capitals, and audio tags such as [pause].
 * Anything else, a word added, dropped or changed, is reported with its place.
 *
 * With --transcript the comparison is lenient: digits are accepted for a number, apostrophes are ignored, and a name the speech-to-text spells differently is listed apart and not counted. Common words are still compared exactly.
 *
 * It does not read the numbers code's decisions: a number is accepted if what
 * the voice says is a valid spelling of it, so a bug in narration_speech.mjs
 * that wrote the wrong words would still be caught. The same comparison reads
 * a speech-to-text transcript of a recording against the approved text.
 *
 *   node Build/tools/check_narration_words.mjs --all [--voice alice|daniel]
 *   node Build/tools/check_narration_words.mjs --id <movement id> [--voice alice|daniel]
 *   node Build/tools/check_narration_words.mjs --id <id> --transcript <file>
 *
 * Free: reads files only. Exits 1 if any difference is found.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { cardinal, ordinal, yearWords, romanToInt } from './narration_speech.mjs';
import { loadPronunciations, requestTextFor, narrationTextFor, applyPronunciations } from './generate_tree_narration.mjs';

const VOICES = { alice: 'Xb7hH8MSUJpSbSDYk0k2', daniel: 'onwK4e9ZLuTAKqWW03F9' };
const MODEL = 'eleven_multilingual_v2';

/** UK spelling to the US spelling the page uses. Stems also match -s, -ed, -ing, -er. */
const UK_STEMS = {
  honour: 'honor', defence: 'defense', centre: 'center', favour: 'favor', labour: 'labor', neighbour: 'neighbor', theatre: 'theater',
  grey: 'gray', programme: 'program', saviour: 'savior', judgement: 'judgment', mould: 'mold', plough: 'plow', fulfil: 'fulfill',
  catalogue: 'catalog', vigour: 'vigor', rumour: 'rumor', colour: 'color', behaviour: 'behavior', harbour: 'harbor', armour: 'armor',
  organise: 'organize', recognise: 'recognize', baptise: 'baptize', realise: 'realize', civilisation: 'civilization', authorise: 'authorize',
  emphasise: 'emphasize', criticise: 'criticize', memorise: 'memorize', sympathise: 'sympathize', summarise: 'summarize', apologise: 'apologize',
  organisation: 'organization', modernise: 'modernize', centralise: 'centralize', canonise: 'canonize', excommunicate: 'excommunicate',
};
const UK_MAP = new Map();
for (const [uk, us] of Object.entries(UK_STEMS)) {
  for (const [a, b] of [['', ''], ['s', 's'], ['d', 'd'], ['r', 'r'], ['rs', 'rs'], ['ed', 'ed'], ['ing', 'ing']]) {
    UK_MAP.set(uk + a, us + b);
    if (uk.endsWith('e')) { UK_MAP.set(uk.slice(0, -1) + (a === 'd' ? 'ed' : a), us.replace(/e$/, '') + (a === 'd' ? 'ed' : a)); }
  }
}
const canon = (w) => UK_MAP.get(w) || w;

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const pluralDecade = (w) => (w.endsWith('hundred') ? `${w}s` : w.replace(/y$/, 'ies'));
const words = (s) => s.toLowerCase().split(/[\s-]+/).filter(Boolean);
const INSERTABLE = new Set(['the', 'of', 'to']);


const SMALL = Object.fromEntries(['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'].map((w, i) => [w, i]));
const TENS_VAL = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
const NUMW = new Set([...Object.keys(SMALL), ...Object.keys(TENS_VAL), 'hundred', 'thousand', 'oh']);
function parseCardinal(ws) {
  let total = 0;
  let cur = 0;
  for (const w of ws) {
    if (w in SMALL) cur += SMALL[w];
    else if (w in TENS_VAL) cur += TENS_VAL[w];
    else if (w === 'hundred') cur = (cur || 1) * 100;
    else if (w === 'thousand') { total += (cur || 1) * 1000; cur = 0; } else return null;
  }
  return total + cur;
}
/** The digit strings a run of number words can stand for: as an amount, or as a year ("seventeen thirteen", "three oh five"). */
function valuesOf(ws) {
  const out = new Set();
  const card = parseCardinal(ws);
  if (card !== null) out.add(String(card));
  for (let s = 1; s < ws.length; s++) {
    const hi = parseCardinal(ws.slice(0, s));
    const lo = ws[s] === 'oh' ? parseCardinal(ws.slice(s + 1)) : parseCardinal(ws.slice(s));
    if (hi !== null && lo !== null && hi < 100 && lo < 100) out.add(String(hi * 100 + lo));
  }
  return out;
}

/** Undo the table's respellings in an audio script, for the voice that said it. */
export function undoRespellings(text, entries, voiceId = null) {
  let out = text;
  for (const e of entries) {
    const say = (voiceId && e.voices?.[voiceId]) || e.say;
    if (say === e.written) continue;
    out = out.replace(new RegExp(`(?<![\\p{L}\\p{M}\\p{N}_])${say.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\p{L}\\p{M}\\p{N}_])`, 'giu'), e.written);
  }
  return out;
}

/** The approved text as a list of items: { w } for a word, { slot: [[words]...] } for a number or numeral. */
export function expectedItems(text, regnal = [], { lenient = false } = {}) {
  const items = [];
  const names = new Set(regnal);
  const re = new RegExp([
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<r1>\\d{3,4})[\\u2013\\u2014-](?<r2>\\d{2,4})(?![\\p{L}\\p{N}])',
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<dec>\\d{3,4})s(?![\\p{L}\\p{N}])',
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<ord>\\d{1,3})(?:st|nd|rd|th)(?![\\p{L}\\p{N}])',
    `(?<![\\p{L}\\p{N}.,\\u2019'-])(?<day>\\d{1,2}) (?<mon>${MONTHS.join('|')})(?![\\p{L}\\p{N}])`,
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<com>\\d{1,3}(?:,\\d{3})+)(?![\\p{L}\\p{N}])',
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<dp>\\d+)\\.(?<dq>\\d+)(?![\\p{L}\\p{N}])',
    '(?<![\\p{L}\\p{N}.,\\u2019\'-])(?<num>\\d+)(?![\\p{L}\\p{N}])',
    '(?<name>\\p{Lu}[\\p{L}]+) (?<rom>XXIII|XXII|XXI|XX|XIX|XVIII|XVII|XVI|XV|XIV|XIII|XII|XI|X|IX|VIII|VII|VI|IV|V|III|II|I)(?![\\p{L}\\p{N}\'\\u2019])',
    '(?<word>[\\p{L}\\p{M}\\p{N}]+(?:[\'\\u2019][\\p{L}]+)?)',
  ].join('|'), 'gu');
  const withDigits = (alts, raw) => (lenient ? [...alts, [raw]] : alts);
  const num = (n) => {
    const x = Number(n);
    if (n.length >= 6 || n.startsWith('0') || x >= 1000000) return [[n]];
    return withDigits([...new Set([words(cardinal(x)).join(' '), words(yearWords(x)).join(' ')])].map((s) => s.split(' ')), n);
  };
  for (const m of text.matchAll(re)) {
    const g = m.groups;
    if (g.r1) {
      let y2 = Number(g.r2);
      if (g.r2.length < g.r1.length) y2 = Number(g.r1.slice(0, g.r1.length - g.r2.length) + g.r2);
      items.push({ slot: num(g.r1) }, { slot: num(String(y2)) });
    } else if (g.dec) items.push({ slot: withDigits([words(pluralDecade(yearWords(Number(g.dec))))], `${g.dec}s`) });
    else if (g.ord) items.push({ slot: withDigits([words(ordinal(Number(g.ord)))], `${g.ord}${/1$/.test(g.ord) && g.ord !== '11' ? 'st' : /2$/.test(g.ord) && g.ord !== '12' ? 'nd' : /3$/.test(g.ord) && g.ord !== '13' ? 'rd' : 'th'}`) });
    else if (g.day) items.push({ slot: withDigits([words(ordinal(Number(g.day))), words(cardinal(Number(g.day)))], g.day) }, { w: g.mon.toLowerCase() });
    else if (g.com) items.push({ slot: [words(cardinal(Number(g.com.replace(/,/g, ''))))] });
    else if (g.dp) items.push({ slot: [[...words(cardinal(Number(g.dp))), 'point', ...[...g.dq].map((d) => cardinal(Number(d)))]] });
    else if (g.num) items.push({ slot: num(g.num) });
    else if (g.rom) {
      const lower = g.rom.toLowerCase();
      items.push({ w: g.name.toLowerCase(), cap: true }, { slot: names.has(g.name) ? [[lower], ['the', ...words(ordinal(romanToInt(g.rom)))]] : [[lower]] });
    } else if (g.word) items.push({ w: g.word.toLowerCase().replace(/\u2019/g, "'"), cap: /^\p{Lu}/u.test(g.word) });
  }
  return items;
}

/** Tokens of the audio script (or a transcript): lower case words, tags and punctuation gone. */
export function actualTokens(text) {
  return [...text.replace(/\[[^\]]*\]/g, ' ').toLowerCase().replace(/’/g, "'").matchAll(/[\p{L}\p{M}\p{N}]+(?:'[\p{L}]+)?/gu)].map((m) => m[0]);
}

/**
 * Compare approved text with what is said. Returns the differences:
 * { kind: 'missing' | 'extra' | 'changed', expected, actual, context }.
 */
export function compareWords(approved, spoken, { entries = [], regnal = [], voiceId = null, band: minBand = 80, lenient = false } = {}) {
  const exp = expectedItems(approved, regnal, { lenient });
  const flat = (w) => (lenient ? w.replace(/'/g, '') : w);
  const act = actualTokens(undoRespellings(spoken, entries, voiceId)).map((w) => flat(canon(w)));
  const eq = (item, tok) => (item.w !== undefined ? flat(canon(item.w)) === tok : false);
  const n = exp.length;
  const m = act.length;
  const band = Math.max(minBand, Math.abs(n - m) + 40); // many spelled numbers lengthen the audio script; widen the window to fit
  const INF = 1e9;
  const width = 2 * band + 1;
  const cost = Array.from({ length: n + 1 }, () => new Int32Array(width).fill(INF));
  const back = Array.from({ length: n + 1 }, () => new Int8Array(width));
  const at = (i, j) => j - i + band;
  const cell = (i, j) => (j - i + band >= 0 && j - i + band < width ? cost[i][j - i + band] : INF);
  cost[0][at(0, 0)] = 0;
  const set = (i, j, c, b) => { const k = j - i + band; if (k < 0 || k >= width) return; if (c < cost[i][k]) { cost[i][k] = c; back[i][k] = b; } };
  for (let i = 0; i <= n; i++) {
    for (let j = Math.max(0, i - band); j <= Math.min(m, i + band); j++) {
      const c = cell(i, j);
      if (c >= INF) continue;
      if (i < n) {
        const it = exp[i];
        if (it.slot) {
          for (const alt of it.slot) {
            if (j + alt.length <= m && alt.every((w, k) => flat(canon(w)) === act[j + k])) set(i + 1, j + alt.length, c, 4 + alt.length);
          }
          set(i + 1, j, c + 1, 2); // missing
          if (j < m) set(i + 1, j + 1, c + 1, 3); // changed
        } else {
          if (lenient && j < m && /^\d+$/.test(act[j]) && NUMW.has(it.w)) {
            // the speech-to-text wrote digits where the text has number words
            for (let k = 1; k <= 8 && i + k <= n && exp[i + k - 1].w !== undefined && NUMW.has(exp[i + k - 1].w); k++) {
              if (valuesOf(exp.slice(i, i + k).map((x) => x.w)).has(act[j])) set(i + k, j + 1, c, 40 + k);
            }
          }
          if (j < m && eq(it, act[j])) set(i + 1, j + 1, c, 1);
          set(i + 1, j, c + 1, 2);
          if (j < m) set(i + 1, j + 1, c + 1, 3);
        }
      }
      if (j < m) {
        const near = (i < n && exp[i].slot) || (i > 0 && exp[i - 1].slot);
        set(i, j + 1, c + (INSERTABLE.has(act[j]) && near ? 0 : 1), 0); // extra
      }
    }
  }
  if (cell(n, m) >= INF) return [{ kind: 'changed', expected: '(too different to align)', actual: '', context: '' }];
  const diffs = [];
  let i = n;
  let j = m;
  const ctx = (jj) => act.slice(Math.max(0, jj - 5), jj + 5).join(' ');
  while (i > 0 || j > 0) {
    const b = back[i][at(i, j)];
    if (b === 1) { i--; j--; }
    else if (b >= 40) { i -= b - 40; j--; }
    else if (b >= 5) { const len = b - 4; i--; j -= len; }
    else if (b === 0) {
      if (!(INSERTABLE.has(act[j - 1]) && ((i < n && exp[i].slot) || (i > 0 && exp[i - 1].slot)))) diffs.push({ kind: 'extra', expected: '', actual: act[j - 1], context: ctx(j - 1) });
      j--;
    } else if (b === 2) { diffs.push({ kind: 'missing', expected: exp[i - 1].w ?? exp[i - 1].slot[0].join(' '), actual: '', context: ctx(j) }); i--; }
    else { diffs.push({ kind: lenient && exp[i - 1].cap ? 'name' : 'changed', expected: exp[i - 1].w ?? exp[i - 1].slot[0].join(' '), actual: act[j - 1], context: ctx(j - 1) }); i--; j--; }
  }
  return diffs.reverse();
}

/** The audio script a run would send for an approved text, compared with that text. */
export function checkScript(approved, { voiceId, model = MODEL, pronunciations = loadPronunciations() } = {}) {
  const sent = requestTextFor(approved, { pronunciations, model, voiceId });
  return compareWords(approved, sent, { entries: pronunciations.entries, regnal: pronunciations.regnal, voiceId });
}

function main() {
  const argv = process.argv.slice(2);
  const arg = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null; };
  const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
  const census = JSON.parse(fs.readFileSync(path.join(root, 'cic-website', 'data', 'world-census.json'), 'utf-8'));
  const pronunciations = loadPronunciations();
  const voiceNames = arg('--voice') ? [arg('--voice')] : Object.keys(VOICES);
  const only = arg('--id');
  const rows = census.movements.filter((m) => (only ? m.id === only : true) && narrationTextFor(m));
  if (!only && !argv.includes('--all')) { console.error('Give --all or --id <id>.'); process.exit(2); }
  let bad = 0;
  let checked = 0;
  for (const vn of voiceNames) {
    const voiceId = VOICES[vn];
    for (const m of rows) {
      const approved = narrationTextFor(m);
      let diffs;
      if (arg('--transcript')) {
        diffs = compareWords(approved, fs.readFileSync(arg('--transcript'), 'utf-8'), { regnal: pronunciations.regnal, entries: [], voiceId, lenient: true });
      } else diffs = checkScript(approved, { voiceId, pronunciations });
      checked++;
      const names = diffs.filter((d) => d.kind === 'name');
      diffs = diffs.filter((d) => d.kind !== 'name');
      if (names.length) console.log(`${vn} ${m.id}: names heard differently by the speech-to-text (not counted): ${[...new Set(names.map((d) => `${d.expected} -> ${d.actual}`))].join(', ')}`);
      if (diffs.length) {
        bad++;
        console.log(`${vn} ${m.id}: ${diffs.length} difference(s)`);
        diffs.slice(0, 12).forEach((d) => console.log(`  ${d.kind}: expected "${d.expected}" heard "${d.actual}"  ...${d.context}...`));
      }
    }
  }
  console.log(`checked ${checked} script(s) in ${voiceNames.join(' and ')}: ${bad === 0 ? 'every audio script says the approved words' : `${bad} with differences`}`);
  process.exit(bad === 0 ? 0 : 1);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
