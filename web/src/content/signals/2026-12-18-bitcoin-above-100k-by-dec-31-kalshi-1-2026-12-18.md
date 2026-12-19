---
signal_id: "CMSIG2026121808"
signal_slug: "bitcoin-above-100k-by-dec-31-kalshi-1-2026-12-18"
headline: "Bitcoin above $100K by Dec 31: Kalshi 1%"
semantic_title: "Bitcoin above $100K by year-end stays priced as a long shot"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-18T05:40:00.000Z"
event_id: "CM-EVT-0MWN62PNG9"
event_slug: "kxbtcmaxy-26dec31"
event_question: "Bitcoin price above $100,000 by Dec 31, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMAXY-26DEC31-99999.99"
  question_raw: "Will Bitcoin be above $99,999.99 by Dec 31, 2026 at 11:59 PM ET?"
  current_price: 0.01
  volume_24h_usd: 6.57
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T04:59:00Z"
bullets:
  - "Kalshi ladder puts only 1% on Bitcoin exceeding $100,000 by December 31, 2026, with no meaningful probability mass above that level."
  - "JPMorgan's extremely bearish positioning read and Bitcoin trading near $47,000 are consistent with the market pricing a greater-than-50% gap to the $100K threshold."
  - "The 'painful 2026' Reuters framing and quantum-driven institutional outflows noted across stories this week reinforce the subdued year-end price outlook."
  - "Companion Polymarket contract CM-EVT-5164WKTMF7 prices 0% on MicroStrategy bankruptcy before 2027, suggesting corporate distress is not the primary bearish driver."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "JPMorgan reported bitcoin positioning turned extremely bearish amid quantum computing fears, with the asset trading near $47,000 as developers revised their quantum upgrade proposal."
    publisher: "Yogita Khatri"
    published_at: "2026-12-18T05:40:00.000Z"
    source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-18-jpmorgan-quantum-bitcoin-traders-extremely-bearish-justin-drake-warns-more-serious-cryptographic-attack-crypto-news-456033"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Yogita Khatri"
        source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-18-jpmorgan-quantum-bitcoin-traders-extremely-bearish-justin-drake-warns-more-serious-cryptographic-attack-crypto-news-456033"
        retrieved_at: "2026-12-19T07:47:51+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder at 1% above $100K reflects the full gap between current $47K price and the threshold, with no recovery scenario priced in."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Yogita Khatri: JPMorgan says quantum fears turn bitcoin traders 'extremely bearish',"
    url: "https://www.theblock.co/newsletters/the-daily/2026-12-18-jpmorgan-quantum-bitcoin-traders-extremely-bearish-justin-drake-warns-more-serious-cryptographic-attack-crypto-news-456033"
    published_at: "2026-12-18T05:40:00.000Z"
    retrieved_at: "2026-12-19T07:47:51+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
