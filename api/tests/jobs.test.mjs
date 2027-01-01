// Tests for the three scheduled jobs that copy the morning results into the database:
//   sweep_apply       - statuses from the daily status sweep
//   screen_apply      - records from the daily eligibility screen
//   kalshi_finalized  - settlements from the hourly Kalshi snapshot
// Each job reads a file from storage. Here a small local server stands in for storage and serves
// recorded-shape files, so the tests need no network and no Cloudflare login. The jobs are started
// through the operator trigger (/v1/admin/run) with a token that exists only inside this test.
// Run: npm test
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { spawn, execFileSync } from 'node:child_process';
import { createServer } from 'node:http';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { randomUUID } from 'node:crypto';
import { SCHEMA_SQL } from '../scripts/d1-schema.mjs';
import { FIXTURE_SQL, IDS } from './fixture.mjs';

const API_DIR = join(dirname(fileURLToPath(import.meta.url)), '..');
const PORT = 8912;
const DATA_PORT = 8913;
const BASE = `http://127.0.0.1:${PORT}`;
const TOKEN = `test-${randomUUID()}`;
const REGIME = 'ciro-26-0215';
const OLD_REGIME = 'ciro-26-0076';
let dev, dir, data;

const iso = (msAgo = 0) => new Date(Date.now() - msAgo).toISOString();
const DAY = 864e5;

// The files the stand-in storage serves. Tests replace entries to model a bad or stale file.
const files = {};
const filler = (n) => Object.fromEntries(Array.from({ length: n }, (_, i) => [`CM-MKT-FILLER${i}`, { status: 'not_eligible', reasons: ['category_not_permitted'] }]));

const market = async (id) => (await (await fetch(`${BASE}/v1/markets/${id}`)).json());
const run = async (step, extra = '', init = {}) => {
  const r = await fetch(`${BASE}/v1/admin/run?step=${step}${extra}`, { method: 'POST', headers: { Authorization: `Bearer ${TOKEN}` }, ...init });
  return { status: r.status, body: await r.json() };
};

before(async () => {
  data = createServer((req, res) => {
    const key = decodeURIComponent(new URL(req.url, 'http://x').pathname.slice(1));
    if (!(key in files)) { res.writeHead(404, { 'content-type': 'application/json' }); res.end('{"error":"not found"}'); return; }
    res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(files[key]));
  });
  await new Promise((r) => data.listen(DATA_PORT, '127.0.0.1', r));

  dir = mkdtempSync(join(tmpdir(), 'cm-jobs-'));
  const sql = join(dir, 'db.sql');
  writeFileSync(sql, SCHEMA_SQL + '\n' + FIXTURE_SQL);
  const env = { ...process.env, CI: '1', WRANGLER_SEND_METRICS: 'false' };
  execFileSync('npx', ['wrangler', 'd1', 'execute', 'clearmarket', '--local', '--persist-to', dir, '--file', sql, '-y'], { cwd: API_DIR, env, stdio: 'pipe' });
  dev = spawn('npx', ['wrangler', 'dev', '--local', '--persist-to', dir, '--port', String(PORT), '--inspector-port', '9312', '--ip', '127.0.0.1',
    '--var', `DATA_BASE:http://127.0.0.1:${DATA_PORT}`, '--var', `ADMIN_TOKEN:${TOKEN}`], { cwd: API_DIR, env, stdio: 'pipe', detached: true });
  let log = ''; dev.stdout.on('data', (d) => (log += d)); dev.stderr.on('data', (d) => (log += d));
  const deadline = Date.now() + 90_000;
  for (;;) {
    try { if ((await fetch(BASE + '/health')).ok) break; } catch {}
    if (Date.now() > deadline) throw new Error('the local Worker did not start:\n' + log.slice(-2000));
    await new Promise((r) => setTimeout(r, 500));
  }
});

