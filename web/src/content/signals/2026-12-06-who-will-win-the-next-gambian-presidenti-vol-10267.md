---
signal_id: "CMSIG20261206VS05"
signal_slug: "who-will-win-the-next-gambian-presidenti-vol-10267"
headline: "Gambian presidential race: 95% on $10K Kalshi spike"
semantic_title: "Heavy trading backs the Gambian incumbent at 95%"
telemetry: "95% · $10K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-06T07:48:20+00:00"
event_id: "CM-EVT-QWL4XW2R90"
event_slug: "kxthegambiapres-26"
event_question: "Will the winner of the Gambian presidential election be determined by December 31, 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXTHEGAMBIAPRES-26-ABAR"
  question_raw: "Who will win the next Gambian presidential election?"
  current_price: 0.95
  volume_24h_usd: 10267.89
  volume_cumulative_usd: 26051.71
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-31T15:00:00Z"
bullets:
  - "At 95%, the market is pricing near-certainty on the leading candidate, leaving only 5% for all challengers combined."
  - "$10.3K in 24h is 39% of all-time volume on this contract, a significant session for a niche geopolitical market."
  - "Surge in a low-liquidity political market often precedes or follows a concrete election development, polling, ballot confirmation, or media coverage."
  - "Resolution tied to official Gambian election results; thin market means pricing can move sharply on small order flow."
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
      kalshi_vol_24h_usd: 10267.89
sources:
  - label: "ClearMarket market record: Will the winner of the Gambian presidential election be"
    url: "https://clearmarket.fyi/events/kxthegambiapres-26"
    retrieved_at: "2026-12-06T07:48:20+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A near-consensus price spike in a thinly traded frontier-election market warrants monitoring for an underlying news catalyst, volume surges in low-ATH contracts frequently precede public information reaching mainstream outlets.
