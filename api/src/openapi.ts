// Single source of truth for the response-contract version (header, OpenAPI info, MCP serverInfo).
export const CONTRACT_VERSION = '0.2.1';

/**
 * OpenAPI 3.1 spec for the public REST surface, served at /openapi.json (+ probed aliases)
 * so agents and codegen tools can wire themselves in without reading the human docs.
 *
 * Component schemas are the CANONICAL JSON Schemas from /schema (Zod-first pipeline exports,
 * draft 2020-12 — the dialect OpenAPI 3.1 embeds natively), imported at build time so the
 * spec cannot drift from the published data shapes. Paths/params are maintained here by hand;
 * they change rarely and each route in index.ts is the source of truth.
 *
 * agents.json (also here) is the directory-facing manifest AgenstryBot & co. probe daily —
 * it points at this spec plus the MCP/A2A/llms.txt surfaces rather than describing anything itself.
 */
import EVENT_SCHEMA from '../../schema/events.schema.json';
import MARKET_SCHEMA from '../../schema/markets.schema.json';
import MARK_SCHEMA from '../../schema/marks.schema.json';
import RESOLUTION_LOG_SCHEMA from '../../schema/resolution_log.schema.json';

const CATEGORIES = ['economics', 'financials', 'crypto', 'companies', 'technology', 'politics', 'geopolitics', 'health', 'climate'];
const PLATFORMS = ['kalshi', 'polymarket'];
const GRADES = ['A', 'B', 'C'];

// Embed a canonical schema as a RESPONSE component: drop $schema (3.1 sets the dialect
// document-wide) and drop `additionalProperties: false` — the canonical files describe the
// strict data contract, but API responses decorate rows with serve-time fields (_provenance,
// _notice, venues_covered, current_primary_mark, …). A validating client must not reject those.
const responseShape = (s: any) => {
  const { $schema, additionalProperties, ...rest } = s;
  return {
    ...rest,
    description:
      (rest.description ? rest.description + ' ' : '') +
      'API responses add serve-time fields beyond this canonical schema (_provenance, _notice, and per-endpoint extras).',
  };
};

// ---- SERVED shapes ------------------------------------------------------------------------
// What the API actually returns (marketOut / marketConcise / eventSummary / getEvent in index.ts).
// The canonical schemas above describe the STORED record, which is flat; responses nest resolution
// and rcg, rename a few fields and add serve-time ones. api/tests/contract.test.mjs checks every
// response against these and fails when the Worker returns a field that is not declared here.
const S = { type: 'string' } as const;
const NS = { type: ['string', 'null'] } as const;
const NN = { type: ['number', 'null'] } as const;
const STATUS = { type: 'string', enum: ['open', 'closed', 'resolved', 'delisted'] } as const;
const PROVENANCE = { type: 'object', description: 'Attribution block; cite it when you republish.' } as const;
const NOTICE_S = { type: 'object', description: 'Service notice. Additive; its shape does not change.' } as const;
const SCREEN_PARAM = { name: 'apply_screen', in: 'query', description: 'Optional. Name of an eligibility screen (for example ciro-26-0215). When set, related_markets, same_contract and also_on keep only linked markets that are eligible under that screen; other links are removed and the response carries _screen_applied_to_links. Off by default.', schema: { type: 'string' } } as const;

const ELIGIBILITY_RECORD = {
  type: 'object',
  description: 'Fit against ONE named distribution rule set. Not market quality (that is rcg.grade). Screening data supporting a dealer\'s own determination, not a compliance opinion.',
  required: ['regime', 'screen_version', 'status', 'reasons', 'screened_at'],
  properties: {
    regime: S, bulletin_date: S, screen_version: S,
    status: { type: 'string', enum: ['eligible', 'review', 'not_eligible'] },
    reasons: { type: 'array', items: S, description: 'Reason codes; definitions are published with the screen summary.' },
    permitted_category: NS,
    series: { type: 'string', description: 'Venue series the contract belongs to. The screen decides once per series.' },
    subject_type: { type: 'string', description: 'What the series settles on: published_figure, market_price, weather_measurement, single_company_figure, personal_figure, event_or_decision, other.' },
    publisher: { type: 'string', description: 'Organisation whose published number settles the contract.' },
    publisher_class: S,
    publisher_basis: { type: 'string', enum: ['named_in_rules', 'inferred_from_subject', 'from_kalshi_series_record', 'not_established'], description: 'How the publisher was established.' },
    venue_category_event: S, venue_category_series: S,
    term_method: { type: 'string', enum: ['from_listing', 'time_remaining'], description: 'How the 30-day term was measured.' },
    decided: { type: 'object', description: 'Present when a named decision replaced the table result.', properties: { by: S, on: S } },
    screened_at: S,
  },
} as const;

