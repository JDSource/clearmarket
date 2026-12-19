---
signal_id: "CMSIG2026121702"
signal_slug: "fed-funds-upper-bound-above-4-25-kalshi-91-2026-12-17"
headline: "Fed funds upper bound above 4.25%: Kalshi 91%"
semantic_title: "Fed funds well above zero stays heavily priced in through year-end"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-17T15:35:55.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Federal funds upper bound above 4.25%"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.91
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 91% probability on the federal funds upper bound remaining above 4.25%, with 96% above 4.00%."
  - "Goolsbee's warning that AI-fueled demand could keep inflation elevated is consistent with the market's strong pricing of rates holding at elevated levels."
  - "Williams and Goolsbee commentary this week collectively reinforce the same high-rate consensus the ladder reflects."
  - "Companion Kalshi contract CM-EVT-RWRZ1R3SD6 prices 0% on any cut exceeding 25bp, corroborating the ladder's hawkish tilt."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Chicago Fed President Austan Goolsbee warned that AI-driven demand is fueling persistent inflation risks, keeping rate-cut expectations subdued."
    publisher: "Luke Juricic"
    published_at: "2026-12-17T15:35:55.000Z"
    source_url: "https://www.investing.com/news/economy-news/feds-goolsbee-warns-aidriven-demand-is-fueling-persistent-inflation-risks-5093069"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Luke Juricic"
        source_url: "https://www.investing.com/news/economy-news/feds-goolsbee-warns-aidriven-demand-is-fueling-persistent-inflation-risks-5093069"
        retrieved_at: "2026-12-19T07:47:51+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder implies the market is not pricing any near-term relief; 91% above 4.25% with no meaningful probability mass below 4.00%."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Luke Juricic: Fed’s Goolsbee warns AI-driven demand is fueling persistent inflation"
    url: "https://www.investing.com/news/economy-news/feds-goolsbee-warns-aidriven-demand-is-fueling-persistent-inflation-risks-5093069"
    published_at: "2026-12-17T15:35:55.000Z"
    retrieved_at: "2026-12-19T07:47:51+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
