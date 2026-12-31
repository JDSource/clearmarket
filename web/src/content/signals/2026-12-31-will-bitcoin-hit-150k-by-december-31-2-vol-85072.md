---
signal_id: "CMSIG20261231VS01"
signal_slug: "will-bitcoin-hit-150k-by-december-31-2-vol-85072"
headline: "BTC $150K by 2027: 11% on $85K volume spike"
semantic_title: "Bitcoin $150K by end of 2027 draws buyers at long-shot odds"
telemetry: "11% · $85K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-NJCS7H1VQ2"
event_slug: "when-will-bitcoin-hit-150k"
event_question: "Will Bitcoin reach $150,000?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x06522df051bb603ccbe68d5f21cf1b03f5a4591538bbab73c2cad479625800df"
  question_raw: "Will Bitcoin hit $150k by December 31, 2027?"
  current_price: 0.11
  volume_24h_usd: 85072.117466
  volume_cumulative_usd: 164414.62541
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T05:00:00Z"
bullets:
  - "Polymarket prices a $150K Bitcoin by Dec 31, 2027 at 11%, a live but deeply discounted scenario."
  - "$85K in 24h volume represents 52% of all-time, the majority of lifetime activity arriving in one session."
  - "Year-end 2026 crypto positioning and BTC spot levels likely pulling fresh capital into the contract."
  - "Resolves Dec 31, 2027 against BTC spot price."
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
      poly_vol_24h_usd: 85072.117466
sources:
  - label: "ClearMarket market record: Will Bitcoin reach $150,000?"
    url: "https://clearmarket.fyi/events/when-will-bitcoin-hit-150k"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

More than half the contract's lifetime volume arriving on year-end 2026 suggests desks are using this as a cheap tail-risk expression heading into 2027, the 11% price warrants monitoring as a macro crypto sentiment barometer.
