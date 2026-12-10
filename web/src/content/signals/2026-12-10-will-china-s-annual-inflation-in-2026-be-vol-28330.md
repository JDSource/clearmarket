---
signal_id: "CMSIG20261210VS00"
signal_slug: "will-china-s-annual-inflation-in-2026-be-vol-28330"
headline: "China 2026 inflation band: 55% on heavy $28K surge"
semantic_title: "China 2026 inflation in the 0.6%, 1.0% band stays the favorite"
telemetry: "55% · $28K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-10T07:47:55+00:00"
event_id: "CM-EVT-WD50S1B919"
event_slug: "china-annual-inflation-2026"
event_question: "Will China's annual inflation for 2026 exceed 3%?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xf2b7f54d9b88d9baeddb2a541d503cafd7bbe35fdf0ebd3bdf9adb44432dcfe1"
  question_raw: "Will China's annual inflation in 2026 be between 0.6% and 1.0%?"
  current_price: 0.55
  volume_24h_usd: 28330.415318
  volume_cumulative_usd: 85642.800666
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-10T00:00:00Z"
bullets:
  - "55% odds favor China's full-year 2026 CPI landing in the 0.6%, 1.0% corridor, a slim but above-even conviction."
  - "24h volume of $28K equals 33% of all-time flow, compressing a third of lifetime activity into a single session."
  - "Late-year positioning ahead of final CPI prints is drawing fresh attention as the annual figure comes into resolution range."
  - "Market resolves on China's official 2026 annual inflation figure; proximity to year-end sharpens near-term focus."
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
      poly_vol_24h_usd: 28330.415318
sources:
  - label: "ClearMarket market record: Will China's annual inflation for 2026 exceed 3%?"
    url: "https://clearmarket.fyi/events/china-annual-inflation-2026"
    retrieved_at: "2026-12-10T07:47:55+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A one-day volume burst consuming a third of lifetime notional signals desks are actively repositioning on China's deflation-or-recovery call as the 2026 annual CPI reading approaches finality.
