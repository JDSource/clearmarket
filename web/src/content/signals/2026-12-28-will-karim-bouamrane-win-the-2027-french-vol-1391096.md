---
signal_id: "CMSIG20261228VS00"
signal_slug: "will-karim-bouamrane-win-the-2027-french-vol-1391096"
headline: "Bouamrane 2027 presidency: 0% on $1.4M surge"
semantic_title: "Bouamrane 2027 presidency bid trades to zero"
telemetry: "0% · $1.4M 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-28T07:47:54+00:00"
event_id: "CM-EVT-GD1GGR4710"
event_slug: "next-french-presidential-election"
event_question: "Will a new French president be elected in the next French Presidential Election?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x53e78cfec087a9bc8d1336c16a2da9db577cacedb5569c36e776711b264351a6"
  question_raw: "Will Karim Bouamrane win the 2027 French presidential election?"
  current_price: 0.001
  volume_24h_usd: 1391096.23
  volume_cumulative_usd: 2726506.379283
  arbitration_model: "uma_oracle"
  resolves_at: "2027-04-30T00:00:00Z"
bullets:
  - "Market prices Bouamrane's 2027 Élysée bid at 0%, a near-total dismissal of his candidacy."
  - "$1.39M traded in 24h, 51% of all-time volume, marks a decisive, concentrated settlement move."
  - "Late-December timing suggests year-end positioning or a triggering event that closed the debate."
  - "Contract resolves on the 2027 French presidential election outcome."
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
      poly_vol_24h_usd: 1391096.23
sources:
  - label: "ClearMarket market record: Will a new French president be elected in the next Fren"
    url: "https://clearmarket.fyi/events/next-french-presidential-election"
    retrieved_at: "2026-12-28T07:47:54+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A majority of all-time volume landing in a single session at 0% signals the market has reached a terminal verdict on Bouamrane's candidacy, a desk should treat this as a resolved-in-all-but-name contract and monitor for the underlying political catalyst.
