---
signal_id: "CMSIG20261215VS01"
signal_slug: "will-mercadolibre-inc-report-above-3-1-vol-13708"
headline: "MercadoLibre 3.1B items 2026: 95% on $14K inflow"
semantic_title: "MercadoLibre 3.1B items sold stays a near-certainty on Kalshi"
telemetry: "95% · $14K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-15T07:47:54+00:00"
event_id: "CM-EVT-B77SNX3N32"
event_slug: "kxmelia-28janitems"
event_question: "MercadoLibre items sold, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXMELIA-28JANITEMS-3100000000.0"
  question_raw: "Will MercadoLibre Inc. report Above 3.1 billion items sold in 2026?"
  current_price: 0.95
  volume_24h_usd: 13708.5
  volume_cumulative_usd: 34123.08
  arbitration_model: "kalshi_staff"
  resolves_at: "2028-03-31T05:00:00Z"
bullets:
  - "Market prices a 95% probability MercadoLibre reports more than 3.1 billion items sold in 2026."
  - "24h volume of $14K is 40% of all-time contract volume, pointing to a sharp burst of conviction."
  - "Late-year trading into an already-stretched price suggests participants are locking in near-certain 'yes' exposure ahead of annual results."
  - "Resolution depends on MercadoLibre's full-year 2026 earnings disclosure."
atomic_claims:
  - type: "volume_anomaly"
    provenance: "24h + cumulative volume direct from kalshi API; intensity = 24h/cumulative (derived)"
    field_provenance:
      volume_24h_usd:
        tier: "direct"
        method: "kalshi_api"
      intensity:
        tier: "derived"
        method: "arithmetic"
        inputs: ["volume_24h_usd", "volume_cumulative_usd"]
    liquidity_context:
      kalshi_vol_24h_usd: 13708.5
sources:
  - label: "ClearMarket market record: MercadoLibre items sold, 2026"
    url: "https://clearmarket.fyi/events/kxmelia-28janitems"
    retrieved_at: "2026-12-15T07:47:54+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Volume clustering at 95% odds suggests a desk views the 3.1B threshold as already cleared and is harvesting the residual premium before the earnings confirm it.
