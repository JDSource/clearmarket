---
signal_id: "CMSIG2026113004"
signal_slug: "nasdaq-100-dec-31-level-seen-27k-28k-ladder-70-above-27k-37-2026-11-30"
headline: "Nasdaq-100 Dec 31 level seen 27K-28K: ladder 70% above 27K, 37% above 28K"
semantic_title: "Nasdaq-100 year-end near 27K to 28K stays the consensus range"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-30T20:21:18.000Z"
event_id: "CM-EVT-GNKG1GYDT6"
event_slug: "kxndqdiry-26dec31h1600"
event_question: "Nasdaq-100 closing level on December 31, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXNDQDIRY-26DEC31H1600-T28000"
  question_raw: "Will the Nasdaq-100 be above 28000 on Dec 31, 2026 at 4pm EST?"
  current_price: 0.37
  volume_24h_usd: 806.29
  arbitration_model: "kalshi_staff"
  resolution_source: "For example, Google Finance"
  resolves_at: "2027-01-08T00:00:00Z"
bullets:
  - "Ladder puts 70% odds on Nasdaq-100 above 27,000 and 37% above 28,000 at year-end, implying a consensus range of 27K-28K."
  - "Last week's 6.7% Nasdaq surge on the Nvidia CEO news drove trading volume on this contract up 31x day-over-day, flagging fresh positioning around the year-end level."
  - "Above-28K probability drops sharply to 37%, suggesting the market treats the Nvidia rebound as already partially priced and not a lock for a further leg higher."
  - "Resolves via the official Nasdaq-100 closing print at 4pm EST on December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Investing.com flagged a gauntlet of macro data for the week of Nov 30 to Dec 4, 2026, with S&P 500 up 5.6% and Nasdaq up 6.7% the prior week on Jensen Huang's reinstatement as Nvidia CEO."
    publisher: "investing.com"
    published_at: "2026-11-30T20:21:18.000Z"
    source_url: "https://www.investing.com/news/stock-market-news/key-economic-data-to-watch-the-week-of-nov-30dec-4-2026-93CH-5056669"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "investing.com"
        source_url: "https://www.investing.com/news/stock-market-news/key-economic-data-to-watch-the-week-of-nov-30dec-4-2026-93CH-5056669"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Volume surge of 31x day-over-day on this ladder contract is the strongest activity signal in the equity space this session."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "investing.com: Key economic data to watch the week of Nov 30, Dec 4, 2026 By Investing"
    url: "https://www.investing.com/news/stock-market-news/key-economic-data-to-watch-the-week-of-nov-30dec-4-2026-93CH-5056669"
    published_at: "2026-11-30T20:21:18.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
