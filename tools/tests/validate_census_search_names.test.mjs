// The sourced search names file beside the census: every row needs a real target, a kind and a basis.
// Run: node --test tools/tests/validate_census_search_names.test.mjs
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


const censusText = readFileSync("cic-website/data/world-census.json", "utf8");

function validate(rows) {
  const dir = tempDir("census-names-");
  writeFileSync(join(dir, "world-census.json"), censusText);
  writeFileSync(join(dir, "search-names.json"), JSON.stringify({ rows }));
  const run = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", join(dir, "world-census.json")], { encoding: "utf8" });
  return run.stdout.split("\n").filter((l) => l.startsWith("ERROR") && l.includes("search-names"));
}

const good = {
  name: "Montanist",
  kind: "name given by opponents",
  entry: "montanism-the-new-prophecy",
  basis: { source: "tree", entry: "montanism-the-new-prophecy", field: "legacy", text: "Procopius says the Montanists of Phrygia shut themselves in their churches and set them alight." },
};

test("a row with a real entry, a kind and a basis passes", () => {
  assert.deepEqual(validate([good]), []);
});

test("a row with no real entry fails", () => {
  assert.equal(validate([{ ...good, entry: "no-such-entry" }]).length, 1);
});

test("a row with no kind or a wrong kind fails", () => {
  assert.equal(validate([{ ...good, kind: undefined }]).length, 1);
  assert.equal(validate([{ ...good, kind: "nickname" }]).length, 1);
});

test("a name the entry tells, kind told here, passes", () => {
  assert.deepEqual(validate([{ ...good, name: "Phrygian churches", kind: "told here" }]), []);
});

test("a row with no basis fails", () => {
  const { basis: _, ...bare } = good;
  assert.equal(validate([bare]).length, 1);
});

test("a tree basis that is not word for word in the entry fails", () => {
  assert.equal(validate([{ ...good, basis: { ...good.basis, text: "words the entry never says" } }]).length, 1);
});

test("a row needs exactly one of entry, country or region", () => {
  assert.equal(validate([{ ...good, country: "Iran" }]).length, 1);
});

const sid = "le-chambon-sur-lignon";
const storyRow = {
  name: "Le Chambon",
  kind: "told here",
  story: sid,
  basis: { source: "story", story: sid, field: "text", text: "The high plateau around Le Chambon-sur-Lignon had been Protestant since the Reformation" },
};

test("a row that targets a story, with a basis word for word in that story, passes", () => {
  assert.deepEqual(validate([storyRow]), []);
});

test("a story target needs a real story", () => {
  assert.equal(validate([{ ...storyRow, story: "no-such-story" }]).length, 1);
});

test("a row cannot target a story and an entry", () => {
  assert.equal(validate([{ ...storyRow, entry: "montanism-the-new-prophecy" }]).length, 1);
});

test("a story basis must name a real story, a text field and words that are in it", () => {
  assert.equal(validate([{ ...storyRow, basis: { ...storyRow.basis, story: "no-such-story" } }]).length, 1);
  assert.equal(validate([{ ...storyRow, basis: { ...storyRow.basis, field: "sources" } }]).length, 1);
  assert.equal(validate([{ ...storyRow, basis: { ...storyRow.basis, text: "words the story never says" } }]).length, 1);
});
