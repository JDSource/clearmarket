// Review export for the CIRO 26-0215 screen: one row per Kalshi series, review first.
// A compliance officer decides by series, not by contract; a dealer keeps its own list of
// cleared and blocked series and applies it after reading the data.
import { getScreenSeries } from '../../lib/eligibility';

const esc = (v: string) => (/[",\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v);
const COLS = [
  'series', 'title', 'series_status', 'reason', 'subject_type', 'publisher', 'publisher_class', 'publisher_basis',
  'explanation', 'venue_category_series', 'example_contract', 'open_eligible', 'open_review', 'open_not_eligible',
  'decided_by', 'decided_on',
];

export async function GET() {
  const rows = [COLS, ...getScreenSeries().map((r) => COLS.map((c) => String(r[c] ?? '')))];
  // UTF-8 BOM so Excel opens non-ASCII text correctly.
  const body = '\ufeff' + rows.map((r) => r.map(esc).join(',')).join('\n') + '\n';
  return new Response(body, { headers: { 'Content-Type': 'text/csv; charset=utf-8' } });
}
