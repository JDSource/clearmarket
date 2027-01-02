---
signal_id: "CMSIG20270102VS07"
signal_slug: "will-the-iranian-regime-fall-before-2028-vol-302131"
headline: "Iranian regime falls before 2028: 21% on $302K"
semantic_title: "Betting picks up on Iranian regime falling before 2028 at 21%"
telemetry: "21% · $302K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-4QS8SKLXW2"
event_slug: "will-the-iranian-regime-fall-by-the-end-of-2027"
event_question: "Will the Iranian regime fall before 2028?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x6d97a19a05c7670ea08cc623c4cc90ec262324aca61b52eee6ccb5c4966aee9e"
  question_raw: "Will the Iranian regime fall before 2028?"
  current_price: 0.21
  volume_24h_usd: 302131.658024
  volume_cumulative_usd: 1052974.144124
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T04:59:00Z"
bullets:
  - "Polymarket prices full Iranian regime collapse before 2028 at 21%, notably below the 80%+ leadership-change contracts."
  - "24h volume of $302K is 29% of all-time on a $1.05M market, running alongside the broader Iran contract cluster."
  - "The gap between 80% leadership change and 21% regime collapse signals the market sharply distinguishes succession from systemic collapse."
  - "Resolves December 31, 2027."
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
      poly_vol_24h_usd: 302131.658024
sources:
  - label: "ClearMarket market record: Will the Iranian regime fall before 2028?"
    url: "https://clearmarket.fyi/events/will-the-iranian-regime-fall-by-the-end-of-2027"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The stark 59-point spread between leadership-change and regime-collapse pricing is the key signal for desks: the market is pricing an orderly transition as the base case, with full collapse remaining a significant but minority tail risk.
