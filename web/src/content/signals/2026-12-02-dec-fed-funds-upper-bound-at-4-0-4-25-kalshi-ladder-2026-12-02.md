---
signal_id: "CMSIG2026120201"
signal_slug: "dec-fed-funds-upper-bound-at-4-0-4-25-kalshi-ladder-2026-12-02"
headline: "Dec Fed funds upper bound at 4.0-4.25%: Kalshi ladder"
semantic_title: "December Fed funds upper bound seen firmly at 4.0-4.25%"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T12:22:53.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "December 2026 Fed funds upper bound"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.05
  volume_24h_usd: 762.73
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder pins December 2026 Fed funds upper bound in the 4.0-4.25% range: 98% above 4.0%, only 5% above 4.25%."
  - "Reuters poll of economists confirms a December 9 hike is expected; Kalshi pricing is consistent with that consensus."
  - "Trading volume on this contract rose 4,603% day over day, signaling a sharp surge in fresh attention to the December hike call."
  - "A companion Kalshi ladder (CM-EVT-KWX3HB7XG9) shows 56% odds the upper bound exceeds 4.25% over a longer horizon, flagging residual Q1 2027 hike risk."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Reuters reports the Federal Reserve will raise its key interest rate at the December 9 meeting and again in Q1 2027."
    publisher: "investing.com"
    published_at: "2026-12-02T12:22:53.000Z"
    source_url: "https://www.investing.com/news/economy-news/fed-to-raise-interest-rates-this-month-and-again-early-next-year-reuters-poll-5061281"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "investing.com"
        source_url: "https://www.investing.com/news/economy-news/fed-to-raise-interest-rates-this-month-and-again-early-next-year-reuters-poll-5061281"
        retrieved_at: "2026-12-03T07:47:44+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder, resolved by Federal Reserve announcement; volume spike confirms the Reuters hike call is drawing active prediction-market positioning."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "investing.com: Fed to raise interest rates this month and again early next year By Re"
    url: "https://www.investing.com/news/economy-news/fed-to-raise-interest-rates-this-month-and-again-early-next-year-reuters-poll-5061281"
    published_at: "2026-12-02T12:22:53.000Z"
    retrieved_at: "2026-12-03T07:47:44+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
