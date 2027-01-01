// Contract tests for the Worker. They start the real Worker locally against a small database built
// from the real layout (scripts/d1-schema.mjs), call it as a client would, and check three things:
//   1. every response matches the published API description (/openapi.json);
//   2. the Worker returns no field the description does not declare;
//   3. the web API and the agent interface (MCP) agree with each other.
// Run: npm test   (needs no network and no Cloudflare login)
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { spawn, execFileSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import Ajv2020 from 'ajv/dist/2020.js';
import { SCHEMA_SQL } from '../scripts/d1-schema.mjs';
import { FIXTURE_SQL, IDS } from './fixture.mjs';

const API_DIR = join(dirname(fileURLToPath(import.meta.url)), '..');
const PORT = 8911;
const BASE = `http://127.0.0.1:${PORT}`;
let dev, dir, spec, ajv;

const get = async (path) => { const r = await fetch(BASE + path); return { status: r.status, headers: r.headers, body: await r.json() }; };
const mcp = async (method, params) => {
  const r = await fetch(BASE + '/mcp', { method: 'POST', headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream' }, body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params }) });
  const text = await r.text();
  const body = JSON.parse(text.startsWith('{') ? text : text.split('\n').find((l) => l.startsWith('data:')).slice(5));
  return body.result;
};
const tool = async (name, args) => JSON.parse((await mcp('tools/call', { name, arguments: args })).content[0].text);

// Validate against a component schema; also fail on any field the schema does not declare.
function check(name, value) {
  const validate = ajv.getSchema(`spec#/components/schemas/${name}`);
  assert.ok(validate(value), `${name}: ${JSON.stringify(validate.errors)}`);
  undeclared(spec.components.schemas[name], value, name);
}
function undeclared(schema, value, path) {
  if (!schema?.properties || value === null || typeof value !== 'object' || Array.isArray(value)) return;
  for (const k of Object.keys(value)) {
    assert.ok(k in schema.properties, `${path}.${k} is returned by the Worker but not declared in the API description`);
    const sub = schema.properties[k];
    if (sub?.properties) undeclared(sub, value[k], `${path}.${k}`);
    if (sub?.items?.properties && Array.isArray(value[k])) for (const it of value[k]) undeclared(sub.items, it, `${path}.${k}[]`);
  }
}

before(async () => {
  dir = mkdtempSync(join(tmpdir(), 'cm-contract-'));
  const sql = join(dir, 'db.sql');
  writeFileSync(sql, SCHEMA_SQL + '\n' + FIXTURE_SQL);
  const env = { ...process.env, CI: '1', WRANGLER_SEND_METRICS: 'false' };
  execFileSync('npx', ['wrangler', 'd1', 'execute', 'clearmarket', '--local', '--persist-to', dir, '--file', sql, '-y'], { cwd: API_DIR, env, stdio: 'pipe' });
  dev = spawn('npx', ['wrangler', 'dev', '--local', '--persist-to', dir, '--port', String(PORT), '--ip', '127.0.0.1', '--var', 'DATA_BASE:http://127.0.0.1:9'], { cwd: API_DIR, env, stdio: 'pipe', detached: true });
  let log = ''; dev.stdout.on('data', (d) => (log += d)); dev.stderr.on('data', (d) => (log += d));
  const deadline = Date.now() + 90_000;
  for (;;) {
    try { const r = await fetch(BASE + '/openapi.json'); if (r.ok) { spec = await r.json(); break; } } catch {}
    if (Date.now() > deadline) throw new Error('the local Worker did not start:\n' + log.slice(-2000));
    await new Promise((r) => setTimeout(r, 500));
  }
  ajv = new Ajv2020({ strict: false, allErrors: true });
  ajv.addSchema(spec, 'spec');
});

after(() => {
  if (dev?.pid) { try { process.kill(-dev.pid, 'SIGTERM'); } catch {} }
  if (dir) rmSync(dir, { recursive: true, force: true });
});

test('one version string across the web API, its description and the agent interface', async () => {
  const init = await mcp('initialize', { protocolVersion: '2025-03-26', capabilities: {}, clientInfo: { name: 't', version: '0' } });
  const m = await get(`/v1/markets/${IDS.mEligible}`);
  assert.equal(init.serverInfo.version, spec.info.version);
  assert.equal(m.headers.get('x-cm-schema-version'), `v${spec.info.version}`);
});

test('a market matches the description, full and by venue ticker', async () => {
  const m = await get(`/v1/markets/${IDS.mEligible}`);
  assert.equal(m.status, 200);
  check('MarketResponse', m.body);
  assert.equal(m.body.resolution.source_status, 'platform_named');
  const byTicker = await get(`/v1/markets/${IDS.ticker}`);
  assert.equal(byTicker.body.market_id, IDS.mEligible);
  assert.equal((await get('/v1/markets/CM-MKT-NOPE')).status, 404);
});

test('the eligibility record carries the screen fields', async () => {
  const rec = (await get(`/v1/markets/${IDS.mEligible}`)).body.eligibility_screens[0];
  check('EligibilityScreenRecord', rec);
  assert.equal(rec.status, 'eligible');
  assert.equal(rec.publisher_basis, 'named_in_rules');
  assert.equal(rec.series, 'KXTESTCPI');
});

test('apply_screen removes links to markets that are not eligible, and only when asked', async () => {
  const plain = (await get(`/v1/markets/${IDS.mEligible}`)).body;
  assert.equal(plain.also_on[0].market_id, IDS.mPoly);
  assert.deepEqual(plain.related_markets, [{ venue: 'polymarket', market_id: IDS.mPoly }]);
  assert.equal(plain.same_contract, null, 'a related market is not the same contract unless the rules passed');
  assert.deepEqual(Object.keys(plain.also_on[0]).sort(), ['market_id', 'price', 'venue'], 'also_on keeps its earlier shape');
  assert.equal(plain._screen_applied_to_links, undefined);
  const screened = (await get(`/v1/markets/${IDS.mEligible}?apply_screen=ciro-26-0215`)).body;
  assert.equal(screened.also_on, null);
  assert.equal(screened.related_markets, null);
  assert.equal(screened._screen_applied_to_links, 'ciro-26-0215');
  check('MarketResponse', screened);
  const ev = (await get(`/v1/events/kxtestcpi-27dec?apply_screen=ciro-26-0215`)).body;
  assert.ok(ev.markets.every((x) => x.also_on === null));
  assert.equal(ev.markets.length, 2, 'the markets themselves are never removed');
});

test('an event matches the description, full and concise, by slug and by id', async () => {
  const full = await get('/v1/events/kxtestcpi-27dec');
  assert.equal(full.status, 200);
  check('EventDetail', full.body);
  for (const m of full.body.markets) check('MarketResponse', m);
  const concise = (await get(`/v1/events/${IDS.evK}?detail=concise`)).body;
  for (const m of concise.markets) check('MarketConcise', m);
  assert.equal((await get('/v1/events/no-such-event')).status, 404);
});

test('the event list matches the description; active first; status filter works', async () => {
  const all = (await get('/v1/events')).body;
  assert.equal(all.total, 2);
  for (const e of all.events) check('EventSummary', e);
  const active = (await get('/v1/events?status=active')).body;
  assert.ok(active.events.every((e) => e.resolved === false));
  const none = (await get('/v1/events?category=nonsense')).body;
  assert.equal(none.count, 0);
  assert.ok(none.category_notice);
});

test('the event title is the venue title; search also finds the earlier title; leading outcome is named', async () => {
  const ev = (await get('/v1/events/kxtestcpi-27dec')).body;
  assert.equal(ev.question, 'CPI in December 2027?');
  assert.equal(ev.title_normalized, 'Will US inflation exceed 3% in December 2027?');
  assert.deepEqual(ev.leading_outcome, { market_id: IDS.mEligible, label: 'Above 3.0%', price: 0.41 });
  const byOld = (await get('/v1/events?q=inflation+exceed')).body;
  assert.equal(byOld.count, 1);
  assert.equal(byOld.events[0].question, 'CPI in December 2027?');
  assert.deepEqual(byOld.events[0].leading_outcome, ev.leading_outcome);
  const poly = (await get('/v1/events/test-poly-election')).body;
  assert.equal(poly.leading_outcome, null, 'one open market: no leading outcome');
});

test('the agent interface returns the same data as the web API', async () => {
  const names = (await mcp('tools/list', {})).tools.map((t) => t.name).sort();
  assert.deepEqual(names, ['get_event', 'get_market', 'get_signal', 'list_events', 'list_signals', 'list_upcoming_catalysts']);

  const strip = ({ _notice, ...rest }) => rest;
  const restMarket = strip((await get(`/v1/markets/${IDS.mEligible}`)).body);
  assert.deepEqual(strip(await tool('get_market', { market_id: IDS.mEligible })), restMarket);

  const restList = (await get('/v1/events?status=active')).body;
  const mcpList = await tool('list_events', { status: 'active' });
  assert.deepEqual(mcpList.events, restList.events);
  assert.equal(mcpList.total, restList.total);

  const restEvent = (await get('/v1/events/kxtestcpi-27dec')).body;
  const mcpEvent = await tool('get_event', { slug: 'kxtestcpi-27dec' });
  assert.deepEqual(mcpEvent.markets, restEvent.markets);

  const screened = await tool('get_market', { market_id: IDS.mEligible, apply_screen: 'ciro-26-0215' });
  assert.equal(screened.also_on, null);
});

test('the status endpoint answers and the marks feed lists open markets', async () => {
  const st = await get('/v1/status');
  assert.equal(st.status, 200);
  assert.ok(['ok', 'degraded', 'stale'].includes(st.body.state));
  const marks = (await get('/v1/marks?status=open')).body;
  assert.equal(marks.count, 3);
});
