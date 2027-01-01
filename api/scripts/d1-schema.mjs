// The D1 database layout, in one place. export-d1.mjs writes it to seed/schema.sql for a reload;
// the Worker's tests build a local database from it. Run directly to print it:
//   node scripts/d1-schema.mjs > schema.sql
export const SCHEMA_SQL = `-- ClearMarket D1 schema (defined in scripts/d1-schema.mjs; written by export-d1.mjs)
-- Nothing is dropped. events/markets are upserted (description columns only; see header);
-- catalyst_calendar is derived data (20 catalyst types from a local file) — seed.sql clears and refills it.
CREATE TABLE IF NOT EXISTS events (
  event_id TEXT PRIMARY KEY,
  slug TEXT UNIQUE NOT NULL,
  question TEXT NOT NULL,            -- the venue's own event title
  title_normalized TEXT,             -- earlier model-rewritten title, kept for search; NULL when none
  category TEXT NOT NULL,
  tags TEXT,
  primary_market_id TEXT,
  event_type TEXT,            -- 'BINARY' | 'LADDER' (multinomial strike ladder)
  ladder_distribution TEXT,   -- JSON {direction, implied_band, strikes[]} for LADDER events (patch_ladders.py)
  catalyst_types TEXT,        -- JSON array of catalyst-type pointers: ["cpi","fomc","earnings:NVDA"]
  catalyst_dates TEXT,        -- JSON array of BESPOKE per-event catalysts only (Exa/FDA); recurring derived at read-time
  venue TEXT,
  editorial_notes TEXT,
  bundle_type TEXT,            -- categorical|date_ladder|strike_ladder|augmented_negrisk|singleton
  resolution_reference TEXT,   -- generic subject-free event resolution ontology (OCC class-level rule)
  rcg_factors TEXT,            -- JSON: the 5 LLM factor ratings + "why" reasoning (audit trail)
  is_demo INTEGER NOT NULL DEFAULT 0,
  published INTEGER NOT NULL DEFAULT 1,
  created_at TEXT,
  updated_at TEXT,
  bundle_vintage TEXT         -- _meta.generated_at of the bundle that last wrote this row (reload-upsert-migration 2026-10-08)
);
CREATE INDEX IF NOT EXISTS idx_events_category ON events(category);
CREATE INDEX IF NOT EXISTS idx_events_demo ON events(is_demo);

-- Shared catalyst calendar: type -> {label, source_url, dates[]}. The Worker joins
-- events.catalyst_types against this at read-time and windows by resolution date.
-- Refreshed monthly (recurring macro + demand-driven earnings); no per-event storage.
CREATE TABLE IF NOT EXISTS catalyst_calendar (
  type TEXT PRIMARY KEY,      -- 'cpi' | 'jobs' | 'gdp' | 'fomc' | 'earnings:<TICKER>'
  label TEXT NOT NULL,
  source_url TEXT NOT NULL,
  dates TEXT NOT NULL         -- JSON array of ISO dates
);

CREATE TABLE IF NOT EXISTS markets (
  market_id TEXT PRIMARY KEY,
  event_id TEXT NOT NULL,
  platform TEXT,
  platform_market_id TEXT,
  question_raw TEXT,
  description_raw TEXT,
  contract_type TEXT,
  settlement_currency TEXT,
  underlying_reference TEXT,
  group_item_title TEXT,       -- per-child subject (the OSI-symbol analog; composes underlying_reference)
  close_at TEXT,
  resolve_at TEXT,
  status TEXT,
  resolution_rules_raw TEXT,
  arbitration_model TEXT,
  resolution_proposer TEXT,
  resolution_source TEXT,
  source_citation TEXT,
  resolution_source_type TEXT,
  resolution_source_quality TEXT,
  source_commitment TEXT,
  source_commitment_subtype TEXT,
  source_of_record TEXT,       -- the committed authority the LLM identified (grade-only; display stays verbatim)
  resolution_source_list TEXT, -- JSON [{name,url,provenance}] — full venue-listed + prose-surfaced source set
  source_status TEXT,          -- stamped at enrich: platform_named | no_committed_source | no_source_stated
  source_mechanism TEXT,       -- single_authority | precedence | quorum
  source_hedge_text TEXT,
  resolution_clarity_grade TEXT,
  rcg_score INTEGER,
  rcg_caps TEXT,
  rcg_applied_factors INTEGER,
  rcg TEXT,                    -- JSON audit: per-factor {rating,engine,weight,points} + caps + commitment
  last_price REAL,
  volume_24h_usd REAL,
  volume_total_usd REAL,
  last_updated_at TEXT,      -- ISO; stamped by the hourly marks cron on every price write (NULL until first refresh)
  reconciled_at TEXT,        -- ISO; stamped by the daily reconcileStatus cron when it confirms a market's status vs the venue
  settlement_style TEXT,
  direction TEXT,
  threshold REAL,
  question_id TEXT,
  also_on TEXT,              -- JSON [{venue, market_id, price}] of the same question on other venues; NULL if unique
  tags TEXT,
  eligibility_screens TEXT,  -- JSON [{regime, screen_version, status, reasons, bucket, screened_at}]; rule-set fit, NOT market quality
  last_checked_at TEXT,      -- ISO; stamped by the hourly marks cron for EVERY market seen in a venue live feed (freshness-migration 2026-09-17)
  row_changed_at TEXT,       -- ISO; Worker commit clock — /v1/marks?since= and its cursor key on THIS column (commit-clock-migration 2026-09-18)
  bundle_vintage TEXT,       -- _meta.generated_at of the bundle that last wrote this row's descriptions (reload-upsert-migration 2026-10-08)
  delisted_at TEXT           -- ISO (= the vintage that retired it); set when a still-open market is absent from a reload; cleared if it reappears
);
CREATE INDEX IF NOT EXISTS idx_markets_event ON markets(event_id);
CREATE INDEX IF NOT EXISTS idx_markets_grade ON markets(resolution_clarity_grade);
CREATE INDEX IF NOT EXISTS idx_markets_platform ON markets(platform);
CREATE INDEX IF NOT EXISTS idx_markets_question ON markets(question_id);
CREATE INDEX IF NOT EXISTS idx_markets_platform_mkt ON markets(platform_market_id);
CREATE INDEX IF NOT EXISTS idx_markets_last_updated ON markets(last_updated_at);
CREATE INDEX IF NOT EXISTS idx_markets_last_checked ON markets(last_checked_at);
CREATE INDEX IF NOT EXISTS idx_markets_reconciled ON markets(reconciled_at);
CREATE INDEX IF NOT EXISTS idx_markets_row_changed ON markets(row_changed_at);
CREATE INDEX IF NOT EXISTS idx_markets_status ON markets(status);
CREATE INDEX IF NOT EXISTS idx_markets_vintage ON markets(bundle_vintage);
CREATE INDEX IF NOT EXISTS idx_markets_changed_mkt ON markets(COALESCE(row_changed_at,''), market_id);

-- Auth (Option 3): free-key signup + per-day rate limiting.
CREATE TABLE IF NOT EXISTS api_keys (
  key TEXT PRIMARY KEY,
  email TEXT NOT NULL,
  created_at TEXT NOT NULL,
  daily_limit INTEGER NOT NULL DEFAULT 1000,
  revoked INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS usage (
  key TEXT NOT NULL,
  day TEXT NOT NULL,
  count INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (key, day)
);
CREATE TABLE IF NOT EXISTS spot (
  coin TEXT PRIMARY KEY,
  price_usd REAL,
  as_of TEXT
);

-- Per-call audit log: one row per data request to the REST API or MCP. Records WHAT was
-- queried (which endpoint/tool + the key argument), WHO (api key or ip), and from WHERE.
-- Operational table — IF NOT EXISTS so it persists across reseeds (like api_keys/usage).
CREATE TABLE IF NOT EXISTS call_log (
  ts TEXT NOT NULL,           -- ISO timestamp of the call
  surface TEXT NOT NULL,      -- 'rest' | 'mcp'
  action TEXT NOT NULL,       -- endpoint or MCP tool name (e.g. 'get_event', 'list_events')
  target TEXT,                -- the key argument: slug / market_id / JSON of filters
  requester TEXT,             -- 'key:<key>' if authenticated, else 'ip:<addr>'
  country TEXT,               -- Cloudflare-resolved country of the caller
  user_agent TEXT             -- request UA — crawlers self-identify (GPTBot, ClaudeBot, …)
);
CREATE INDEX IF NOT EXISTS idx_call_log_ts ON call_log(ts);

-- End-of-day price/volume history (one row per market per day). Hourly cron keeps
-- markets.last_price fresh in place; this table is the daily time-series captured at the
-- EOD cron hour, so wires can report multi-day moves + volume-spike baselines. Scoped to
-- the ~2,700 linked+primary markets the marks cron actually refreshes (others stay stale).
CREATE TABLE IF NOT EXISTS marks_daily (
  market_id TEXT NOT NULL,
  day TEXT NOT NULL,
  last_price REAL,
  volume_24h_usd REAL,
  volume_total_usd REAL,
  captured_at TEXT,
  price_as_of TEXT,          -- ISO; the market's last_updated_at at snapshot time (freshness-migration 2026-09-17)
  carried_forward INTEGER,   -- 1 when the market was not seen in any live feed in the 24h before the snapshot
  PRIMARY KEY (market_id, day)
);
-- (market_id) alone needs no index: the primary key (market_id, day) already serves it.
-- Read-path indexes added 2026-11-10 after the D1 overload; a rebuilt database must have them.
CREATE INDEX IF NOT EXISTS idx_marks_daily_day ON marks_daily(day, carried_forward);

-- Run ledger + pipeline metadata (freshness-migration 2026-09-17). Operational tables —
-- IF NOT EXISTS so they persist across reseeds; listed here so a from-scratch DB is complete.
CREATE TABLE IF NOT EXISTS cron_runs (
  run_id TEXT NOT NULL,
  step TEXT NOT NULL,
  venue TEXT NOT NULL DEFAULT '',
  started_at TEXT,
  finished_at TEXT,
  fetched INTEGER,
  changed INTEGER,
  error TEXT,
  PRIMARY KEY (run_id, step, venue)
);
CREATE INDEX IF NOT EXISTS idx_cron_runs_step ON cron_runs(step, started_at);
CREATE TABLE IF NOT EXISTS feed_meta (
  key TEXT PRIMARY KEY,
  value TEXT,
  updated_at TEXT
);

-- Resolution log: append-only resolved-market history. SINCE 2026-10-04 PRODUCTION D1 IS THE
-- SYSTEM OF RECORD for this table — the Worker crons (sweep apply, kalshi_finalized, reconcile)
-- write it daily and a reseed must NOT drop or reseed it (the laptop file knows nothing about
-- cron-written rows). web/data/resolution-log.json is a site-build input only. Seeding happens
-- ONLY on a from-scratch bootstrap via: node export-d1.mjs --with-resolution-log
CREATE TABLE IF NOT EXISTS resolution_log (
  market_id TEXT NOT NULL,
  event_id TEXT NOT NULL,
  platform TEXT,
  event_type TEXT,            -- 'resolved' | 'status_change'
  occurred_at TEXT,           -- when it settled (venue settlement time; deadline only as fallback)
  occurred_basis TEXT,        -- 'venue_settlement' | 'deadline' (which of the two occurred_at holds)
  recorded_at TEXT,           -- pull date that first observed it
  from_value TEXT,            -- prior state (e.g. 'open'); NULL for legacy rows
  to_value TEXT,              -- 'YES' | 'NO' | 'PENDING' (resolved) | 'closed' (status_change)
  final_price REAL,
  source TEXT,
  source_ref TEXT,
  actor TEXT,
  PRIMARY KEY (market_id, occurred_at)
);
CREATE INDEX IF NOT EXISTS idx_resolution_log_event ON resolution_log(event_id);
`;

if (import.meta.url === `file://${process.argv[1]}`) process.stdout.write(SCHEMA_SQL);
