// Story cards show reader text only: no census or story id, and no builder's note in "How it connects".
// Run: node --test tools/tests/validate_census_story_text.test.mjs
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


const censusPath = "cic-website/data/world-census.json";
const census = JSON.parse(readFileSync(censusPath, "utf8"));
const stories = census.stories;

function run(list, extraArgs = []) {
  const dir = tempDir("census-stories-");
  const file = join(dir, "world-census.json");
  writeFileSync(file, JSON.stringify({ ...census, stories: list }, null, 1));
  const out = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", file, ...extraArgs], { encoding: "utf8" });
  return out.stdout.split("\n").filter(l => l.startsWith("ERROR"));
}
const validate = list => run(list).filter(l => l.includes("story "));
const withSummary = (i, text, field = "relationsSummary") => stories.map((s, j) => j === i ? { ...s, [field]: text } : s);

test("every story card on the page reads as plain text", () => {
  assert.deepEqual(validate(stories), []);
});

test("a census id in How it connects fails", () => {
  const errs = validate(withSummary(0, "It belongs beside the-moravian-church-at-herrnhut."));
  assert.equal(errs.length, 1);
  assert.match(errs[0], /shows the id "the-moravian-church-at-herrnhut"/);
});

test("a one-word census id fails only in its lower-case slug form", () => {
  assert.equal(validate(withSummary(0, "Its rival was donatism.")).length, 1);
  assert.deepEqual(validate(withSummary(0, "Its rival was Donatism.")), []);
});

test("an id in the caveat or teaser fails too", () => {
  assert.equal(validate(withSummary(0, "See puritanism for more.", "caveat")).length, 1);
  assert.equal(validate(withSummary(0, "Close to anatolian-church-third-century.", "teaser")).length, 1);
});

test("builder notes in How it connects fail", () => {
  for (const note of [
    "Donatism grew from it, though that record never names Abitinae.",
    "Tertullian, whose record sits with the Latin apologists, cites her vision.",
    "Placed at 3.5 because the church spoke Greek.",
    "The flagellants of 1260, drafted separately below, followed it.",
    "He appears here as a story rather than as his own entry.",
    "The Maronite church is recorded on this map only up to 1517.",
  ]) assert.ok(validate(withSummary(0, note)).length >= 1, note);
});

test("history's own records are not builder notes", () => {
  assert.deepEqual(validate(withSummary(0, "Her trial record survives in Latin, with the French minute of the court.")), []);
});

test("the census holds the gap stories, and a missing list fails", () => {
  assert.equal(stories.length, 60);
  assert.ok(run([]).some(l => l.includes("stories: missing or empty")));
});

test("a story needs its fields, a river, a confidence and related entries that exist", () => {
  const bad = (patch) => validate(stories.map((s, j) => j === 0 ? { ...s, ...patch } : s));
  assert.equal(bad({ title: "" }).length, 1);
  assert.equal(bad({ year: "1707" }).length, 1);
  assert.equal(bad({ laneOrder: 99.5 }).length, 1);
  assert.equal(bad({ confidence: "Certain" }).length, 1);
  assert.equal(bad({ sources: [] }).length, 1);
  assert.equal(bad({ sources: [{ work: "A", type: "blog", note: "n" }] }).length, 1);
  assert.equal(bad({ relatedIds: ["no-such-entry"] }).length, 1);
  assert.ok(bad({ placeLabel: "Nowhere" }).some(l => /placeLabel "Nowhere" is not in its region text/.test(l)));
});

test("a repeated story id fails", () => {
  assert.equal(validate([...stories, stories[0]]).filter(l => /duplicate story id/.test(l)).length, 1);
});

test("a story published in the base census may not disappear", () => {
  const dir = tempDir("census-stories-base-");
  const base = join(dir, "base.json");
  writeFileSync(base, JSON.stringify(census));
  const errs = run(stories.slice(1), ["--base", base]);
  assert.ok(errs.some(l => l.includes(`story ${stories[0].id} was published and is gone`)));
});

