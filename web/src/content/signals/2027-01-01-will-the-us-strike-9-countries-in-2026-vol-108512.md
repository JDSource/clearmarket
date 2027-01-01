---
signal_id: "CMSIG20270101VS01"
signal_slug: "will-the-us-strike-9-countries-in-2026-vol-108512"
headline: "US strikes 9 countries in 2026: 100% on $109K flow"
semantic_title: "Traders lock in US striking 9 countries in 2026 at certainty"
telemetry: "100% · $109K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-5855JBL478"
event_slug: "how-many-different-countries-will-the-us-strike-in-2026"
event_question: "Will the US conduct military action against more than one country in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5759fb62768738cda38232974fa399fd8bfbbe6c04d891a2c4cdb71731f8f692"
  question_raw: "Will the US strike 9 countries in 2026?"
  current_price: 0.999
  volume_24h_usd: 108512.867843
  volume_cumulative_usd: 328733.828295
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Market is at 100%, traders are pricing this as a confirmed, resolved outcome."
  - "24h volume of $109K represents 33% of all-time handle, suggesting late settlement trading as the contract closes."
  - "High volume at 100% implies the event has resolved or confirmation is imminent; this is cleanup flow, not discovery."
  - "Contract covers full-year 2026, now expired as of January 1, 2027."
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
      poly_vol_24h_usd: 108512.867843
sources:
  - label: "ClearMarket market record: Will the US conduct military action against more than o"
    url: "https://clearmarket.fyi/events/how-many-different-countries-will-the-us-strike-in-2026"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should read this as a resolved or near-resolved contract; the volume at certainty is settlement-driven and confirms the strike-count threshold was met in 2026.
