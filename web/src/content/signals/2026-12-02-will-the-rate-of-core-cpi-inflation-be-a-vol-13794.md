---
signal_id: "CMSIG20261202VS04"
signal_slug: "will-the-rate-of-core-cpi-inflation-be-a-vol-13794"
headline: "Core CPI >2.4% Nov: 99% on $14K volume"
semantic_title: "Core CPI above 2.4% through November priced as certain"
telemetry: "99% · $14K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-02T07:48:33+00:00"
event_id: "CM-EVT-BXDL61HVR9"
event_slug: "kxcpicoreyoy-26nov"
event_question: "Will core inflation in November 2026 be measured by Core CPI year-over-year change?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPICOREYOY-26NOV-T2.4"
  question_raw: "Will the rate of core CPI inflation be above 2.4% for the year ending in November 2026?"
  current_price: 0.99
  volume_24h_usd: 13794.68
  volume_cumulative_usd: 52389.97
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-17T15:00:00Z"
bullets:
  - "Kalshi prices this at 99%, the lower 2.4% threshold is seen as even more assured than the 2.5% contract."
  - "$13.8K in 24h volume equals 26% of all-time, showing parallel fresh interest alongside the sibling contract."
  - "Coordinated flow into both the 2.4% and 2.5% thresholds points to systematic inflation positioning, not isolated trades."
  - "Resolves on the BLS core CPI 12-month rate for the period ending November 2026."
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
      kalshi_vol_24h_usd: 13794.68
sources:
  - label: "ClearMarket market record: Will core inflation in November 2026 be measured by Cor"
    url: "https://clearmarket.fyi/events/kxcpicoreyoy-26nov"
    retrieved_at: "2026-12-02T07:48:33+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Simultaneous volume spikes in both the 2.4% and 2.5% core CPI contracts indicate a macro desk or systematic strategy building a layered inflation hedge, reinforcing the conviction that the November print stays well above target.
