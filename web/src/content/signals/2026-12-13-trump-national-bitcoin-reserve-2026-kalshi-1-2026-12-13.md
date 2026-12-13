---
signal_id: "CMSIG2026121305"
signal_slug: "trump-national-bitcoin-reserve-2026-kalshi-1-2026-12-13"
headline: "Trump National Bitcoin Reserve 2026: Kalshi 1%"
semantic_title: "National Bitcoin Reserve in 2026 stays a long shot despite rebound"
telemetry: "Kalshi 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-13T00:00:00.000Z"
event_id: "CM-EVT-JQRXSG4ZX9"
event_slug: "kxbtcreserve-27"
event_question: "Will Trump create a National Bitcoin Reserve in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCRESERVE-27-JAN01"
  question_raw: "Will Trump create a National Bitcoin Reserve before Jan 1, 2027?"
  current_price: 0.011
  volume_24h_usd: 40.93
  arbitration_model: "kalshi_staff"
  resolution_source: "The New York Times"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi contract on Trump creating a National Bitcoin Reserve in 2026 sits at just 1%."
  - "Bitcoin's recovery above $60K has not moved the needle on this policy contract, which the market treats as a near-impossible outcome before year-end."
  - "No executive or legislative action signaling a reserve has emerged; the prediction market is consistent with that silence."
  - "The companion ladder (CM-EVT-0MWN62PNG9) pricing only 1% above $100K by Dec. 31 suggests the crypto rebound is seen as fragile, not a regime shift."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin broke above $60,000 during holiday trading as risk assets rebounded alongside tech stocks, recovering from a multi-week losing streak."
    publisher: "gmteight.com"
    published_at: "2026-12-13T00:00:00.000Z"
    source_url: "https://gmteight.com/flash/detail/1630164"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "gmteight.com"
        source_url: "https://gmteight.com/flash/detail/1630164"
        retrieved_at: "2026-12-13T07:47:41+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via The New York Times reporting on a formal Trump policy action; year-end proximity makes resolution within 2026 near-mathematically ruled out."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "gmteight.com: GMT EIGHT - Latest - Risk assets rose during holiday trading; Bitcoin"
    url: "https://gmteight.com/flash/detail/1630164"
    published_at: "2026-12-13T00:00:00.000Z"
    retrieved_at: "2026-12-13T07:47:41+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
