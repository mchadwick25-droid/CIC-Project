// A brief of more than one part: briefParts names each part and counts its paragraphs, which add up to the
// blank-line paragraphs of longDescription. Run: node --test tools/tests/validate_census_brief_parts.test.mjs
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

function errorsFor(c) {
  const dir = tempDir("census-parts-");
  const path = join(dir, "census.json");
  writeFileSync(path, JSON.stringify(c));
  const run = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", path], { encoding: "utf8" });
  return run.stdout.split("\n").filter(l => l.startsWith("ERROR"));
}

const paras = m => m.longDescription.split("\n\n").length;
const [a, b, c, d] = census.movements.filter(m => m.longDescription && paras(m) >= 4);
const person = census.movements.find(m => m.kind === "person" && m.longDescription && paras(m) >= 2);
const split = (m, one, two) => {
  const n = paras(m), first = Math.ceil(n / 2);
  return [{ title: one, paragraphs: first }, { title: two, paragraphs: n - first }];
};

test("the census as it stands passes, and a tradition or a person takes parts that add up to its paragraphs", () => {
  const cc = structuredClone(census);
  const by = id => cc.movements.find(m => m.id === id);
  by(a.id).briefParts = split(a, "How it began", "What it became");
  by(person.id).briefParts = split(person, "Early life", "Later years");
  assert.deepEqual(errorsFor(cc), []);
});

test("parts must be a list of two or more, each with a plain title and a whole count, adding up to the paragraphs", () => {
  const cc = structuredClone(census);
  const by = id => cc.movements.find(m => m.id === id);
  by(a.id).briefParts = [{ title: "Only one part", paragraphs: paras(a) }];
  by(b.id).briefParts = [{ title: "First", paragraphs: 1 }, { title: "Second", paragraphs: paras(b) }];
  by(c.id).briefParts = [{ title: "A <b>bold</b> title", paragraphs: 0 }, { title: " Spaced ", paragraphs: 1.5, note: "x" }, { title: "", paragraphs: paras(c) }];
  by(d.id).briefParts = "two parts";
  const errs = errorsFor(cc);
  const has = (id, rx) => assert.ok(errs.some(e => e.includes(`${id}: briefParts`) && rx.test(e)), `${id} ${rx}\n${errs.join("\n")}`);
  has(a.id, /must be a list of two or more parts/);
  has(b.id, new RegExp(`counts ${paras(b) + 1} paragraphs, but longDescription has ${paras(b)}`));
  has(c.id, /\[0\]\.title "A <b>bold<\/b> title" must be plain text/);
  has(c.id, /\[0\]\.paragraphs must be a whole number of 1 or more/);
  has(c.id, /\[1\]\.title " Spaced " must be plain text/);
  has(c.id, /\[1\]\.paragraphs must be a whole number/);
  has(c.id, /\[1\]\.note is not allowed/);
  has(c.id, /\[2\]\.title must be a non-empty string/);
  has(d.id, /must be a list of two or more parts/);
  assert.ok(!errs.some(e => e.includes(`${c.id}: briefParts counts`)), "a count is not summed while a part is malformed");
});

test("parts need the brief itself", () => {
  const cc = structuredClone(census);
  const m = cc.movements.find(x => !x.longDescription);
  if (!m) return;
  m.briefParts = [{ title: "One", paragraphs: 1 }, { title: "Two", paragraphs: 1 }];
  assert.ok(errorsFor(cc).some(e => e.includes(`${m.id}: briefParts needs the brief itself in longDescription`)));
});

test("a brief's own title is plain text on one line", () => {
  for (const [title, ok] of [["The Potters’ Songs", true], ["", false], ["*Told*", false], ["Two\nlines", false]]) {
    const c = structuredClone(census);
    const m = c.movements.find(x => x.longDescription);
    m.briefTitle = title;
    assert.equal(errorsFor(c).some(e => e.includes("briefTitle")), !ok, JSON.stringify(title));
  }
});
