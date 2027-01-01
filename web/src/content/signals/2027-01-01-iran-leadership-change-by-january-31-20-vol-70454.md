---
signal_id: "CMSIG20270101VS00"
signal_slug: "iran-leadership-change-by-january-31-20-vol-70454"
headline: "Iran Jan 31 leadership change: 7% on $70K surge"
semantic_title: "Iran leadership change by Jan 31 stays a long shot"
telemetry: "7% · $70K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Will there be a change in Iran's leadership by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x47f30de9cdccf767c0e521b10045eb7411055f7806a6255443ad7e78acf14f0a"
  question_raw: "Iran leadership change by January 31, 2027?"
  current_price: 0.069
  volume_24h_usd: 70454.368657
  volume_cumulative_usd: 111314.177912
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Market prices only 7% odds, traders see regime continuity as near-certain within 31 days."
  - "24h volume of $70K is 63% of all-time handle, signaling an unusually concentrated burst of attention."
  - "Surge likely driven by fresh geopolitical headlines; attention to Iran leadership risk is spiking at year-start."
  - "Resolves January 31, 2027, very short runway amplifies the low-probability read."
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
      poly_vol_24h_usd: 70454.368657
sources:
  - label: "ClearMarket market record: Will there be a change in Iran's leadership by 2026?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should treat this as a geopolitical tail-risk monitor: the 63% all-time volume share in a single day means new money is stress-testing the near-zero probability, not confirming it.
