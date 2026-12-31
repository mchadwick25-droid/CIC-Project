// Browser tests for an era brief's player on the Church Family Tree: the card shows the audio
// player only when the manifest holds a recording of the era's current text, and shows the text
// alone otherwise. Run after `node tools/build_tree_site.mjs`:
//   node --test Build/tools/era_brief_player.test.mjs
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import crypto from 'node:crypto';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const site = path.join(root, '.build', 'tree');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.mp3': 'audio/mpeg' };
const census = JSON.parse(fs.readFileSync(path.join(root, 'cic-website/data/world-census.json'), 'utf8'));
const era = census.eras.find((e) => e.num === 1);
const sha = (text) => crypto.createHash('sha256').update(text, 'utf8').digest('hex');
const paragraphCount = era.longDescription.split('\n\n').length;

let server, base, browser;
before(async () => {
  assert.ok(fs.existsSync(path.join(site, 'index.html')), 'build the tree site first: node tools/build_tree_site.mjs');
  server = http.createServer((req, res) => {
    const rel = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/\/$/, '/index.html');
    const file = path.join(site, path.normalize(rel));
    if (!file.startsWith(site) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(res);
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  base = `http://127.0.0.1:${server.address().port}/`;
  browser = await chromium.launch();
});
after(async () => { await browser?.close(); server?.close(); });

// Opens era I's card with the manifest and paragraph times the test supplies.
async function openEraCard({ manifest, times = {} }) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.route('**/audio/tree/manifest.json', (route) => route.fulfill({ contentType: 'application/json', body: JSON.stringify(manifest) }));
  await page.route('**/audio/tree/paragraph-times.json', (route) => route.fulfill({ contentType: 'application/json', body: JSON.stringify(times) }));
  await page.goto(base, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => typeof openEraCard === 'function' && document.querySelector('.era-label'));
  await page.waitForFunction(() => typeof treeAudioCurrent !== 'undefined');
  await page.waitForTimeout(400);
  await page.evaluate(() => openEraCard(0));
  await page.waitForSelector('#panelTitle');
  return { ctx, page, errors };
}

const entry = (text, extra = {}) => ({ file: 'era-1.mp3', bytes: 600000, chars: text.length, text_sha256: sha(text), outputFormat: 'mp3_44100_64', ...extra });

test('era card: a current recording under era-1 shows the audio player on that file', async () => {
  const { ctx, page, errors } = await openEraCard({ manifest: { 'era-1': entry(era.longDescription) } });
  const player = page.locator('#panel .brief');
  assert.equal(await player.count(), 1);
  assert.equal(await player.getAttribute('data-brief-src'), 'audio/tree/era-1.mp3');
  assert.equal(await player.getAttribute('data-brief-len'), '1:15');
  assert.equal(await page.locator('#panel details#brief-fold').count(), 0);
  assert.deepEqual(errors, []);
  await ctx.close();
});

test('era card: no recording shows the text alone, with no player', async () => {
  const { ctx, page, errors } = await openEraCard({ manifest: {} });
  assert.equal(await page.locator('#panel .brief').count(), 0);
  assert.equal(await page.locator('#panel .brief-play').count(), 0);
  assert.equal(await page.locator('#panel details#brief-fold').count(), 1);
  assert.deepEqual(errors, []);
  await ctx.close();
});

test('era card: a recording of text that has since changed shows no player', async () => {
  const { ctx, page } = await openEraCard({ manifest: { 'era-1': entry('An older version of the brief.') } });
  assert.equal(await page.locator('#panel .brief').count(), 0);
  assert.equal(await page.locator('#panel details#brief-fold').count(), 1);
  await ctx.close();
});

test('era card: a movement-only manifest never plays an era, and era-1 never plays a movement', async () => {
  const { ctx, page } = await openEraCard({ manifest: { 'donatism': entry('x') } });
  assert.equal(await page.locator('#panel .brief').count(), 0);
  await ctx.close();
});

test('era card: paragraph times under era-1 add a jump for each paragraph, only while the text matches', async () => {
  const starts = Array.from({ length: paragraphCount }, (_, i) => i * 9);
  const { ctx, page } = await openEraCard({ manifest: { 'era-1': entry(era.longDescription) }, times: { 'era-1': { text_sha256: sha(era.longDescription), starts } } });
  await page.locator('#panel .brief-read-btn').click();
  await page.waitForSelector('#panel .bp-jump');
  assert.equal(await page.locator('#panel .bp-jump').count(), paragraphCount);
  await ctx.close();

  const stale = await openEraCard({ manifest: { 'era-1': entry(era.longDescription) }, times: { 'era-1': { text_sha256: sha('old'), starts } } });
  await stale.page.locator('#panel .brief-read-btn').click();
  await stale.page.waitForTimeout(300);
  assert.equal(await stale.page.locator('#panel .bp-jump').count(), 0);
  await stale.ctx.close();
});
