---
signal_id: "CMSIG2026122508"
signal_slug: "trump-creates-bitcoin-reserve-in-2026-kalshi-0-2026-12-25"
headline: "Trump creates Bitcoin reserve in 2026: Kalshi 0%"
semantic_title: "National Bitcoin Reserve creation in 2026 priced as a near-certainty no"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-25T00:00:00.000Z"
event_id: "CM-EVT-JQRXSG4ZX9"
event_slug: "kxbtcreserve-27"
event_question: "Will Trump create a National Bitcoin Reserve in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCRESERVE-27-JAN01"
  question_raw: "Will Trump create a National Bitcoin Reserve before Jan 1, 2027?"
  current_price: 0.004
  volume_24h_usd: 5.68
  arbitration_model: "kalshi_staff"
  resolution_source: "The New York Times"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi contract sits at 0% on Trump creating a National Bitcoin Reserve in 2026, resolving via The New York Times."
  - "The 2025 executive order establishing a reserve is historical context, the Kalshi question appears to ask about a 2026 action, which the market treats as already settled or moot."
  - "Bitcoin near $50,000 and rising shows no meaningful price support from a fresh 2026 reserve catalyst, the crypto rally is attributed to oil and tech sentiment."
  - "Resolution is via New York Times confirmation of a 2026 reserve creation; with the year ending December 31, any action would need to be reported and confirmed in days."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Trump signed an executive order establishing a strategic Bitcoin reserve in March 2025, but a separate Kalshi contract asks whether he will create one in 2026."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-25T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
        retrieved_at: "2026-12-25T07:47:51+00:00"
  - type: "pm_response"
    notes: "Kalshi at 0% resolves via The New York Times; the 2025 executive order does not reset the clock on this 2026-specific question, leaving the contract effectively closed."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump signs order to establish strategic bitcoin reserve | DD News"
    url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    published_at: "2026-12-25T00:00:00.000Z"
    retrieved_at: "2026-12-25T07:47:51+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
