---
signal_id: "CMSIG20261206VS01"
signal_slug: "nothing-ever-happens-satoshi-nakamoto-vol-52748"
headline: "Satoshi nothing happens: 94% on $52K volume spike"
semantic_title: "Nothing-happens bet on Satoshi holds firm at 94%"
telemetry: "94% · $53K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-06T07:48:20+00:00"
event_id: "CM-EVT-24JSNTN2D5"
event_slug: "nothing-ever-happens-satoshi-nakamoto"
event_question: "Will Satoshi Nakamoto's identity be publicly revealed by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xb00e791c299299858a0e333a31b841f51038e6f14321f25eba03c41a5b6f58f7"
  question_raw: "Nothing Ever Happens: Satoshi Nakamoto"
  current_price: 0.941
  volume_24h_usd: 52748.663994999995
  volume_cumulative_usd: 73346.237414
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "At 94%, Polymarket's 'Nothing Ever Happens' Satoshi contract prices near-certainty that the wallets remain untouched."
  - "$52.7K in 24h is 72% of this contract's all-time volume, an outsized flush of activity for a small-cap market."
  - "Parallel surge with the larger Satoshi-move contract suggests coordinated attention across the Nakamoto wallet narrative."
  - "High price near ceiling leaves little room to move; volume here likely reflects hedging or arbitrage against Spike 0."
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
      poly_vol_24h_usd: 52748.663994999995
sources:
  - label: "ClearMarket market record: Will Satoshi Nakamoto's identity be publicly revealed b"
    url: "https://clearmarket.fyi/events/nothing-ever-happens-satoshi-nakamoto"
    retrieved_at: "2026-12-06T07:48:20+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The 72% all-time share in one session on a thinly traded contract points to arbitrage flow between correlated Satoshi markets rather than independent conviction.
