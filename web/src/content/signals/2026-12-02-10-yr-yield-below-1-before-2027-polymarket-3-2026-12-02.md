---
signal_id: "CMSIG2026120203"
signal_slug: "10-yr-yield-below-1-before-2027-polymarket-3-2026-12-02"
headline: "10-yr yield below 1% before 2027: Polymarket 3%"
semantic_title: "10-year Treasury yield dropping below 1 percent stays a long shot"
telemetry: "Polymarket ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T09:31:56.000Z"
event_id: "CM-EVT-BD6QB5GC44"
event_slug: "how-low-will-10-year-treasury-yield-get-before-2027"
event_question: "10-year Treasury yield floor before 2027"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0828a02d7e64a7f79fde3e895356b6b102629344f801d930cb748a1e3a566c15"
  question_raw: "Will the 10-year Treasury yield dip below 1.0% before 2027?"
  current_price: 0.034
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket ladder shows only 1-3% across all strikes for the 10-year yield dipping below 3.9% before 2027, with the highest strike sampled at 3%."
  - "A yield above 5% is deeply inconsistent with a sub-1% outcome; the Polymarket contract reflects near-zero probability of a historic collapse in rates."
  - "The Kalshi contract (CM-EVT-RWRZ1R3SD6) at 1% on a large cut this year confirms the broader rates-staying-high consensus across venues."
  - "Resolves via UMA oracle; settlement requires a sustained move below threshold, not just an intraday print."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The 10-year Treasury yield held above 5% as traders positioned ahead of the December 4 jobs report and the December 9 Fed meeting."
    publisher: "Sean Conlon, Natalie Feary"
    published_at: "2026-12-02T09:31:56.000Z"
    source_url: "https://www.cnbc.com/2026/12/02/treasury-yields-bonds-fed.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Sean Conlon, Natalie Feary"
        source_url: "https://www.cnbc.com/2026/12/02/treasury-yields-bonds-fed.html"
        retrieved_at: "2026-12-03T07:47:44+00:00"
  - type: "pm_response"
    notes: "Polymarket ladder, resolved by UMA oracle; distribution assigns negligible probability to any sub-4% yield level before year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Sean Conlon, Natalie Feary: 10-year Treasury yield holds above 5%"
    url: "https://www.cnbc.com/2026/12/02/treasury-yields-bonds-fed.html"
    published_at: "2026-12-02T09:31:56.000Z"
    retrieved_at: "2026-12-03T07:47:44+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
