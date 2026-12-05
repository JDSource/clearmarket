---
signal_id: "CMSIG20261205VS00"
signal_slug: "will-ernest-urtasun-be-the-next-prime-mi-vol-20000"
headline: "Urtasun Spain PM: 0% on $20K volume surge"
semantic_title: "Traders rule out Urtasun as Spain's next PM"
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
  platform_market_id: "0x2073548754879c64346bbe17313bb8abc871505b224560e98b276ce7d8187179"
  question_raw: "Will Ernest Urtasun be the next Prime Minister of Spain?"
  current_price: 0.001
  volume_24h_usd: 20000.0
  volume_cumulative_usd: 41264.34325
  arbitration_model: "uma_oracle"
  resolves_at: "2028-03-31T23:59:00Z"
bullets:
  - "Market prices Urtasun at 0%, no credible path to PM seen."
  - "24h volume of $20K is 48% of all-time, a near-total reset of interest."
  - "Fresh attention may trail domestic speculation on Sánchez coalition stress."
  - "Resolves if Urtasun becomes Spain's next Prime Minister."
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

A concentrated burst covering nearly half all-time volume at zero odds signals a desk checking exposure on Spanish left-coalition succession risk and walking away flat.
