// A small database for the contract tests: two events, four markets, covering an open eligible
// Kalshi market linked to a Polymarket market, a review sibling, and a resolved market.
const q = (v) => (v === null || v === undefined ? 'NULL' : typeof v === 'number' ? String(v) : `'${String(v).replace(/'/g, "''")}'`);
const ins = (table, row) => `INSERT INTO ${table} (${Object.keys(row).join(',')}) VALUES (${Object.values(row).map(q).join(',')});`;
const j = (v) => JSON.stringify(v);
const FAR = '2099-01-01T00:00:00Z';

const screen = (extra) => j([{ regime: 'ciro-26-0215', bulletin_date: '2026-10-16', screen_version: 'v2', screened_at: '2027-01-01', permitted_category: null, ...extra }]);

export const IDS = { evK: 'CM-EVT-TESTKALSHI', evP: 'CM-EVT-TESTPOLY', mEligible: 'CM-MKT-TESTELIG', mReview: 'CM-MKT-TESTREVIEW', mPoly: 'CM-MKT-TESTPOLY', mResolved: 'CM-MKT-TESTRESOLVED', ticker: 'KXTESTCPI-27DEC-T3' };

export const FIXTURE_SQL = [
  ins('events', { event_id: IDS.evK, slug: 'kxtestcpi-27dec', question: 'CPI in December 2027?', title_normalized: 'Will US inflation exceed 3% in December 2027?', category: 'economics', tags: j(['inflation']), primary_market_id: IDS.mEligible, venue: 'kalshi', event_type: 'BINARY', catalyst_types: j([]), catalyst_dates: j([]), created_at: '2026-12-01T00:00:00Z', updated_at: '2026-12-30T00:00:00Z' }),
  ins('events', { event_id: IDS.evP, slug: 'test-poly-election', question: 'Who wins the test election?', category: 'politics', tags: j(['election']), primary_market_id: IDS.mPoly, venue: 'polymarket', event_type: 'BINARY', catalyst_types: j([]), catalyst_dates: j([]), created_at: '2026-12-01T00:00:00Z', updated_at: '2026-12-29T00:00:00Z' }),
  ins('markets', { market_id: IDS.mEligible, event_id: IDS.evK, platform: 'kalshi', platform_market_id: IDS.ticker, question_raw: 'Above 3.0%', group_item_title: 'Above 3.0%', status: 'open', close_at: FAR, resolve_at: FAR, resolution_clarity_grade: 'A', rcg_score: 92, rcg_caps: j([]), last_price: 0.41, last_updated_at: '2027-01-01T12:00:00Z', last_checked_at: '2027-01-01T12:00:00Z', source_commitment: 'named', resolution_source: 'Bureau of Labor Statistics', tags: j([]), also_on: j([{ venue: 'polymarket', market_id: IDS.mPoly, price: 0.4, same_contract: false }]),
    eligibility_screens: screen({ status: 'eligible', reasons: [], permitted_category: 'economic_indicators', series: 'KXTESTCPI', subject_type: 'published_figure', publisher: 'Bureau of Labor Statistics', publisher_class: 'government_statistics_agency', publisher_basis: 'named_in_rules', venue_category_event: 'economics', venue_category_series: 'Economics', term_method: 'from_listing' }) }),
  ins('markets', { market_id: IDS.mReview, event_id: IDS.evK, platform: 'kalshi', platform_market_id: 'KXTESTCPI-27DEC-T4', question_raw: 'Above 4.0%', status: 'open', close_at: FAR, resolve_at: FAR, resolution_clarity_grade: 'B', rcg_score: 70, rcg_caps: j([]), last_price: 0.1, tags: j([]),
    eligibility_screens: screen({ status: 'review', reasons: ['single_company_figure'], series: 'KXTESTCPI' }) }),
  ins('markets', { market_id: IDS.mPoly, event_id: IDS.evP, platform: 'polymarket', platform_market_id: '0xtestcondition', question_raw: 'Candidate A wins', status: 'open', close_at: FAR, resolve_at: FAR, resolution_clarity_grade: 'C', rcg_score: 40, rcg_caps: j(['uncommitted_placeholder']), last_price: 0.4, tags: j([]) }),
  ins('markets', { market_id: IDS.mResolved, event_id: IDS.evP, platform: 'polymarket', platform_market_id: '0xtestresolved', question_raw: 'Candidate B wins', status: 'resolved', close_at: '2026-06-01T00:00:00Z', resolve_at: '2026-06-01T00:00:00Z', resolution_clarity_grade: 'C', rcg_score: 40, rcg_caps: j([]), last_price: 0, tags: j([]) }),
].join('\n') + '\n';