const RELATED_MARKETS = { type: ['array', 'null'], description: 'Markets on another venue about the same subject. The terms can differ (threshold, direction, date, settlement source), so compare the two contracts before treating their prices as comparable. Call the market endpoint for a current price. null when there is none.', items: { type: 'object', properties: { venue: S, market_id: S } } } as const;
const SAME_CONTRACT = { type: ['array', 'null'], description: 'The subset of related_markets that passed fixed rules: economics or financials category, equal numeric threshold, same direction, same settlement style, settlement dates at most 7 days apart. The rules do not compare settlement sources. null when no linked market passed.', items: { type: 'object', properties: { venue: S, market_id: S } } } as const;
const ALSO_ON = { type: ['array', 'null'], description: 'Earlier form of related_markets, kept for existing clients: the same list with the price at the last data reload (not a live price). Prefer related_markets and same_contract.', items: { type: 'object', properties: { venue: S, market_id: S, price: NN } } } as const;

const MARKET_RESPONSE = {
  type: 'object',
  description: 'One market as served.',
  required: ['market_id', 'event_id', 'platform', 'status', 'resolution', 'rcg'],
  properties: {
    market_id: { type: 'string', description: 'Canonical ClearMarket id (CM-MKT-…).' },
    event_id: S, platform: { type: 'string', enum: PLATFORMS }, platform_market_id: NS,
    question: NS, description: NS, contract_type: NS, settlement_currency: NS, underlying_reference: NS,
    close_at: NS, resolve_at: NS, status: STATUS,
    resolution: {
      type: 'object',
      properties: {
        rules_raw: NS, arbitration_model: NS, proposer: NS, source: NS,
        source_status: { type: 'string', enum: ['platform_named', 'no_committed_source', 'no_source_stated', 'unknown'] },
        source_citation: NS,
        sources: { type: ['array', 'null'], items: { type: 'object' } },
        source_of_record: NS, source_mechanism: NS, source_type: NS, source_quality: NS,
        source_commitment: NS, source_commitment_subtype: NS, source_hedge_text: NS,
      },
    },
    rcg: {
      type: 'object',
      description: 'Resolution Clarity Grade.',
      properties: { grade: { type: ['string', 'null'], enum: ['A', 'B', 'C', null] }, score: NN, caps: { type: 'array', items: S }, applied_factors: NN },
    },
    last_price: NN, implied_probability: NN,
    price_as_of: { type: ['string', 'null'], description: 'Last time the price changed.' },
    volume_24h_usd: NN, volume_total_usd: NN,
    settlement_style: NS, direction: NS, threshold: NN,
    question_id: { type: ['string', 'null'], description: 'Grouping key for related markets across venues. Not a guarantee that two markets are the same contract; see same_contract.' },
    related_markets: RELATED_MARKETS, same_contract: SAME_CONTRACT, also_on: ALSO_ON,
    tags: { type: 'array', items: S },
    eligibility_screens: { type: ['array', 'null'], items: ELIGIBILITY_RECORD },
    last_checked_at: { type: ['string', 'null'], description: 'Last time the hourly job confirmed the price against the venue. null = not confirmed since the last reload.' },
    reconciled_at: { type: ['string', 'null'], description: 'Last time status was verified against the venue.' },
    _provenance: PROVENANCE, _notice: NOTICE_S, _screen_applied_to_links: S,
  },
} as const;

const MARKET_CONCISE = {
  type: 'object',
  description: 'A strict subset of Market, returned inside an event when detail=concise.',
  properties: {
    market_id: S, platform: S, question: NS, last_price: NN, implied_probability: NN, price_as_of: NS, status: STATUS,
    rcg: { type: 'object', properties: { grade: { type: ['string', 'null'] }, score: NN } },
    resolution: { type: 'object', properties: { arbitration_model: NS, source: NS, source_status: S } },
    question_id: NS, related_markets: RELATED_MARKETS, same_contract: SAME_CONTRACT, also_on: ALSO_ON, last_checked_at: NS,
  },
} as const;