after(() => {
  if (dev?.pid) { try { process.kill(-dev.pid, 'SIGTERM'); } catch {} }
  data?.close();
  if (dir) rmSync(dir, { recursive: true, force: true });
});

test('the operator trigger refuses a call without the token, and a call that is not a POST', async () => {
  const noToken = await fetch(`${BASE}/v1/admin/run?step=sweep_apply`, { method: 'POST' });
  assert.equal(noToken.status, 401);
  const get = await fetch(`${BASE}/v1/admin/run?step=sweep_apply`, { headers: { Authorization: `Bearer ${TOKEN}` } });
  assert.equal(get.status, 405);
  assert.equal((await run('no_such_step')).status, 400);
});

test('screen apply: refuses a file that is too small to be a full screen', async () => {
  files[`eligibility-${REGIME}.json`] = { [IDS.mEligible]: { status: 'not_eligible', reasons: [] } };
  files[`eligibility-${REGIME}-summary.json`] = { screen_version: 'v2', screened_at: '2027-01-02' };
  const r = await run('screen_apply');
  assert.match(r.body.result.error, /suspiciously small/);
  assert.equal((await market(IDS.mEligible)).eligibility_screens[0].status, 'eligible');
});

test('screen apply: writes changed records, keeps the new fields, and is a no-op the second time', async () => {
  files[`eligibility-${REGIME}.json`] = {
    ...filler(1000),
    [IDS.mEligible]: { status: 'review', reasons: ['term_under_30_days'], permitted_category: 'economic_indicators', series: 'KXTESTCPI', subject_type: 'published_figure', publisher: 'Bureau of Labor Statistics', publisher_class: 'government_statistics_agency', term_method: 'from_listing' },
    [IDS.mPoly]: { status: 'not_eligible', reasons: ['venue_not_in_scope'] },
  };
  files[`eligibility-${REGIME}-summary.json`] = { screen_version: 'v2', screened_at: '2027-01-02', bulletin_date: '2026-10-16' };
  const first = await run('screen_apply');
  assert.equal(first.body.result.error, undefined);
  assert.equal(first.body.result.total, 1002);
  assert.equal(first.body.result.applied, 2);          // filler ids are not in the database; mReview is not in the file

  const rec = (await market(IDS.mEligible)).eligibility_screens[0];
  assert.equal(rec.status, 'review');
  assert.deepEqual(rec.reasons, ['term_under_30_days']);
  assert.equal(rec.screen_version, 'v2');
  assert.equal(rec.screened_at, '2027-01-02');
  assert.equal(rec.publisher_class, 'government_statistics_agency');
  assert.equal(rec.term_method, 'from_listing');
  assert.equal((await market(IDS.mPoly)).eligibility_screens[0].status, 'not_eligible');
  // A market the file does not name keeps the record it had.
  assert.equal((await market(IDS.mReview)).eligibility_screens[0].status, 'review');

  const second = await run('screen_apply');
  assert.equal(second.body.result.applied, 0);
});

test('screen apply: a later screening date alone does not rewrite an unchanged record', async () => {
  files[`eligibility-${REGIME}-summary.json`] = { screen_version: 'v2', screened_at: '2027-01-03', bulletin_date: '2026-10-16' };
  const r = await run('screen_apply');
  assert.equal(r.body.result.applied, 0);
  assert.equal((await market(IDS.mEligible)).eligibility_screens[0].screened_at, '2027-01-02');
});

test('screen apply: a new screen version rewrites every record it names', async () => {
  files[`eligibility-${REGIME}-summary.json`] = { screen_version: 'v3', screened_at: '2027-01-04', bulletin_date: '2026-10-16', supersedes: OLD_REGIME };
  const r = await run('screen_apply');
  assert.equal(r.body.result.applied, 2);
  const screens = (await market(IDS.mEligible)).eligibility_screens;
  assert.equal(screens.length, 1);
  assert.equal(screens[0].screen_version, 'v3');
  assert.ok(!screens.some((s) => s.regime === OLD_REGIME));
});

