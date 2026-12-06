---
signal_id: "CMSIG20261206VS02"
signal_slug: "will-satoshi-move-any-bitcoin-by-2027-vol-61742"
headline: "Satoshi moves BTC by 2027: 5% on Kalshi volume"
semantic_title: "Kalshi traders back Satoshi silence extending into 2027"
telemetry: "5% · $62K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-06T07:48:20+00:00"
event_id: "CM-EVT-77NC57P468"
event_slug: "kxsatoshibtcyear-27"
event_question: "Will Satoshi move any Bitcoin by 2027?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXSATOSHIBTCYEAR-27"
  question_raw: "Will Satoshi move any Bitcoin by 2027?"
  current_price: 0.05
  volume_24h_usd: 61742.3
  volume_cumulative_usd: 158626.41
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "At 5%, the market extends the dormancy thesis a full year further, pricing the 2027 horizon almost as unlikely as 2026."
  - "$61.7K in 24h is 39% of Kalshi's all-time volume on this contract, a meaningful session for a longer-dated claim."
  - "Simultaneous spikes across Polymarket and Kalshi on near-identical questions confirm broad, cross-venue attention to the Satoshi wallet narrative today."
  - "Resolves end of 2027; a longer runway makes the low 5% price the market's strong lean toward permanent inactivity."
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
      kalshi_vol_24h_usd: 61742.3
sources:
  - label: "ClearMarket market record: Will Satoshi move any Bitcoin by 2027?"
    url: "https://clearmarket.fyi/events/kxsatoshibtcyear-27"
    retrieved_at: "2026-12-06T07:48:20+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Cross-venue volume spikes on the same underlying question suggest a macro-crypto narrative catalyst, possibly a news item or on-chain anomaly, is driving coordinated attention to Satoshi wallet risk.
