import { test, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';
import vm from 'node:vm';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const census = JSON.parse(fs.readFileSync(path.join(root, 'cic-website/data/world-census.json'), 'utf8'));

const tempDirs = [];
function tempDir(prefix) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  tempDirs.push(dir);
  return dir;
}
afterEach(() => {
  for (const dir of tempDirs.splice(0)) fs.rmSync(dir, { recursive: true, force: true });
});

function generate(c, audio = null, extra = []) {
  const dir = tempDir('tree-pages-');
  const file = path.join(dir, 'census.json');
  fs.writeFileSync(file, JSON.stringify(c));
  execFileSync('node', [path.join(root, 'Build/tools/generate_tree_pages.mjs'), '--census', file, '--out', dir, ...(audio ? ['--audio', audio] : []), ...extra], { stdio: 'ignore' });
  return name => fs.readFileSync(path.join(dir, 'cft-website', name), 'utf8');
}

const open = census.movements.find(m => m.publicOpen);
const exampleLinkId = JSON.parse(fs.readFileSync(path.join(root, 'Build/tools/tree_site_pages.json'), 'utf8')).citationExamples.link;
const withLinks = (c, n) => {
  const example = c.edges.find(e => e.id === exampleLinkId);
  c.edges = [example, ...c.edges.filter(e => e !== example).slice(0, n - 1)];
};

test('a built world names no Representative and opens no door to Church in Conversation, on its page or its map card', () => {
  const page = generate(census)(`tree/${open.id}.html`);
  assert.doesNotMatch(page, /class="door-quiet"|churchinconversation\.com\/traditions\//);
  assert.ok(!page.includes(open.entry.representativeName), 'the page does not name the Representative');
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.doesNotMatch(map, /class="repline"|function worldDoor|CONVERSATIONS_LIVE/);
});

test('a built world without a short description stands in its teaser, like every other card', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.ok(map.includes('h+=shortDescHTML(m.shortDescription||m.teaser);'), 'the tradition card uses the same stand-in for every tradition');
  assert.doesNotMatch(map, /entry\.tile/);
});

test('the support page says who publishes it and that payments are not tax-deductible', () => {
  const page = fs.readFileSync(path.join(root, 'cft-website/support.html'), 'utf8');
  assert.match(page, /Published by Faithways Studio, Inc\., a Colorado public benefit corporation\./);
  assert.match(page, /not charitable donations\. They are not tax-deductible\./);
  assert.match(page, />Support once<\/a><a href="[^"]+">Support monthly<\/a>/);
})

test('major links are marked, and a link with an outcome shows its lasting result', () => {
  const c = structuredClone(census);
  const judged = c.edges.find(e => e.type === 'argued against');
  judged.outcome = 'The council condemned the group by name.';
  const lineage = c.edges.find(e => e.type === 'continued as');
  const minor = c.edges.find(e => e.type === 'influenced' && !e.outcome && e.from !== judged.from && e.from !== lineage.from);
  const read = generate(c);
  const item = (page, id) => page.match(new RegExp(`<li id="${id}">[\\s\\S]*?</li>`))[0];
  const judgedItem = item(read(`tree/${judged.from}.html`), judged.id);
  assert.match(judgedItem, /class="lineage-major">Major</);
  assert.match(judgedItem, /<i>Lasting result:<\/i> The council condemned the group by name\./);
  assert.match(item(read(`tree/${lineage.from}.html`), lineage.id), /class="lineage-major">Major</);
  assert.doesNotMatch(item(read(`tree/${minor.from}.html`), minor.id), /lineage-major|Lasting result/);
});

