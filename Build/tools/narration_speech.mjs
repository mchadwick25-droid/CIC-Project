/**
 * The audio script's numbers, dates and numerals spelled the way a narrator
 * says them, for the request text only (Mark, 2026-12-06: "spelled out sounds
 * better, use that", after hearing both forms in Alice and Daniel). The page
 * text, the census and the recording fingerprint do not change.
 *
 *   328 -> three twenty-eight     1713 -> seventeen thirteen     200 (a year) -> two hundred
 *   1,200 -> one thousand two hundred     the 300s -> the three hundreds     1840s -> eighteen forties
 *   5th -> fifth     14 September -> the fourteenth of September     325-381 -> three twenty-five to three eighty-one
 *   Leo I -> Leo the First     Pope John Paul II -> Pope John Paul the Second
 *
 * Nothing is guessed silently. A 3 or 4 digit number is read as a year unless
 * a counted noun follows ("200 people"), and then it is read as an amount. Every change is returned so the run can print
 * it; a number this module cannot place is left as written and returned too.
 */

const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
const ORD_IRREGULAR = { one: 'first', two: 'second', three: 'third', five: 'fifth', eight: 'eighth', nine: 'ninth', twelve: 'twelfth' };

export function cardinal(n) {
  if (!Number.isInteger(n) || n < 0 || n >= 1000000) throw new RangeError(`cardinal: ${n}`);
  if (n < 20) return ONES[n];
  if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? `-${ONES[n % 10]}` : '');
  if (n < 1000) return `${ONES[Math.floor(n / 100)]} hundred${n % 100 ? ` ${cardinal(n % 100)}` : ''}`;
  return `${cardinal(Math.floor(n / 1000))} thousand${n % 1000 ? ` ${cardinal(n % 1000)}` : ''}`;
}

/** "twenty-one" -> "twenty-first", "forty" -> "fortieth", "one hundred fourteen" -> "one hundred fourteenth". */
export function ordinalFromCardinal(words) {
  const parts = words.split(/([ -])/);
  const last = parts.pop();
  let o;
  if (ORD_IRREGULAR[last]) o = ORD_IRREGULAR[last];
  else if (last.endsWith('y')) o = `${last.slice(0, -1)}ieth`;
  else o = `${last}th`;
  return [...parts, o].join('');
}
export const ordinal = (n) => ordinalFromCardinal(cardinal(n));

/** A year as spoken: 328 "three twenty-eight", 305 "three oh five", 1713 "seventeen thirteen", 1905 "nineteen oh five", 1000 "one thousand", 2009 "two thousand nine". */
export function yearWords(n) {
  if (n < 100) return cardinal(n);
  if (n % 1000 === 0) return cardinal(n);
  if (n >= 2000 && n < 2010) return `two thousand ${cardinal(n % 100)}`;
  const hi = Math.floor(n / 100);
  const lo = n % 100;
  if (lo === 0) return `${cardinal(hi)} hundred`;
  if (lo < 10) return `${cardinal(hi)} oh ${cardinal(lo)}`;
  return `${cardinal(hi)} ${cardinal(lo)}`;
}

const pluralDecade = (w) => (w.endsWith('hundred') ? `${w}s` : w.replace(/y$/, 'ies'));

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const MONTH_RE = MONTHS.join('|');

/**
 * Nouns a counted number sits in front of ("200 bishops"). A 3 or 4 digit
 * number followed by one of these is an amount; anywhere else it is a year
 * ("in 412 adopted", "By 200 the churches"). Add to this list when a run's
 * printout shows a year read as an amount or an amount read as a year.
 */
export const COUNTED_NOUNS = new Set(['people', 'men', 'women', 'children', 'bishops', 'delegates', 'envoys', 'fathers', 'priests', 'monks', 'nuns', 'martyrs', 'soldiers', 'clergy', 'families', 'churches', 'villages', 'towns', 'cities', 'miles', 'years', 'days', 'months', 'weeks', 'pages', 'copies', 'manuscripts', 'books', 'letters', 'names', 'seals', 'dead', 'members', 'believers', 'followers', 'congregations', 'ships', 'pounds', 'coins', 'verses', 'chapters', 'words', 'lines', 'sermons', 'homilies', 'canons', 'sheets', 'volumes', 'scholars', 'sailors', 'horsemen', 'prisoners', 'slaves', 'workers', 'students', 'pupils', 'laymen', 'nobles', 'warriors']);

const LEAD = '(?<![\\p{L}\\p{N}.,\\u2019\'-])';
const TAIL = '(?![\\p{L}\\p{N}])';

