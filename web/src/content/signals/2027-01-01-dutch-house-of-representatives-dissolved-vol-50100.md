---
signal_id: "CMSIG20270101VS02"
signal_slug: "dutch-house-of-representatives-dissolved-vol-50100"
headline: "Dutch House dissolved 2026: 0% on $50K surge"
semantic_title: "Dutch House dissolution in 2026 priced out at zero"
telemetry: "0% · $50K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-YY5SZJSJG7"
event_slug: "dutch-house-of-representatives-dissolved-in-2026"
event_question: "Will the Dutch House of Representatives be dissolved in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x91e33c9060d6b19bc54f0ea3dcf0bd20bf73893f13026682833622c5f5a377bb"
  question_raw: "Dutch House of Representatives dissolved in 2026?"
  current_price: 0.001
  volume_24h_usd: 50100.0
  volume_cumulative_usd: 134259.261563
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Market prices 0%, dissolution in 2026 is treated as a closed question with the year now ended."
  - "24h volume of $50K is 37% of all-time handle, pointing to year-end settlement flow rather than fresh speculation."
  - "Contract expires with 2026 concluded; volume spike reflects traders exiting or settling at the floor."
  - "Resolves as NO, no dissolution occurred during the contract window."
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
      poly_vol_24h_usd: 50100.0
sources:
  - label: "ClearMarket market record: Will the Dutch House of Representatives be dissolved in"
    url: "https://clearmarket.fyi/events/dutch-house-of-representatives-dissolved-in-2026"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should treat this as confirmed-NO settlement activity; the volume surge is mechanical year-end closure, not a signal of renewed European political risk.
