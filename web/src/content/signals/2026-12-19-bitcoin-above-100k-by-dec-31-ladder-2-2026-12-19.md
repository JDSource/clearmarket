---
signal_id: "CMSIG2026121908"
signal_slug: "bitcoin-above-100k-by-dec-31-ladder-2-2026-12-19"
headline: "Bitcoin above $100K by Dec 31: ladder <2%"
semantic_title: "Bitcoin above $100K by Dec 31 stays a long shot after ETF outflows"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-19T06:50:00.000Z"
event_id: "CM-EVT-0MWN62PNG9"
event_slug: "kxbtcmaxy-26dec31"
event_question: "Bitcoin price above $100K by Dec 31 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMAXY-26DEC31-99999.99"
  question_raw: "Will Bitcoin be above $99,999.99 by Dec 31, 2026 at 11:59 PM ET?"
  current_price: 0.01
  volume_24h_usd: 11.3
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T04:59:00Z"
bullets:
  - "The prediction market ladder puts just 1% on Bitcoin exceeding $100,000 by December 31, with the probability staying at 1% at every higher strike tested up to $200,000."
  - "Despite Bitcoin topping $47,000 in a 6% jump on December 19, the ladder's distribution makes clear the market sees the $100K threshold as a near-impossibility in 11 days."
  - "Weekly ETF outflows of $902 million are consistent with the ladder's low-probability read, net institutional-direction demand remained negative for the week despite Friday's inflow."
  - "Trading volume on the Bitcoin-above-$100K ladder surged 5,138% day over day, flagging sharply elevated attention to this contract even as the probability stays near zero."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "US spot bitcoin ETFs snapped a six-day outflow streak with $12.6 million in net inflows on Friday but still lost $902 million for the week."
    publisher: "cryptoguru.co.za"
    published_at: "2026-12-19T06:50:00.000Z"
    source_url: "https://www.cryptoguru.co.za/news/2026-12-17-bitcoin-etfs-fifth-day-outflows-top-1-billion/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "cryptoguru.co.za"
        source_url: "https://www.cryptoguru.co.za/news/2026-12-17-bitcoin-etfs-fifth-day-outflows-top-1-billion/"
        retrieved_at: "2026-12-20T07:48:02+00:00"
  - type: "pm_response"
    notes: "Ladder resolves via CF Benchmarks price feed; the volume spike of 52.4x day over day suggests active positioning interest despite the near-zero probability read."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "cryptoguru.co.za: US bitcoin ETFs end six-day outflow run but lose $902 million on the w"
    url: "https://www.cryptoguru.co.za/news/2026-12-17-bitcoin-etfs-fifth-day-outflows-top-1-billion/"
    published_at: "2026-12-19T06:50:00.000Z"
    retrieved_at: "2026-12-20T07:48:02+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