const LEADING_OUTCOME = {
  type: ['object', 'null'],
  description: 'The outcome currently priced highest among the open markets of this event. null when the event has fewer than two open priced markets.',
  properties: { market_id: S, label: NS, price: NN },
} as const;

const EVENT_SUMMARY = {
  type: 'object',
  description: 'One row of the event list.',
  required: ['event_id', 'slug', 'question'],
  properties: {
    event_id: S, slug: S, question: { type: 'string', description: "The venue's own event title." }, title_normalized: { type: ['string', 'null'], description: 'An earlier model-rewritten title, kept for search. Not the venue wording.' }, leading_outcome: LEADING_OUTCOME,
    category: NS, event_type: S, tags: { type: 'array', items: S },
    venues_covered: { type: 'array', items: S }, market_count: { type: 'integer' }, primary_market_id: NS,
    grade: NS, rcg_score: NN, last_price: NN, price_as_of: NS, last_checked_at: NS,
    status: { type: ['string', 'null'], description: 'Status of the primary market.' },
    resolved: { type: 'boolean', description: 'true when the event has no open market.' },
    updated_at: { type: ['string', 'null'], description: 'When the description was last refreshed. Not price recency.' },
    _provenance: PROVENANCE,
  },
} as const;

const EVENT_DETAIL = {
  type: 'object',
  description: 'One event with its markets. Event fields are at the top level.',
  required: ['event_id', 'slug', 'question', 'markets'],
  properties: {
    _notice: NOTICE_S, _screen_applied_to_links: S,
    event_id: S, slug: S, question: { type: 'string', description: "The venue's own event title." }, title_normalized: { type: ['string', 'null'], description: 'An earlier model-rewritten title, kept for search. Not the venue wording.' }, leading_outcome: LEADING_OUTCOME,
    category: NS, event_type: S,
    ladder_distribution: { type: ['object', 'array', 'null'] },
    tags: { type: 'array', items: S }, catalyst_types: { type: 'array', items: S },
    catalyst_dates: { type: 'array', items: { type: 'object' } },
    editorial_notes: NS, venues_covered: { type: 'array', items: S }, primary_market_id: NS,
    current_primary_mark: { type: ['object', 'null'], properties: { last_price: NN, implied_probability: NN, as_of: NS } },
    created_at: NS, updated_at: NS,
    markets: { type: 'array', items: { anyOf: [{ $ref: '#/components/schemas/MarketResponse' }, { $ref: '#/components/schemas/MarketConcise' }] } },
    resolution_log: { type: 'array', items: { type: 'object' } },
    _provenance: PROVENANCE,
  },
} as const;

