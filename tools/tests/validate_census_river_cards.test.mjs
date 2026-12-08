// A river's card, stored in the census's riverCards list: its keys, its id, its lane, its title against the page's
// river name, its layout fields and the traditions and people it names as influential.
// Run: node --test tools/tests/validate_census_river_cards.test.mjs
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
const AFRICA_OF = c => c.riverCards.find(x => x.lane === 4);
const AFRICA = AFRICA_OF(census);

function errorsFor(c, withPage = true) {
  const dir = tempDir("census-river-cards-");
  const path = join(dir, "census.json");
  writeFileSync(path, JSON.stringify(c));
  const args = ["tools/validate-census.mjs", "--skip-quotes", path];
  if (withPage) args.push("--atlas", "cft-website/index.html");
  const run = spawnSync("node", args, { encoding: "utf8" });
  return run.stdout.split("\n").filter(l => l.startsWith("ERROR") && (l.includes("riverCards") || l.includes("river cards")));
}
const withCard = change => {
  const c = structuredClone(census);
  change(AFRICA_OF(c), c);
  return c;
};

test("the census as it stands passes", () => {
  assert.ok(census.riverCards.length >= 1);
  assert.deepEqual(errorsFor(census), []);
  assert.deepEqual(errorsFor(census, false), []);
});

test("a census with no riverCards still passes", () => {
  const c = structuredClone(census);
  delete c.riverCards;
  assert.deepEqual(errorsFor(c), []);
});

test("each fault fails with its own message", () => {
  const person = census.movements.find(m => m.kind === "person" && m.laneOrder === 4).id;
  const elsewhere = census.movements.find(m => !m.kind && m.laneOrder === 5 && !census.edges.some(e => (e.from === m.id && census.movements.find(x => x.id === e.to)?.laneOrder === 4) || (e.to === m.id && census.movements.find(x => x.id === e.from)?.laneOrder === 4))).id;
  const faults = [
    [card => { card.text = "A brief."; }, "text is not allowed"],
    [card => { card.era = 1; }, "era is not allowed"],
    [card => { delete card.shortDescription; }, "shortDescription is missing"],
    [card => { delete card.timeline; }, "timeline is missing"],
    [card => { delete card.influential; }, "influential is missing"],
    [card => { card.id = "africa"; }, 'id must be "river-" and a slug'],
    [card => { card.lane = 4.25; }, "lane must be the lane of a church body in the census"],
    [card => { card.lane = "4"; }, "lane must be the lane of a church body in the census"],
    [card => { card.lane = 99; }, "lane must be the lane of a church body in the census"],
    [card => { card.title = "Egypt"; }, 'title "Egypt" must be the page\'s name for the river, "Africa"'],
    [card => { card.dates = " "; }, "dates must be a non-empty string"],
    [card => { card.datesNote = ""; }, "datesNote must be a non-empty string"],
    [card => { card.legacy = ["A line.", " "]; }, "legacy must be a list of non-empty strings"],
    [card => { card.legacy = "A line."; }, "legacy must be a list of non-empty strings"],
    [card => { card.uncertain = [3]; }, "uncertain must be a list of non-empty strings"],
    [card => { card.briefSources = [{ title: "X", file: "cic/texts/no-such-file.xml" }]; }, "briefSources[0].file cic/texts/no-such-file.xml must be an existing file under cic/texts/"],
    [card => { card.timeline[0].lines[0].reference = ""; }, "timeline[0].lines[0].reference must be a non-empty string"],
    [card => { card.timeline[0].lines[0].confidence = "Probably"; }, "timeline[0].lines[0].confidence must be one of the five confidence levels"],
    [card => { card.modernWorks = []; }, "modernWorks must be a non-empty list"],
    [card => { card.modernWorks = [{ title: "A history" }]; }, "modernWorks[0].author must be a non-empty string"],
    [card => { card.influential.extra = []; }, "influential.extra is not allowed"],
    [card => { delete card.influential.people; }, "influential.people is missing"],
    [card => { card.influential.traditions = "x"; }, "influential.traditions must be a list"],
    [card => { card.influential.traditions[0].id = person; }, `influential.traditions[0].id ${person} must be a movement on this lane or one linked to it, not a person`],
    [card => { card.influential.traditions[0].id = elsewhere; }, `influential.traditions[0].id ${elsewhere} must be a movement on this lane or one linked to it, not a person`],
    [card => { card.influential.traditions[0].id = "no-such-entry"; }, "influential.traditions[0].id no-such-entry must be a movement"],
    [card => { card.influential.people[0].id = "alexandria-catechetical"; }, "influential.people[0].id alexandria-catechetical must be a person entry"],
    [card => { card.influential.people[0].why = " "; }, "influential.people[0].why must be a non-empty string"],
    [card => { delete card.influential.people[0].reference; }, "influential.people[0].reference must be a non-empty string"],
    [card => { card.influential.people[0].years = 190; }, "influential.people[0].years must be a non-empty string"],
    [card => { card.influential.people[0].note = "x"; }, "influential.people[0].note is not allowed"],
  ];
  // One run holds every fault, each on its own copy of the card, which the error line names by position.
  const c = structuredClone(census);
  c.riverCards = faults.map(([change], i) => { const card = structuredClone(AFRICA); card.id = `river-fault-${i}`; change(card); return card; });
  const errs = errorsFor(c);
  faults.forEach(([, message], i) => {
    assert.ok(errs.some(l => l.includes(`riverCards[${i}] `) && l.includes(message)), `${message}: got ${JSON.stringify(errs.filter(l => l.includes(`riverCards[${i}] `)))}`);
  });
});

test("a tradition linked to the lane by an edge, from another lane, passes", () => {
  const onLane = new Set(census.movements.filter(m => !m.kind && m.laneOrder === 4).map(m => m.id));
  const byId = new Map(census.movements.map(m => [m.id, m]));
  const edge = census.edges.find(e => (onLane.has(e.from) && byId.get(e.to) && !byId.get(e.to).kind && byId.get(e.to).laneOrder !== 4) || (onLane.has(e.to) && byId.get(e.from) && !byId.get(e.from).kind && byId.get(e.from).laneOrder !== 4));
  const other = onLane.has(edge.from) ? edge.to : edge.from;
  assert.deepEqual(errorsFor(withCard(card => { card.influential.traditions[0].id = other; })), []);
});

test("a second card with the same id fails", () => {
  const c = structuredClone(census);
  c.riverCards.push(structuredClone(AFRICA_OF(c)));
  assert.ok(errorsFor(c).some(l => l.includes("id is used twice")));
});

test("a valid modern work and a confidence on a line pass", () => {
  assert.deepEqual(errorsFor(withCard(card => {
    card.modernWorks = [{ title: "A history", author: "A. Writer", year: "2001" }];
    card.timeline[0].lines[0].confidence = "Dominant Modern Reconstruction";
  })), []);
});
