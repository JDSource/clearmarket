---
signal_id: "CMSIG2026122807"
signal_slug: "microstrategy-margin-called-in-2026-polymarket-1-2026-12-28"
headline: "MicroStrategy margin called in 2026: Polymarket 1%"
semantic_title: "MicroStrategy margin call in 2026 stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-28T07:01:42.000Z"
event_id: "CM-EVT-27GSKRDLZ7"
event_slug: "will-microstrategy-be-margin-called-in-2026"
event_question: "Will MicroStrategy be margin called in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x48f7e0d0c13d8dba8f533d8fcac51c873727ac8993fc8eb1ca7c13b7cabe3c20"
  question_raw: "Will MicroStrategy be margin called in 2026?"
  current_price: 0.007
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "The Polymarket contract on MicroStrategy being margin called in 2026 sits at 1%, pricing the scenario as a near-certain non-event for this year."
  - "The Mt. Gox transfer of $1.66 billion in BTC is a potential supply overhang, but with Bitcoin trading near $48,500, the market sees minimal margin-call risk for MicroStrategy before year-end."
  - "Bitcoin's current price near $48,500 (down roughly 2% per concurrent reporting) would need a far sharper decline to trigger MicroStrategy's disclosed loan thresholds."
  - "Resolution via UMA oracle; contract expires end of 2026, leaving only days for the scenario to materialize."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Mt. Gox moved $1.66 billion in bitcoin to fresh wallets after a six-month pause, leaving just 28.813 BTC in tracked wallets, raising questions about large BTC supply overhang."
    publisher: "Danny Park"
    published_at: "2026-12-28T07:01:42.000Z"
    source_url: "https://www.theblock.co/news/business/2026-12-28-mt-gox-moves-bitcoin-to-fresh-wallets-457896"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Danny Park"
        source_url: "https://www.theblock.co/news/business/2026-12-28-mt-gox-moves-bitcoin-to-fresh-wallets-457896"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; at 1% with days left in 2026, the contract is effectively priced as resolved NO barring a sudden BTC crash."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Danny Park: Mt. Gox moves $1.66 billion worth of bitcoin to fresh wallets after si"
    url: "https://www.theblock.co/news/business/2026-12-28-mt-gox-moves-bitcoin-to-fresh-wallets-457896"
    published_at: "2026-12-28T07:01:42.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
