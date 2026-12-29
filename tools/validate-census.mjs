#!/usr/bin/env node
// Census contract validator — Blueprint increment A2.b (§L Loop Protocol).
// Run on EVERY census edit: node tools/validate-census.mjs [path]
// Exits non-zero on any violation; prints each violation on its own line.
import { readFileSync, existsSync } from "node:fs";

const args = process.argv.slice(2);
const baseIdx = args.indexOf("--base");
const basePath = baseIdx >= 0 ? args[baseIdx + 1] : null;
if (baseIdx >= 0) args.splice(baseIdx, 2);
const treeIdx = args.indexOf("--tree");
const treeDir = treeIdx >= 0 ? args[treeIdx + 1] : null;
if (treeIdx >= 0) args.splice(treeIdx, 2);
const atlasIdx = args.indexOf("--atlas");
const atlasPath = atlasIdx >= 0 ? args[atlasIdx + 1] : null;
if (atlasIdx >= 0) args.splice(atlasIdx, 2);
// --skip-quotes leaves out the check of quotations against the Library files, which reads hundreds of megabytes.
// The schema tests use it; CI and every census edit run the full check.
const skipQuotes = args.includes("--skip-quotes");
if (skipQuotes) args.splice(args.indexOf("--skip-quotes"), 1);
// --renderings PATH reads another listing in place of tools/quote_renderings.json; the tests use it.
const rendIdx = args.indexOf("--renderings");
const renderingsPath = rendIdx >= 0 ? args[rendIdx + 1] : new URL("./quote_renderings.json", import.meta.url);
if (rendIdx >= 0) args.splice(rendIdx, 2);
const path = args[0] ?? "cic-website/data/world-census.json";
const errs = [];
const warn = [];
let d;
try { d = JSON.parse(readFileSync(path, "utf8")); }
catch (e) { console.error(`PARSE FAIL: ${e.message}`); process.exit(2); }

const EDGE_TYPES = new Set(["gave rise to", "continued as", "influenced", "argued against", "broke with", "in contact with", "member of"]);
const SYMMETRIC_TYPES = new Set(["broke with", "in contact with"]);
const MAJOR_BY_TYPE = new Set(["gave rise to", "continued as", "broke with"]);
const CONFIDENCE = new Set(["Documented", "Widely Accepted", "Dominant Modern Reconstruction", "Contested", "Inferential-Thin"]);
const SPECIFICITY = new Set(["A", "B", "C", "D", "E"]);
const VERIFICATION = new Set(["verified-direct", "verified-online", "verified-via-authority", "named-not-rechecked", "unverified"]);
const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const SOURCE_KINDS = new Set(["primary", "secondary"]);
const INTERNAL_NOTE = [/\.\.(?!\.)/, /\b(edges?|continuesAs|grade[ds]?)\b/i, /\b(the|this|our) census\b(?!\s+(recorded|listing|of\s+\d))/i, /\b[IVX]+\.\d+[a-z]?\b/];
const squash = s => s.replace(/\s+/g, " ").trim();
// A quote stands in its lines verbatim, whitespace aside. Where a line ends by breaking a word with "-",
// the quote may give the word whole or with the break kept.
function standsIn(lines, quote) {
  const q = squash(quote);
  if (squash(lines.join(" ")).includes(q)) return true;
  let joined = "";
  for (const line of lines) {
    const t = line.trim();
    joined = /\p{L}-$/u.test(joined) && /^\p{L}/u.test(t) ? joined.slice(0, -1) + t : `${joined} ${t}`;
  }
  return squash(joined).includes(q);
}
const textCache = new Map();
function textLines(file) {
  if (!textCache.has(file)) textCache.set(file, existsSync(file) ? readFileSync(file, "utf8").split("\n") : null);
  return textCache.get(file);
}
// A quote from a Library file must stand verbatim (whitespace aside) in the cited lines.
function checkHeldQuote(st, s) {
  if (!s.file.startsWith("cic/texts/")) { errs.push(`${st}: file must be under cic/texts/`); return; }
  const lines = textLines(s.file);
  if (!lines) { errs.push(`${st}: file not found ${s.file}`); return; }
  const m = /^(\d+)(?:-(\d+))?$/.exec(String(s.lines));
  if (!m) { errs.push(`${st}: lines must be "n" or "a-b"`); return; }
  const a = +m[1], b = +(m[2] ?? m[1]);
  if (a < 1 || b < a || b > lines.length) { errs.push(`${st}: lines ${s.lines} outside ${s.file}`); return; }
  if (!standsIn(lines.slice(a - 1, b), s.quote)) errs.push(`${st}: quote not found verbatim in ${s.file} lines ${s.lines}`);
}
const HEX = /^#[0-9A-Fa-f]{6}$/;
// A movement's kind: absent means a church body; "cross-church movement" is a defined
// movement that runs across church bodies rather than being one; "person" is a person
// entry (Decision-Log 2026-11-06, ruling 14).
const MOVEMENT_KINDS = new Set(["cross-church movement", "person", "major-council"]);

// --- eras ---
if (!Array.isArray(d.eras) || d.eras.length === 0) errs.push("eras: missing/empty");
const eraNums = new Set();
const eraCards = [];
(d.eras ?? []).forEach(e => {
  eraNums.add(e.num);
  for (const k of ["no", "num", "title", "dates", "ground", "groundDark"])
    if (e[k] == null) errs.push(`era ${e.num ?? "?"}: missing ${k}`);
  if (e.ground && !HEX.test(e.ground)) errs.push(`era ${e.num}: bad ground hex`);
  if (e.groundDark && !HEX.test(e.groundDark)) errs.push(`era ${e.num}: bad groundDark hex`);
  eraCards.push(e);
});

// --- movements ---
const byId = new Map();
(d.movements ?? []).forEach(m => {
  if (byId.has(m.id)) errs.push(`duplicate movement id: ${m.id}`);
  byId.set(m.id, m);
  for (const k of ["id", "atlasId", "era", "name", "dates", "start", "end", "laneOrder", "status", "statusWord"])
    if (m[k] == null) errs.push(`${m.id ?? m.atlasId ?? "?"}: missing ${k}`);
  if (typeof m.start === "number" && typeof m.end === "number" && m.start > m.end)
    errs.push(`${m.id}: start ${m.start} > end ${m.end}`);
  if (m.era != null && !eraNums.has(m.era)) errs.push(`${m.id}: unknown era ${m.era}`);
  if (m.kind !== undefined && !MOVEMENT_KINDS.has(m.kind))
    errs.push(`${m.id}: unknown kind "${m.kind}" (leave it off for a church body; allowed: ${[...MOVEMENT_KINDS].join(", ")})`);
  if (m.status === "Built & Live" && !m.entry) errs.push(`${m.id}: Built & Live but no entry block`);
  if (m.shortName && m.shortName.length > 20) warn.push(`${m.id}: shortName >20 chars ("${m.shortName}")`);
  // Decision 7 (2026-09-25, Mark's ruling "a"): statusWord is plain words at
  // the source, never a build-stage tag - the "(Era N Step 0)" suffix this
  // check guards against was dropped fleet-wide from all 220 movements that
  // carried it, and must not come back.
  if (m.statusWord && (m.statusWord.includes("Step 0") || m.statusWord.includes("(Era ")))
    errs.push(`${m.id}: statusWord carries a build-stage tag ("${m.statusWord}") - plain words only`);
});

