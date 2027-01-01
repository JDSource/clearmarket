---
signal_id: "CMSIG20270101VS04"
signal_slug: "uk-announces-transfer-of-falklands-to-ar-vol-34428"
headline: "UK Falklands transfer 2026: 2% on $34K volume"
semantic_title: "Falklands transfer to Argentina stays near zero on heavy flow"
telemetry: "2% · $34K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-0BWVT6VJN6"
event_slug: "uk-announces-transfer-of-falklands-to-argentina-in-2026"
event_question: "Will the UK announce a transfer of the Falklands to Argentina by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x32ed010ef587b84b343f976ddbae69e370fa2f47c5ddd9c88097f73e0e026708"
  question_raw: "UK announces transfer of Falklands to Argentina in 2026?"
  current_price: 0.017
  volume_24h_usd: 34428.61
  volume_cumulative_usd: 75059.187792
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Market prices only 2%, traders overwhelming reject any Falklands sovereignty transfer in 2026."
  - "24h volume of $34K is 46% of all-time handle, an unusually large single-day share for a low-liquidity contract."
  - "Year-end resolution flow is likely driving the spike; 2026 has now closed with no transfer announced."
  - "Contract resolves NO, 2% residual reflects rounding and thin settlement, not genuine probability."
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
      poly_vol_24h_usd: 34428.61
sources:
  - label: "ClearMarket market record: Will the UK announce a transfer of the Falklands to Arg"
    url: "https://clearmarket.fyi/events/uk-announces-transfer-of-falklands-to-argentina-in-2026"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk can treat this as a confirmed near-zero outcome; the 46% all-time share in one day is settlement mechanics, not a signal of renewed UK-Argentina tension.
