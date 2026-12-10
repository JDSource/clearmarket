---
signal_id: "CMSIG2026120901"
signal_slug: "fed-funds-upper-bound-4-25-kalshi-ladder-79-2026-12-09"
headline: "Fed funds upper bound >=4.25%: Kalshi ladder 79%"
semantic_title: "Fed funds above 4.25 percent stays near 79% odds after hike"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-09T13:02:02.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound (post-December 2026 meeting)"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.79
  volume_24h_usd: 350.21
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder prices 79% odds the federal funds upper bound will exceed 4.25%, with near-certainty (97-99%) it stays above every rung below 4.0%."
  - "The Fed delivered the expected 25-basis-point hike to 4.0%-4.25%; trading volume on this Kalshi contract surged 72.7x day-over-day, signaling sharp fresh attention on the 4.25% threshold."
  - "The 79% read at the 4.25% strike implies markets are pricing meaningful but not certain follow-through -- consistent with a Fed that signaled more hikes but stopped short of a firm commitment."
  - "The Kalshi contract resolves via the Federal Reserve's own published rate decisions; any inter-meeting adjustment or guidance revision before the next FOMC meeting would be the key edge case."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Fed raised its benchmark rate 25 basis points to a 4.0%-4.25% upper bound on December 9, signaling further hikes in 2027."
    publisher: "Stephen Alpher, James Van Straten"
    published_at: "2026-12-09T13:02:02.000Z"
    source_url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Stephen Alpher, James Van Straten"
        source_url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
        retrieved_at: "2026-12-10T07:47:38+00:00"
  - type: "pm_response"
    notes: "Kalshi is the venue; trading volume jumped 72.7x day-over-day, making this the highest-signal prediction market event tied to the December 2026 Fed decision."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Stephen Alpher, James Van Straten: Live updates: Bitcoin slips below $50,000 after Fed hikes, points to f"
    url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
    published_at: "2026-12-09T13:02:02.000Z"
    retrieved_at: "2026-12-10T07:47:38+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
