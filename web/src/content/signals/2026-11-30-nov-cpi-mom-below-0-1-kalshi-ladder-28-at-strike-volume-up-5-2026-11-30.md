---
signal_id: "CMSIG2026113002"
signal_slug: "nov-cpi-mom-below-0-1-kalshi-ladder-28-at-strike-volume-up-5-2026-11-30"
headline: "Nov CPI MoM below -0.1%: Kalshi ladder 28% at strike, volume up 53x"
semantic_title: "November CPI below negative 0.1 percent stays the market's base case"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-30T16:26:53.000Z"
event_id: "CM-EVT-T57DHL6V48"
event_slug: "kxcpi-26nov"
event_question: "November 2026 CPI month-over-month change"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPI-26NOV-T-0.1"
  question_raw: "Will CPI rise more than -0.1% in November 2026?"
  current_price: 0.28
  volume_24h_usd: 1479.4
  arbitration_model: "kalshi_staff"
  resolution_source: "Bureau of Labor Statistics"
  resolves_at: "2027-03-11T14:56:00Z"
bullets:
  - "Kalshi ladder puts 28% odds on CPI coming in below -0.1% MoM in November, with probability collapsing rapidly above zero."
  - "Hot PCE data is at odds with the market's skew toward a negative CPI print; trading volume surged 53x day-over-day, signaling fresh attention to the inflation debate."
  - "The companion Kalshi ladder at CM-EVT-BXDL61HVR9 implies core CPI year-over-year near 2.8-2.9%, well below the 3.3% PCE reading, suggesting markets expect divergence between the two gauges."
  - "Resolves via the Bureau of Labor Statistics CPI release for November 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Fed's preferred PCE gauge accelerated to a 3-year high with core PCE rising 3.3% year-over-year through October 2026, the fastest pace since November 2023."
    publisher: "lbmjournal.com"
    published_at: "2026-11-30T16:26:53.000Z"
    source_url: "https://www.lbmjournal.com/industry-news/data/press-release/16579302/national-association-of-home-builders-feds-preferred-inflation-gauge-accelerates-to-3year-high"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "lbmjournal.com"
        source_url: "https://www.lbmjournal.com/industry-news/data/press-release/16579302/national-association-of-home-builders-feds-preferred-inflation-gauge-accelerates-to-3year-high"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Kalshi volume spike of 53x day-over-day flags this as the week's most actively repriced inflation contract."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "lbmjournal.com: Fed’s Preferred Inflation Gauge Accelerates to 3-Year High | LBM Journ"
    url: "https://www.lbmjournal.com/industry-news/data/press-release/16579302/national-association-of-home-builders-feds-preferred-inflation-gauge-accelerates-to-3year-high"
    published_at: "2026-11-30T16:26:53.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