test('the Listen block shows only when the recording matches the page text', () => {
  const m = census.movements.find(x => x.longDescription && !fs.existsSync(path.join(root, `cic-website/data/worlds/${x.id}.json`)));
  const sha = t => crypto.createHash('sha256').update(t, 'utf8').digest('hex');
  const withManifest = entry => {
    const dir = tempDir('tree-audio-');
    fs.writeFileSync(path.join(dir, 'manifest.json'), JSON.stringify(entry ? { [m.id]: entry } : {}));
    return generate(census, dir)(`tree/${m.id}.html`);
  };
  const base = { file: `${m.id}.mp3`, bytes: 1, md5: 'x' };
  const match = withManifest({ ...base, text_sha256: sha(m.longDescription) });
  assert.match(match, /<div class="bp" data-brief-id=/);
  assert.match(match, /var box = document\.querySelector\('\.bp'\)/);
  assert.doesNotMatch(match, /not a recording/);
  for (const stale of [withManifest({ ...base, text_sha256: sha('older text') }), withManifest(base), withManifest(null)]) {
    assert.doesNotMatch(stale, /class="bp"|class="bp-|document\.querySelector\('\.bp'\)/);
  }
});

test('the Listen block is labeled as the brief for its entry, with its length from the recording', () => {
  const m = census.movements.find(x => x.longDescription && !fs.existsSync(path.join(root, `cic-website/data/worlds/${x.id}.json`)));
  const sha = crypto.createHash('sha256').update(m.longDescription, 'utf8').digest('hex');
  const dir = tempDir('tree-audio-');
  fs.writeFileSync(path.join(dir, 'manifest.json'), JSON.stringify({ [m.id]: { file: `${m.id}.mp3`, bytes: 1200000, outputFormat: 'mp3_44100_64', text_sha256: sha } }));
  assert.ok(generate(census, dir)(`tree/${m.id}.html`).includes(`<p class="bp-label">The brief · ${m.name.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')}</p>`));
  assert.match(generate(census, dir)(`tree/${m.id}.html`), /data-duration="150"/);
});

test('the data page reads its release number, date and counts from the census', () => {
  const c = structuredClone(census);
  c.meta.release = { number: 987, date: '2031-02-03' };
  withLinks(c, 40);
  const page = generate(c)('data.html');
  assert.match(page, /The current file is release 987, dated February 3, 2031\./);
  assert.match(page, /release 987 \(February 3, 2031\), CC BY-NC 4\.0/);
  assert.match(page, new RegExp(`It holds ${c.movements.length} movements and 40 links\\.`));
  assert.doesNotMatch(page, new RegExp(`release ${census.meta.release.number}\\b`));
});

test('the citation examples name a real movement and a real link', () => {
  const content = JSON.parse(fs.readFileSync(path.join(root, 'Build/tools/tree_site_pages.json'), 'utf8'));
  const { movement, link } = content.citationExamples;
  assert.ok(census.movements.some(m => m.id === movement));
  const edge = census.edges.find(e => e.id === link);
  assert.ok(edge);
  const page = generate(census)('data.html');
  assert.ok(page.includes(`https://www.churchfamilytree.com/tree/${movement}`));
  assert.ok(page.includes(`https://www.churchfamilytree.com/tree/${edge.to}#${link}`));
  assert.match(generate(census)(`tree/${edge.to}.html`), new RegExp(`<li id="${link}">`));
});

test('the method page names the latest era and the census counts', () => {
  const c = structuredClone(census);
  withLinks(c, 25);
  const latest = c.eras.reduce((a, b) => (b.num > a.num ? b : a));
  const page = generate(c)('method.html');
  assert.ok(page.includes(`The tenth era, ${latest.title} (${latest.dates}), is not yet linked`));
  assert.match(page, new RegExp(`Today the tree holds 25 links among ${c.movements.length} movements\\.`));
  assert.match(page, /None of it has yet been reviewed by an independent scholar\./);
});

test('the method page says the narrated briefs are a synthesized voice reading the card text', () => {
  const page = generate(census)('method.html');
  assert.match(page, /<h2>The narrated briefs<\/h2>/);
  assert.match(page, /read by a synthesized voice, made with the ElevenLabs text-to-speech service\. No person recorded it\./);
});

test('the method and data pages are linked from the about page, the map, every page footer and the sitemap', () => {
  const read = generate(census);
  const about = read('about.html');
  assert.match(about, /<a href="method.html">method page<\/a>/);
  assert.match(about, /<a href="data.html">data and citation page<\/a>/);
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const keyFoot = map.match(/key\+=`<div class="foot">[^`]*`/)[0];
  assert.match(keyFoot, /<a href="method.html">Method<\/a>/);
  assert.match(keyFoot, /<a href="data.html">Data and citation<\/a>/);
  assert.match(read(`tree/${open.id}.html`), /<a href="\.\.\/method.html">Method<\/a>[\s\S]*<a href="\.\.\/data.html">Data and citation<\/a>/);
  const sitemap = read('sitemap.xml');
  assert.ok(sitemap.includes('<loc>https://www.churchfamilytree.com/method</loc>'));
  assert.ok(sitemap.includes('<loc>https://www.churchfamilytree.com/data</loc>'));
});

test('the about page counts traditions, rivers and eras from the census', () => {
  const c = structuredClone(census);
  const traditions = c.movements.filter(m => !m.kind);
  const rivers = new Set(traditions.map(m => m.laneOrder)).size;
  const page = generate(c)('about.html');
  assert.match(page, new RegExp(`The tree maps ${traditions.length} church traditions, and the councils, people and stories that shaped them\\.`));
  assert.match(page, new RegExp(`The traditions flow in ${rivers} rivers across ${c.eras.length} eras\\.`));
  assert.doesNotMatch(page, /in full/);
  assert.match(page, new RegExp(`<meta name="description" content="[^"]*with ${traditions.length} church traditions`));
});

test('a person page says which tradition tells it, and opens no door to Church in Conversation', () => {
  const c = structuredClone(census);
  const person = c.movements.find(m => m.kind === 'person');
  const read = generate(c);
  const page = read(`tree/${person.id}.html`);
  const home = c.movements.find(m => m.id === person.toldWithin);
  const world = c.movements.find(m => m.id === open.id);
  assert.match(page, new RegExp(`<p class="told-within">A person. The tradition that tells their story: <a href="${home.id}.html">`));
  assert.match(page, /<h2>About This Person<\/h2>/);
  assert.match(read(`tree/${home.id}.html`), new RegExp(`<ul class="people-list">\\s*<li><a href="${person.id}.html">`));
  person.toldWithin = world.id;
  home.people = [];
  world.people = [{ person: person.id }];
  const opened = generate(c);
  assert.doesNotMatch(opened(`tree/${person.id}.html`), /churchinconversation.com\/traditions\//);
  assert.match(opened(`tree/${world.id}.html`), new RegExp(`<a href="${person.id}.html">`));
  person.toldWithin = null;
  world.people = [];
  assert.match(generate(c)(`tree/${person.id}.html`), /A person whose story no single tradition tells\./);
});

test('the map keeps person entries off the rivers and shows them through Who', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const at = map.indexOf("const PERSON_IDS=new Set(DATA.movements.filter(m=>m.kind==='person')");
  assert.ok(at > 0);
  assert.ok(at < map.indexOf('const byId={}; DATA.movements.forEach'));
  assert.match(map, /const personEntries=DATA\.movements\.filter\(m=>PERSON_IDS\.has\(m\.id\)\);/);
  assert.match(map, /DATA\.edges=DATA\.edges\.filter\(e=>!PERSON_IDS\.has\(e\.from\)&&!PERSON_IDS\.has\(e\.to\)\);/);
  assert.match(map, /const RIVER_WHO_MAX=5, TRAD_WHO_MAX=4,/);
  assert.doesNotMatch(map, /data-view-btn=/);
});

test('Who and the connection lines are never shown together', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /svg\.who-on \.edge-line,svg\.who-on \.edge-hit,svg\.who-on \.continues\{display:none!important\}/);
  assert.match(map, /function setWho\(scope,opts\)\{\n  clearConnections\(\);/);
  assert.match(map, /function showConnections\(m,line,back\)\{\n  clearConnections\(\); if\(whoScope\)clearWho\(\);/);
});

test('the map holds every tradition\'s people, every person\'s home tradition and card', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const start = map.indexOf('const DATA = ') + 'const DATA = '.length;
  const data = JSON.parse(map.slice(start, map.indexOf('\n;\n', start)));
  const held = new Map(data.movements.map(m => [m.id, m]));
  for (const m of census.movements) {
    const h = held.get(m.id);
    assert.deepEqual(h.people, m.people, `${m.id}: people`);
    assert.equal(h.peopleNote, m.peopleNote, `${m.id}: peopleNote`);
    assert.equal(h.toldWithin, m.toldWithin, `${m.id}: toldWithin`);
    assert.deepEqual(h.card, m.card, `${m.id}: card`);
    assert.deepEqual(h.council, m.council, `${m.id}: council`);
  }
});

test('a movement that names no one says why, in its own People section', () => {
  const c = structuredClone(census);
  const m = c.movements.find(x => x.kind !== 'person');
  m.people = [];
  m.peopleNote = 'The Library holds no words of its own leaders.';
  assert.match(generate(c)(`tree/${m.id}.html`), /<h2>People and Stories<\/h2>\s*<h3>People<\/h3>\s*<p class="people-note">The Library holds no words of its own leaders\.<\/p>/);
  delete m.peopleNote;
  assert.doesNotMatch(generate(c)(`tree/${m.id}.html`), /<h3>People<\/h3>/);
});

test('Who shows person entries only: named voices are not listed as people', () => {
  const c = structuredClone(census);
  const m = c.movements.find(x => x.kind !== 'person' && !x.people.some(p => p.person));
  m.people = [{ name: 'Named Voice', year: 100, voice: 0, source: { work: 'w', file: 'f', lines: '1', quote: 'q' } }];
  const page = generate(c)(`tree/${m.id}.html`);
  assert.doesNotMatch(page, /<h2>People<\/h2>/);
  assert.doesNotMatch(page, /Named Voice/);
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /const WHO_ENTRIES_ONLY=true;/);
  assert.match(map, /if\(WHO_ENTRIES_ONLY&&!row\.person\)return;/);
});

test('every page states its review status in plain words', () => {
  const c = structuredClone(census);
  const [a, b] = c.movements;
  b.reviewStatus = 'scholar-reviewed';
  const read = generate(c);
  assert.match(read(`tree/${a.id}.html`), /<p class="review-status"><b>Review:<\/b> checked with AI tools\. Review by church history experts is planned as funding and partnerships allow\./);
  assert.match(read(`tree/${b.id}.html`), /<b>Review:<\/b> reviewed by a scholar\./);
});

test('a movement retired into another loses its page and redirects permanently', () => {
  const c = structuredClone(census);
  const [kept, gone] = c.movements;
  c.movements = c.movements.filter(m => m !== gone);
  c.edges = c.edges.filter(e => e.from !== gone.id && e.to !== gone.id);
  c.retiredMovements = [{ id: gone.id, date: '2031-01-01', reason: 'Merged.', redirectTo: kept.id }];
  const read = generate(c);
  assert.throws(() => read(`tree/${gone.id}.html`));
  assert.equal(read('_redirects'), `/tree/${gone.id} /tree/${kept.id} 301\n/tree/${gone.id}.html /tree/${kept.id} 301\n`);
});

test('the method page and the era 10 band say where the history ends, in the same words', () => {
  const line = "The map runs to about 2010. Traditions that began after that will be added once enough time has passed.";
  const page = generate(census)('method.html').replace(/&#039;/g, "'");
  assert.ok(page.includes(`<p>${line}</p>`));
  assert.ok(page.includes('<p>Nothing after 2010 is mapped yet.</p>'));
  assert.ok(page.includes('<h2>What the living mark means</h2>'));
  assert.ok(page.includes('<p>A living mark means one thing: the tradition is alive today, in 2026.'));
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.ok(map.includes(`10:${JSON.stringify(line)}`));
});

test('a retired movement with no redirect gets a retired page with only its census record', () => {
  const c = structuredClone(census);
  c.retiredMovements = [
    { id: 'gone-movement', name: 'Gone & Movement', date: '2026-11-08', reason: 'Its story falls after the tree ends.' },
    { id: 'merged-movement', name: 'Merged', date: '2026-11-08', reason: 'Merged.', redirectTo: census.movements[0].id },
  ];
  const read = generate(c);
  const page = read('tree/gone-movement.html');
  assert.match(page, /<main class="page" id="content" data-retired="true">/);
  assert.match(page, /<h1>Gone &amp; Movement<\/h1>/);
  assert.match(page, /<p>This entry was removed from the tree on November 8, 2026\.<\/p>/);
  assert.match(page, /<p>Its story falls after the tree ends\.<\/p>/);
  assert.match(page, /<header class="site-header">/);
  assert.match(page, /<meta name="robots" content="noindex">/);
  assert.doesNotMatch(page, /In Its Own Record|Sources<\/h2>/);
  assert.throws(() => read('tree/merged-movement.html'));
});

test('a cross-church movement shows its kind, and a church body shows none', () => {
  const movement = census.movements.find(m => m.kind === 'cross-church movement');
  const body = census.movements.find(m => m.kind === undefined);
  const read = generate(census);
  assert.match(read(`tree/${movement.id}.html`), /<p class="kind-label">A movement across churches<\/p>/);
  assert.doesNotMatch(read(`tree/${body.id}.html`), /class="kind-label"/);
});

test('the map draws cross-church movements in their own column, not over a river', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.doesNotMatch(map, /current-hatch|current-band|currentPath|striped band/);
  assert.match(map, /const churchBodies=DATA\.movements\.filter\(m=>!isAcross\(m\)\);/);
  assert.match(map, /const laneKeys=\[\.\.\.new Set\(churchBodies\.map\(m=>m\.laneOrder\)\)\]/);
  assert.match(map, /laneMembers\[k\]=churchBodies\.filter\(m=>m\.laneOrder===k\)/);
  assert.match(map, /if\(!a\|\|!b\|\|isAcross\(a\)\|\|isAcross\(b\)\)return;/);
});

test('the movements column sits left of the era rivers, its names reading leftward', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /left=Math\.min\(left,g\.own\[k\]\[j\]-g\.half\[k\]\[j\]\)/);
  assert.match(map, /const x0=\(Number\.isFinite\(left\)\?left:70\)-ACROSS_GAP;/);
  assert.match(map, /m\._x=x0-tracks\[j\]\*ACROSS_TRACK;/);
  assert.match(map, /class:'across-lbl',x:m\._x-7,y:m\._labelY,'text-anchor':'end'/);
});

test('there is no Movements switch: a movement across churches shows while a river it touches is on, and always when it touches none', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.doesNotMatch(map, /data-toggle="movements"/);
  assert.match(map, /g\.classList\.toggle\('across-out',!!ls\.size&&!\[\.\.\.ls\]\.some\(k=>!laneOff\(k\)\)\)/);
});

test('ties come only from census links, and a movement line never runs under a later name', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /acrossMovements\.forEach\(m=>\{\n\s*DATA\.edges\.forEach\(edg=>\{\n\s*if\(edg\.from!==m\.id&&edg\.to!==m\.id\)return;/);
  const src = map.match(/function acrossTracks\(items\)\{[\s\S]*?\n\}/)[0];
  const acrossTracks = new Function(`${src}; return acrossTracks;`)();
  const across = census.movements.filter(m => m.kind === 'cross-church movement');
  for (const era of new Set(across.map(m => m.era))) {
    const items = across.filter(m => m.era === era).sort((a, b) => a.start - b.start || a.end - b.end || a.id.localeCompare(b.id));
    const tracks = acrossTracks(items);
    items.forEach((m, i) => items.forEach((o, j) => {
      if (j >= i || o.end < m.start) return;
      assert.ok(tracks[j] < tracks[i], `${o.id} runs under the name of ${m.id}`);
    }));
  }
  assert.deepEqual(acrossTracks([{ start: 1900, end: 2000 }, { start: 1910, end: 1920 }, { start: 1930, end: 1940 }]), [0, 1, 1]);
  assert.deepEqual(acrossTracks([{ start: 1900, end: 1950 }, { start: 1910, end: 2000 }, { start: 1960, end: 1990 }]), [0, 1, 2]);
});

test('the Terms page is on both sites with the same text, and every tree footer links to it', () => {
  const read = generate(census);
  const strip = s => s.replace(/<[^>]+>/g, '').replace(/&rsquo;/g, '’').replace(/&#0?39;|'/g, '’').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const items = page => [...page.matchAll(/<(?:h2|p|li)>([\s\S]*?)<\/(?:h2|p|li)>/g)].map(m => strip(m[1]));
  const tree = read('terms.html');
  const cic = fs.readFileSync(path.join(root, 'cic-website/terms.html'), 'utf8');
  const treeMain = tree.slice(tree.indexOf('<main class="page" id="content">'), tree.indexOf('<footer'));
  const cicMain = cic.slice(cic.indexOf('<main'), cic.indexOf('</main>'));
  const terms = JSON.parse(fs.readFileSync(path.join(root, 'Build/tools/tree_site_pages.json'), 'utf8')).terms;
  for (const sec of terms.sections) {
    for (const line of [sec.heading, ...sec.paragraphs, ...(sec.list || []), ...(sec.after || [])]) {
      const text = strip(line.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1'));
      assert.ok(items(treeMain).includes(text), `tree Terms is missing: ${text}`);
      assert.ok(items(cicMain).includes(text), `Church in Conversation Terms is missing: ${text}`);
    }
  }
  assert.match(read(`tree/${open.id}.html`), /<a href="\.\.\/terms.html">Terms<\/a>/);
  assert.ok(read('sitemap.xml').includes('<loc>https://www.churchfamilytree.com/terms</loc>'));
});

test('the tree serves its own copy of the license page, with every section of the Church in Conversation page', () => {
  const read = generate(census);
  const tree = read('license.html');
  const cic = fs.readFileSync(path.join(root, 'cic-website/license.html'), 'utf8');
  const headings = page => [...page.matchAll(/<h2>([\s\S]*?)<\/h2>/g)].map(m => m[1]);
  assert.ok(headings(cic).length > 10);
  assert.deepEqual(headings(tree), headings(cic));
  assert.ok(tree.includes('Ministry and Scholarship Permission'));
  assert.match(read(`tree/${open.id}.html`), /<a href="\.\.\/license.html">License<\/a>/);
  assert.ok(read('sitemap.xml').includes('<loc>https://www.churchfamilytree.com/license</loc>'));
});

test('a major council page shows its kind, its record, its traditions and its Who', () => {
  const council = census.movements.find(m => m.id === 'council-of-nicaea-325');
  const page = generate(census)(`tree/${council.id}.html`);
  assert.match(page, /<p class="kind-label">Major council<\/p>/);
  assert.match(page, /<h2>About This Council<\/h2>/);
  for (const h of ['Timeline', 'People and Stories', 'What Happened', 'Connections', 'Legacy and Today', 'Open Questions', 'Sources']) {
    assert.match(page, new RegExp(`<h2>${h}</h2>`), h);
  }
  for (const h of ['Why They Met', 'Who Came', 'What They Decided', 'What Came of It', 'Traditions It Touched', 'Who', 'Whose Account We Have', 'What Is Uncertain']) {
    assert.match(page, new RegExp(`<h3>${h}</h3>`), h);
  }
  const order = ['Timeline', 'People and Stories', 'What Happened', 'Connections', 'Legacy and Today', 'Open Questions', 'Sources'].map(h => page.indexOf(`<h2>${h}</h2>`));
  assert.deepEqual(order, [...order].sort((a, b) => a - b), 'the menu runs in the kit\'s order');
  assert.match(page, /<nav class="lineage-strip" aria-label="Major councils before and after"><span><a href="council-of-arles-314\.html">/);
  assert.match(page, /class="part-group">Gathered</);
  assert.match(page, /class="part-group">Condemned</);
  assert.match(page, /<a href="arius\.html">Arius<\/a> · /);
  assert.doesNotMatch(page, /Not yet assessed|Profile to come/);
  assert.match(page, /<p class="source-group">From the council<\/p>/);
  assert.doesNotMatch(page, /No sources recorded/);
  assert.doesNotMatch(page, /<h2>In Its Own Record<\/h2>/);
  assert.doesNotMatch(page, /class="told-within"/);
});

test('a person page shows the card: facts, key works, legacy, councils, what is uncertain and sources in two groups', () => {
  const read = generate(census);
  const page = read('tree/arius.html');
  const arius = census.movements.find(m => m.id === 'arius');
  assert.ok(page.includes(`<p class="short-desc">${arius.card.knownFor.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;')}</p>`));
  assert.match(page, /<h2>Timeline<\/h2>\s*<dl class="facts"><dt>Dates<\/dt>/);
  assert.match(page, /<h2>Key Works<\/h2>/);
  assert.match(page, /<h2>Legacy and Today<\/h2>/);
  assert.match(page, /<h3>At Major Councils<\/h3>[\s\S]*council-of-nicaea-325\.html/);
  assert.match(page, /<h2>Open Questions<\/h2>/);
  assert.match(page, /<p class="source-group">Their own words<\/p>/);
  assert.match(page, /<p class="source-group">Written about them<\/p>/);
  assert.doesNotMatch(page, /No sources recorded/);
  assert.match(read('tree/josephus.html'), /<p class="kind-label">Outside witness<\/p>/);
  assert.doesNotMatch(page, /<p class="kind-label">Outside witness<\/p>/);
});

test('a person page shows each other name with its note beside it', () => {
  const c = structuredClone(census);
  c.movements.find(m => m.id === 'frumentius').card.otherNames = [{ name: 'Abba Salama of Axum', note: 'a note' }, 'Frumentios'];
  const page = generate(c)('tree/frumentius.html');
  assert.match(page, /<p class="ident">Also called Abba Salama of Axum \(a note\), Frumentios<\/p>/);
});

test('the map card shows each other name with its note beside it, and drops one that is the entry\'s own name', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /\.map\(n=>typeof n==='string'\?\{name:n\}:n\)\.filter\(o=>normName\(o\.name\)!==normName\(fullName\)\)\.map\(o=>o\.note\?`\$\{o\.name\} \(\$\{o\.note\}\)`:o\.name\)/);
});

