---
signal_id: "CMSIG2026113008"
signal_slug: "fed-cut-greater-than-25-bps-in-2026-kalshi-0-2026-11-30"
headline: "Fed cut greater than 25 bps in 2026: Kalshi 0%"
semantic_title: "Fed rate cut greater than 25 basis points this year priced out"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-30T15:00:23.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.003
  volume_24h_usd: 12.71
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices zero probability on the Federal Reserve delivering a rate cut greater than 25 basis points at any remaining 2026 meeting."
  - "With core PCE at a 3-year high of 3.3% and the Fed in quiet period ahead of a December hike, the zero probability is fully consistent with current macro conditions."
  - "The Kalshi ladder at CM-EVT-MR57HVWJT3 pins the December funds rate ceiling at 4.0-4.25%, confirming the directional consensus is for tightening, not easing."
  - "Resolves via the Federal Reserve's official rate decision announcements for all remaining 2026 FOMC meetings."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Mixed Fed signals with cool CPI and PPI prints but persistent inflation above the 2% target left the central bank navigating conflicting data with rate-hike bets dominating."
    publisher: "localtrusttx.com"
    published_at: "2026-11-30T15:00:23.000Z"
    source_url: "https://www.localtrusttx.com/resources/insights/articles/by-the-numbers_081426"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "localtrusttx.com"
        source_url: "https://www.localtrusttx.com/resources/insights/articles/by-the-numbers_081426"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Kalshi's 0% reading is the starkest single data point in the rate space, leaving no residual probability on a large cut scenario."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "localtrusttx.com: By the Numbers: Fed receiving conflicting inflation and job market sig"
    url: "https://www.localtrusttx.com/resources/insights/articles/by-the-numbers_081426"
    published_at: "2026-11-30T15:00:23.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