export const OPENAPI_SPEC = {
  openapi: '3.1.0',
  info: {
    title: 'ClearMarket API',
    version: CONTRACT_VERSION,
    description:
      'Reference data layer for prediction markets: cross-venue event linking, Resolution Clarity Grades (A/B/C), ' +
      'committed resolution sources with provenance, jurisdiction eligibility screens, live marks, and CM Signal wires ' +
      'across Kalshi and Polymarket. Open access, no key required (optional free key raises rate limits). ' +
      'Attribution required: clearmarket.fyi. Same data via MCP (https://api.clearmarket.fyi/mcp) and ' +
      'A2A (https://api.clearmarket.fyi/a2a).',
    contact: { name: 'ClearMarket', url: 'https://clearmarket.fyi/for-data/' },
  },
  servers: [{ url: 'https://api.clearmarket.fyi' }],
  externalDocs: { description: 'Human docs, schema tour, and grading methodology', url: 'https://clearmarket.fyi/for-data/' },
  paths: {
    '/': {
      get: {
        operationId: 'serviceInfo',
        summary: 'Service status, coverage counts, and valid filter values',
        description: 'Returns live event/market counts plus the valid category/platform/grade filter vocabulary so a client can discover query values without guessing.',
        responses: { '200': { description: 'Service info', content: { 'application/json': { schema: { type: 'object' } } } } },
      },
    },
    '/v1/events': {
      get: {
        operationId: 'listEvents',
        summary: 'List graded events',
        parameters: [
          { name: 'category', in: 'query', schema: { type: 'string', enum: CATEGORIES } },
          { name: 'platform', in: 'query', schema: { type: 'string', enum: PLATFORMS } },
          { name: 'grade', in: 'query', description: 'Resolution Clarity Grade of the primary market', schema: { type: 'string', enum: GRADES } },
          { name: 'q', in: 'query', description: 'Token-AND search across question and tags', schema: { type: 'string' } },
          { name: 'status', in: 'query', description: 'active = has at least one open market; resolved = none', schema: { type: 'string', enum: ['all', 'active', 'resolved'], default: 'all' } },
          { name: 'limit', in: 'query', schema: { type: 'integer', maximum: 100, default: 50 } },
          { name: 'offset', in: 'query', schema: { type: 'integer', default: 0 } },
        ],
        responses: {
          '200': {
            description: 'Paged event list. Unknown filter values return an empty page plus a notice naming the valid set.',
            content: { 'application/json': { schema: {
              type: 'object',
              properties: { count: { type: 'integer', description: 'rows in this page' }, total: { type: 'integer', description: 'full count under the active filters' }, limit: { type: 'integer' }, offset: { type: 'integer' }, events: { type: 'array', items: { $ref: '#/components/schemas/EventSummary' } } },
              additionalProperties: true,
            } } },
          },
        },
      },
    },
    '/v1/events/{slug}': {
      get: {
        operationId: 'getEvent',
        summary: 'One event with all linked markets, cross-venue prices, catalysts, and resolution detail',
        parameters: [
          { name: 'slug', in: 'path', required: true, description: 'Event slug OR ClearMarket event_id — both resolve', schema: { type: 'string' } },
          { name: 'detail', in: 'query', schema: { type: 'string', enum: ['full', 'concise'], default: 'full' } },
          SCREEN_PARAM,
        ],
        responses: {
          '200': { description: 'Event fields at the top level (not wrapped in an `event` key), plus its markets and resolution log', content: { 'application/json': { schema: { $ref: '#/components/schemas/EventDetail' } } } },
          '404': { description: 'Unknown slug/event_id' },
        },
      },
    },
    '/v1/markets/{id}': {
      get: {
        operationId: 'getMarket',
        summary: 'One market by ClearMarket market_id, venue-native id or Kalshi ticker',
        parameters: [{ name: 'id', in: 'path', required: true, schema: { type: 'string' } }, SCREEN_PARAM],
        responses: {
          '200': { description: 'Market', content: { 'application/json': { schema: { $ref: '#/components/schemas/MarketResponse' } } } },
          '404': { description: 'Unknown market_id' },
        },
      },
    },
    '/v1/marks': {
      get: {
        operationId: 'listMarks',
        summary: 'Bulk + incremental pull of every market\'s price, volume, status and freshness clocks (the way to consume the hourly cadence)',
        description: 'Baseline: call without since= and page with next_cursor (1,000/page). Incremental: since=<ISO of your last as_of> returns only markets whose price/volume or status changed after that instant. Each row carries price_as_of (last price change), last_checked_at (last seen in a live venue feed; null = not since the last reload) and reconciled_at (last venue status check). Timestamps UTC.',
        parameters: [
          { name: 'since', in: 'query', description: 'ISO-8601 UTC instant; return rows changed after it', schema: { type: 'string', format: 'date-time' } },
          { name: 'cursor', in: 'query', description: 'Opaque next_cursor from the previous page', schema: { type: 'string' } },
          { name: 'status', in: 'query', schema: { type: 'string', enum: ['open', 'resolved', 'closed'] } },
          { name: 'platform', in: 'query', schema: { type: 'string', enum: ['kalshi', 'polymarket'] } },
          { name: 'limit', in: 'query', schema: { type: 'integer', maximum: 1000, default: 500 } },
        ],
        responses: { '200': { description: 'as_of, schema_version, count, next_cursor, marks[]', content: { 'application/json': { schema: { type: 'object' } } } }, '400': { description: 'Bad since/cursor/status/platform' } },
      },
    },
    '/v1/status': {
      get: {
        operationId: 'feedStatus',
        summary: 'Feed integrity: per-pipeline freshness (prices, daily history, status reconcile, sweep apply, eligibility screen) with an overall ok / degraded / stale state',
        description: 'Poll this to know whether the feed is healthy before trusting a pull. state is the worst of checks[]; each check carries as_of, age_hours and the threshold it is judged against. runs[] is the latest outcome of every cron step, including errors. Cache-Control: no-store.',
        responses: { '200': { description: 'Status object', content: { 'application/json': { schema: { type: 'object' } } } } },
      },
    },
    '/v1/markets/movers': {
      get: {
        operationId: 'listMovers',
        summary: 'Day-over-day volume movers across all tracked markets',
        parameters: [
          { name: 'min_mult', in: 'query', description: 'Minimum volume multiple vs prior day', schema: { type: 'number', minimum: 1, default: 2 } },
          { name: 'limit', in: 'query', schema: { type: 'integer', maximum: 200, default: 50 } },
        ],
        responses: { '200': { description: 'Movers (empty with a notice when adjacent daily snapshots are unavailable)', content: { 'application/json': { schema: { type: 'object' } } } } },
      },
    },
    '/v1/catalysts/upcoming': {
      get: {
        operationId: 'listUpcomingCatalysts',
        summary: 'Scheduled catalysts (FOMC, CPI, earnings, elections…) in the next N days',
        parameters: [{ name: 'days', in: 'query', schema: { type: 'integer', minimum: 1, maximum: 365, default: 30 } }],
        responses: { '200': { description: 'Dated catalyst calendar with source URLs', content: { 'application/json': { schema: { type: 'object' } } } } },
      },
    },
    '/v1/signals': {
      get: {
        operationId: 'listSignals',
        summary: 'CM Signal wire index (analytics bulletins built on the reference layer)',
        responses: { '200': { description: 'Wire index', content: { 'application/json': { schema: { type: 'object' } } } } },
      },
    },
    '/v1/signals/{slug}': {
      get: {
        operationId: 'getSignal',
        summary: 'One CM Signal bulletin',
        parameters: [{ name: 'slug', in: 'path', required: true, schema: { type: 'string' } }],
        responses: { '200': { description: 'Bulletin JSON' }, '404': { description: 'Unknown wire' } },
      },
    },
    '/v1/spot': {
      get: {
        operationId: 'getSpot',
        summary: 'Reference spot prices (USD) for coins referenced by crypto markets',
        responses: { '200': { description: 'Spot table with as-of timestamps' } },
      },
    },
    '/v1/keys': {
      post: {
        operationId: 'createKey',
        summary: 'Create a free API key (optional — anonymous access works; a key raises the daily limit)',
        requestBody: { required: true, content: { 'application/json': { schema: { type: 'object', required: ['email'], properties: { email: { type: 'string', format: 'email' } } } } } },
        responses: { '201': { description: 'Key issued; send as `Authorization: Bearer <key>` or `?key=`' }, '400': { description: 'Invalid email' } },
      },
    },
  },
  components: {
    schemas: {
      // Served shapes: what the endpoints return.
      MarketResponse: MARKET_RESPONSE,
      MarketConcise: MARKET_CONCISE,
      EventSummary: EVENT_SUMMARY,
      EventDetail: EVENT_DETAIL,
      EligibilityScreenRecord: ELIGIBILITY_RECORD,
      // Stored record shapes (flat), kept for reference; no endpoint returns these as-is.
      Event: responseShape(EVENT_SCHEMA),
      Market: responseShape(MARKET_SCHEMA),
      Mark: responseShape(MARK_SCHEMA),
      ResolutionLogEntry: responseShape(RESOLUTION_LOG_SCHEMA),
    },
  },
} as const;