test('sweep apply: refuses a stale file and a file with no date', async () => {
  files['stale.json'] = { generated_at: iso(5 * DAY), changes: [{ market_id: IDS.mPoly, status: 'resolved', last_price: 1 }] };
  files['undated.json'] = { changes: [{ market_id: IDS.mPoly, status: 'resolved', last_price: 1 }] };
  assert.match((await run('sweep_apply', '&file=stale.json')).body.result.error, /stale/);
  assert.match((await run('sweep_apply', '&file=undated.json')).body.result.error, /generated_at/);
  assert.equal((await market(IDS.mPoly)).status, 'open');
});

test('sweep apply: closes and resolves open markets, leaves resolved ones alone, and applies a file once', async () => {
  files['status-sweep-latest.json'] = { generated_at: iso(60_000), changes: [
    { market_id: IDS.mEligible, status: 'resolved', last_price: 1, settled_at: iso(3_600_000) },
    { market_id: IDS.mPoly, status: 'closed' },
    { market_id: IDS.mResolved, status: 'resolved', last_price: 1 },   // already resolved at 0: must not change
    { market_id: 'CM-MKT-NOT-IN-DB', status: 'resolved', last_price: 1 },
    { market_id: IDS.mReview, status: 'open' },                         // not a status the job may write
  ] };
  const first = await run('sweep_apply');
  assert.equal(first.body.result.error, undefined);
  assert.equal(first.body.result.applied, 2);
  assert.equal(first.body.result.total, 5);

  const resolved = await market(IDS.mEligible);
  assert.equal(resolved.status, 'resolved');
  assert.equal(resolved.last_price, 1);
  const closed = await market(IDS.mPoly);
  assert.equal(closed.status, 'closed');
  assert.equal(closed.last_price, 0.4);                                 // a close does not change the price
  assert.equal((await market(IDS.mResolved)).last_price, 0);
  assert.equal((await market(IDS.mReview)).status, 'open');

  const second = await run('sweep_apply');
  assert.equal(second.body.result.skipped, 'already applied');
  assert.equal(second.body.result.applied, 0);
});

test('sweep apply: a closed market can move to resolved, but not be closed twice', async () => {
  files['status-sweep-latest.json'] = { generated_at: iso(30_000), changes: [{ market_id: IDS.mPoly, status: 'closed' }] };
  assert.equal((await run('sweep_apply')).body.result.applied, 0);
  files['status-sweep-latest.json'] = { generated_at: iso(10_000), changes: [{ market_id: IDS.mPoly, status: 'resolved', last_price: 0 }] };
  assert.equal((await run('sweep_apply')).body.result.applied, 1);
  const m = await market(IDS.mPoly);
  assert.equal(m.status, 'resolved');
  assert.equal(m.last_price, 0);
});

test('Kalshi settlements: refuses an old snapshot, then resolves only markets the venue reports as finalized', async () => {
  const markets = [
    { t: 'KXTESTCPI-27DEC-T4', s: 'finalized', r: 'no', ct: '2027-01-02T15:00:00Z' },   // mReview: open in the database
    { t: 'KXNOTTRACKED-1', s: 'finalized', r: 'yes' },
    { t: IDS.ticker, s: 'active', r: '' },
  ];
  files['kalshi-tracked-latest.json'] = { generated_at: iso(2 * DAY), markets };
  assert.match((await run('kalshi_finalized')).body.result.error, /too old/);
  assert.equal((await market(IDS.mReview)).status, 'open');

  files['kalshi-tracked-latest.json'] = { generated_at: iso(60_000), markets };
  const r = await run('kalshi_finalized');
  assert.equal(r.body.result.error, undefined);
  assert.equal(r.body.result.applied, 1);
  const m = await market(IDS.mReview);
  assert.equal(m.status, 'resolved');
  assert.equal(m.last_price, 0);

  assert.equal((await run('kalshi_finalized')).body.result.applied, 0);
});