test('a page with nothing in its own record leaves the record heading out', () => {
  assert.doesNotMatch(generate(census)('tree/bede-of-jarrow.html'), /<h2>In Its Own Record<\/h2>/);
});

test('the map draws major councils in their own column, off the rivers, and a council opens its own card', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /const councilEntries=DATA\.movements\.filter\(m=>m\.kind===COUNCIL_KIND\);/);
  assert.match(map, /DATA\.movements=DATA\.movements\.filter\(m=>m\.kind!==COUNCIL_KIND\);/);
  assert.match(map, /\[COUNCIL_KIND\]:'Major council'/);
  assert.match(map, /if\(councilById\[m\.id\]\)\{openCouncilCard\(m\);return;\}/);
  assert.match(map, /const x0=Math\.min\(\.\.\.cols\.map\(c=>c\.left\)\)-COUNCIL_GAP;/);
  assert.match(map, /c\._y=Math\.max\(yearToY\(c\.start\),lastY\+COUNCIL_ROW\)/);
  assert.match(map, /cap\.textContent='Major councils';/);
});

test('Who is a mark: a group figure with a count for each river in each era, and a single figure with a count beside each tradition, even for one person', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /class:'who-pill river-pill'/);
  assert.match(map, /class:'who-pill prof-pill'/);
  const river = map.slice(map.indexOf('function renderWhoPills'), map.indexOf('function whoFigure'));
  assert.match(river, /groupGlyph\(\)/);
  assert.match(river, /t\.textContent=String\(n\)/);
  assert.doesNotMatch(river, /n===1\?''/);
  const figure = map.slice(map.indexOf('function whoFigure'), map.indexOf('function setWhoMark'));
  assert.match(figure, /personGlyph/);
  assert.match(figure, /cn\.textContent=String\(n\)/);
  assert.doesNotMatch(figure, /groupGlyph/);
  assert.doesNotMatch(map.slice(map.indexOf('function renderWhoPills'), map.indexOf('function setWhoMark')), /textContent='Who'/);
});