// --- edges ---
const edgeIds = new Set();
(d.edges ?? []).forEach((e, i) => {
  const tag = `edge[${i}] ${e.id ?? `${e.from}->${e.to}`}`;
  if (!byId.has(e.from)) errs.push(`${tag}: unknown from ${e.from}`);
  if (!byId.has(e.to)) errs.push(`${tag}: unknown to ${e.to}`);
  if (!EDGE_TYPES.has(e.type)) errs.push(`${tag}: unknown type "${e.type}"`);
  if (!CONFIDENCE.has(e.confidence)) errs.push(`${tag}: unknown confidence "${e.confidence}"`);
  if (SYMMETRIC_TYPES.has(e.type) && !(e.from < e.to)) errs.push(`${tag}: "${e.type}" is symmetric; from and to must be in alphabetical order`);
  const pair = `${e.from}--${e.to}`;
  if (!e.id || !(e.id === pair || new RegExp(`^${pair.replace(/[-]/g, "\\-")}--[2-9]$`).test(e.id))) errs.push(`${tag}: id must be "${pair}" or "${pair}--N"`);
  if (edgeIds.has(e.id)) errs.push(`${tag}: duplicate id`);
  edgeIds.add(e.id);
  if (!e.note) errs.push(`${tag}: no note`);
  else INTERNAL_NOTE.forEach(rx => { if (rx.test(e.note)) errs.push(`${tag}: note carries internal text (${rx})`); });
  // Major links (Decision-Log 2026-11-08): lineage and breaks are major by type; any other
  // link is major only when it carries `outcome`, one plain sentence from its own sources.
  if (e.outcome !== undefined) {
    if (MAJOR_BY_TYPE.has(e.type)) errs.push(`${tag}: outcome is only for "influenced", "argued against" or "in contact with" links; "${e.type}" is major by type`);
    // A church joining a council is membership, not a rule changed (Decision-Log 2026-11-10, "a seventh link type").
    if (e.type === "member of") errs.push(`${tag}: outcome is only for "influenced", "argued against" or "in contact with" links; "member of" is never major`);
    if (typeof e.outcome !== "string" || !e.outcome.trim()) errs.push(`${tag}: outcome must be a non-empty sentence, or left off`);
    else {
      INTERNAL_NOTE.forEach(rx => { if (rx.test(e.outcome)) errs.push(`${tag}: outcome carries internal text (${rx})`); });
      if (e.outcome.trim().split(/\s+/).length > 30) errs.push(`${tag}: outcome runs past 30 words`);
      if (!/[.!?]['’"”)]?$/.test(e.outcome.trim())) errs.push(`${tag}: outcome must end as a sentence`);
    }
  }
  if (!SPECIFICITY.has(e.citation_specificity)) errs.push(`${tag}: citation_specificity must be A-E`);
  if (!VERIFICATION.has(e.verification_state)) errs.push(`${tag}: unknown verification_state "${e.verification_state}"`);
  const sources = Array.isArray(e.sources) ? e.sources : [];
  if (!sources.length) errs.push(`${tag}: no sources`);
  sources.forEach((s, j) => {
    const st = `${tag} source[${j}]`;
    if (!SOURCE_KINDS.has(s.kind)) errs.push(`${st}: kind must be primary or secondary`);
    if (!s.work) errs.push(`${st}: no work`);
    // A source read online (Decision-Log 2026-11-10, "Change order: evidence for era 10 links"):
    // a web address and the date it was read stand in for a Library file. It cannot be re-checked
    // in the Library, so a link resting on it can never be Documented (checked below).
    if (s.url !== undefined || s.accessed !== undefined) {
      if (s.file || s.lines) errs.push(`${st}: a source read online carries url and accessed, not file and lines`);
      if (typeof s.url !== "string" || !/^https:\/\/\S+$/.test(s.url)) errs.push(`${st}: url must be an https address`);
      if (typeof s.accessed !== "string" || !ISO_DATE.test(s.accessed)) errs.push(`${st}: accessed must be the date read, YYYY-MM-DD`);
      if (s.kind === "primary") for (const k of ["locus", "quote", "license"]) if (!s[k]) errs.push(`${st}: primary source read online missing ${k}`);
      return;
    }
    // A secondary work held in cic/texts/ may carry file, lines and quote (Decision-Log
    // 2026-11-08, whole-set rulings): all three together, and the quote checked like a primary's.
    if (s.kind !== "primary") {
      const held = ["file", "lines", "quote"].filter(k => s[k]);
      if (!held.length) return;
      if (held.length < 3) { errs.push(`${st}: a secondary source with a file needs file, lines and quote together`); return; }
    } else {
      for (const k of ["file", "lines", "locus", "quote", "license"]) if (!s[k]) errs.push(`${st}: primary source missing ${k}`);
    }
    if (!s.file || !s.lines || !s.quote) return;
    checkHeldQuote(st, s);
  });
  if (e.confidence === "Documented") {
    if (!sources.some(s => s.kind === "primary")) errs.push(`${tag}: Documented needs a primary source`);
    if (e.verification_state !== "verified-direct") errs.push(`${tag}: Documented needs verification_state verified-direct`);
    if (!sources.some(s => s.kind === "primary" && s.file && !s.url)) errs.push(`${tag}: Documented needs a primary source held in the Library, not only read online`);
  }
  // A "member of" link may be Widely Accepted on the council's or member's own dated membership
  // record alone (Decision-Log 2026-11-10, "The grade of a 'member of' link"): a primary suffices.
  const memberOnRecord = e.type === "member of" && e.confidence === "Widely Accepted" && sources.some(s => s.kind === "primary");
  if ((e.confidence === "Widely Accepted" || e.confidence === "Dominant Modern Reconstruction") && !sources.some(s => s.kind === "secondary") && !memberOnRecord)
    errs.push(`${tag}: ${e.confidence} needs a secondary source`);
});

// --- entry kinds, people and review status (Decision-Log 2026-11-06 rulings 14 and 18; 2026-11-09, "The gap sweep ruled") ---
const REVIEW = new Set(["AI-checked", "partner-contributed", "scholar-reviewed"]);
const isPerson = m => m?.kind === "person";
const isCouncil = m => m?.kind === "major-council";
const COUNCIL_VERDICTS = new Set(["WHO", "STORY", "LISTED", "NOT SCORED"]);
const yearOf = item => item.person ? byId.get(item.person)?.start : item.year;
// A held voice names a row on the movement's own Library shelf (cic/corpus-map/<id>.yaml) and that row's author.
const shelfCache = new Map();
function shelfAuthor(movementId, rowId) {
  if (!shelfCache.has(movementId)) {
    const f = `cic/corpus-map/${movementId}.yaml`;
    const rows = new Map();
    if (existsSync(f)) {
      let row = null;
      for (const line of readFileSync(f, "utf8").split("\n")) {
        const r = /^- row_id: (.+)$/.exec(line);
        if (r) { row = r[1].trim(); rows.set(row, null); continue; }
        const a = /^  author: (.+)$/.exec(line);
        if (a && row && rows.get(row) === null) rows.set(row, a[1].trim());
      }
    }
    shelfCache.set(movementId, rows);
  }
  return shelfCache.get(movementId).get(rowId);
}
// A person card: one-line summary, role, up to three key works, legacy, open questions and the sources behind it.
const CARD_KEYS = ["otherNames", "label", "knownFor", "shortDescription", "datesNote", "placeNote", "role", "keyWorks", "legacy", "uncertain", "sources", "briefReferences", "quotationOriginals", "briefSources", "timeline"];
// The printed wording behind each quotation a brief or story gives in our modern English: the modern words as it
// quotes them, the printed words, the work they come from, the file the entry cites and the lines that hold them, and the verdict of the second
// reading, with a note where the two readings differ. Where the printed wording is a translation, the original may be
// given beside it (original, originalFile, originalLines); where it is the original, a printed English may be
// (englishPrinted, englishFile, englishLines). Every quotation in the text has one, and each wording stands in its lines.
const QUOTATION_ORIGINAL_KEYS = ["modern", "printed", "work", "file", "lines", "secondReading", "uncertain", "original", "originalFile", "originalLines", "englishPrinted", "englishFile", "englishLines"];
const QUOTATION_COMPANIONS = [["original", "originalFile", "originalLines"], ["englishPrinted", "englishFile", "englishLines"]];
// A wording stands in a cited file at its lines (tags, notes, line-end hyphens and listed scan faults aside); the fault, or null.
function wordingFault(words, file, lines, cited) {
  if (!(file.startsWith("cic/texts/") && existsSync(file))) return `${file} must be an existing file under cic/texts/`;
  if (!cited.includes(file)) return `${file} is not among the files the entry cites`;
  const r = /^(\d+)(?:-(\d+))?$/.exec(String(lines ?? ""));
  const first = r ? Number(r[1]) : 0, last = r ? Number(r[2] ?? r[1]) : 0;
  if (!r || first < 1 || last < first || last > lineCount(file)) return `lines ${lines} must be a line or range inside ${file}`;
  const seg = withReadings(file, readFileSync(file, "utf8")).split("\n").slice(first - 1, last).join("\n");
  const held = [seg.replace(/<[^>]+>/g, " "), seg.replace(/<[^>]+>/g, ""), seg.replace(/<note[\s\S]*?<\/note>/g, " ").replace(/<[^>]+>/g, " "), seg.replace(/-[ \t]*\r?\n\s*/g, "")].map(fold);
  return held.some(h => h.includes(fold(words))) ? null : `"${words.slice(0, 40)}" does not stand in ${file} lines ${lines}`;
}
function checkQuotationOriginals(m, list, text, sources, at, where = "quotationOriginals") {
  if (!Array.isArray(list) || !list.length) { errs.push(`${at(where)} must be a non-empty list`); return; }
  const cited = Object.values(isObj(sources) ? sources : {}).flat().map(s => s?.file).filter(Boolean);
  // A quotation the text breaks around "he says" or an ellipsis is one entry: its modern words are the spans, in order.
  const spans = [...String(text ?? "").matchAll(/"([^"]+)"/g)].map(q => fold(q[1]));
  const quoted = spans.flatMap((_, i) => [1, 2, 3, 4].map(k => spans.slice(i, i + k)).filter(r => r.length).map(r => r.join(" ")));
  const covered = new Set();
  const runs = spans.flatMap((_, i) => [1, 2, 3, 4].filter(k => i + k <= spans.length).map(k => ({ i, k, f: spans.slice(i, i + k).join(" ") })));
  list.forEach((e, i) => {
    const p = `${where}[${i}]`;
    if (!isObj(e)) { errs.push(`${at(p)} must be an object`); return; }
    Object.keys(e).filter(k => !QUOTATION_ORIGINAL_KEYS.includes(k)).forEach(k => errs.push(`${at(`${p}.${k}`)} is not allowed (allowed: ${QUOTATION_ORIGINAL_KEYS.join(", ")})`));
    ["modern", "printed", "work", "file", "lines"].forEach(k => { if (!plain(e[k])) errs.push(`${at(`${p}.${k}`)} must be a non-empty string`); });
    if (e.uncertain !== undefined && !plain(e.uncertain)) errs.push(`${at(`${p}.uncertain`)} must be a non-empty string`);
    if (e.secondReading === CHECKED_AT_CARD) {
      if (plain(e.modern) && fold(e.modern).split(" ").length >= BLIND_MIN_WORDS) errs.push(`${at(`${p}.secondReading`)} "checked at card" is only for a quotation under ${BLIND_MIN_WORDS} words; this one is read blind`);
    } else if (!SECOND_READING_VERDICTS.has(e.secondReading)) errs.push(`${at(`${p}.secondReading`)} must be "same", "minor" or "changes meaning", or "checked at card" for a quotation under ${BLIND_MIN_WORDS} words`);
    if (plain(e.modern) && !quoted.includes(fold(e.modern))) errs.push(`${at(`${p}.modern`)} "${e.modern.slice(0, 40)}" is not a quotation in the brief`);
    for (const [w, f, l] of QUOTATION_COMPANIONS) {
      const given = [w, f, l].filter(k => e[k] !== undefined);
      if (!given.length) continue;
      if (given.length < 3 || ![w, f, l].every(k => plain(e[k]))) { errs.push(`${at(p)}: ${w}, ${f} and ${l} go together, each a non-empty string`); continue; }
      const fault = wordingFault(e[w], e[f], e[l], cited);
      if (fault) errs.push(`${at(`${p}.${w}`)} ${fault}`);
    }
    if (!plain(e.file) || !plain(e.printed)) return;
    const fault = wordingFault(e.printed, e.file, e.lines, cited);
    if (fault) errs.push(`${at(`${p}.printed`)} ${fault}`);
  });
  for (const e of list) if (plain(e?.modern)) runs.filter(r => r.f === fold(e.modern)).forEach(r => { for (let j = r.i; j < r.i + r.k; j++) covered.add(j); });
  [...String(text ?? "").matchAll(/"([^"]+)"/g)].forEach((q, j) => {
    if (!covered.has(j)) errs.push(`${at(where)}: the quotation "${q[1].slice(0, 40)}" has no entry`);
  });
}
const CARD_LABELS = new Set(["Outside witness"]);
// An other name is the name alone, which search shows: a string, or {name, note} where the note, shown on the card
// beside it, says where the form stands or what it is. A name still carrying a note (in brackets, after a semicolon,
// or after a comma that opens a source, an office, a form or a gloss in quotes) fails, and so does a note with brackets of its own.
const OTHER_NAME_NOTE = [
  /[()[\];]/,
  /,\s*(?:in|by|from)\s/i,
  /,\s*(?:bishop|archbishop|patriarch|deacon|presbyter|abbot|abbess)\b/i,
  /,\s*(?:a|the)\s+(?:\S+\s+)?forms?\b/i,
  /,\s*(?:the\s+)?(?:\S+'s|his|her|their)\s+name\b/i,
  /,\s*["“]/,
];
const carriesNote = s => OTHER_NAME_NOTE.some(r => r.test(s));
function checkOtherNames(list, at) {
  if (!Array.isArray(list)) { errs.push(`${at("otherNames")} must be a list`); return; }
  list.forEach((x, i) => {
    const p = `otherNames[${i}]`;
    if (isObj(x)) {
      Object.keys(x).filter(k => k !== "name" && k !== "note").forEach(k => errs.push(`${at(`${p}.${k}`)} is not allowed (allowed: name, note)`));
      if (!plain(x.name)) errs.push(`${at(`${p}.name`)} must be a non-empty string`);
      else if (carriesNote(x.name)) errs.push(`${at(`${p}.name`)} "${x.name}" still carries a note; the name goes in name, the rest in note`);
      if (!plain(x.note)) errs.push(`${at(`${p}.note`)} must be a non-empty string (a name with no note is a plain string)`);
      else if (/[()]/.test(x.note)) errs.push(`${at(`${p}.note`)} "${x.note}" has brackets; the card shows the note in brackets, so give it without them`);
    } else if (!plain(x)) errs.push(`${at(p)} must be a non-empty string or an object with name and note`);
    else if (carriesNote(x)) errs.push(`${at(p)} "${x}" carries a note; give it as {"name", "note"}`);
  });
}
const plain = x => typeof x === "string" && x.trim() !== "";
const isObj = x => x !== null && typeof x === "object" && !Array.isArray(x);
// The card layout's own fields (Stage Two Kit, sections 1 and 2): a short description of one or two sentences; the short
// list of old sources the brief draws on, each {title, author?, file?}, a file being one under cic/texts/; the open
// questions, as plain strings; and the timeline, in periods, each {when, headline, witness?, lines}, every line
// {when, text, reference, note?, confidence?}. A person keeps them in card, a council in council, a tradition and an era on the entry.
const BRIEF_SOURCE_KEYS = ["title", "author", "file"];
const PERIOD_KEYS = ["when", "headline", "witness", "lines"];
const TIMELINE_LINE_KEYS = ["when", "text", "reference", "note", "confidence"];
function checkCardLayout(obj, at) {
  if (obj.shortDescription !== undefined && !plain(obj.shortDescription)) errs.push(`${at("shortDescription")} must be a non-empty string`);
  if (obj.briefSources !== undefined) {
    if (!Array.isArray(obj.briefSources) || !obj.briefSources.length) errs.push(`${at("briefSources")} must be a non-empty list`);
    else obj.briefSources.forEach((s, i) => {
      const p = `briefSources[${i}]`;
      if (!isObj(s)) { errs.push(`${at(p)} must be an object with title`); return; }
      Object.keys(s).filter(k => !BRIEF_SOURCE_KEYS.includes(k)).forEach(k => errs.push(`${at(`${p}.${k}`)} is not allowed (allowed: ${BRIEF_SOURCE_KEYS.join(", ")})`));
      if (!plain(s.title)) errs.push(`${at(`${p}.title`)} must be a non-empty string`);
      if (s.author !== undefined && !plain(s.author)) errs.push(`${at(`${p}.author`)} must be a non-empty string`);
      if (s.file !== undefined && !(plain(s.file) && s.file.startsWith("cic/texts/") && existsSync(s.file))) errs.push(`${at(`${p}.file`)} ${s.file} must be an existing file under cic/texts/`);
    });
  }
  if (obj.uncertain !== undefined && (!Array.isArray(obj.uncertain) || obj.uncertain.some(x => !plain(x)))) errs.push(`${at("uncertain")} must be a list of non-empty strings`);
  if (obj.timeline === undefined) return;
  if (!Array.isArray(obj.timeline) || !obj.timeline.length) { errs.push(`${at("timeline")} must be a non-empty list of periods`); return; }
  obj.timeline.forEach((per, i) => {
    const p = `timeline[${i}]`;
    if (!isObj(per)) { errs.push(`${at(p)} must be a period object`); return; }
    Object.keys(per).filter(k => !PERIOD_KEYS.includes(k)).forEach(k => errs.push(`${at(`${p}.${k}`)} is not allowed (allowed: ${PERIOD_KEYS.join(", ")})`));
    ["when", "headline"].forEach(k => { if (!plain(per[k])) errs.push(`${at(`${p}.${k}`)} must be a non-empty string`); });
    if (per.witness !== undefined && !plain(per.witness)) errs.push(`${at(`${p}.witness`)} must be a non-empty string`);
    if (!Array.isArray(per.lines) || !per.lines.length) { errs.push(`${at(`${p}.lines`)} must be a non-empty list`); return; }
    per.lines.forEach((l, j) => {
      const q = `${p}.lines[${j}]`;
      if (!isObj(l)) { errs.push(`${at(q)} must be an object`); return; }
      Object.keys(l).filter(k => !TIMELINE_LINE_KEYS.includes(k)).forEach(k => errs.push(`${at(`${q}.${k}`)} is not allowed (allowed: ${TIMELINE_LINE_KEYS.join(", ")})`));
      ["when", "text", "reference"].forEach(k => { if (!plain(l[k])) errs.push(`${at(`${q}.${k}`)} must be a non-empty string`); });
      if (l.note !== undefined && !plain(l.note)) errs.push(`${at(`${q}.note`)} must be a non-empty string`);
      if (l.confidence !== undefined && !CONFIDENCE.has(l.confidence)) errs.push(`${at(`${q}.confidence`)} must be one of the five confidence levels`);
    });
  });
}
// A brief of more than one part keeps one recording and one longDescription, its parts joined by a blank line.
// briefParts names each part in order, [{title, paragraphs}], paragraphs being how many of the brief's blank-line
// paragraphs the part holds. The counts add up to the brief's paragraphs. The title shows as a heading and a button label.
const BRIEF_PART_KEYS = ["title", "paragraphs"];
function checkBriefParts(m) {
  if (m.briefParts === undefined) return;
  const at = p => `${m.id}: briefParts${p}`;
  if (!Array.isArray(m.briefParts) || m.briefParts.length < 2) { errs.push(`${at("")} must be a list of two or more parts`); return; }
  if (!plain(m.longDescription)) { errs.push(`${at("")} needs the brief itself in longDescription`); return; }
  let total = 0;
  m.briefParts.forEach((part, i) => {
    const p = `[${i}]`;
    if (!isObj(part)) { errs.push(`${at(p)} must be an object with title and paragraphs`); return; }
    Object.keys(part).filter(k => !BRIEF_PART_KEYS.includes(k)).forEach(k => errs.push(`${at(`${p}.${k}`)} is not allowed (allowed: ${BRIEF_PART_KEYS.join(", ")})`));
    if (!plain(part.title)) errs.push(`${at(`${p}.title`)} must be a non-empty string`);
    else if (part.title !== part.title.trim() || /[\n\r\t<>*_`#|]/.test(part.title)) errs.push(`${at(`${p}.title`)} "${part.title}" must be plain text on one line, with no markup or surrounding spaces`);
    if (!Number.isInteger(part.paragraphs) || part.paragraphs < 1) errs.push(`${at(`${p}.paragraphs`)} must be a whole number of 1 or more`);
    else total += part.paragraphs;
  });
  const count = m.longDescription.split("\n\n").length;
  if (m.briefParts.every(part => isObj(part) && Number.isInteger(part.paragraphs) && part.paragraphs > 0) && total !== count)
    errs.push(`${at("")} counts ${total} paragraphs, but longDescription has ${count} (paragraphs are split on a blank line)`);
}
// A brief may carry a title of its own. It shows in the player and above the brief's text.
function checkBriefTitle(m) {
  if (m.briefTitle === undefined) return;
  if (!plain(m.longDescription)) errs.push(`${m.id}: briefTitle needs the brief itself in longDescription`);
  if (!plain(m.briefTitle)) errs.push(`${m.id}: briefTitle must be a non-empty string`);
  else if (m.briefTitle !== m.briefTitle.trim() || /[\n\r\t<>*_`#|]/.test(m.briefTitle)) errs.push(`${m.id}: briefTitle "${m.briefTitle}" must be plain text on one line, with no markup or surrounding spaces`);
}
// How a documented story stands against its primary text, as the reader is told.
const STORY_VERIFICATION = ["checked directly against the primary text", "checked against the primary text in translation", "from reference summaries; primary text not yet read"];
const ENTRY_LAYOUT_KEYS = ["shortDescription", "briefSources", "timeline", "uncertain", "quotationOriginals"];
function checkEntryLayout(m) {
  const present = ENTRY_LAYOUT_KEYS.filter(k => m[k] !== undefined);
  if (!present.length) return;
  if (isPerson(m) || isCouncil(m)) { present.forEach(k => errs.push(`${m.id}: ${k} is kept in ${isPerson(m) ? "card" : "council"} for a ${isPerson(m) ? "person" : "major council"}`)); return; }
  const at = p => `${m.id}: ${p}`;
  checkCardLayout(m, at);
  if (m.quotationOriginals !== undefined) checkQuotationOriginals(m, m.quotationOriginals, m.longDescription, { sources: m.sources ?? [], briefSources: m.briefSources ?? [] }, at);
}
function checkCard(m) {
  const at = p => `${m.id}: card.${p}`;
  const card = m.card;
  if (!isPerson(m)) { errs.push(`${m.id}: card is only for a person entry`); return; }
  if (!isObj(card)) { errs.push(`${m.id}: card must be an object`); return; }
  Object.keys(card).filter(k => !CARD_KEYS.includes(k)).forEach(k => errs.push(`${at(k)} is not allowed (allowed: ${CARD_KEYS.join(", ")})`));
  const text = (obj, key, path) => { if (obj[key] !== undefined && !plain(obj[key])) errs.push(`${at(path)} must be a non-empty string`); };
  const strings = (list, path) => {
    if (!Array.isArray(list)) errs.push(`${at(path)} must be a list of non-empty strings`);
    else list.forEach((x, i) => { if (!plain(x)) errs.push(`${at(`${path}[${i}]`)} must be a non-empty string`); });
  };
  const only = (obj, allowed, path) => Object.keys(obj).filter(k => !allowed.includes(k)).forEach(k => errs.push(`${at(`${path}.${k}`)} is not allowed (allowed: ${allowed.join(", ")})`));
  text(card, "knownFor", "knownFor");
  text(card, "datesNote", "datesNote");
  text(card, "placeNote", "placeNote");
  text(card, "role", "role");
  if (card.otherNames !== undefined) checkOtherNames(card.otherNames, at);
  if (card.label !== undefined && !CARD_LABELS.has(card.label)) errs.push(`${at("label")} must be one of: ${[...CARD_LABELS].join(", ")}`);
  if (card.keyWorks !== undefined) {
    if (!Array.isArray(card.keyWorks)) errs.push(`${at("keyWorks")} must be a list`);
    else {
      if (card.keyWorks.length > 3) errs.push(`${at("keyWorks")} holds at most 3 works, has ${card.keyWorks.length}`);
      card.keyWorks.forEach((w, i) => {
        if (!isObj(w)) { errs.push(`${at(`keyWorks[${i}]`)} must be an object with title and about`); return; }
        only(w, ["title", "about"], `keyWorks[${i}]`);
        ["title", "about"].forEach(k => { if (!plain(w[k])) errs.push(`${at(`keyWorks[${i}].${k}`)} must be a non-empty string`); });
      });
    }
  }
  if (card.legacy !== undefined) {
    if (!isObj(card.legacy)) errs.push(`${at("legacy")} must be an object with traces and remembered`);
    else {
      only(card.legacy, ["traces", "remembered"], "legacy");
      ["traces", "remembered"].forEach(k => { if (card.legacy[k] !== undefined) strings(card.legacy[k], `legacy.${k}`); });
    }
  }
  if (card.uncertain !== undefined) strings(card.uncertain, "uncertain");
  checkCardLayout(card, at);
  if (card.briefReferences !== undefined) strings(card.briefReferences, "briefReferences");
  if (card.quotationOriginals !== undefined) checkQuotationOriginals(m, card.quotationOriginals, m.longDescription, card.sources, at);
  if (card.sources !== undefined) {
    if (!isObj(card.sources)) { errs.push(`${at("sources")} must be an object with ownWords and about`); return; }
    only(card.sources, ["ownWords", "about"], "sources");
    const listing = (key, required, extra) => {
      const items = card.sources[key];
      if (items === undefined) return;
      if (!Array.isArray(items)) { errs.push(`${at(`sources.${key}`)} must be a list`); return; }
      items.forEach((s, i) => {
        const path = `sources.${key}[${i}]`;
        if (!isObj(s)) { errs.push(`${at(path)} must be an object`); return; }
        only(s, [...required, ...extra], path);
        required.filter(k => k !== "author").forEach(k => { if (!plain(s[k])) errs.push(`${at(`${path}.${k}`)} must be a non-empty string`); });
        if (key === "about" && s.author !== null && !plain(s.author)) errs.push(`${at(`${path}.author`)} must be a non-empty string, or null for a work with no named author`);
        if (plain(s.file) && !(s.file.startsWith("cic/texts/") && existsSync(s.file))) errs.push(`${at(`${path}.file`)} ${s.file} must be an existing file under cic/texts/`);
        if (s.disputed !== undefined && !plain(s.disputed)) errs.push(`${at(`${path}.disputed`)} must be a non-empty string`);
        if ((key === "about" || s.date !== undefined) && s.date !== null && !plain(s.date)) errs.push(`${at(`${path}.date`)} must be a string or null`);
        if (key === "ownWords" && s.author !== undefined && s.author !== null && !plain(s.author)) errs.push(`${at(`${path}.author`)} must be a non-empty string, or null`);
      });
    };
    listing("ownWords", ["title", "file", "language"], ["disputed", "author", "date"]);
    listing("about", ["title", "author", "language", "file"], ["date"]);
  }
}
// --- major councils (Decision-Log 2026-11-14, "Major councils, eras 1 and 2"; Brief-Kit/kinds/council.md) ---
const COUNCIL_RIVERS = { "The First Churches": 0, "Syriac East": 1, "Caucasus": 2, "Greek East": 3, "Africa": 4, "Latin West": 5, "Non-Nicene": 80 };
const WITNESS_KINDS = new Set(["acts", "participant", "later narrative", "modern reconstruction"]);
const COUNCIL_PARTS = new Set(["Gathered", "Condemned", "Refused", "Affected"]);
const COUNCIL_SOURCE_GROUPS = ["fromTheCouncil", "fromThoseThere", "writtenLater"];
function checkCouncil(m) {
  const at = p => `${m.id}: council.${p}`;
  const c = m.council;
  if (!isCouncil(m)) { errs.push(`${m.id}: council is only for a major council`); return; }
  if (!isObj(c)) { errs.push(`${m.id}: council must be an object`); return; }
  const allowed = ["rivers", "knownFor", "shortDescription", "datesNote", "issue", "calledBy", "attended", "decided", "outcome", "record", "traditions", "uncertain", "sources", "howItWorked", "briefReferences", "quotationOriginals", "briefSources", "timeline"];
  Object.keys(c).filter(k => !allowed.includes(k)).forEach(k => errs.push(`${at(k)} is not allowed (allowed: ${allowed.join(", ")})`));
  const text = (key, required) => { if (c[key] === undefined) { if (required) errs.push(`${at(key)} is required`); } else if (!plain(c[key])) errs.push(`${at(key)} must be a non-empty string`); };
  const list = (key, required) => {
    if (c[key] === undefined) { if (required) errs.push(`${at(key)} is required`); return; }
    if (!Array.isArray(c[key]) || (required && !c[key].length)) { errs.push(`${at(key)} must be a list of non-empty strings`); return; }
    c[key].forEach((x, i) => { if (!plain(x)) errs.push(`${at(`${key}[${i}]`)} must be a non-empty string`); });
  };
  text("knownFor", true); text("datesNote", false); text("calledBy", false);
  list("issue", true); list("decided", true); list("outcome", true); list("attended", false); list("uncertain", false); list("howItWorked", false); list("briefReferences", false);
  checkCardLayout(c, at);
  if (c.quotationOriginals !== undefined) checkQuotationOriginals(m, c.quotationOriginals, m.longDescription, c.sources, at);
  (m.documentedStories ?? []).forEach((s, i) => {
    if (s?.quotationOriginals !== undefined) checkQuotationOriginals(m, s.quotationOriginals, s.text, c.sources, p => `${m.id}: documentedStories[${i}].${p}`);
  });
  if (!Array.isArray(c.rivers) || !c.rivers.length) errs.push(`${at("rivers")} must name at least one river`);
  else c.rivers.forEach(r => { if (!(r in COUNCIL_RIVERS)) errs.push(`${at("rivers")} "${r}" is not a river (${Object.keys(COUNCIL_RIVERS).join(", ")})`); });
  if (Array.isArray(c.rivers) && c.rivers[0] in COUNCIL_RIVERS && COUNCIL_RIVERS[c.rivers[0]] !== m.laneOrder) errs.push(`${m.id}: laneOrder ${m.laneOrder} is not the lane of its first river, ${c.rivers[0]}`);
  if (!Array.isArray(c.record) || !c.record.length) errs.push(`${at("record")} must list the main witnesses`);
  else c.record.forEach((w, i) => {
    if (!isObj(w)) { errs.push(`${at(`record[${i}]`)} must be an object`); return; }
    Object.keys(w).filter(k => !["witness", "kind", "side", "note"].includes(k)).forEach(k => errs.push(`${at(`record[${i}].${k}`)} is not allowed`));
    ["witness", "note"].forEach(k => { if (!plain(w[k])) errs.push(`${at(`record[${i}].${k}`)} must be a non-empty string`); });
    if (w.side !== undefined && !plain(w.side)) errs.push(`${at(`record[${i}].side`)} must be a non-empty string`);
    if (!WITNESS_KINDS.has(w.kind)) errs.push(`${at(`record[${i}].kind`)} must be one of ${[...WITNESS_KINDS].join(", ")}`);
  });
  if (!Array.isArray(c.traditions) || !c.traditions.length) errs.push(`${at("traditions")} must list the traditions it touched`);
  else c.traditions.forEach((t, i) => {
    if (!isObj(t)) { errs.push(`${at(`traditions[${i}]`)} must be an object`); return; }
    Object.keys(t).filter(k => !["id", "name", "part", "note"].includes(k)).forEach(k => errs.push(`${at(`traditions[${i}].${k}`)} is not allowed`));
    const who = byId.get(t.id);
    if (!who || isCouncil(who)) errs.push(`${at(`traditions[${i}]`)} ${t.id} is not an entry of the tree`);
    else if (t.name !== who.name && t.name !== who.shortName) errs.push(`${at(`traditions[${i}]`)} name "${t.name}" is not the name of ${t.id} ("${who.name}")`);
    if (!COUNCIL_PARTS.has(t.part)) errs.push(`${at(`traditions[${i}].part`)} must be one of ${[...COUNCIL_PARTS].join(", ")}`);
    if (!plain(t.note)) errs.push(`${at(`traditions[${i}].note`)} must be one sourced line`);
  });
  if (!isObj(c.sources)) errs.push(`${at("sources")} must be an object with ${COUNCIL_SOURCE_GROUPS.join(", ")}`);
  else {
    Object.keys(c.sources).filter(k => !COUNCIL_SOURCE_GROUPS.includes(k)).forEach(k => errs.push(`${at(`sources.${k}`)} is not allowed (allowed: ${COUNCIL_SOURCE_GROUPS.join(", ")})`));
    COUNCIL_SOURCE_GROUPS.forEach(g => (c.sources[g] ?? []).forEach((s, i) => checkSourceItem(`${m.id}: council.sources.${g}[${i}]`, s, ["title", "author", "language", "file"])));
  }
}
// Modern works a visitor may read further in: on an entry, or on one of its documented stories. Each names a
// title and an author; year, publisher, url and note are optional strings, the note one plain sentence.
const MODERN_WORK_KEYS = ["title", "author", "year", "publisher", "url", "note"];
function checkModernWorks(m) {
  const one = (list, path) => {
    if (list === undefined) return;
    if (!Array.isArray(list) || !list.length) { errs.push(`${path} must be a non-empty list`); return; }
    list.forEach((w, i) => {
      const at = `${path}[${i}]`;
      if (!isObj(w)) { errs.push(`${at} must be an object`); return; }
      Object.keys(w).filter(k => !MODERN_WORK_KEYS.includes(k)).forEach(k => errs.push(`${at}.${k} is not allowed (allowed: ${MODERN_WORK_KEYS.join(", ")})`));
      ["title", "author"].forEach(k => { if (!plain(w[k])) errs.push(`${at}.${k} must be a non-empty string`); });
      ["year", "publisher", "url", "note"].forEach(k => { if (w[k] !== undefined && !plain(w[k])) errs.push(`${at}.${k} must be a non-empty string`); });
    });
  };
  one(m.modernWorks, `${m.id}: modernWorks`);
  (m.documentedStories ?? []).forEach((s, i) => one(s?.modernWorks, `${m.id}: documentedStories[${i}].modernWorks`));
}
// One source line of a card or council: title, language and an existing file under cic/texts/, with an author where one applies.
function checkSourceItem(path, s, keys) {
  if (!isObj(s)) { errs.push(`${path} must be an object`); return; }
  Object.keys(s).filter(k => !keys.includes(k)).forEach(k => errs.push(`${path}.${k} is not allowed (allowed: ${keys.join(", ")})`));
  ["title", "language", "file"].forEach(k => { if (!plain(s[k])) errs.push(`${path}.${k} must be a non-empty string`); });
  if (s.author !== undefined && !plain(s.author)) errs.push(`${path}.author must be a non-empty string`);
  if (plain(s.file) && !(s.file.startsWith("cic/texts/") && existsSync(s.file))) errs.push(`${path}.file ${s.file} must be an existing file under cic/texts/`);
}
// Every quotation in a person's or council's prose stands verbatim in a file the entry cites (case, punctuation and
// spelling marks aside), unless it is a listed rendering (tools/quote_renderings.json). Greek letters are compared
// like Latin ones: accents, breathings and iota subscripts set aside, final sigma read as σ, and the scans' letter
// variants (ϑ, ϲ, ϐ, ϕ and the like) read as their plain forms by NFKD.
const fold = s => s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/æ/g, "ae").replace(/œ/g, "oe").replace(/ς/g, "σ").replace(/[^a-z0-9α-ω]+/g, " ").trim();
function proseOf(x, out = []) {
  if (typeof x === "string") out.push(x);
  else if (Array.isArray(x)) x.forEach(y => proseOf(y, out));
  else if (isObj(x)) Object.entries(x).forEach(([k, v]) => { if (k !== "sources" && k !== "file" && k !== "quotationOriginals") proseOf(v, out); });
  return out;
}
// A rendering is the narrator's English of a non-English original, marked "in modern words" in the prose. Its words
// are not in the file, so each one is listed by entry, with its original, in tools/quote_renderings.json after review
// against that original. The check skips exactly the listed spans, and a listing whose span is gone is an error.
// Each listing maps to its original: a file under cic/texts/ that the entry's own sources cite, a line range inside
// that file and a language. Each also records its second, independent rendering (Decision-Log 2026-11-16, "Renderings
// made at the point of use and checked twice"): the record that holds it and the verdict of the comparison.
const SECOND_READING_VERDICTS = new Set(["same", "minor", "changes meaning"]);
// A card quotation under six words is not read blind; the card checker checks it against its original and print, and
// it carries "checked at card" (Decision-Log 2026-11-21, "Kit change order: reused quotes, fewer blind readings").
const CHECKED_AT_CARD = "checked at card";
const BLIND_MIN_WORDS = 6;
const renderings = new Map();
const lineCounts = new Map();
function lineCount(file) {
  if (!lineCounts.has(file)) lineCounts.set(file, readFileSync(file, "utf8").split("\n").length);
  return lineCounts.get(file);
}
for (const r of JSON.parse(readFileSync(renderingsPath, "utf8")).renderings) {
  const at = `tools/quote_renderings.json: ${r.id}: "${String(r.quote).slice(0, 40)}"`;
  const o = r.original ?? {};
  if (typeof o.file !== "string" || !o.file.startsWith("cic/texts/") || !existsSync(o.file)) errs.push(`${at}: original.file ${o.file} must be an existing file under cic/texts/`);
  else {
    const m = /^(\d+)(?:-(\d+))?$/.exec(String(o.lines ?? ""));
    const first = m ? Number(m[1]) : 0, last = m ? Number(m[2] ?? m[1]) : 0;
    if (!m || first < 1 || last < first || last > lineCount(o.file)) errs.push(`${at}: original.lines ${o.lines} must be a line or range inside ${o.file}`);
    const entry = byId.get(r.id);
    const groups = (entry?.card ?? entry?.council)?.sources ?? {};
    const cited = Object.values(groups).flat().map(s => s?.file).filter(Boolean);
    if (!entry) errs.push(`${at}: no census entry ${r.id}`);
    else if (!cited.includes(o.file)) errs.push(`${at}: original.file ${o.file} is not among the files ${r.id} cites`);
  }
  if (typeof o.language !== "string" || !o.language.trim()) errs.push(`${at}: original.language is required`);
  const s = r.second_reading;
  if (!isObj(s)) errs.push(`${at}: second_reading is required (the record of the second rendering and its verdict)`);
  else {
    if (typeof s.record !== "string" || !existsSync(s.record)) errs.push(`${at}: second_reading.record ${s.record} must be an existing file`);
    if (!SECOND_READING_VERDICTS.has(s.verdict)) errs.push(`${at}: second_reading.verdict must be "same", "minor" or "changes meaning"`);
  }
  renderings.set(`${r.id}\u0000${r.quote}`, false);
}
// Scan faults inside quoted spans, each named with its file, lines and the printed reading (tools/quote_scan_readings.json).
const scanReadings = new Map();
for (const r of JSON.parse(readFileSync(new URL("./quote_scan_readings.json", import.meta.url), "utf8")).readings) {
  if (!scanReadings.has(r.file)) scanReadings.set(r.file, []);
  scanReadings.get(r.file).push(r);
}
function withReadings(file, raw) {
  const list = scanReadings.get(file);
  if (!list) return raw;
  const lines = raw.split("\n");
  // Later lines first, so a reading that joins lines does not move the lines of the readings above it.
  for (const r of [...list].sort((a, b) => parseInt(b.lines) - parseInt(a.lines))) {
    const [a, b = a] = String(r.lines).split("-").map(Number);
    const seg = lines.slice(a - 1, b).join("\n");
    if (!seg.includes(r.scan)) { errs.push(`tools/quote_scan_readings.json: ${file} lines ${r.lines} no longer read "${r.scan}"`); continue; }
    if (r.drop) {
      // A dropped range holds only the declared lines (a running head, page number or footnote) and blank lines.
      const held = lines.slice(a - 1, b).map(x => x.trim()).filter(Boolean);
      if (JSON.stringify(held) !== JSON.stringify(r.lines_held)) { errs.push(`tools/quote_scan_readings.json: ${file} lines ${r.lines} hold more or other than the declared lines`); continue; }
      lines.fill("", a - 1, b); continue;
    }
    // A reading that joins lines is padded with blank lines, so the lines below it keep their numbers.
    const read = seg.replace(r.scan, r.reads).split("\n");
    while (read.length < b - a + 1) read.push("");
    lines.splice(a - 1, b - a + 1, ...read);
  }
  return lines.join("\n");
}
function checkQuotes(m) {
  const groups = (m.card ?? m.council)?.sources ?? {};
  const files = [...new Set(Object.values(groups).flat().map(s => s.file).filter(Boolean))];
  if (!files.length) return;
  const prose = [m.longDescription, ...proseOf(m.card ?? {}), ...proseOf({ ...(m.council ?? {}), sources: undefined }), ...(m.people ?? []).map(p => p.part), ...(m.documentedStories ?? []).filter(s => s?.quotationOriginals).map(s => s.text)].filter(x => typeof x === "string");
  const pending = [];
  for (const para of prose.flatMap(t => t.split("\n"))) {
    if ((para.match(/"/g) ?? []).length % 2) { errs.push(`${m.id}: unbalanced quotation marks in "${para.slice(0, 60)}"`); continue; }
    for (const q of para.matchAll(/"([^"]+)"/g)) {
      const rk = `${m.id}\u0000${q[1]}`;
      if (renderings.has(rk)) { renderings.set(rk, true); continue; }
      for (const piece of q[1].split(/\.\.\.|…/)) {
        const f = fold(piece);
        if (f.length >= 8) pending.push({ piece, f });
      }
    }
  }
  if (!skipQuotes) quoteJobs.push({ id: m.id, files, left: pending });
}
// Each Library file is read and folded once for the whole census, one file at a time (the files are large).
const quoteJobs = [];
function finishQuotes() {
  const byFile = new Map();
  quoteJobs.forEach(j => j.files.forEach(f => { if (!byFile.has(f)) byFile.set(f, []); byFile.get(f).push(j); }));
  for (const [file, jobs] of byFile) {
    if (!existsSync(file) || !jobs.some(j => j.left.length)) continue;
    // Only an XML edition has markup to remove; a plain-text scan may hold a stray "<" that is not a tag.
    // A page-break anchor can fall inside a word, so the markup is removed both as a space and as nothing.
    // A quotation may stand in the text proper (an editor's footnote not counted) or in a footnote the brief quotes.
    // In a plain-text scan, a page or section number can fall inside a quoted sentence, and a word can be broken
    // across lines with a hyphen; neither is part of the words.
    const raw = withReadings(file, readFileSync(file, "utf8"));
    const xml = file.endsWith(".xml");
    const variants = xml
      ? [() => fold(raw.replace(/<[^>]+>/g, " ")), () => fold(raw.replace(/<[^>]+>/g, "")), () => fold(raw.replace(/<note[\s\S]*?<\/note>/g, " ").replace(/<[^>]+>/g, " "))]
      : [() => fold(raw), () => fold(raw).replace(/\b\d+ /g, ""), () => fold(raw.replace(/-[ \t]*\r?\n\s*/g, ""))];
    for (const make of variants) {
      if (!jobs.some(j => j.left.length)) break;
      const held = make();
      jobs.forEach(j => { j.left = j.left.filter(q => !held.includes(q.f)); });
    }
  }
  if (!skipQuotes) for (const [k, used] of renderings) if (!used) errs.push(`tools/quote_renderings.json: "${k.split("\u0000")[1].slice(0, 60)}" no longer stands in ${k.split("\u0000")[0]}`);
  quoteJobs.forEach(j => j.left.forEach(q => errs.push(`${j.id}: quotation not found verbatim in the files it cites: "${q.piece.trim().slice(0, 90)}"`)));
}
(d.movements ?? []).forEach(m => {
  if (isPerson(m)) {
    if (!("toldWithin" in m)) errs.push(`${m.id}: a person entry needs toldWithin (a movement ID, or null)`);
    else if (m.toldWithin !== null) {
      const home = byId.get(m.toldWithin);
      if (!home) errs.push(`${m.id}: toldWithin ${m.toldWithin} is not a movement`);
      else if (isPerson(home) || isCouncil(home)) errs.push(`${m.id}: toldWithin ${m.toldWithin} is a ${isPerson(home) ? "person" : "major council"}, not a movement`);
      else if (!(home.people ?? []).some(p => p.person === m.id)) errs.push(`${m.id}: missing from the people list of ${m.toldWithin}`);
    }
    if (m.people !== undefined) errs.push(`${m.id}: a person entry has no people list`);
    if (typeof m.major !== "boolean") errs.push(`${m.id}: a person entry needs major, true or false`);
    if (!Number.isInteger(m.activeYear)) errs.push(`${m.id}: a person entry needs activeYear, one whole year`);
  } else {
    if ("toldWithin" in m) errs.push(`${m.id}: toldWithin is only for a person entry`);
    if ("major" in m || "activeYear" in m) errs.push(`${m.id}: major and activeYear are only for a person entry`);
    if (!Array.isArray(m.people)) errs.push(`${m.id}: people must be a list (empty when it names no one)`);
    else if (!m.people.length && (typeof m.peopleNote !== "string" || !m.peopleNote.trim())) errs.push(`${m.id}: names no one, so it needs peopleNote, one plain sentence saying why`);
    else if (m.people.length && m.peopleNote !== undefined) errs.push(`${m.id}: peopleNote is only for a movement that names no one`);
  }
  if (isPerson(m) && m.peopleNote !== undefined) errs.push(`${m.id}: a person entry has no peopleNote`);
  if (m.card !== undefined) checkCard(m);
  checkEntryLayout(m);
  checkBriefParts(m);
  checkBriefTitle(m);
  checkModernWorks(m);
  (m.documentedStories ?? []).forEach((s, i) => {
    if (!STORY_VERIFICATION.includes(s?.verification)) errs.push(`${m.id}: documentedStories[${i}].verification must be one of: ${STORY_VERIFICATION.map(v => `"${v}"`).join(", ")}`);
  });
  if (isCouncil(m) || m.council !== undefined) checkCouncil(m);
  else (m.documentedStories ?? []).forEach((s, i) => {
    if (s?.quotationOriginals !== undefined) checkQuotationOriginals(m, s.quotationOriginals, s.text, { sources: Array.isArray(s.sources) ? s.sources : [], briefSources: m.briefSources ?? [] }, p => `${m.id}: documentedStories[${i}].${p}`);
  });
  if (isPerson(m) || isCouncil(m)) checkQuotes(m);
  if (!REVIEW.has(m.reviewStatus)) errs.push(`${m.id}: reviewStatus must be "AI-checked", "partner-contributed" or "scholar-reviewed"`);
  if (m.livingEvidence?.descentConfidence !== undefined) {
    if (!CONFIDENCE.has(m.livingEvidence.descentConfidence)) errs.push(`${m.id}: livingEvidence.descentConfidence must be one of the five formation_confidence levels`);
    if (m.living !== true) errs.push(`${m.id}: livingEvidence.descentConfidence grades a living tradition, but living is not true`);
    if (typeof m.livingEvidence.basis !== "string" || !m.livingEvidence.basis.trim()) errs.push(`${m.id}: livingEvidence.descentConfidence needs livingEvidence.basis, what the grade rests on`);
  }
  // The living mark (Decision-Log 2026-11-10, "What 'living' means"): every living tradition says what
  // the mark rests on, and either names the entries that carry it today or holds its own graded evidence.
  if (m.living === true && !isPerson(m)) {
    const ev = m.livingEvidence;
    if (typeof ev?.basis !== "string" || !ev.basis.trim()) errs.push(`${m.id}: living, so it needs livingEvidence.basis, what the mark rests on`);
    else if (ev.carrier === undefined && !/^(CD|CR|none)\b/.test(ev.grade ?? "")) errs.push(`${m.id}: living, so livingEvidence needs a carrier or its own grade (CD, CR or none)`);
  }
  if (m.livingEvidence?.carrier !== undefined) {
    const carrier = m.livingEvidence.carrier;
    if (!Array.isArray(carrier) || !carrier.length) errs.push(`${m.id}: livingEvidence.carrier must be a list of movement IDs`);
    else carrier.forEach(id => {
      const c = byId.get(id);
      if (!c || isPerson(c)) errs.push(`${m.id}: livingEvidence.carrier ${id} is not a movement`);
      else if (id === m.id) errs.push(`${m.id}: livingEvidence.carrier names the entry itself`);
      else if (c.living !== true) errs.push(`${m.id}: livingEvidence.carrier ${id} is not living`);
      else if (c.livingEvidence?.carrier !== undefined) errs.push(`${m.id}: livingEvidence.carrier ${id} is carried by another entry; name the entry that holds the evidence`);
    });
    if (m.living !== true) errs.push(`${m.id}: livingEvidence.carrier is only for a living tradition`);
  }
  const seen = new Set();
  let last = -Infinity;
  (Array.isArray(m.people) ? m.people : []).forEach((p, j) => {
    const pt = `${m.id} people[${j}]`;
    if (isCouncil(m)) {
      // A major council's people are its Who click: a person entry with the part played, or a named line with a verdict.
      const keys = Object.keys(p);
      if (p.person !== undefined) {
        if (!isPerson(byId.get(p.person))) errs.push(`${pt}: ${p.person} is not a person entry`);
        if (keys.some(k => !["person", "part"].includes(k))) errs.push(`${pt}: a person entry is named by its ID and the part played`);
      } else {
        if (keys.some(k => !["name", "verdict", "part"].includes(k))) errs.push(`${pt}: a named person has name, verdict and part, nothing else`);
        if (!plain(p.name)) errs.push(`${pt}: a named person needs a name`);
        if (!COUNCIL_VERDICTS.has(p.verdict)) errs.push(`${pt}: verdict must be one of ${[...COUNCIL_VERDICTS].join(", ")}`);
        const twin = [...byId.values()].find(w => isPerson(w) && plain(p.name) && w.name === p.name);
        if (twin) errs.push(`${pt}: ${p.name} has the person entry ${twin.id}; list the entry`);
      }
      if (!plain(p.part)) errs.push(`${pt}: part must say what part this person played`);
      const key = p.person ?? p.name;
      if (seen.has(key)) errs.push(`${pt}: ${key} is listed twice`);
      seen.add(key);
      return;
    }
    if (p.person !== undefined) {
      const who = byId.get(p.person);
      if (!isPerson(who)) errs.push(`${pt}: ${p.person} is not a person entry`);
      else if (who.toldWithin !== m.id) errs.push(`${pt}: ${p.person} is told within ${who.toldWithin}, not here`);
      if (Object.keys(p).length !== 1) errs.push(`${pt}: a person entry is named by its ID alone`);
    } else {
      if (typeof p.name !== "string" || !p.name.trim()) errs.push(`${pt}: a named voice needs a name`);
      if (!Number.isInteger(p.year)) errs.push(`${pt}: a named voice needs a whole-number year`);
      const line = (m.voices ?? [])[p.voice];
      if (typeof line !== "string") errs.push(`${pt}: voice must be the index of a line in voices`);
      else if (p.name && !line.includes(p.name)) errs.push(`${pt}: "${p.name}" is not named in voices[${p.voice}]`);
      if ((p.held === undefined) === (p.source === undefined)) errs.push(`${pt}: a named voice needs held (a Library row of their words) or source (a quote of their words), one of the two`);
      if (p.held !== undefined) {
        const author = shelfAuthor(m.id, p.held);
        if (author === undefined) errs.push(`${pt}: held ${p.held} is not a row on the ${m.id} Library shelf`);
        else if (!p.author || author !== p.author) errs.push(`${pt}: held row ${p.held} is by ${author}, not by the voice's author ${p.author}`);
      }
      const twin = (m.people ?? []).map(q => q.person && byId.get(q.person)).filter(Boolean)
        .find(w => p.name && [w.shortName, w.name].some(n => n && new RegExp(`(^|\\W)${n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(\\W|$)`).test(p.name)));
      if (twin) errs.push(`${pt}: ${p.name} is already in this row as the person entry ${twin.id}`);
      if (p.source !== undefined) {
        const s = p.source;
        if (!s.work || !s.file || !s.lines || !s.quote) errs.push(`${pt}: source needs work, file, lines and quote`);
        else {
          const lines = s.file.startsWith("cic/texts/") ? textLines(s.file) : null;
          const r = /^(\d+)(?:-(\d+))?$/.exec(String(s.lines));
          if (!lines || !r) errs.push(`${pt}: source ${s.file} lines ${s.lines} not found under cic/texts/`);
          else if (!standsIn(lines.slice(+r[1] - 1, +(r[2] ?? r[1])), s.quote)) errs.push(`${pt}: quote not found verbatim in ${s.file} lines ${s.lines}`);
        }
      }
    }
    const key = p.person ?? p.name;
    if (seen.has(key)) errs.push(`${pt}: ${key} is listed twice`);
    seen.add(key);
    const y = yearOf(p);
    if (typeof y === "number") { if (y < last) errs.push(`${pt}: the people list is not in date order`); last = y; }
  });
});
finishQuotes();
(d.edges ?? []).forEach((e, i) => {
  if (e.concerns === undefined) return;
  const tag = `edge[${i}] ${e.id}`;
  const who = byId.get(e.concerns);
  if (typeof e.concerns !== "string" || !isPerson(who)) { errs.push(`${tag}: concerns ${e.concerns} is not a person entry`); return; }
  const names = [who.shortName, who.name].filter(Boolean);
  const texts = [e.note ?? "", ...(e.sources ?? []).map(s => s.quote ?? "")];
  if (!names.some(n => texts.some(t => t.includes(n)))) errs.push(`${tag}: concerns ${e.concerns}, but neither its note nor a source quote names ${names.join(" or ")}`);
});

// --- era cards (Stage Two Kit, section 1; Brief-Kit/kinds/era.md): the card's own fields, on the era ---
const ERA_KEYS = ["no", "num", "title", "academicName", "dates", "keyEvents", "tag", "stepStatus", "ground", "groundDark", "rec", "chooserTint", "shortDescription", "longDescription", "briefSources", "timeline", "uncertain", "modernWorks", "quotationOriginals"];
eraCards.forEach(e => {
  const at = p => `era ${e.num}: ${p}`;
  Object.keys(e).filter(k => !ERA_KEYS.includes(k)).forEach(k => errs.push(`${at(k)} is not allowed (allowed: ${ERA_KEYS.join(", ")})`));
  if (e.longDescription !== undefined && !plain(e.longDescription)) errs.push(`${at("longDescription")} must be a non-empty string`);
  checkCardLayout(e, at);
  checkModernWorks({ id: `era ${e.num}`, modernWorks: e.modernWorks });
  if (e.quotationOriginals !== undefined) checkQuotationOriginals(e, e.quotationOriginals, e.longDescription, { briefSources: e.briefSources ?? [] }, at);
});

// --- river cards: a river's whole-river card, stored at the top level of the census ---
// The page builds the rest of the card (the direct line, how it began, every tradition and person on the lane, the
// links across it) from the census and its RIVER_ORIGINS record. The title is the page's name for the river (its FAM list).
const RIVER_CARD_KEYS = ["id", "lane", "title", "dates", "datesNote", "shortDescription", "timeline", "influential", "legacy", "uncertain", "briefSources", "modernWorks"];
const INFLUENCE_KEYS = ["id", "years", "why", "reference"];
function checkRiverCards(html) {
  if (d.riverCards === undefined) return;
  if (!Array.isArray(d.riverCards)) { errs.push("riverCards: must be a list"); return; }
  const byId = new Map((d.movements ?? []).map(m => [m.id, m]));
  const lanes = new Set((d.movements ?? []).filter(m => !m.kind).map(m => m.laneOrder));
  const names = new Map();
  if (html !== null) {
    const from = html.indexOf("const FAM=[");
    const fam = from < 0 ? "" : html.slice(from, html.indexOf("];", from));
    for (const m of fam.matchAll(/\{k:\s*([\d.]+)\s*,\s*name:\s*"([^"]*)"/g)) names.set(Number(m[1]), m[2]);
    if (!names.size) errs.push("river cards: the page has no FAM list of river names");
  }
  const ids = new Set();
  d.riverCards.forEach((c, i) => {
    if (!isObj(c)) { errs.push(`riverCards[${i}] must be an object`); return; }
    const at = p => `riverCards[${i}] ${c.id ?? "?"}: ${p}`;
    Object.keys(c).filter(k => !RIVER_CARD_KEYS.includes(k)).forEach(k => errs.push(`${at(k)} is not allowed (allowed: ${RIVER_CARD_KEYS.join(", ")})`));
    for (const k of ["id", "lane", "title", "dates", "shortDescription", "timeline", "influential"]) if (c[k] === undefined) errs.push(`${at(k)} is missing`);
    for (const k of ["id", "title", "dates", "datesNote"]) if (c[k] !== undefined && !plain(c[k])) errs.push(`${at(k)} must be a non-empty string`);
    if (plain(c.id)) {
      if (!/^river-[a-z0-9]+(-[a-z0-9]+)*$/.test(c.id)) errs.push(`${at("id")} must be "river-" and a slug`);
      if (ids.has(c.id)) errs.push(`${at("id")} is used twice`);
      ids.add(c.id);
    }
    if (c.lane !== undefined) {
      if (typeof c.lane !== "number" || !lanes.has(c.lane)) errs.push(`${at("lane")} must be the lane of a church body in the census`);
      else if (html !== null && !names.has(c.lane)) errs.push(`${at("lane")} ${c.lane} has no river name on the page`);
      else if (html !== null && plain(c.title) && c.title !== names.get(c.lane)) errs.push(`${at("title")} "${c.title}" must be the page's name for the river, "${names.get(c.lane)}"`);
    }
    for (const k of ["legacy", "uncertain"])
      if (c[k] !== undefined && (!Array.isArray(c[k]) || c[k].some(x => !plain(x)))) errs.push(`${at(k)} must be a list of non-empty strings`);
    checkCardLayout(c, at);
    checkModernWorks({ id: `riverCards[${i}] ${c.id ?? "?"}`, modernWorks: c.modernWorks });
    if (c.influential === undefined) return;
    if (!isObj(c.influential)) { errs.push(`${at("influential")} must be an object`); return; }
    Object.keys(c.influential).filter(k => !["traditions", "people"].includes(k)).forEach(k => errs.push(`${at(`influential.${k}`)} is not allowed (allowed: traditions, people)`));
    const linked = new Set();
    for (const e of d.edges ?? []) {
      if (byId.get(e.from)?.laneOrder === c.lane && !byId.get(e.from)?.kind) linked.add(e.to);
      if (byId.get(e.to)?.laneOrder === c.lane && !byId.get(e.to)?.kind) linked.add(e.from);
    }
    for (const [list, label] of [["traditions", "a movement on this lane or one linked to it, not a person"], ["people", "a person entry"]]) {
      const rows = c.influential[list];
      if (rows === undefined) { errs.push(`${at(`influential.${list}`)} is missing`); continue; }
      if (!Array.isArray(rows)) { errs.push(`${at(`influential.${list}`)} must be a list`); continue; }
      rows.forEach((r, j) => {
        const q = `influential.${list}[${j}]`;
        if (!isObj(r)) { errs.push(`${at(q)} must be an object`); return; }
        Object.keys(r).filter(k => !INFLUENCE_KEYS.includes(k)).forEach(k => errs.push(`${at(`${q}.${k}`)} is not allowed (allowed: ${INFLUENCE_KEYS.join(", ")})`));
        for (const k of INFLUENCE_KEYS) if (!plain(r[k])) errs.push(`${at(`${q}.${k}`)} must be a non-empty string`);
        if (!plain(r.id)) return;
        const m = byId.get(r.id);
        const ok = list === "people" ? isPerson(m) : m && !isPerson(m) && (m.laneOrder === c.lane || linked.has(m.id));
        if (!ok) errs.push(`${at(`${q}.id`)} ${r.id} must be ${label}`);
      });
    }
  });
}
checkRiverCards(atlasPath ? readFileSync(atlasPath, "utf8") : null);

// --- retired links and movements: never reused, replacements resolve ---
const retiredLinkIds = new Set();
(d.retiredLinks ?? []).forEach((r, i) => {
  if (!r.id || !r.date || !r.reason) errs.push(`retiredLinks[${i}]: needs id, date and reason`);
  if (edgeIds.has(r.id)) errs.push(`retiredLinks[${i}]: ${r.id} is retired but still in use`);
  if (retiredLinkIds.has(r.id)) errs.push(`retiredLinks[${i}]: duplicate ${r.id}`);
  retiredLinkIds.add(r.id);
  if (r.replacedBy && !edgeIds.has(r.replacedBy)) errs.push(`retiredLinks[${i}]: replacedBy ${r.replacedBy} is not a current link`);
});
const retiredMovementIds = new Set();
(d.retiredMovements ?? []).forEach((r, i) => {
  if (!r.id || !r.date || !r.reason) errs.push(`retiredMovements[${i}]: needs id, date and reason`);
  if (byId.has(r.id)) errs.push(`retiredMovements[${i}]: ${r.id} is retired but still in use`);
  retiredMovementIds.add(r.id);
  if (r.redirectTo && !byId.has(r.redirectTo)) errs.push(`retiredMovements[${i}]: redirectTo ${r.redirectTo} is not a current movement`);
  if (!r.redirectTo && !r.name) errs.push(`retiredMovements[${i}]: ${r.id} keeps its own retired page, which needs the movement's name`);
});

// --- release and identifier promise ---
if (!d.meta?.release?.number || !/^\d{4}-\d{2}-\d{2}$/.test(d.meta?.release?.date ?? "")) errs.push("meta.release: needs number and date (YYYY-MM-DD)");
if (!d.meta?.identifiers) errs.push("meta.identifiers: the permanence statement is missing");
// The credit line is the release number and date written out, so it can never name another release.
if (d.meta?.release?.number && /^\d{4}-\d{2}-\d{2}$/.test(d.meta.release.date ?? "")) {
  const longDate = new Intl.DateTimeFormat("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" }).format(new Date(`${d.meta.release.date}T00:00:00Z`));
  const expectedCredit = `From the Church Family Tree by Faithways Studio, Inc., release ${d.meta.release.number} (${longDate}), CC BY-NC 4.0.`;
  if (d.meta.license?.credit !== expectedCredit) errs.push(`meta.license.credit must read exactly: ${expectedCredit}`);
}

// --- permanence against a base version: nothing published disappears unretired ---
if (basePath) {
  let base = null;
  try { base = JSON.parse(readFileSync(basePath, "utf8")); } catch (e) { errs.push(`--base: cannot read ${basePath}: ${e.message}`); }
  if (base) {
    for (const e of base.edges ?? []) if (e.id && !edgeIds.has(e.id) && !retiredLinkIds.has(e.id)) errs.push(`link ${e.id} was published and is gone without a retiredLinks entry`);
    for (const m of base.movements ?? []) if (!byId.has(m.id) && !retiredMovementIds.has(m.id)) errs.push(`movement ${m.id} was published and is gone without a retiredMovements entry`);
    for (const r of base.retiredLinks ?? []) if (!retiredLinkIds.has(r.id)) errs.push(`retired link ${r.id} dropped from retiredLinks`);
    // The whole file is published, so any change to it is a new release: a higher number and a date that does not go back.
    const published = o => JSON.stringify({ ...o, meta: { ...o.meta, release: undefined, license: { ...o.meta?.license, credit: undefined } } });
    const bn = base.meta?.release?.number, bd = base.meta?.release?.date;
    const cn = d.meta?.release?.number, cd = d.meta?.release?.date;
    if (bn && cn) {
      if (cn < bn) errs.push(`meta.release.number ${cn} is lower than the published ${bn}`);
      else if (cn === bn && (cd !== bd || published(base) !== published(d)))
        errs.push(`the census changed but meta.release.number is still ${bn}; every change to a published field needs a new release number and date`);
      else if (cn > bn && cd < bd) errs.push(`meta.release.date ${cd} is earlier than the published release ${bn} (${bd})`);
    }
  }
}

// --- continuesAs: pairs exist, adjacent-era, successor starts no earlier than predecessor ---
(d.movements ?? []).forEach(m => {
  if (!m.continuesAs) return;
  const s = byId.get(m.continuesAs);
  if (!s) { errs.push(`${m.id}: continuesAs unknown id ${m.continuesAs}`); return; }
  const gap = s.era - m.era;
  if (gap < 0 || gap > 1) errs.push(`${m.id} -> ${s.id}: continuesAs spans era ${m.era}->${s.era} (must be same or adjacent)`);
  if (typeof s.start === "number" && typeof m.start === "number" && s.start < m.start)
    warn.push(`${m.id} -> ${s.id}: successor starts before predecessor`);
});

// --- meta consistency: counts must match the movements array (caught stale at the Era 5 survey, 2026-08-02) ---
if (d.meta) {
  const n = (d.movements ?? []).length;
  if (d.meta.totalEntries !== n) errs.push(`meta.totalEntries ${d.meta.totalEntries} != ${n} movements`);
  const live = (d.movements ?? []).filter(m => m.status === "Built & Live").length;
  if (d.meta.liveCount !== undefined && d.meta.liveCount !== live) errs.push(`meta.liveCount ${d.meta.liveCount} != ${live} Built & Live`);
  if (d.meta.statusCounts) {
    const sc = {};
    for (const m of d.movements ?? []) sc[m.status] = (sc[m.status] || 0) + 1;
    for (const [k, v] of Object.entries(d.meta.statusCounts))
      if (sc[k] !== v) errs.push(`meta.statusCounts["${k}"] ${v} != actual ${sc[k] ?? 0}`);
    for (const k of Object.keys(sc))
      if (!(k in d.meta.statusCounts)) errs.push(`meta.statusCounts missing status "${k}" (actual ${sc[k]})`);
  }
}

// --- place labels: drawn only from the entry's own region text ---
function checkPlaceLabel(label, entry) {
  if (typeof entry.region !== "string" || !entry.region.trim()) { errs.push(`${label}: missing region`); return; }
  const p = entry.placeLabel;
  if (typeof p !== "string" || !p.trim()) { errs.push(`${label}: missing placeLabel`); return; }
  const parts = p.replace(/ and beyond$/, "").split(" · ");
  if (parts.length > 2) errs.push(`${label}: placeLabel names more than two places`);
  let from = 0;
  for (const part of parts) {
    const at = entry.region.indexOf(part, from);
    if (!part.trim() || at < 0) errs.push(`${label}: placeLabel "${part}" is not in its region text`);
    else from = at + part.length;
  }
  for (const [place, words] of Object.entries(entry.placeQualifiers ?? {})) {
    if (!parts.includes(place)) errs.push(`${label}: place qualifier for "${place}", which is not on the place label`);
    if (typeof words !== "string" || !words.trim()) errs.push(`${label}: empty place qualifier for "${place}"`);
  }
  if (!Array.isArray(entry.modernCountries)) { errs.push(`${label}: modernCountries missing (an empty list when no country applies)`); return; }
  for (const c of entry.modernCountries) {
    if (!c || typeof c.country !== "string" || !c.country.trim()) errs.push(`${label}: a modern country has no name`);
    if (!/^Q\d+$/.test(c?.countryId ?? "")) errs.push(`${label}: modern country "${c?.country}" has no Wikidata ID`);
    if (!/^Q\d+$/.test(c?.placeId ?? "")) errs.push(`${label}: modern country "${c?.country}" has no source place ID`);
    if (!parts.includes(c?.place)) errs.push(`${label}: modern country "${c?.country}" comes from "${c?.place}", which is not on the place label`);
  }
}
// --- story cards: reader text only, never an identifier or a builder's note ---
// A story card shows its title, teaser, text, caveat and "How it connects" line to visitors.
// None of them may carry a census or story id; a tradition is named by its name. The
// "How it connects" line also may not talk about the data: records, entries, rows, lanes,
// placement or what a record does or does not name.
const STORY_TEXT_FIELDS = ["title", "teaser", "text", "caveat", "relationsSummary"];
const STORY_BUILDER = [
  /\b(that|this|its|whose|neither|either|each|both|these|those|movement|own|no) records?\b/i,
  /\brecords? (sits?|begins?|starts?|ends?|stops?|opens?|names?|mentions?|describes?|notes?|says?|lists?|records?|traces?|credits?)\b/i,
  /\b(entry|entries|row|rows|lane|lanes|census|slug|drafted|coverage|story marker)\b/i,
  /\bplaced (at|here|with|on)\b/i,
  /\b(the|this|in the) file\b/i,
  /\brecorded (on|in) (this|the) map\b/i,
  /\bmap exists\b/i,
  ...INTERNAL_NOTE,
];
function checkStoryText(stories) {
  const ids = new Set([
    ...(d.movements ?? []).map(m => m.id),
    ...(d.retiredMovements ?? []).map(m => m.id),
    ...(d.edges ?? []).map(e => e.id),
    ...stories.map(s => s.id),
    ...(d.retiredStories ?? []).map(r => r?.id),
  ].filter(Boolean));
  for (const s of stories) {
    for (const f of STORY_TEXT_FIELDS) {
      const t = s[f];
      if (typeof t !== "string") continue;
      for (const tok of t.match(/[a-z0-9]+(?:-{1,2}[a-z0-9]+)*/g) ?? [])
        if (ids.has(tok) || tok.includes("--")) errs.push(`story ${s.id}: ${f} shows the id "${tok}"; name it in words`);
    }
    const r = s.relationsSummary;
    if (typeof r === "string")
      STORY_BUILDER.forEach(rx => { if (rx.test(r)) errs.push(`story ${s.id}: relationsSummary carries a builder's note (${rx})`); });
  }
}

(d.movements ?? []).forEach(m => checkPlaceLabel(m.id, m));

// --- gap stories: the map's book icons, told within no tradition's card ---
// The census holds them in `stories`; the map page's own copy must match them exactly. A story's id is
// its own and permanent, in a list apart from the movements' ids (one person's id may also name a story).
const STORY_SOURCE_TYPES = new Set(["primary", "reference"]);
function checkStories() {
  if (!Array.isArray(d.stories) || d.stories.length === 0) { errs.push("stories: missing or empty"); return; }
  const lanes = new Set((d.movements ?? []).map(m => m.laneOrder));
  const seen = new Set();
  d.stories.forEach((s, i) => {
    const at = p => `story ${s?.id ?? `#${i}`}: ${p}`;
    if (!s || typeof s !== "object") { errs.push(`stories[${i}] must be an object`); return; }
    if (typeof s.id !== "string" || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(s.id)) errs.push(at("id must be a lower-case slug"));
    else if (seen.has(s.id)) errs.push(at("duplicate story id"));
    seen.add(s.id);
    for (const f of ["title", "region", "teaser", "text", "caveat", "relationsSummary"])
      if (typeof s[f] !== "string" || !s[f].trim()) errs.push(at(`missing ${f}`));
    if (!Number.isInteger(s.year)) errs.push(at("year must be a whole number"));
    if (!lanes.has(s.laneOrder)) errs.push(at(`laneOrder ${s.laneOrder} is not a river`));
    if (!CONFIDENCE.has(s.confidence)) errs.push(at("confidence must be on the five-level scale"));
    if (!Array.isArray(s.sources) || !s.sources.length) errs.push(at("needs at least one source"));
    (s.sources ?? []).forEach((src, j) => {
      if (!src || typeof src.work !== "string" || !src.work.trim()) errs.push(at(`source ${j} has no work`));
      if (!STORY_SOURCE_TYPES.has(src?.type)) errs.push(at(`source ${j} type must be primary or reference`));
      if (typeof src?.note !== "string" || !src.note.trim()) errs.push(at(`source ${j} has no note`));
    });
    if (!Array.isArray(s.relatedIds) || !s.relatedIds.length) errs.push(at("relatedIds must name at least one entry"));
    (s.relatedIds ?? []).forEach(r => { if (!byId.has(r)) errs.push(at(`relatedIds names "${r}", which is not an entry`)); });
    checkPlaceLabel(`story ${s.id}`, s);
  });
  checkStoryText(d.stories);
}
checkStories();

// --- retired stories: a replaced story's id is never reused, and its replacement resolves ---
// replacedBy names the tradition (an entry's id) and the new story (the title of an item in its documentedStories).
const retiredStoryIds = new Set();
const heldStoryIds = new Set((d.stories ?? []).map(s => s?.id));
(d.retiredStories ?? []).forEach((r, i) => {
  if (!r?.id || !r.date || !r.reason || !r.replacedBy) errs.push(`retiredStories[${i}]: needs id, date, reason and replacedBy`);
  if (!r?.id) return;
  if (heldStoryIds.has(r.id)) errs.push(`retiredStories[${i}]: ${r.id} is retired but still in use`);
  if (retiredStoryIds.has(r.id)) errs.push(`retiredStories[${i}]: duplicate ${r.id}`);
  retiredStoryIds.add(r.id);
  const by = r.replacedBy;
  if (!by) return;
  const home = byId.get(by.tradition);
  if (!home) errs.push(`retiredStories[${i}]: replacedBy.tradition ${by.tradition} is not a current entry`);
  else if (!(home.documentedStories ?? []).some(s => s?.title === by.story))
    errs.push(`retiredStories[${i}]: replacedBy.story "${by.story}" is not a story in ${by.tradition}`);
});
if (basePath) {
  let base = null;
  try { base = JSON.parse(readFileSync(basePath, "utf8")); } catch (e) { base = null; }
  for (const s of base?.stories ?? []) if (!heldStoryIds.has(s.id) && !retiredStoryIds.has(s.id)) errs.push(`story ${s.id} was published and is gone without a retiredStories entry`);
  for (const r of base?.retiredStories ?? []) {
    if (!retiredStoryIds.has(r.id)) errs.push(`retired story ${r.id} dropped from retiredStories`);
    if (heldStoryIds.has(r.id)) errs.push(`retired story ${r.id} is reused for a new story`);
  }
}
if (atlasPath) {
  const html = readFileSync(atlasPath, "utf8");
  const at = html.indexOf('"stories":', html.indexOf("const DATA"));
  const open = html.indexOf("[", at);
  let depth = 0, end = open;
  for (; end < html.length; end++) { if (html[end] === "[") depth++; else if (html[end] === "]" && --depth === 0) break; }
  const pageStories = JSON.parse(html.slice(open, end + 1));
  if (JSON.stringify(pageStories) !== JSON.stringify(d.stories ?? []))
    errs.push("stories: the map page's copy differs from the census; run python -m engine.m6.cli atlas-sync");
  checkRiverOrigins(html);
}

// --- river origins: where each river leaves its parent ---
// A river's first movements are all its church bodies tied at its earliest start. Its parent is
// the river of the strongest descent link into them: "gave rise to" or "continued as" (lineage)
// before "broke with" (a break, counted only from a movement that started earlier); then a major
// link before a minor one; then higher confidence; then the parent's earlier start, its id, and
// the link's id. "influenced" and other links never decide it. With no such link the page's
// record declares the parent, with its reason and source. The record must match this rule.
function riverOriginLink(lane, bodies) {
  const members = bodies.filter(m => m.laneOrder === lane);
  const first = Math.min(...members.map(m => m.start));
  const genesis = new Set(members.filter(m => m.start === first).map(m => m.id));
  const body = new Map(bodies.map(m => [m.id, m]));
  const conf = [...CONFIDENCE];
  const found = [];
  for (const e of d.edges ?? []) {
    let other = null, rank = null;
    if ((e.type === "gave rise to" || e.type === "continued as") && genesis.has(e.to)) { other = e.from; rank = 0; }
    else if (e.type === "broke with" && (genesis.has(e.to) || genesis.has(e.from))) { other = genesis.has(e.to) ? e.from : e.to; rank = 1; }
    const o = body.get(other);
    if (!o || o.laneOrder === lane || (rank === 1 && o.start >= first)) continue;
    const major = MAJOR_BY_TYPE.has(e.type) || !!e.outcome ? 0 : 1;
    found.push({ e, o, key: [rank, major, conf.indexOf(e.confidence), o.start] });
  }
  found.sort((x, y) => {
    for (let i = 0; i < x.key.length; i++) if (x.key[i] !== y.key[i]) return x.key[i] - y.key[i];
    return x.o.id < y.o.id ? -1 : x.o.id > y.o.id ? 1 : x.e.id < y.e.id ? -1 : x.e.id > y.e.id ? 1 : 0;
  });
  return found[0] ?? null;
}
function checkRiverOrigins(html) {
  const at = html.indexOf("const RIVER_ORIGINS = ");
  if (at < 0) { errs.push("river origins: the page has no RIVER_ORIGINS record"); return; }
  const start = at + "const RIVER_ORIGINS = ".length;
  let record;
  try { record = JSON.parse(html.slice(start, html.indexOf("\n;\n", start))); }
  catch (e) { errs.push(`river origins: RIVER_ORIGINS does not parse: ${e.message}`); return; }
  const bodies = (d.movements ?? []).filter(m => !m.kind);
  const lanes = [...new Set(bodies.map(m => m.laneOrder))].sort((a, b) => a - b);
  const byLane = new Map();
  for (const o of record) {
    const rt = `river origin ${o.lane}`;
    if (byLane.has(o.lane)) errs.push(`${rt}: listed twice`);
    byLane.set(o.lane, o);
    if (!lanes.includes(o.lane)) errs.push(`${rt}: no river has this lane`);
  }
  for (const lane of lanes) {
    const o = byLane.get(lane), rt = `river origin ${lane}`;
    if (!o) { errs.push(`${rt}: the record has no entry for this river`); continue; }
    if (lane === 0) {
      if (o.basis !== "origin" || o.parent !== null) errs.push(`${rt}: the origin trunk has basis "origin" and parent null`);
      continue;
    }
    const pick = riverOriginLink(lane, bodies);
    if (pick) {
      if (o.basis !== "lineage" || o.link !== pick.e.id || o.parent !== pick.o.laneOrder)
        errs.push(`${rt}: the strongest descent link is ${pick.e.id} (${pick.e.type}, from river ${pick.o.laneOrder}); the record must say basis "lineage", link ${pick.e.id}, parent ${pick.o.laneOrder}`);
      continue;
    }
    if (o.basis !== "declared") { errs.push(`${rt}: no descent link reaches this river's first movements, so its parent must be declared`); continue; }
    if (!lanes.includes(o.parent)) errs.push(`${rt}: parent ${o.parent} is not a river`);
    if (typeof o.reason !== "string" || !o.reason.trim()) errs.push(`${rt}: a declared parent needs its reason`);
    if (!CONFIDENCE.has(o.confidence)) errs.push(`${rt}: a declared parent needs a confidence on the five-level scale`);
    if (!Array.isArray(o.sources) || !o.sources.length) errs.push(`${rt}: a declared parent needs a source`);
    (o.sources ?? []).forEach((s, j) => {
      const st = `${rt} source[${j}]`;
      if (!SOURCE_KINDS.has(s.kind)) errs.push(`${st}: kind must be primary or secondary`);
      if (!s.work) errs.push(`${st}: no work`);
      if (s.kind === "primary") for (const k of ["file", "lines", "locus", "quote"]) if (!s[k]) errs.push(`${st}: primary source missing ${k}`);
      if (s.file || s.lines || s.quote) {
        if (!s.file || !s.lines || !s.quote) errs.push(`${st}: file, lines and quote go together`);
        else checkHeldQuote(st, s);
      }
    });
  }
  for (const lane of lanes) {
    const seen = new Set();
    let k = lane;
    while (k !== 0 && byLane.get(k) && !seen.has(k)) { seen.add(k); k = byLane.get(k).parent; }
    if (k !== 0 && byLane.has(k)) errs.push(`river origin ${lane}: following its parents never reaches the origin trunk`);
    const parent = byLane.get(lane)?.parent;
    const firstOf = l => Math.min(...bodies.filter(m => m.laneOrder === l).map(m => m.start));
    if (lane !== 0 && lanes.includes(parent) && firstOf(parent) > firstOf(lane)) errs.push(`river origin ${lane}: its parent river ${parent} starts later than it does`);
  }
}

// --- tree pages: every promised address resolves, every link has its anchor ---
if (treeDir) {
  const page = id => { const f = `${treeDir}/${id}.html`; return existsSync(f) ? readFileSync(f, "utf8") : null; };
  for (const m of d.movements ?? []) if (page(m.id) === null) errs.push(`${m.id}: no tree page at ${treeDir}/${m.id}.html`);
  const redirectsFile = `${treeDir}/../_redirects`;
  const redirects = existsSync(redirectsFile) ? readFileSync(redirectsFile, "utf8").split("\n").map(l => l.trim().split(/\s+/)) : [];
  for (const r of d.retiredMovements ?? []) {
    if (r.redirectTo) {
      if (page(r.redirectTo) === null) errs.push(`retired ${r.id}: its redirect target ${r.redirectTo} has no tree page`);
      if (page(r.id) !== null) errs.push(`retired ${r.id}: its old page still stands in ${treeDir}, so the redirect would never be reached`);
      for (const from of [`/tree/${r.id}`, `/tree/${r.id}.html`])
        if (!redirects.some(([a, b, code]) => a === from && b === `/tree/${r.redirectTo}` && code === "301")) errs.push(`retired ${r.id}: _redirects has no "${from} /tree/${r.redirectTo} 301" line`);
      continue;
    }
    const html = page(r.id);
    if (html === null) errs.push(`retired ${r.id}: no retired page at ${treeDir}/${r.id}.html`);
    else if (!html.includes('data-retired="true"')) errs.push(`retired ${r.id}: its tree page still serves the old entry, not the retired notice`);
  }
  for (const e of d.edges ?? []) {
    for (const end of [e.from, e.to]) {
      const html = page(end);
      if (html !== null && !html.includes(`id="${e.id}"`)) errs.push(`${e.id}: no anchor on the ${end} tree page`);
    }
  }
}

// --- sourced search names: every row has a real target, a kind and a basis that is really there ---
{
  const namesPath = new URL("search-names.json", new URL(path, `file://${process.cwd()}/`)).pathname;
  if (existsSync(namesPath)) {
    let nf;
    try { nf = JSON.parse(readFileSync(namesPath, "utf8")); } catch (e) { errs.push(`search-names.json: ${e.message}`); }
    const rows = Array.isArray(nf) ? nf : nf?.rows;
    if (nf && !Array.isArray(rows)) errs.push("search-names.json: holds no list of rows");
    const kinds = new Set(["other name", "older name", "spelling", "name given by opponents", "told here"]);
    const countries = new Set((d.movements ?? []).flatMap(m => (m.modernCountries ?? []).map(c => c.country)));
    const regions = new Set((d.movements ?? []).flatMap(m => m.regions ?? []));
    const storyById = new Map((d.stories ?? []).map(s => [s.id, s]));
    const squash = s => String(s).replace(/\s+/g, "");
    const seen = new Set();
    (rows ?? []).forEach((r, i) => {
      const at = `search-names.json row ${i} (${r?.name ?? "no name"})`;
      if (!r || typeof r.name !== "string" || !r.name.trim()) { errs.push(`${at}: no name`); return; }
      if (!kinds.has(r.kind)) errs.push(`${at}: kind must be one of ${[...kinds].join(", ")}`);
      const targets = ["entry", "country", "region", "story"].filter(k => r[k] != null);
      if (targets.length !== 1) errs.push(`${at}: needs exactly one of entry, country, region or story`);
      else if (r.entry != null && !byId.has(r.entry)) errs.push(`${at}: no entry ${r.entry}`);
      else if (r.country != null && !countries.has(r.country)) errs.push(`${at}: the census holds no country ${r.country}`);
      else if (r.region != null && !regions.has(r.region)) errs.push(`${at}: the census holds no region ${r.region}`);
      else if (r.story != null && !storyById.has(r.story)) errs.push(`${at}: no story ${r.story}`);
      const key = `${r.name.toLowerCase()}|${targets.map(k => r[k]).join()}`;
      if (seen.has(key)) errs.push(`${at}: the same name and target twice`); seen.add(key);
      const b = r.basis;
      if (!b || typeof b.text !== "string" || !b.text.trim()) { errs.push(`${at}: no basis`); return; }
      if (b.source === "tree") {
        let o = byId.get(b.entry);
        if (!o) { errs.push(`${at}: basis entry ${b.entry} does not exist`); return; }
        for (const part of String(b.field).split(".")) o = o == null ? undefined : o[part];
        if (typeof o !== "string") errs.push(`${at}: basis field ${b.field} is not text on ${b.entry}`);
        else if (!o.includes(b.text)) errs.push(`${at}: basis text is not word for word in ${b.entry} ${b.field}`);
      } else if (b.source === "story") {
        let o = storyById.get(b.story);
        if (!o) { errs.push(`${at}: basis story ${b.story} does not exist`); return; }
        for (const part of String(b.field).split(".")) o = o == null ? undefined : o[part];
        if (typeof o !== "string") errs.push(`${at}: basis field ${b.field} is not text on story ${b.story}`);
        else if (!o.includes(b.text)) errs.push(`${at}: basis text is not word for word in story ${b.story} ${b.field}`);
      } else if (b.source === "library") {
        const m = /^(\d+)-(\d+)$/.exec(String(b.lines));
        if (!m || typeof b.file !== "string" || !b.file.startsWith("cic/texts/")) { errs.push(`${at}: a library basis needs a cic/texts file and lines like 10-14`); return; }
        if (skipQuotes) return;
        if (!existsSync(b.file)) { errs.push(`${at}: basis file ${b.file} does not exist`); return; }
        const seg = readFileSync(b.file, "utf8").split("\n").slice(Number(m[1]) - 1, Number(m[2])).join("");
        if (!squash(seg).includes(squash(b.text))) errs.push(`${at}: basis words are not in ${b.file} lines ${b.lines}`);
      } else errs.push(`${at}: basis source must be "tree", "story" or "library"`);
    });
  }
}

// --- items named with no source held: a name, where the sweep looked, and one plain fact about the Library ---
{
  const listPath = new URL("named-no-source.json", new URL(path, `file://${process.cwd()}/`)).pathname;
  if (existsSync(listPath)) {
    let nf;
    try { nf = JSON.parse(readFileSync(listPath, "utf8")); } catch (e) { errs.push(`named-no-source.json: ${e.message}`); }
    const rows = Array.isArray(nf) ? nf : nf?.rows;
    if (nf && !Array.isArray(rows)) errs.push("named-no-source.json: holds no list of rows");
    const windows = new Set(["era 7", "eras 8 and 9", "era 10"]);
    const allowed = new Set(["id", "name", "loggedIn", "sourceHeld", "heldFiles", "wanted"]);
    const seen = new Set();
    (rows ?? []).forEach((r, i) => {
      const at = `named-no-source.json row ${i} (${r?.name ?? "no name"})`;
      if (!r || typeof r.name !== "string" || !r.name.trim()) { errs.push(`${at}: no name`); return; }
      for (const k of Object.keys(r)) if (!allowed.has(k)) errs.push(`${at}: field ${k} is not allowed (a named item says its name and whether a source is held, nothing more)`);
      if (typeof r.id !== "string" || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(r.id)) errs.push(`${at}: id must be lower-case words joined by hyphens`);
      else if (seen.has(r.id)) errs.push(`${at}: the id ${r.id} is used twice`);
      else seen.add(r.id);
      if (!windows.has(r.loggedIn)) errs.push(`${at}: loggedIn must be one of ${[...windows].join(", ")}`);
      if (typeof r.sourceHeld !== "boolean") { errs.push(`${at}: sourceHeld must be true or false`); return; }
      if (r.sourceHeld) {
        if (r.wanted != null) errs.push(`${at}: an item with a source held carries no wanted line`);
        if (!Array.isArray(r.heldFiles) || !r.heldFiles.length) { errs.push(`${at}: a source held needs heldFiles`); return; }
        for (const f of r.heldFiles) {
          if (typeof f !== "string" || !f.startsWith("cic/texts/")) errs.push(`${at}: heldFile ${f} must be a cic/texts file`);
          else if (!existsSync(f)) errs.push(`${at}: heldFile ${f} does not exist`);
        }
      } else {
        if (r.heldFiles != null) errs.push(`${at}: an item with no source held carries no heldFiles`);
        if (typeof r.wanted !== "string" || !r.wanted.trim()) errs.push(`${at}: an item with no source held says what source is wanted`);
      }
    });
  }
}

// --- report ---
warn.forEach(w => console.log("WARN  " + w));
errs.forEach(e => console.log("ERROR " + e));
console.log(`${path}: ${byId.size} movements, ${(d.edges ?? []).length} edges, ${(d.eras ?? []).length} eras — ${errs.length} errors, ${warn.length} warnings`);
process.exit(errs.length ? 1 : 0);
