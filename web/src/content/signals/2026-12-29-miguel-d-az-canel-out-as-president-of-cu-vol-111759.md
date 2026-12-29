---
signal_id: "CMSIG20261229VS01"
signal_slug: "miguel-d-az-canel-out-as-president-of-cu-vol-111759"
headline: "Díaz-Canel ouster by Dec 31: 4% on $112K"
semantic_title: "Fresh volume returns to Díaz-Canel out by Dec 31, market holds at 4%"
telemetry: "4% · $112K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-29T07:48:13+00:00"
event_id: "CM-EVT-C08H9KGDG0"
event_slug: "miguel-daz-canel-out-as-president-of-cuba-by-june-30"
event_question: "Will Miguel Díaz-Canel no longer be President of Cuba in 2026? (multi-deadline series)"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x2952817b1f49f7658ab3c1730fcc38a8a2fa67ca002651821870a60ee2084c1b"
  question_raw: "Miguel Díaz-Canel out as President of Cuba by December 31?"
  current_price: 0.044
  volume_24h_usd: 111759.134688
  volume_cumulative_usd: 270044.737817
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Priced at 4%: Polymarket assigns negligible probability Díaz-Canel leaves the presidency before Dec 31."
  - "$112K in 24h represents 41% of all-time volume, clustering activity in the final days of the contract."
  - "Late-window volume burst echoes the custody market spike, both Cuba-regime contracts drawing simultaneous attention."
  - "Contract resolves Dec 31; correlated volume across Cuba contracts suggests a single narrative driving parallel bets."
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
      poly_vol_24h_usd: 111759.134688
sources:
  - label: "ClearMarket market record: Will Miguel Díaz-Canel no longer be President of Cuba i"
    url: "https://clearmarket.fyi/events/miguel-daz-canel-out-as-president-of-cuba-by-june-30"
    retrieved_at: "2026-12-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Simultaneous volume spikes across two Cuba regime-change contracts with sub-5% prices point to a shared catalyst, likely social media rumor or news cycle, that a desk should monitor but not trade directionally.
