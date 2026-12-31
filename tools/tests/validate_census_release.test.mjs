// The release number: any change to the published census needs a new number and date, and the credit line follows them.
// Run: node --test tools/tests/validate_census_release.test.mjs
import { test, afterEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const tempDirs = [];
afterEach(() => {
  for (const dir of tempDirs.splice(0)) rmSync(dir, { recursive: true, force: true });
});

const census = JSON.parse(readFileSync("cic-website/data/world-census.json", "utf8"));

function withRelease(data, number, date) {
  const c = structuredClone(data);
  c.meta.release = { number, date };
  const [y, m, d] = date.split("-").map(Number);
  const long = new Intl.DateTimeFormat("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" }).format(new Date(Date.UTC(y, m - 1, d)));
  c.meta.license.credit = `From the Church Family Tree by Faithways Studio, Inc., release ${number} (${long}), CC BY-NC 4.0.`;
  return c;
}

function errorsFor(base, current) {
  const dir = mkdtempSync(join(tmpdir(), "census-release-"));
  tempDirs.push(dir);
  writeFileSync(join(dir, "base.json"), JSON.stringify(base));
  writeFileSync(join(dir, "census.json"), JSON.stringify(current));
  const run = spawnSync("node", ["tools/validate-census.mjs", "--skip-quotes", "--base", join(dir, "base.json"), join(dir, "census.json")], { encoding: "utf8" });
  return run.stdout.split("\n").filter(l => l.startsWith("ERROR") && /release|credit/.test(l));
}

test("the same census with the same release passes", () => {
  assert.deepEqual(errorsFor(census, census), []);
});

test("a change to a movement's text with the same release number fails", () => {
  const changed = structuredClone(census);
  changed.movements[0].why = `${changed.movements[0].why ?? ""} Changed.`;
  assert.equal(errorsFor(census, changed).length, 1);
});

test("a change with a higher number and a later date passes", () => {
  const changed = withRelease(census, census.meta.release.number + 1, "2999-01-01");
  changed.movements[0].why = `${changed.movements[0].why ?? ""} Changed.`;
  assert.deepEqual(errorsFor(census, changed), []);
});

test("a new date on the same number fails", () => {
  assert.equal(errorsFor(census, withRelease(census, census.meta.release.number, "2999-01-01")).length, 1);
});

test("a lower number fails", () => {
  assert.equal(errorsFor(census, withRelease(census, census.meta.release.number - 1, census.meta.release.date)).length, 1);
});

test("a credit line that names another release fails", () => {
  const c = structuredClone(census);
  c.meta.license.credit = c.meta.license.credit.replace(/release \d+/, "release 1");
  assert.equal(errorsFor(census, c).length, 1);
});
