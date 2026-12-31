// The list of items named with no source held: a name, where the sweep looked, and whether a source is held.
// Run: node --test tools/tests/validate_census_named_no_source.test.mjs
import { test, afterEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdtempSync, readdirSync, rmSync } from "node:fs";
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
const oneText = "cic/texts/" + readdirSync("cic/texts").find((f) => f.endsWith(".txt"));

function validate(rows) {
  const dir = tempDir("census-named-");
  writeFileSync(join(dir, "world-census.json"), censusText);
  writeFileSync(join(dir, "named-no-source.json"), JSON.stringify({ rows }));
  const run = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", join(dir, "world-census.json")], { encoding: "utf8" });
  return run.stdout.split("\n").filter((l) => l.startsWith("ERROR") && l.includes("named-no-source"));
}

const held = { id: "the-example", name: "The example", loggedIn: "era 7", sourceHeld: true, heldFiles: [oneText] };
const bare = { id: "the-bare-example", name: "The bare example", loggedIn: "eras 8 and 9", sourceHeld: false, wanted: "A source on the example." };

test("a held item with real files and an item with a wanted line pass", () => {
  assert.deepEqual(validate([held, bare]), []);
});

test("a held item needs files, and each file must exist under cic/texts", () => {
  assert.equal(validate([{ ...held, heldFiles: undefined }]).length, 1);
  assert.equal(validate([{ ...held, heldFiles: ["cic/texts/no-such-file.txt"] }]).length, 1);
  assert.equal(validate([{ ...held, heldFiles: ["README.md"] }]).length, 1);
});

test("an item with no source held says what is wanted and carries no files", () => {
  assert.equal(validate([{ ...bare, wanted: undefined }]).length, 1);
  assert.equal(validate([{ ...bare, heldFiles: [oneText] }]).length, 1);
});

test("a held item carries no wanted line", () => {
  assert.equal(validate([{ ...held, wanted: "x" }]).length, 1);
});

test("a named item carries nothing beyond its name and the Library's fact: no date, place or story", () => {
  assert.equal(validate([{ ...bare, dates: "1600-1650" }]).length, 1);
  assert.equal(validate([{ ...bare, story: "Something happened." }]).length, 1);
});

test("the window and the id are checked, and an id is used once", () => {
  assert.equal(validate([{ ...bare, loggedIn: "era 10" }]).length, 0);
  assert.equal(validate([{ ...bare, loggedIn: "era 11" }]).length, 1);
  assert.equal(validate([{ ...bare, id: "Not A Slug" }]).length, 1);
  assert.equal(validate([bare, { ...bare, name: "Another" }]).length, 1);
});
