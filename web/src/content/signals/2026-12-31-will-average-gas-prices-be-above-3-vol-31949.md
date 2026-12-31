---
signal_id: "CMSIG20261231VS05"
signal_slug: "will-average-gas-prices-be-above-3-vol-31949"
headline: "Gas above $3.32: 93% on $32K Kalshi surge"
semantic_title: "Gas prices above $3.32 stays a near-certainty through heavy flow"
telemetry: "93% · $32K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-L42MK8NKQ7"
event_slug: "kxaaagasw-27jan04"
event_question: "National average gas price, January 4, 2027"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXAAAGASW-27JAN04-3.3200"
  question_raw: "Will average **gas prices** be above $3.3200?"
  current_price: 0.93
  volume_24h_usd: 31949.16
  volume_cumulative_usd: 63851.13
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-04T15:00:00Z"
bullets:
  - "Kalshi prices average gas above $3.3200 at 93%, the market treats the threshold as already cleared."
  - "$32K in 24h is 50% of all-time volume, exactly half the contract's lifetime arriving in one session."
  - "Year-end pump prices and seasonal demand data likely confirming the threshold, drawing in settlement flow."
  - "Resolves against official average gas price print."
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
      kalshi_vol_24h_usd: 31949.16
sources:
  - label: "ClearMarket market record: National average gas price, January 4, 2027"
    url: "https://clearmarket.fyi/events/kxaaagasw-27jan04"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 93% price holding through half the contract's lifetime volume in one session signals high-conviction settlement positioning, desks tracking consumer inflation and energy pass-through should treat this as a near-resolved data point for Q1 2027 cost-of-living models.