// Directory-facing manifest. No single "agents.json" standard has won, so this stays minimal:
// identity + where the machine-usable surfaces live. Directories that want detail follow openapi.
export const AGENTS_MANIFEST = {
  name: 'ClearMarket',
  description:
    'Reference data layer for prediction markets — graded resolution clarity (A/B/C), committed resolution sources, cross-venue linking, live marks, and signal wires for Kalshi + Polymarket. Open, free, attribution required.',
  url: 'https://clearmarket.fyi',
  openapi: 'https://api.clearmarket.fyi/openapi.json',
  interfaces: {
    rest: { base: 'https://api.clearmarket.fyi/v1', spec: 'https://api.clearmarket.fyi/openapi.json', auth: 'none (optional free key)' },
    mcp: { endpoint: 'https://api.clearmarket.fyi/mcp', transport: 'streamable-http', manifest: 'https://api.clearmarket.fyi/.well-known/mcp.json' },
    a2a: { endpoint: 'https://api.clearmarket.fyi/a2a', agent_card: 'https://api.clearmarket.fyi/.well-known/agent-card.json' },
  },
  llms_txt: 'https://clearmarket.fyi/llms.txt',
  api_catalog: 'https://api.clearmarket.fyi/.well-known/api-catalog',
  x402: 'https://api.clearmarket.fyi/.well-known/x402',
  terms: 'Attribution required. clearmarket.fyi',
};
