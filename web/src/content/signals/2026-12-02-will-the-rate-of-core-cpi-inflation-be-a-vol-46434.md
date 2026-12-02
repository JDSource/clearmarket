---
signal_id: "CMSIG20261202VS01"
signal_slug: "will-the-rate-of-core-cpi-inflation-be-a-vol-46434"
headline: "Core CPI >2.5% Nov: 99% on $46K volume"
semantic_title: "Core CPI above 2.5% through November holds near certain"
telemetry: "99% · $46K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-02T07:48:33+00:00"
event_id: "CM-EVT-BXDL61HVR9"
event_slug: "kxcpicoreyoy-26nov"
event_question: "Will core inflation in November 2026 be measured by Core CPI year-over-year change?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPICOREYOY-26NOV-T2.5"
  question_raw: "Will the rate of core CPI inflation be above 2.5% for the year ending in November 2026?"
  current_price: 0.99
  volume_24h_usd: 46434.86
  volume_cumulative_usd: 142409.82
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-17T15:00:00Z"
bullets:
  - "Kalshi prices this at 99%, traders treat above-2.5% core CPI as a near-certainty."
  - "$46K traded in 24h, equal to 33% of the contract's entire all-time volume."
  - "Fresh flow into an already-crowded consensus trade may reflect macro desk hedging ahead of the November CPI print."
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
      kalshi_vol_24h_usd: 46434.86
sources:
  - label: "ClearMarket market record: Will core inflation in November 2026 be measured by Cor"
    url: "https://clearmarket.fyi/events/kxcpicoreyoy-26nov"
    retrieved_at: "2026-12-02T07:48:33+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A one-third-of-lifetime volume burst into a 99% contract suggests desks are using this as a low-cost inflation hedge or locking in near-certain resolution value ahead of the official print.
