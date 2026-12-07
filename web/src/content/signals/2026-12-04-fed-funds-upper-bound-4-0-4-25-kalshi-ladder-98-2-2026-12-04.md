---
signal_id: "CMSIG2026120403"
signal_slug: "fed-funds-upper-bound-4-0-4-25-kalshi-ladder-98-2-2026-12-04"
headline: "Fed funds upper bound 4.0-4.25%: Kalshi ladder 98%/2%"
semantic_title: "Fed funds range firmly priced in the 4.0-to-4.25 percent band"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T19:47:46.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Fed funds upper bound following next meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.02
  volume_24h_usd: 1269.5
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder puts 98% odds on the upper bound above 4.00% but only 2% above 4.25%, placing the market-implied destination firmly at 4.00-4.25%."
  - "The weak jobs report raised doubts about further hikes; the market's distribution is consistent with one final hike landing at 4.25% as the ceiling."
  - "The near-zero probability above 4.25% means markets are rejecting the Reuters consensus of two more 2027 hikes as near-term risk."
  - "Cross-read: the separate ladder event (CM-EVT-KWX3HB7XG9) at 62% above 4.25% covers a different horizon, suggesting terminal-rate doubt grows over time."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Experts weighed in after a surprise jobs miss asked whether the Fed would still hike next week given softening labor-market data."
    publisher: "Max Zahn"
    published_at: "2026-12-04T19:47:46.000Z"
    source_url: "https://abcnews.com/Business/weak-jobs-report-interest-rates-experts-weigh/story?id=138665075"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Max Zahn"
        source_url: "https://abcnews.com/Business/weak-jobs-report-interest-rates-experts-weigh/story?id=138665075"
        retrieved_at: "2026-12-07T07:47:57+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder resolves via Federal Reserve announcement; the sharp 98%-to-2% step at the 4.25% strike is the key settlement threshold."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Max Zahn: What does the weak jobs report mean for interest rates? Experts weigh"
    url: "https://abcnews.com/Business/weak-jobs-report-interest-rates-experts-weigh/story?id=138665075"
    published_at: "2026-12-04T19:47:46.000Z"
    retrieved_at: "2026-12-07T07:47:57+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