/**
 * Spell the numbers in `text`. `regnal` is the list of names that take a
 * regnal numeral (Leo, Gregory, John Paul ...); a bare "I" counts as a numeral
 * only after one of them. Returns { text, changes, unplaced }.
 */
export function spellForSpeech(text, { regnal = [] } = {}) {
  const changes = [];
  const unplaced = [];
  const note = (kind, from, to) => { changes.push({ kind, from, to }); return to; };
  let out = text;

  // 325-381, 641-42: a range of years.
  out = out.replace(new RegExp(`${LEAD}(\\d{3,4})[\\u2013\\u2014-](\\d{2,4})${TAIL}`, 'gu'), (m, a, b) => {
    let y1 = Number(a);
    let y2 = Number(b);
    if (b.length < a.length) y2 = Number(a.slice(0, a.length - b.length) + b);
    if (!(y2 > y1)) { unplaced.push(m); return m; }
    return note('range', m, `${yearWords(y1)} to ${yearWords(y2)}`);
  });

  // 300s, 1840s.
  out = out.replace(new RegExp(`${LEAD}(\\d{3,4})s${TAIL}`, 'gu'), (m, a) => {
    const n = Number(a);
    if (n % 10 !== 0) { unplaced.push(m); return m; }
    return note('decade', m, pluralDecade(yearWords(n)));
  });

  // 5th, 114th.
  out = out.replace(new RegExp(`${LEAD}(\\d{1,3})(?:st|nd|rd|th)${TAIL}`, 'gu'), (m, a) => note('ordinal', m, ordinal(Number(a))));

  // 14 September -> the fourteenth of September.
  out = out.replace(new RegExp(`${LEAD}(\\d{1,2}) (${MONTH_RE})${TAIL}`, 'gu'), (m, d, mo) => {
    const n = Number(d);
    if (n < 1 || n > 31) { unplaced.push(m); return m; }
    return note('date', m, `the ${ordinal(n)} of ${mo}`);
  });

  // 1,200 and 1.2 million.
  out = out.replace(new RegExp(`${LEAD}(\\d{1,3}(?:,\\d{3})+)${TAIL}`, 'gu'), (m, a) => {
    const n = Number(a.replace(/,/g, ''));
    if (n >= 1000000) { unplaced.push(m); return m; }
    return note('amount', m, cardinal(n));
  });
  out = out.replace(new RegExp(`${LEAD}(\\d+)\\.(\\d+)${TAIL}`, 'gu'), (m, a, b) => {
    if (a.length > 3) { unplaced.push(m); return m; }
    return note('decimal', m, `${cardinal(Number(a))} point ${[...b].map((d) => ONES[Number(d)]).join(' ')}`);
  });

  // Plain numbers: years, amounts, small numbers.
  out = out.replace(new RegExp(`${LEAD}(\\d+)${TAIL}`, 'gu'), (m, a, offset, whole) => {
    const n = Number(a);
    if (a.length >= 6 || n >= 1000000) { unplaced.push(m); return m; }
    if (a.length <= 2 || a.startsWith('0')) return a.startsWith('0') ? (unplaced.push(m), m) : note('number', m, cardinal(n));
    const before = whole.slice(0, offset).match(/([\p{L}.]+)\s*$/u)?.[1] || '';
    const after = whole.slice(offset + m.length).match(/^\s*([\p{L}]+)/u)?.[1] || '';
    const monthBefore = MONTHS.includes(before);
    const quantity = !monthBefore && COUNTED_NOUNS.has(after);
    if (quantity) return note('amount', m, cardinal(n));
    return note('year', m, yearWords(n));
  });

  // Leo I, Gregory II, Pope John Paul II.
  const names = new Set(regnal);
  out = out.replace(/\b([\p{Lu}][\p{L}]+) (XXIII|XXII|XXI|XX|XIX|XVIII|XVII|XVI|XV|XIV|XIII|XII|XI|X|IX|VIII|VII|VI|IV|V|III|II|I)(?![\p{L}\p{N}'’])/gu, (m, name, numeral) => {
    if (!names.has(name)) return m;
    return note('regnal', m, `${name} the ${ordinal(romanToInt(numeral))}`);
  });

  return { text: out, changes, unplaced };
}

export function romanToInt(s) {
  const v = { I: 1, V: 5, X: 10 };
  let total = 0;
  for (let i = 0; i < s.length; i++) total += v[s[i]] < (v[s[i + 1]] || 0) ? -v[s[i]] : v[s[i]];
  return total;
}
