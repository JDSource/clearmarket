---
signal_id: "CMSIG20261205VS01"
signal_slug: "will-mar-a-jes-s-montero-be-the-next-pri-vol-20000"
headline: "Montero Spain PM: 0% on $20K inflow"
semantic_title: "Heavy trading keeps Montero Spain PM odds at zero"
telemetry: "0% · $20K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-05T07:48:04+00:00"
event_id: "CM-EVT-D9KHM803Y2"
event_slug: "next-prime-minister-of-spain-20260625005215443"
event_question: "Who will be the next Prime Minister of Spain?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x48e2b67721830dd1a9e187827b6ec4dc8d3f41732f12ce9f44717b187001bb3a"
  question_raw: "Will María Jesús Montero be the next Prime Minister of Spain?"
  current_price: 0.001
  volume_24h_usd: 20000.0
  volume_cumulative_usd: 65006.287000000004
  arbitration_model: "uma_oracle"
  resolves_at: "2028-03-31T23:59:00Z"
bullets:
  - "Montero priced at 0%, market assigns no realistic succession probability."
  - "24h volume of $20K equals 31% of all-time, a sharp single-day concentration."
  - "Paired surge with Urtasun contract suggests coordinated review of PSOE succession names."
  - "Resolves if Montero becomes Spain's next Prime Minister."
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
      poly_vol_24h_usd: 20000.0
sources:
  - label: "ClearMarket market record: Who will be the next Prime Minister of Spain?"
    url: "https://clearmarket.fyi/events/next-prime-minister-of-spain-20260625005215443"
    retrieved_at: "2026-12-05T07:48:04+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Simultaneous zero-odds volume across two senior PSOE ministers points to desks stress-testing Spanish political continuity assumptions, likely on Sánchez government stability news flow.
