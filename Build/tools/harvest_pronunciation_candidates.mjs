#!/usr/bin/env node
/**
 * Harvest the names and places the narration speaks, ranked by how often.
 * Free: reads files only, calls no outside service.
 *
 *   node Build/tools/harvest_pronunciation_candidates.mjs [--out <file.json>] [--top <n>]
 *
 * Sources: every census movement and era text (what the tree narration voices)
 * and every *.brief.txt under Build/Ministry/Features/Church-Family-Tree.
 * A candidate is a capitalised word that is not a plain English word: it is
 * seen capitalised in the middle of a sentence, or never seen in lower case.
 * Words already in tree-narration-pronunciations.json (live or held) are left out.
 * Output is a ranked list for drafting, not a pronunciation.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { loadPronunciations } from './generate_tree_narration.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, '..', '..');
const briefsRoot = path.join(root, 'Build', 'Ministry', 'Features', 'Church-Family-Tree');
const censusPath = path.join(root, 'cic-website', 'data', 'world-census.json');

const WORD = /[\p{Lu}\p{Ll}][\p{L}\p{M}'’-]*/gu;
const isUpper = (w) => /^\p{Lu}/u.test(w);

export function walk(dir, pred, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, pred, out);
    else if (pred(p)) out.push(p);
  }
  return out;
}

/** Texts to scan: [{ source, text }]. */
export function loadTexts() {
  const census = JSON.parse(fs.readFileSync(censusPath, 'utf-8'));
  const texts = [];
  for (const m of census.movements) if (m.longDescription) texts.push({ source: `census:${m.id}`, text: m.longDescription });
  for (const e of census.eras) if (e.longDescription) texts.push({ source: `era:${e.num ?? e.no}`, text: e.longDescription });
  for (const f of walk(briefsRoot, (p) => p.endsWith('.brief.txt'))) texts.push({ source: path.relative(root, f), text: fs.readFileSync(f, 'utf-8') });
  return texts;
}

const stripPossessive = (w) => w.replace(/['’]s$/, '').replace(/['’]$/, '');

export function harvest(texts, known = new Set()) {
  const lower = new Set();
  const stats = new Map(); // word -> { count, mid, docs:Set }
  for (const { source, text } of texts) {
    for (const para of text.split(/\n+/)) {
      const sentences = para.split(/(?<=[.!?])["”’']?\s+/);
      for (const s of sentences) {
        const words = s.match(WORD) || [];
        words.forEach((raw, i) => {
          const w = stripPossessive(raw);
          if (!w) return;
          if (!isUpper(w)) { lower.add(w); return; }
          const st = stats.get(w) || { count: 0, mid: 0, docs: new Set() };
          st.count += 1;
          if (i > 0) st.mid += 1;
          st.docs.add(source);
          stats.set(w, st);
        });
      }
    }
  }
  const rows = [];
  for (const [word, st] of stats) {
    if (known.has(word) || word.length < 2) continue;
    const plainEnglish = lower.has(word.toLowerCase());
    // An ordinary word (it also appears in lower case) is a name here only if it is almost always capitalised mid-sentence.
    if (plainEnglish && st.mid / st.count < 0.9) continue;
    rows.push({ written: word, count: st.count, briefs: st.docs.size, midSentence: st.mid, alsoLowercase: plainEnglish, nonAscii: /[^\x00-\x7f]/.test(word) });
  }
  rows.sort((a, b) => b.count - a.count || a.written.localeCompare(b.written));
  return rows;
}

function main() {
  const argv = process.argv.slice(2);
  const arg = (n, d = null) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
  const out = arg('--out');
  const top = Number(arg('--top', 40));
  const list = loadPronunciations();
  const known = new Set([...list.entries, ...list.held].map((e) => e.written));
  const texts = loadTexts();
  const rows = harvest(texts, known);
  const totalCount = rows.reduce((s, r) => s + r.count, 0);
  console.log(`texts scanned    : ${texts.length} (${texts.filter((t) => t.source.startsWith('census:') || t.source.startsWith('era:')).length} census, ${texts.filter((t) => t.source.endsWith('.brief.txt')).length} brief files)`);
  console.log(`candidates       : ${rows.length} distinct, ${totalCount} mentions (live/held entries excluded: ${known.size})`);
  let run = 0;
  for (const [n, label] of [[50, 'top 50'], [200, 'top 200'], [500, 'top 500']]) {
    run = rows.slice(0, n).reduce((s, r) => s + r.count, 0);
    console.log(`coverage ${label.padEnd(8)}: ${((run / totalCount) * 100).toFixed(1)}% of mentions`);
  }
  console.log(`seen once        : ${rows.filter((r) => r.count === 1).length}`);
  rows.slice(0, top).forEach((r, i) => console.log(`${String(i + 1).padStart(4)}  ${r.written.padEnd(22)} ${String(r.count).padStart(5)} in ${String(r.briefs).padStart(3)} texts${r.nonAscii ? '  (diacritics)' : ''}`));
  if (out) { fs.writeFileSync(out, JSON.stringify(rows, null, 1)); console.log(`written ${out}`); }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
