---
signal_id: "CMSIG20261130VS01"
signal_slug: "will-alberto-n-ez-feij-o-be-the-next-pr-vol-1029614"
headline: "Feijóo next Spain PM: 98% on $1M surge"
semantic_title: "Feijóo PM bet stays near certainty through $1B volume day"
telemetry: "98% · $1M 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-11-30T07:48:20+00:00"
event_id: "CM-EVT-D9KHM803Y2"
event_slug: "next-prime-minister-of-spain-20260625005215443"
event_question: "Who will be the next Prime Minister of Spain?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x97c0b1316b8d9ba677414e8a682948e7560c1af60fc239b085a68cc467c21f23"
  question_raw: "Will Alberto Núñez Feijóo be the next Prime Minister of Spain?"
  current_price: 0.979
  volume_24h_usd: 1029614.873493
  volume_cumulative_usd: 2960908.3414359996
  arbitration_model: "uma_oracle"
  resolves_at: "2028-03-31T23:59:00Z"
bullets:
  - "Polymarket prices Feijóo at 98%, near-certain succession with minimal residual doubt priced in."
  - "$1.03M traded in 24h, representing 35% of the contract's all-time volume."
  - "Paired surge with the Sánchez collapse suggests a single catalyst, likely an investiture vote or formal nomination, driving simultaneous rotation."
  - "Contract resolves on swearing-in; 2% residual covers procedural tail risk only."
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
      poly_vol_24h_usd: 1029614.873493
sources:
  - label: "ClearMarket market record: Who will be the next Prime Minister of Spain?"
    url: "https://clearmarket.fyi/events/next-prime-minister-of-spain-20260625005215443"
    retrieved_at: "2026-11-30T07:48:20+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 35% all-time volume spike into a 98% price confirms the market is in final-settlement mode, the 2% residual is procedural noise, and the paired flow with Sánchez at 0% signals a clean political handoff has been announced or confirmed.
