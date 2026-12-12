---
signal_id: "CMSIG20261212VS01"
signal_slug: "will-markwayne-mullin-leave-the-trump-ad-vol-15143"
headline: "Mullin leaves Trump admin: 9% on $15K surge"
semantic_title: "Mullin exit odds stay under 25% as fresh bets arrive"
telemetry: "9% · $15K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-12T07:48:17+00:00"
event_id: "CM-EVT-KZSP2MGN63"
event_slug: "who-will-leave-trump-administration-before-2027"
event_question: "Will anyone leave the Trump Administration before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x51397c0612e3ccc1d9dfaf24ec9669deeb767f0c3bd2b42c591997fd13e5dd57"
  question_raw: "Will Markwayne Mullin leave the Trump administration before 2027?"
  current_price: 0.09
  volume_24h_usd: 15143.120391
  volume_cumulative_usd: 46026.534998
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a 9% probability Mullin departs the Trump administration before 2027, market firmly expects him to stay."
  - "$15K in 24h volume represents 33% of the contract's all-time total, a sharp concentration of fresh attention."
  - "One-third of lifetime volume arriving in a single day suggests a specific news catalyst or rumor is driving scrutiny."
  - "Contract resolves if Mullin formally exits any administration role before January 1, 2027."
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
      poly_vol_24h_usd: 15143.120391
sources:
  - label: "ClearMarket market record: Will anyone leave the Trump Administration before 2027?"
    url: "https://clearmarket.fyi/events/who-will-leave-trump-administration-before-2027"
    retrieved_at: "2026-12-12T07:48:17+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

One-third of lifetime volume in a single session on a low-priced contract is a strong signal that a desk or crowd is responding to a specific news development worth monitoring for confirmation.
