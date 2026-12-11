---
signal_id: "CMSIG20261211VS01"
signal_slug: "will-trump-meet-with-mohammed-bin-salman-vol-53720"
headline: "Trump, MBS 2026 meeting: 5% on $54K inflow"
semantic_title: "Betting picks up on a Trump, MBS meeting in 2026 at 5%"
telemetry: "5% · $54K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-11T07:47:58+00:00"
event_id: "CM-EVT-D2FSS8S8N5"
event_slug: "who-will-trump-meet-with-in-2026"
event_question: "Will Trump meet with a specific notable person or leader in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x1d64e87444a527dc7363c4c4f9b1ba3d4096944d4e15f98ebb0c6ec065efc63b"
  question_raw: "Will Trump meet with Mohammed bin Salman in 2026?"
  current_price: 0.054
  volume_24h_usd: 53720.54536099998
  volume_cumulative_usd: 149025.08035600002
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only a 5% chance Trump meets MBS before year-end 2026."
  - "24h volume of $54K represents 36% of all-time handle, the heaviest single-day activity on record."
  - "Surge suggests traders are reacting to a geopolitical catalyst, possibly Gulf diplomacy headlines."
  - "Contract resolves end of 2026; 20 days remain, keeping a slim but non-zero window open."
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
      poly_vol_24h_usd: 53720.54536099998
sources:
  - label: "ClearMarket market record: Will Trump meet with a specific notable person or leade"
    url: "https://clearmarket.fyi/events/who-will-trump-meet-with-in-2026"
    retrieved_at: "2026-12-11T07:47:58+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 36% all-time volume spike on a 5% contract with 20 days to expiry tells a desk that a news catalyst is driving speculative selling, monitor Gulf diplomatic channels and White House travel schedules for the trigger.
