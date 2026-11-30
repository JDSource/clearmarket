---
signal_id: "CMSIG20261130VS00"
signal_slug: "will-pedro-s-nchez-be-the-next-prime-min-vol-1831093"
headline: "Sánchez next Spain PM: 0% on $1.8M surge"
semantic_title: "Sánchez PM odds collapse under heavy Spain trading"
telemetry: "0% · $1.8M 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-11-30T07:48:20+00:00"
event_id: "CM-EVT-D9KHM803Y2"
event_slug: "next-prime-minister-of-spain-20260625005215443"
event_question: "Who will be the next Prime Minister of Spain?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x91e20860241f7c90fcff5ec348a68f953bd66a02d5662ac26cab32ac1f904be6"
  question_raw: "Will Pedro Sánchez be the next Prime Minister of Spain?"
  current_price: 0.004
  volume_24h_usd: 1831093.6320249995
  volume_cumulative_usd: 4437634.108157
  arbitration_model: "uma_oracle"
  resolves_at: "2028-03-31T23:59:00Z"
bullets:
  - "Polymarket prices Sánchez at 0%, the market treats his return as PM a closed question."
  - "$1.83M traded in 24h, equal to 41% of all-time contract volume, a decisive late-stage flush."
  - "Surge likely trails a formal political development in Madrid confirming the succession."
  - "Contract resolves when Spain's next PM is sworn in; current flow points to finality."
atomic_claims:
  - type: "volume_anomaly"
    provenance: "24h + cumulative volume direct from polymarket API; intensity = 24h/cumulative (derived)"
    field_provenance:
      volume_24h_usd:
        tier: "direct"
        method: "polymarket_api"
      intensity:
        tier: "derived"
        method: "arithmetic"
        inputs: ["volume_24h_usd", "volume_cumulative_usd"]
    liquidity_context:
      poly_vol_24h_usd: 1831093.6320249995
sources:
  - label: "ClearMarket market record: Who will be the next Prime Minister of Spain?"
    url: "https://clearmarket.fyi/events/next-prime-minister-of-spain-20260625005215443"
    retrieved_at: "2026-11-30T07:48:20+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 41% single-day share of all-time volume at a 0% price signals terminal liquidation, desks should treat this contract as effectively resolved and watch the Feijóo contract for any residual uncertainty.