test('the map\'s own script parses', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const open = map.indexOf('<script>\n"use strict";');
  assert.ok(open > 0);
  const code = map.slice(open + '<script>'.length, map.indexOf('</script>', open));
  assert.doesNotThrow(() => new vm.Script(code));
});

test('a person card with printed originals shows them, and its references, below the brief', () => {
  const m = census.movements.find(x => x.card && x.card.quotationOriginals && x.card.quotationOriginals.length);
  const page = generate(census)(`tree/${m.id}.html`);
  assert.match(page, /<p class="quotes-note">Quotations are given in our modern English\. The printed wording of each is below\.<\/p><details class="quotes-panel"><summary>Quotations and references<\/summary>/);
  assert.ok(page.indexOf('class="reading"') < page.indexOf('class="quotes-panel"'));
  const e = m.card.quotationOriginals[0];
  assert.ok(page.includes(e.printed.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;')));
  assert.match(page, /<p class="source-group">References<\/p>/);
  const c = structuredClone(census);
  const n = c.movements.find(x => x.id === m.id);
  delete n.card.quotationOriginals; delete n.card.briefReferences;
  assert.doesNotMatch(generate(c)(`tree/${m.id}.html`), /quotes-panel"|quotes-note"/);
});

test('the map card shows the printed originals and references below the brief, collapsed', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /function quotesPanel\(card\)\{/);
  assert.match(map, /<details class="sources-panel quotes-panel"><summary>Quotations and references<\/summary>/);
  assert.match(map, /function briefReadHTML\(text,quotesFrom,sources,entry\)\{\n  let read=briefTextHTML\(text,entry&&entry\.briefParts\);\n  if\(quotesFrom&&quotesFrom\.quotationOriginals&&quotesFrom\.quotationOriginals\.length\)read\+=QUOTES_NOTE;\n  if\(quotesFrom\)read\+=quotesPanel\(quotesFrom\);\n  return read\+briefSourcesHTML\(sources\)\+notesLinkHTML\(entry&&entry\.id\);/);
  assert.match(map, /return src\?briefPlayerHTML\(src,len,read,entryParts\(entry\)\):foldHTML\('Read the brief',len,\[\['',read\]\],'brief-fold',true\);/);
  assert.match(map, /briefReadHTML\(p\.longDescription,card,card\.briefSources,p\),p\)/);
});

test('a council page shows how it worked, the printed wording behind its quotations, and its story with recording', () => {
  // Its own recordings folder: an empty tree manifest, and a docstory manifest made from the story's current text.
  const nicaea = census.movements.find(m => m.id === 'council-of-nicaea-325');
  const audio = path.join(tempDir('tree-audio-'), 'tree');
  fs.mkdirSync(audio); fs.mkdirSync(path.join(path.dirname(audio), 'docstories'));
  fs.writeFileSync(path.join(audio, 'manifest.json'), '{}');
  const hash = crypto.createHash('sha256').update(nicaea.documentedStories[0].text).digest('hex').slice(0, 16);
  fs.writeFileSync(path.join(path.dirname(audio), 'docstories', 'manifest.json'), JSON.stringify({ 'council-of-nicaea-325-0': { hash } }));
  const page = generate(census, audio)('tree/council-of-nicaea-325.html');
  assert.match(page, /<h3>How the Council Worked<\/h3>/);
  assert.match(page, /<details class="quotes-panel"><summary>Quotations and references<\/summary>/);
  assert.ok(page.indexOf('class="reading"') < page.indexOf('class="quotes-panel"'));
  assert.match(page, /<h3 id="story-1">How Nicaea decided<\/h3><div class="narration"><audio controls preload="none" src="\.\.\/audio\/docstories\/council-of-nicaea-325-0\.mp3">/);
  const c = structuredClone(census);
  c.movements.find(m => m.id === 'council-of-nicaea-325').documentedStories[0].text += ' Changed.';
  assert.doesNotMatch(generate(c, audio)('tree/council-of-nicaea-325.html'), /audio\/docstories\/council-of-nicaea-325-0\.mp3/);
});

test('every page names its own address for search engines, and the sitemap lists those addresses', () => {
  const read = generate(structuredClone(census));
  const m = census.movements.find(x => !x.kind);
  const page = read(`tree/${m.id}.html`);
  assert.match(page, new RegExp(`<link rel="canonical" href="https://www.churchfamilytree.com/tree/${m.id}">`));
  assert.match(page, /<meta property="og:image" content="https:\/\/www.churchfamilytree.com\/share\/church-family-tree.jpg">/);
  assert.match(read('about.html'), /<link rel="canonical" href="https:\/\/www.churchfamilytree.com\/about">/);
  assert.match(read('license.html'), /<link rel="canonical" href="https:\/\/www.churchfamilytree.com\/license">/);
  const sitemap = read('sitemap.xml');
  assert.ok(sitemap.includes('<loc>https://www.churchfamilytree.com/about</loc>'));
  assert.ok(!sitemap.includes('.html</loc>'));
});

test('the page for a missing address links back with absolute paths and asks not to be indexed', () => {
  const page = generate(structuredClone(census))('404.html');
  assert.match(page, /<h1>Page not found<\/h1>/);
  assert.match(page, /<meta name="robots" content="noindex">/);
  assert.doesNotMatch(page, /(href|src)="(?!\/|https?:|#|mailto:)/);
});

const DESCENT = new Set(['gave rise to', 'continued as']);
const kindOf = (id) => (census.movements.find(m => m.id === id) || {}).kind || 'tradition';
const bothTraditions = (e) => kindOf(e.from) === 'tradition' && kindOf(e.to) === 'tradition';
const descentEdges = census.edges.filter(e => DESCENT.has(e.type) && bothTraditions(e));
const isTrad = (m) => kindOf(m.id) === 'tradition';
const withLine = census.movements.find(m => isTrad(m) && descentEdges.some(e => e.to === m.id) && descentEdges.some(e => e.from === m.id));
const noLine = census.movements.find(m => isTrad(m) && !descentEdges.some(e => e.from === m.id || e.to === m.id));
const between = (page, from, to) => { const a = page.indexOf(from); const b = page.indexOf(to, a); return page.slice(a, b < 0 ? undefined : b); };

test('a tradition page shows a lineage line, then its direct line, then everything else', () => {
  const page = generate(census)(`tree/${withLine.id}.html`);
  assert.match(page, /<nav class="lineage-strip" aria-label="Direct line of descent">/);
  assert.ok(page.indexOf('class="lineage-strip"') < page.indexOf('<h2>About This Tradition</h2>'));
  assert.match(page, /<h2>Connections<\/h2>/);
  const at = (h) => page.indexOf(`<h3>${h}</h3>`);
  assert.ok(at('Descended from') > 0 && at('Descended from') < at('Direct descendants'));
  const parents = between(page, '<h3>Descended from</h3>', '<h3>Direct descendants</h3>');
  const kids = between(page, '<h3>Direct descendants</h3>', 'lineage-rest-heading');
  for (const e of descentEdges.filter(x => x.to === withLine.id)) assert.ok(parents.includes(`href="${e.from}.html"`), `parent ${e.from}`);
  for (const e of descentEdges.filter(x => x.from === withLine.id)) assert.ok(kids.includes(`href="${e.to}.html"`), `descendant ${e.to}`);
  assert.match(parents, /class="lineage-kind">(continues|grew out of)</);
});

test('a tradition with no direct line says so, and has no lineage line', () => {
  const page = generate(census)(`tree/${noLine.id}.html`);
  assert.match(page, /<p class="lineage-none">No direct parent is recorded\.<\/p>/);
  assert.match(page, /<p class="lineage-none">No direct descendant is recorded\./);
  assert.doesNotMatch(page, /<nav class="lineage-strip"/);
});

test('people, councils and movements across churches keep the plain list of links', () => {
  const read = generate(census);
  const across = census.movements.find(m => m.kind === 'cross-church movement' && census.edges.some(e => e.from === m.id || e.to === m.id));
  for (const id of ['arius', 'council-of-nicaea-325', across.id]) {
    const page = read(`tree/${id}.html`);
    assert.doesNotMatch(page, /Descended from|Direct descendants/, id);
  }
  assert.doesNotMatch(read(`tree/${across.id}.html`), /class="lineage-strip"/);
  assert.match(read('tree/arius.html'), /<nav class="lineage-strip" aria-label="Their tradition&#039;s direct line">/);
});

test('a descent link to a person or a movement is not listed as a direct descendant', () => {
  const odd = census.edges.find(e => DESCENT.has(e.type) && !bothTraditions(e) && kindOf(e.from) === 'tradition');
  const page = generate(census)(`tree/${odd.from}.html`);
  const direct = between(page, '<h3>Direct descendants</h3>', 'lineage-rest-heading');
  assert.ok(!direct.includes(`href="${odd.to}.html"`), 'it must sit with the other links');
  assert.ok(page.includes(`href="${odd.to}.html"`));
});

test('a break has no direction, as the Method page says', () => {
  const brk = census.edges.find(e => e.type === 'broke with' && bothTraditions(e));
  const page = generate(census)(`tree/${brk.from}.html`);
  assert.match(page, /<h3>Broke With<\/h3>/);
  assert.doesNotMatch(page, /this broke with|broke with this/);
});

test('the map card and the tradition pages sort links the same way', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const gen = fs.readFileSync(path.join(root, 'Build/tools/generate_tree_pages.mjs'), 'utf8');
  assert.match(map, /const DESCENT_TYPES=new Set\(\['gave rise to','continued as'\]\)/);
  assert.match(gen, /const DESCENT_TYPES = new Set\(\['gave rise to', 'continued as'\]\)/);
  for (const h of ['Descended from', 'Direct descendants', 'Influence, argument and contact']) {
    assert.ok(map.includes(h), `the map card lacks "${h}"`);
    assert.ok(gen.includes(h), `the page generator lacks "${h}"`);
  }
  assert.ok(map.includes('Broke with') && gen.includes('Broke With'));
  const method = JSON.parse(fs.readFileSync(path.join(root, 'Build/tools/tree_site_pages.json'), 'utf8')).method.sections;
  assert.ok(method.some(s => s.heading === 'Direct descendants and influence'));
});

// The card layout (Stage Two Kit, sections 1 and 2; Decision-Log "The card site build", 2026-11-26).
const sampleTimeline = () => [
  { when: 'Around 200 to 217', headline: 'Zephyrinus, and the quarrel', witness: 'Most of this comes from Hippolytus.', lines: [
    { when: 'Around 200', text: 'Zephyrinus followed Victor.', reference: 'Eusebius, Church History 5.28' },
    { when: 'date unknown', text: 'Natalius came back.', reference: 'Eusebius, Church History 5.28', note: 'A wonder, in its witness\'s voice' }] },
  { when: '251', headline: 'Cornelius, and the split', lines: [{ when: '251', text: 'Cornelius was made bishop.', reference: 'Cyprian, Letter 55' }] }
];

test('a tradition page runs in the card\'s order: short description, line, brief with its old sources, then the menu', () => {
  const c = structuredClone(census);
  const m = c.movements.find(x => x.id === 'roman-church-third-century');
  Object.assign(m, { shortDescription: 'A short description.', timeline: sampleTimeline(), uncertain: ['What Callistus meant.'], briefSources: [{ title: 'Refutation of All Heresies, Book IX', author: 'Hippolytus' }] });
  const page = generate(c)(`tree/${m.id}.html`);
  const at = s => page.indexOf(s);
  assert.ok(at('<p class="short-desc">A short description.</p>') > 0);
  assert.ok(at('class="short-desc"') < at('class="lineage-strip"') && at('class="lineage-strip"') < at('<h2>About This Tradition</h2>'));
  assert.match(page, /<p class="source-group">Sources for this brief<\/p><ul class="sources-list"><li>Hippolytus, Refutation of All Heresies, Book IX<\/li>/);
  const order = ['About This Tradition', 'Timeline', 'People and Stories', 'Connections', 'Legacy and Today', 'Open Questions', 'Sources'].map(h => at(`<h2>${h}</h2>`));
  assert.ok(order.every(i => i > 0), 'every section shows');
  assert.deepEqual(order, [...order].sort((a, b) => a - b));
  assert.match(page, /<button type="button" class="tl-all" hidden>Open every period<\/button><details class="tl-period"><summary><span class="tl-pw">Around 200 to 217<\/span> <span class="tl-ph">Zephyrinus, and the quarrel<\/span><\/summary><p class="tl-wit">Most of this comes from Hippolytus\.<\/p>/);
  assert.match(page, /<li class="undated"><span class="tl-when">date unknown<\/span> Natalius came back\. <span class="source-note">\(Eusebius, Church History 5\.28\)<\/span><span class="tl-note">A wonder, in its witness&#039;s voice<\/span><\/li>/);
  assert.match(page, /<script>document\.querySelectorAll\('\.tl-all'\)/);
  assert.match(page, /<h2>Open Questions<\/h2>\s*<ul><li>What Callistus meant\.<\/li><\/ul>/);
  assert.match(page, /<h3>Why It Is on the Tree<\/h3>/);
});

test('a page with none of the new fields shows its other sections, and no timeline control', () => {
  const page = generate(census)('tree/donatism.html');
  assert.doesNotMatch(page, /<h2>Timeline<\/h2>|<h2>Open Questions<\/h2>|class="tl-all"|Sources for this brief/);
  for (const h of ['People and Stories', 'Connections', 'Legacy and Today', 'Sources']) assert.match(page, new RegExp(`<h2>${h}</h2>`), h);
});

test('a recorded brief keeps its text behind Read along; an unrecorded one shows it open', () => {
  const audio = path.join(tempDir('tree-audio-'), 'tree');
  fs.mkdirSync(audio); fs.writeFileSync(path.join(audio, 'manifest.json'), '{}');
  const open = generate(census, audio)('tree/ambrose-of-milan.html');
  assert.doesNotMatch(open, /class="read-along"/);
  assert.match(open, /<h2>About This Person<\/h2>[\s\S]*?<div class="reading">/);
  const recorded = generate(census)('tree/ambrose-of-milan.html');
  assert.match(recorded, /<audio controls preload="none" src="\.\.\/audio\/tree\/ambrose-of-milan\.mp3"><\/audio>(<div class="bp-next" hidden>.*?<\/ul><\/div>)?\s*<\/div>\s*<details class="read-along"><summary>Read along<\/summary><div class="reading">/);
});

test('modern works sit apart from the old sources', () => {
  const page = generate(census)('tree/john-chrysostom.html');
  assert.match(page, /<h2>Sources<\/h2>[\s\S]*<h3>Modern Works<\/h3><ul class="sources-list"><li>Socrates and Sozomenus/);
});

test('the map shows a story\'s modern works under its sources', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const body = map.slice(map.indexOf('function docStoriesHTML('), map.indexOf('function wireDocStories('));
  assert.ok(body.indexOf('modernWorksHTML(s.modernWorks)') > body.indexOf('s.sources.map('), 'modern works come after the sources');
  assert.match(body, /<p class="source-group">Modern works<\/p>/);
});

test('the map card: one layout for every kind, the line opens the Family line view, and era cards open again', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /--link-line:#7fd3ff;/);
  assert.doesNotMatch(map, /#2e9e4f/);
  assert.match(map, /const MENU_ORDER=\['timeline','people','own','connections','legacy','questions','sources'\];/);
  assert.match(map, /const lb=panelBody\.querySelector\('\.line-btn'\); if\(lb\)lb\.addEventListener\('click',\(\)=>showConnections\(m,true\)\);/);
  assert.match(map, /if\(home\)\{const lb=panelBody\.querySelector\('\.line-btn'\); if\(lb\)lb\.addEventListener\('click',\(\)=>showConnections\(home,true,\{name:p\.shortName\|\|p\.name,open:\(\)=>openPersonCard\(P\)\}\)\);\}/);
  assert.match(map, /function openEraCard\(i\)\{/);
  assert.match(map, /function goIntoEra\(i\)\{/);
  assert.match(map, /peekStrip\.querySelector\('\.pk-open'\)\.addEventListener\('click',\(\)=>\{if\(connBack\)connBack\.open\(\);/);
  for (const fn of ['openPanelNow', 'openPersonCardNow', 'openCouncilCard', 'openEraCard']) {
    const body = map.slice(map.indexOf(`function ${fn}(`), map.indexOf('\n}\n', map.indexOf(`function ${fn}(`)));
    const order = ["'Timeline'", "'People and stories'", "'Connections'", "'Open questions'", "'Sources'"].map(t => body.indexOf(`foldHTML(${t}`)).filter(i => i >= 0);
    assert.deepEqual(order, [...order].sort((a, b) => a - b), `${fn}: the menu runs in the kit's order`);
    assert.ok(body.indexOf('shortDescHTML(') < body.indexOf("foldHTML('Timeline'"), `${fn}: the short description comes first`);
  }
});

// A brief in parts (census briefParts): one recording, the parts as chapters.
const partsEntry = census.movements.find(x => x.longDescription && !x.briefParts && x.longDescription.split('\n\n').length >= 3 && !fs.existsSync(path.join(root, `cic-website/data/worlds/${x.id}.json`)));
const partsCensus = () => {
  const c = structuredClone(census), m = c.movements.find(x => x.id === partsEntry.id), n = m.longDescription.split('\n\n').length;
  m.briefParts = [{ title: 'How it began', paragraphs: 1 }, { title: 'What it became & why', paragraphs: n - 1 }];
  return c;
};
const recordedAudio = m => {
  const dir = tempDir('tree-audio-');
  fs.writeFileSync(path.join(dir, 'manifest.json'), JSON.stringify({ [m.id]: { file: `${m.id}.mp3`, bytes: 1, md5: 'x', text_sha256: crypto.createHash('sha256').update(m.longDescription, 'utf8').digest('hex') } }));
  return dir;
};

test('a recorded brief in parts lists its parts under the player, each a link to its heading, with a heading before each part', () => {
  const page = generate(partsCensus(), recordedAudio(partsEntry))(`tree/${partsEntry.id}.html`);
  const paras = partsEntry.longDescription.split('\n\n');
  const sha = crypto.createHash('sha256').update(partsEntry.longDescription, 'utf8').digest('hex');
  assert.match(page, new RegExp(`<div class="bp" data-brief-id="${partsEntry.id}" data-name="[^"]+" data-text-sha256="${sha}" data-paragraphs="${paras.length}" data-duration="0">`));
  assert.match(page, new RegExp(`<audio controls preload="none" src="\\.\\./audio/tree/${partsEntry.id}\\.mp3"></audio><p class="bp-inbrief">In this brief</p><ol class="bp-parts" aria-label="Parts of the brief"><li><a class="bp-part" href="#part-1" data-para="0"><span class="bp-n">1</span><span class="bp-t">How it began</span><span class="bp-len"></span></a></li><li><a class="bp-part" href="#part-2" data-para="1"><span class="bp-n">2</span><span class="bp-t">What it became &amp; why</span><span class="bp-len"></span></a></li></ol>`));
  assert.match(page, /<div class="reading"><h3 class="brief-part-title" id="part-1" tabindex="-1">1 · How it began<\/h3><p>[^<]+<\/p><h3 class="brief-part-title" id="part-2" tabindex="-1">2 · What it became &amp; why<\/h3><p>/);
  assert.equal(page.match(/<div class="reading">[\s\S]*?<\/div>/)[0].match(/<p>/g).length, paras.length);
  assert.match(page, /fetch\('\.\.\/audio\/tree\/paragraph-times\.json'\)/);
  const script = page.match(/<script>(\(function \(\) \{[\s\S]*?)<\/script>/)[1];
  assert.doesNotThrow(() => new vm.Script(script), 'the player script parses');
  assert.doesNotMatch(page, /narration-player\.js/, 'the brief player alone plays the brief');
});

test('an unrecorded brief in parts shows its headings and no part buttons; a brief whose counts do not add up reads as one', () => {
  const audio = tempDir('tree-audio-');
  fs.writeFileSync(path.join(audio, 'manifest.json'), '{}');
  const open = generate(partsCensus(), audio)(`tree/${partsEntry.id}.html`);
  assert.match(open, /<h3 class="brief-part-title" id="part-1" tabindex="-1">1 · How it began<\/h3>/);
  assert.doesNotMatch(open, /class="bp-part"|class="bp"|data-brief-id|paragraph-times\.json/);
  const c = partsCensus();
  c.movements.find(x => x.id === partsEntry.id).briefParts[0].paragraphs = 99;
  assert.doesNotMatch(generate(c, recordedAudio(partsEntry))(`tree/${partsEntry.id}.html`), /class="brief-part-title"|class="bp-part"|class="bp-parts"/);
});

test('a brief without parts renders as before: one paragraph for each blank-line paragraph, no part controls', () => {
  const page = generate(census, recordedAudio(partsEntry))(`tree/${partsEntry.id}.html`);
  const paras = partsEntry.longDescription.split('\n\n');
  const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;');
  assert.ok(page.includes(`<div class="reading">${paras.map(p => `<p>${esc(p.trim())}</p>`).join('')}</div>`));
  assert.match(page, /<div class="bp" data-brief-id=/);
  assert.doesNotMatch(page, /class="brief-part-title"|class="bp-part"|class="bp-parts"|class="notes-link"/);
});

test('the brief splits into paragraphs on a blank line only, as the map card and the paragraph times do', () => {
  const c = structuredClone(census), m = c.movements.find(x => x.id === partsEntry.id);
  m.longDescription = 'First line\nstill the first paragraph.\n\nThe second paragraph.';
  const page = generate(c)(`tree/${m.id}.html`);
  assert.ok(page.includes('<div class="reading"><p>First line\nstill the first paragraph.</p><p>The second paragraph.</p></div>'));
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /const briefParagraphs=text=>text\.split\('\\n\\n'\);/);
  assert.match(fs.readFileSync(path.join(root, 'Build/tools/align_tree_narration.py'), 'utf8'), /return text\.split\("\\n\\n"\)/);
});

test('a brief with a title of its own shows it in the player and above the text', () => {
  const c = structuredClone(census), m = c.movements.find(x => x.id === partsEntry.id);
  m.briefTitle = 'A Told Title';
  const page = generate(c, recordedAudio(partsEntry))(`tree/${m.id}.html`);
  assert.match(page, /<div class="bp" data-brief-id="[^"]+" data-name="A Told Title"/);
  assert.match(page, /<div class="reading"><h3>A Told Title<\/h3><p>/);
});

test('a film with a sources text makes its brief\'s notes page from the history part, without markup left over', () => {
  const read = generate(census);
  const films = Object.entries(JSON.parse(fs.readFileSync(path.join(root, 'cft-website/video/manifest.json'), 'utf8'))).filter(([, v]) => v.sources);
  assert.ok(films.length > 0);
  for (const [id] of films) {
    const page = read(`tree/notes/${id}.html`);
    assert.equal(page, fs.readFileSync(path.join(root, 'cft-website/tree/notes', `${id}.html`), 'utf8'));
    assert.match(page, /<div class="notes-scroll"><table>/);
    assert.doesNotMatch(page.slice(page.indexOf('<main')), /\*\*|\| |^#/m);
  }
});

test('the notes switch shows at the end of the read-along only when the brief has a notes page', () => {
  const notes = tempDir('tree-notes-');
  const page = () => generate(census, recordedAudio(partsEntry), ['--notes', notes])(`tree/${partsEntry.id}.html`);
  assert.doesNotMatch(page(), /class="notes-link"/);
  fs.writeFileSync(path.join(notes, `${partsEntry.id}.html`), '<!doctype html>');
  assert.match(page(), new RegExp(`<p class="notes-link"><a href="notes/${partsEntry.id}\\.html">Open the sources and notes for this brief</a></p></details>`));
});

test('the map card has the tree pages\' player: a play card, a track, skips, speed, stop after part, a list of its brief, people and stories, and the notes switch', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.ok(map.includes('`<h4 class="brief-part-title" tabindex="-1">${i+1} · ${esc(x.title)}</h4>`'));
  assert.ok(map.includes('<p class="bp-label">${story?\'A story\':\'The brief\'} · <span class="bp-lname"></span></p>'));
  assert.ok(map.includes('<div class="bp-card"><div class="bp-main"><div class="bp-head"><button type="button" class="brief-play"></button><div class="bp-now"><p class="bp-sub"></p><p class="bp-title"></p><p class="bp-pnow" hidden></p></div></div>'));
  assert.ok(map.includes('<button type="button" class="bp-btn brief-part-stop" aria-pressed="false" hidden>Stop after part</button>'));
  assert.ok(map.includes('<div class="bp-menu"><div class="bp-mlist" role="region" aria-label="Audio for this card"><p class="bp-inbrief bp-cardname"></p>'));
  assert.ok(map.includes('(parts?`<ol class="brief-parts" aria-label="Parts of the brief">${parts.map((x,i)=>`<li><button type="button" class="brief-part"><span class="bp-n">${i+1}</span><span class="bp-t">${esc(x.title)}</span><span class="bp-len"></span></button></li>`).join(\'\')}</ol>`'));
  assert.ok(map.includes('<p class="bp-inbrief">Tradition</p>') && map.includes('<p class="bp-inbrief">People</p>') && map.includes('<p class="bp-inbrief">Stories</p>'));
  assert.ok(map.includes('<label><input type="checkbox" class="brief-auto"> Play briefs when a card opens</label>'));
  assert.ok(map.includes('<a href="tree/notes/${esc(id)}.html">Open the sources and notes for this brief</a>'));
  for (const fn of ['openPersonCardNow', 'openPanelNow', 'openCouncilCard']) {
    const body = map.slice(map.indexOf(`function ${fn}(`), map.indexOf('\n}\n', map.indexOf(`function ${fn}(`)));
    assert.match(body, /briefReadHTML\((\w)\.longDescription,\w+,\w+\.briefSources,\1\),\1\)/, `${fn} passes its entry for parts and notes`);
  }
});

test('the map card\'s list holds a built world\'s story and legacy recordings, under headings that name them, and shows a scroll bar; a story card\'s own row is the story', async () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const fn = name => map.match(new RegExp(`function ${name}\\([\\s\\S]*?\\n\\}`))[0];
  const { narrationUrls } = await import(path.join(root, 'cic-website/assets/orientation-render.mjs'));
  const builtWorldPieces = new Function(`${fn('builtWorldPieces')}; return builtWorldPieces;`)();
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'cft-website/audio/worlds-tree/manifest.json'), 'utf8'));
  const narratorWorld = new Function(`${fn('narratorWorld')}; return narratorWorld;`)();
  for (const [id, e] of Object.entries(manifest)) {
    const source = JSON.parse(fs.readFileSync(path.join(root, 'cic-website/data/worlds', `${id}.json`), 'utf8'));
    const { stories, legacy } = builtWorldPieces({ compiled: narratorWorld(source, e), narr: narrationUrls(e, 'audio/worlds-tree/') });
    const want = e._pieces.filter(k => k.startsWith('docstory-')).map(k => `audio/worlds-tree/${e[k].file}`);
    assert.deepEqual(stories.map(s => s.src).sort(), want.sort(), `${id}: every story recording is listed once`);
    const titles = new Map(source.orientation.documented_stories.map(s => [s.story_id, s.title]));
    stories.forEach(s => assert.equal(s.title, titles.get(s.id), `${id}: a story row carries the title its card shows`));
    assert.equal(legacy, e.legacy ? `audio/worlds-tree/${e.legacy.file}` : null, `${id}: the legacy recording is listed`);
  }
  const fill = fn('fillListenMenu');
  assert.match(fill, /BUILT_WORLD_IDS\.has\(m\.id\)\?builtWorldNarration\(m\.id\)\.then\(builtWorldPieces\)/);
  assert.ok(fill.includes('<p class="bp-inbrief">Legacy</p>'));
  assert.ok(map.includes("const PICK_WORD={story:['A story · ','Story'],legacy:['The legacy · ','Legacy']};"));
  assert.ok(map.includes("briefPlayerHTML(`audio/stories/${s.id}.mp3`,'',briefTextHTML(s.text),null,'story')"), 'a story card\'s own recording is marked as a story');
  assert.match(map, /PICK_WORD\[own\?el\.dataset\.ownKind:el\.dataset\.playKind\]/);
  assert.match(map, /#panel \.bp-mlist::-webkit-scrollbar\{width:8px\}/);
  assert.match(map, /@supports not selector\(::-webkit-scrollbar\)\{#panel \.bp-mlist\{scrollbar-width:thin;scrollbar-color:/);
});

test('a recorded brief ends with Keep listening: its people, its stories and where it led, each by name with a link', () => {
  const tradition = census.movements.find(m => m.longDescription && (!m.kind || m.kind === 'tradition') && (m.people || []).some(p => p.person)
    && census.edges.some(e => e.from === m.id && e.type === 'gave rise to' && census.movements.some(x => x.id === e.to && (!x.kind || x.kind === 'tradition'))));
  const c = structuredClone(census), m = c.movements.find(x => x.id === tradition.id);
  m.documentedStories = [{ title: 'A told story', text: 'The story.' }];
  const page = generate(c, recordedAudio(m))(`tree/${m.id}.html`);
  const panel = page.match(/<div class="bp-next" hidden>[\s\S]*?<\/ul><\/div>/)[0];
  const person = c.movements.find(x => x.id === m.people.find(p => p.person).person);
  const child = c.movements.find(x => x.id === c.edges.find(e => e.from === m.id && e.type === 'gave rise to' && c.movements.some(y => y.id === e.to && (!y.kind || y.kind === 'tradition'))).to);
  const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;');
  assert.ok(panel.includes('<p class="bp-next-title">Keep listening</p>'));
  assert.ok(panel.includes(`<a class="bp-link" href="${person.id}.html">`) && panel.includes(`<span class="bp-ln">${esc(person.name)}</span>`));
  assert.ok(panel.includes('<a class="bp-link" href="#story-1"><span class="bp-ico bp-ico-read">') && panel.includes('Story · read on this page'));
  assert.ok(panel.includes('<p class="bp-group">Where it led</p>') && panel.includes(`<a class="bp-link" href="${child.id}.html">`) && panel.includes('grew out of this one'));
  assert.match(page, /<h3 id="story-1">A told story<\/h3>/);
});

test('every released notes page carries the tree look it shares with the tree pages', () => {
  const dir = path.join(root, 'cft-website/tree/notes');
  const css = fs.readFileSync(path.join(root, 'Build/tools/tree_chrome/page.css'), 'utf8').trimEnd();
  const header = fs.readFileSync(path.join(root, 'Build/tools/tree_chrome/header.html'), 'utf8').trimEnd().replaceAll('{up}', '../../');
  const pages = fs.readdirSync(dir).filter(f => f.endsWith('.html'));
  assert.ok(pages.length > 0);
  for (const f of pages) {
    const page = fs.readFileSync(path.join(dir, f), 'utf8');
    assert.ok(page.includes(css), `${f}: rebuild it with the engine's checks/build_notes.py`);
    assert.ok(page.includes(header), `${f}: its header differs from the tree's`);
    assert.ok(page.includes(`<a href="../${f}">`), `${f}: links back to its tree page`);
  }
});

const videoEntry = census.movements.find(m => m.id === 'post-apostolic-house-church');
const treeRec = JSON.parse(fs.readFileSync(path.join(root, 'cft-website/audio/tree/manifest.json'), 'utf8'))[videoEntry.id];
function videoDir(entry) {
  const dir = tempDir('tree-video-');
  fs.copyFileSync(path.join(root, 'cft-website/video/post-apostolic-house-church.jpg'), path.join(dir, 'poster.jpg'));
  fs.writeFileSync(path.join(dir, 'manifest.json'), JSON.stringify({ [videoEntry.id]: entry }));
  return dir;
}
const matching = { youtube: 'abcDEF12_-z', poster: 'poster.jpg', seconds: 790, text_sha256: treeRec.text_sha256, audio_bytes: treeRec.bytes };

test('a brief video shows as a still with a play button, and nothing on the page loads from YouTube before the click', () => {
  const page = generate(census, null, ['--video', videoDir(matching)])(`tree/${videoEntry.id}.html`);
  assert.match(page, /<button type="button" class="lw-b" data-lw="listen" aria-pressed="false">[\s\S]*?Voice only · \d+:\d\d/);
  assert.match(page, /<button type="button" class="lw-b" data-lw="watch" data-youtube="abcDEF12_-z"[\s\S]*?Film · 13:10/);
  assert.match(page, /<img src="\.\.\/video\/poster\.jpg" alt=""/);
  assert.ok(page.indexOf('data-lw="watch"') < page.indexOf('data-lw="listen"'), 'Watch comes first');
  const markup = page.replace(/<script>[\s\S]*?<\/script>/g, '');
  assert.doesNotMatch(markup, /youtube\.com|ytimg|<iframe/);
  assert.match(page, /<script src="\.\.\/assets\/film\.js"><\/script>/);
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  assert.match(map, /<script src="assets\/film\.js" defer><\/script>/);
  assert.match(fs.readFileSync(path.join(root, 'cft-website/assets/film.js'), 'utf8'), /youtube-nocookie\.com\/embed\//);
});

test('a brief video is left off until it has a YouTube id, and while its recording or text differs from the page', () => {
  for (const entry of [{ ...matching, youtube: '' }, { ...matching, text_sha256: 'x' }, { ...matching, audio_bytes: 1 }]) {
    const page = generate(census, null, ['--video', videoDir(entry)])(`tree/${videoEntry.id}.html`);
    assert.doesNotMatch(page, /class="lw"|youtube/);
  }
});

test('a story\'s film shows on its story while the page tells the text it was made from, and not after a change', () => {
  const key = Object.keys(JSON.parse(fs.readFileSync(path.join(root, 'cft-website/video/manifest.json'), 'utf8'))).find(k => !census.movements.some(m => m.id === k));
  const id = key.replace(/-\d+$/, ''), at = Number(key.slice(id.length + 1));
  const page = generate(census)(`tree/${id}.html`), story = page.slice(page.indexOf(`<h3 id="story-${at + 1}">`));
  assert.match(story, /^<h3 id="story-\d+">[^<]+<\/h3><button type="button" class="story-film" data-youtube="[\w-]{11}"/);
  const c = structuredClone(census);
  c.movements.find(m => m.id === id).documentedStories[at].text += ' More.';
  assert.doesNotMatch(generate(c)(`tree/${id}.html`), /class="story-film"/);
});

test('a brief video id that is not a YouTube id stops the build', () => {
  assert.throws(() => generate(census, null, ['--video', videoDir({ ...matching, youtube: 'https://youtu.be/abc' })]));
});

test('the privacy page says what a brief video loads, and when', () => {
  const page = generate(census)('privacy.html');
  assert.match(page, /<section id="other-services">/);
  assert.match(page, /The page loads nothing from YouTube until you press Watch\./);
});

test('a map story shows its player only when its recording exists: a story with no mp3 is listed, opens as text, and a listed story has no mp3', () => {
  const map = fs.readFileSync(path.join(root, 'cft-website/index.html'), 'utf8');
  const listed = new Set([...map.match(/const STORIES_WITHOUT_RECORDING=new Set\(\[([^\]]*)\]\)/)[1].matchAll(/'([^']+)'/g)].map(m => m[1]));
  const recorded = new Set(fs.readdirSync(path.join(root, 'cft-website/audio/stories')).filter(f => f.endsWith('.mp3')).map(f => f.slice(0, -4)));
  for (const s of census.stories) assert.ok(recorded.has(s.id) !== listed.has(s.id), `${s.id}: a story has a recording or is listed without one, never both and never neither`);
  for (const id of listed) assert.ok(census.stories.some(s => s.id === id), `${id}: a listed story is in the census`);
  const outdated = [...map.match(/const STORIES_RECORDED_BEFORE_CORRECTION=new Set\(\[([^\]]*)\]\)/)[1].matchAll(/'([^']+)'/g)].map(m => m[1]);
  for (const id of outdated) assert.ok(recorded.has(id) && !listed.has(id) && census.stories.some(s => s.id === id), `${id}: a story corrected since its recording is in the census and has that recording`);
  assert.ok(map.includes("STORIES_WITHOUT_RECORDING.has(s.id)||STORIES_RECORDED_BEFORE_CORRECTION.has(s.id)?foldHTML('Read the story'"), 'an unrecorded story, or one corrected since its recording, opens its text on the card with no player');
});

test('a Church in Conversation recording marked withheld has no player, on its page or on a rebuilt one', async () => {
  const { narrationUrls } = await import('../../cic-website/assets/orientation-render.mjs');
  const urls = narrationUrls({ story: { file: 'w/story.mp3', withheld: 'reason' }, legacy: { file: 'w/legacy.mp3' }, 'docstory-a': { file: 'w/a.mp3', withheld: 'reason' }, 'docstory-b': { file: 'w/b.mp3' } }, 'audio/');
  assert.deepEqual(urls, { story: null, legacy: 'audio/w/legacy.mp3', documented: { a: null, b: 'audio/w/b.mp3' } });
  const page = fs.readFileSync(path.join(root, 'cic-website/traditions/imperial-juridical-christianity.html'), 'utf8');
  for (const file of ['story.mp3', 'docstory-ijc.story.vision-and-alliance.mp3']) assert.ok(!page.includes(`imperial-juridical-christianity/${file}`), `${file} speaks a corrected sentence`);
});

test('a film\'s sources page leads to the entry that shows the film, and has no link when none does', () => {
  const read = generate(census);
  const films = JSON.parse(fs.readFileSync(path.join(root, 'cft-website/video/manifest.json'), 'utf8'));
  for (const f of fs.readdirSync(path.join(root, 'Build/tools/video_sources')).filter(f => f.endsWith('.md'))) {
    const slug = f.slice(0, -3), page = read(`video/${slug}.html`);
    const link = page.match(/<a class="tree-link" href="\.\.\/tree\/([^"#]+)\.html(?:#([^"]+))?"><img src="([^"]+)"/);
    const shown = Object.values(films).find(v => v.sources === slug || v.page === slug);
    assert.equal(Boolean(link), Boolean(shown), slug);
    if (!link) continue;
    const entry = read(`tree/${link[1]}.html`);
    assert.ok(entry.includes(`data-youtube="${shown.youtube}"`), `${slug}: the page it leads to plays the film`);
    if (link[2]) assert.ok(entry.includes(`id="${link[2]}"`), `${slug}: the story is on the page`);
    assert.equal(link[3], shown.poster);
  }
});

test('a film\'s sources page shows every picture with its credit, keeps the table, and is in the sitemap', () => {
  const read = generate(census);
  const page = read('video/the-potters-songs.html');
  const source = fs.readFileSync(path.join(root, 'Build/tools/video_sources/the-potters-songs.md'), 'utf8');
  const pictures = JSON.parse(fs.readFileSync(path.join(root, 'Sandbox/Brief-Videos/episodes/the-potters-songs/pictures.json'), 'utf8'));
  assert.match(page, /<link rel="canonical" href="https:\/\/www\.churchfamilytree\.com\/video\/the-potters-songs">/);
  for (const p of Object.values(pictures)) assert.ok(page.includes(`href="${p.source.replace(/&/g, '&amp;')}"`), p.caption);
  assert.equal((page.match(/<td data-label="Basis">/g) || []).length, (source.match(/^\| .+ \|$/gm) || []).length - 1);
  assert.ok(!/\*\*|&lt;https|^\|/m.test(page.slice(page.indexOf('<main'), page.indexOf('</main>'))));
  assert.match(read('sitemap.xml'), /https:\/\/www\.churchfamilytree\.com\/video\/the-potters-songs</);
});
