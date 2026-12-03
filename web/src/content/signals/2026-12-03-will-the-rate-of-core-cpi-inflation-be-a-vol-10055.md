---
signal_id: "CMSIG20261203VS02"
signal_slug: "will-the-rate-of-core-cpi-inflation-be-a-vol-10055"
headline: "Core CPI above 2.3% Nov: 99% on 34% all-time vol"
semantic_title: "Core CPI above 2.3% for November holds at 99% through a volume surge"
telemetry: "99% · $10K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-03T07:48:20+00:00"
event_id: "CM-EVT-BXDL61HVR9"
event_slug: "kxcpicoreyoy-26nov"
event_question: "Will core inflation in November 2026 be measured by Core CPI year-over-year change?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPICOREYOY-26NOV-T2.3"
  question_raw: "Will the rate of core CPI inflation be above 2.3% for the year ending in November 2026?"
  current_price: 0.99
  volume_24h_usd: 10055.44
  volume_cumulative_usd: 29522.23
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-17T15:00:00Z"
bullets:
  - "Kalshi prices core CPI above 2.3% for the year ending November 2026 at 99%, market conviction is near-total."
  - "24h volume of $10K is 34% of all-time handle, suggesting a decisive re-engagement ahead of or following the data print."
  - "A 99% read this close to resolution implies the November CPI release has either landed or is imminent, leaving no room for doubt."
  - "Resolution tied to the official BLS print for the year ending November 2026."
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
      kalshi_vol_24h_usd: 10055.44
sources:
  - label: "ClearMarket market record: Will core inflation in November 2026 be measured by Cor"
    url: "https://clearmarket.fyi/events/kxcpicoreyoy-26nov"
    retrieved_at: "2026-12-03T07:48:20+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Near-unanimous pricing with a third of all-time volume in one session tells a desk the inflation-above-target narrative is fully locked in for this window, focus shifts to December data and Fed reaction function.
