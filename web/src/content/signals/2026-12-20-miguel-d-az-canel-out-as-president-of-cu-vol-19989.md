---
signal_id: "CMSIG20261220VS01"
signal_slug: "miguel-d-az-canel-out-as-president-of-cu-vol-19989"
headline: "Díaz-Canel out by Dec 31: 11% on $20K surge"
semantic_title: "Traders back Díaz-Canel holding power through December 31"
telemetry: "11% · $20K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-20T07:48:24+00:00"
event_id: "CM-EVT-C08H9KGDG0"
event_slug: "miguel-daz-canel-out-as-president-of-cuba-by-june-30"
event_question: "Will Miguel Díaz-Canel no longer be President of Cuba in 2026? (multi-deadline series)"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x2952817b1f49f7658ab3c1730fcc38a8a2fa67ca002651821870a60ee2084c1b"
  question_raw: "Miguel Díaz-Canel out as President of Cuba by December 31?"
  current_price: 0.109
  volume_24h_usd: 19989.507904
  volume_cumulative_usd: 53086.541142
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "11% price implies the market sees an 89% chance Díaz-Canel remains Cuba's president through year-end."
  - "$20K in 24h represents 38% of all-time contract volume, outsized attention for a thinly traded market."
  - "With 11 days left to resolution, fresh volume into an 11% price suggests event-driven speculation rather than a credible intelligence signal."
  - "Contract resolves December 31; any leadership change in Havana before then would pay out."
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
      poly_vol_24h_usd: 19989.507904
sources:
  - label: "ClearMarket market record: Will Miguel Díaz-Canel no longer be President of Cuba i"
    url: "https://clearmarket.fyi/events/miguel-daz-canel-out-as-president-of-cuba-by-june-30"
    retrieved_at: "2026-12-20T07:48:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Concentrated late-window volume on a low-probability, imminent-resolution contract warrants monitoring, the all-time volume share is high enough that a desk should check for any Havana news catalyst before dismissing it.
