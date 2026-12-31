// The optional person card: shape, size limits and the files it points at.
// Run: node --test tools/tests/validate_census_card.test.mjs
import { test, afterEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const tempDirs = [];
function tempDir(prefix) {
  const dir = mkdtempSync(join(tmpdir(), prefix));
  tempDirs.push(dir);
  return dir;
}
afterEach(() => {
  for (const dir of tempDirs.splice(0)) rmSync(dir, { recursive: true, force: true });
});


const census = JSON.parse(readFileSync("cic-website/data/world-census.json", "utf8"));
const listing = JSON.parse(readFileSync("tools/quote_renderings.json", "utf8"));
const PERSON = "tertullian-s-voice";
const HOME = "latin-apologists";
const FILE = "cic/texts/AUTHORS.md";
const card = () => ({
  knownFor: "A writer in Latin.",
  role: "Writer",
  keyWorks: [{ title: "Apology", about: "a defence of Christians" }],
  legacy: { traces: ["Cyprian called him the master."], remembered: ["Later writers cited him."] },
  uncertain: ["The date of his death is not known."],
  sources: {
    ownWords: [{ title: "Apology", file: FILE, language: "Latin", disputed: "authorship disputed" }],
    about: [{ title: "On Illustrious Men", author: "Jerome", date: null, language: "English translation", file: FILE }],
  },
});

function errorsFor(change) {
  const c = structuredClone(census);
  change(c, id => c.movements.find(m => m.id === id));
  const dir = tempDir("census-card-");
  const path = join(dir, "census.json");
  writeFileSync(path, JSON.stringify(c));
  // Each case replaces PERSON's card, so PERSON's listed renderings, which cite its real card's files, are left out.
  const renderings = join(dir, "renderings.json");
  writeFileSync(renderings, JSON.stringify({ ...listing, renderings: listing.renderings.filter(r => r.id !== PERSON) }));
  const run = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", "--renderings", renderings, path], { encoding: "utf8" });
  return run.stdout.split("\n").filter(l => l.startsWith("ERROR"));
}

test("a valid card passes", () => {
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = card(); }), []);
});

test("a card with only some fields passes", () => {
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = { knownFor: "A writer in Latin." }; }), []);
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = { sources: { about: card().sources.about } }; }), []);
});

test("a card on a movement fails", () => {
  assert.equal(errorsFor((c, m) => { m(HOME).card = card(); }).length, 1);
});

test("an unknown key fails", () => {
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), mood: "calm" }; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); k.legacy.extra = []; m(PERSON).card = k; }).length, 1);
});

test("four key works fail", () => {
  assert.equal(errorsFor((c, m) => { const k = card(); k.keyWorks = Array(4).fill(k.keyWorks[0]); m(PERSON).card = k; }).length, 1);
});

test("a missing file fails, and so does a file outside cic/texts/", () => {
  assert.equal(errorsFor((c, m) => { const k = card(); k.sources.ownWords[0].file = "cic/texts/no-such-file.txt"; m(PERSON).card = k; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); k.sources.about[0].file = "README.md"; m(PERSON).card = k; }).length, 1);
});

test("an empty string fails", () => {
  assert.equal(errorsFor((c, m) => { const k = card(); k.knownFor = "  "; m(PERSON).card = k; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); k.legacy.traces = [""]; m(PERSON).card = k; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); k.sources.ownWords[0].disputed = ""; m(PERSON).card = k; }).length, 1);
});

test("a source needs its title, language and author, and a date that is a string or null", () => {
  assert.equal(errorsFor((c, m) => { const k = card(); delete k.sources.ownWords[0].language; m(PERSON).card = k; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); delete k.sources.about[0].author; m(PERSON).card = k; }).length, 1);
  assert.deepEqual(errorsFor((c, m) => { const k = card(); k.sources.about[0].author = null; m(PERSON).card = k; }), []);
  assert.equal(errorsFor((c, m) => { const k = card(); k.sources.about[0].date = 553; m(PERSON).card = k; }).length, 1);
  assert.equal(errorsFor((c, m) => { const k = card(); delete k.keyWorks[0].about; m(PERSON).card = k; }).length, 1);
});

test("an other name is a plain name, or a name with its note", () => {
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: ["Tertullianus", { name: "Septimius Tertullianus", note: "in Jerome" }] }; }), []);
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: ["Severus the presbyter, surnamed Sulpitius", "Hermas, author of the Shepherd"] }; }), []);
});

test("an other name that still carries its note fails", () => {
  for (const s of [
    "Novatus (in Eusebius and the Greek writers)",
    "Marcion of Sinope, in Epiphanius of Salamis",
    "Vartan the Great, by a note in Victor Langlois's edition of Lazar of Pharp",
    "Luciferus; Lucifer Calaritanus",
    "Victor, bishop of Vita",
    "Nicetas Pectoratus, the Latin form",
    "Constantine the Philosopher, Cyril's name until he took the name Cyril in Rome",
    "John the Presbyter, the title's name for John",
    "Atheus, \"the godless\", a name Socrates and Sozomen report",
  ]) {
    assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [s] }; }).length, 1, s);
    assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: s, note: "a note" }] }; }).length, 1, s);
  }
});

test("a split other name needs both its name and its note, and nothing else", () => {
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: "Tertullianus" }] }; }).length, 1);
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: "", note: "in Jerome" }] }; }).length, 1);
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: "Tertullianus", note: "in Jerome", source: "x" }] }; }).length, 1);
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [7] }; }).length, 1);
});

test("a note with brackets of its own fails, since the card shows it in brackets", () => {
  assert.equal(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: "Ceadda", note: "(Chad), the form of Bede's Latin" }] }; }).length, 1);
  assert.deepEqual(errorsFor((c, m) => { m(PERSON).card = { ...card(), otherNames: [{ name: "Ceadda", note: "Chad, the form of Bede's Latin" }] }; }), []);
});