const home = census.movements.find(m => (m.documentedStories ?? []).length);
function retire(id, patch = {}) {
  return { id, date: "2026-12-15", reason: "A plain reason.", replacedBy: { tradition: home.id, story: home.documentedStories[0].title }, ...patch };
}
function runRetired(list, retired, baseCensus = { ...census, retiredStories: [] }) {
  const dir = tempDir("census-stories-retired-");
  const base = join(dir, "base.json");
  writeFileSync(base, JSON.stringify(baseCensus));
  const file = join(dir, "world-census.json");
  writeFileSync(file, JSON.stringify({ ...census, stories: list, retiredStories: retired }, null, 1));
  const out = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", "--base", base, file], { encoding: "utf8" });
  return out.stdout.split("\n").filter(l => l.startsWith("ERROR") && /stor/i.test(l));
}

test("a retired story id may leave the stories list", () => {
  assert.deepEqual(runRetired(stories.slice(1), [retire(stories[0].id)]), []);
});

test("a missing story that is not retired still fails", () => {
  const errs = runRetired(stories.slice(2), [retire(stories[0].id)]);
  assert.ok(errs.some(l => l.includes(`story ${stories[1].id} was published and is gone`)));
});

test("a retired story id that is still live fails", () => {
  const errs = runRetired(stories, [retire(stories[0].id)]);
  assert.ok(errs.some(l => l.includes(`${stories[0].id} is retired but still in use`)));
});

test("a retired story id listed twice fails", () => {
  const errs = runRetired(stories.slice(1), [retire(stories[0].id), retire(stories[0].id)]);
  assert.ok(errs.some(l => l.includes(`duplicate ${stories[0].id}`)));
});

test("a retired story id may not be reused for a new story", () => {
  const base = { ...census, stories: stories.slice(1), retiredStories: [retire(stories[0].id)] };
  const errs = runRetired(stories, [retire(stories[0].id)], base);
  assert.ok(errs.some(l => l.includes(`retired story ${stories[0].id} is reused for a new story`)));
});

test("a retired story dropped from the list fails", () => {
  const base = { ...census, stories: stories.slice(1), retiredStories: [retire(stories[0].id)] };
  const errs = runRetired(stories.slice(1), [], base);
  assert.ok(errs.some(l => l.includes(`retired story ${stories[0].id} dropped from retiredStories`)));
});

test("a retired story needs id, date, reason and replacedBy, and its replacement must exist", () => {
  for (const field of ["date", "reason", "replacedBy"]) {
    const errs = runRetired(stories.slice(1), [retire(stories[0].id, { [field]: undefined })]);
    assert.ok(errs.some(l => l.includes("needs id, date, reason and replacedBy")), field);
  }
  assert.ok(runRetired(stories.slice(1), [retire(undefined)]).some(l => l.includes("needs id, date, reason and replacedBy")));
  assert.ok(runRetired(stories.slice(1), [retire(stories[0].id, { replacedBy: { tradition: "no-such-entry", story: "X" } })])
    .some(l => l.includes("is not a current entry")));
  assert.ok(runRetired(stories.slice(1), [retire(stories[0].id, { replacedBy: { tradition: home.id, story: "No Such Story" } })])
    .some(l => l.includes("is not a story in")));
});

test("the map page's copy must equal the census's", () => {
  const page = readFileSync("cft-website/index.html", "utf8");
  const dir = tempDir("census-stories-page-");
  const atlas = join(dir, "index.html");
  const altered = page.replace(stories[0].teaser, stories[0].teaser + " Extra.");
  assert.notEqual(altered, page);
  writeFileSync(atlas, altered);
  assert.ok(run(stories, ["--atlas", atlas]).some(l => l.includes("the map page's copy differs from the census")));
  assert.deepEqual(run(stories, ["--atlas", "cft-website/index.html"]).filter(l => l.includes("copy differs")), []);
});
