---
signal_id: "CMSIG20261231VS00"
signal_slug: "will-stephen-miller-win-the-2028-us-pres-vol-333170"
headline: "Miller 2028 presidency: 0% on $333K surge"
semantic_title: "Miller 2028 bid stays a 0% long shot through heavy trading"
telemetry: "0% · $333K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-H9JL8GZPN1"
event_slug: "presidential-election-winner-2028"
event_question: "Will the Republican candidate win the 2028 U.S. Presidential Election?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xa0a8d610a97d3cd4dd9670e098b58828d826186b4a993dd561dffc2567e0c982"
  question_raw: "Will Stephen Miller win the 2028 US Presidential Election?"
  current_price: 0.001
  volume_24h_usd: 333170.0
  volume_cumulative_usd: 1303213.85
  arbitration_model: "uma_oracle"
  resolves_at: "2028-11-08T04:59:00Z"
bullets:
  - "Polymarket prices Miller's 2028 win at 0%, implying near-zero market credibility."
  - "$333K traded in 24h, 26% of all-time volume, signals a sharp burst of speculative attention."
  - "End-of-year positioning and 2028 field speculation likely driving fresh eyeballs to fringe candidates."
  - "Resolves after 2028 US presidential election result."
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
      poly_vol_24h_usd: 333170.0
sources:
  - label: "ClearMarket market record: Will the Republican candidate win the 2028 U.S. Preside"
    url: "https://clearmarket.fyi/events/presidential-election-winner-2028"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 0% price holding through $333K in fresh volume confirms the market is treating this as a disposal trade, not a live probability, desks should note the attention as a sentiment gauge on Trump-orbit 2028 candidates, not as signal on Miller himself.
