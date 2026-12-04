---
signal_id: "CMSIG20261204VS01"
signal_slug: "will-the-rate-of-core-cpi-inflation-be-a-vol-19871"
headline: "Core CPI above 2.6% Nov: 99% on $20K volume"
semantic_title: "Core CPI above 2.6% for November holds near certain"
telemetry: "99% · $20K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-04T07:48:22+00:00"
event_id: "CM-EVT-BXDL61HVR9"
event_slug: "kxcpicoreyoy-26nov"
event_question: "Will core inflation in November 2026 be measured by Core CPI year-over-year change?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPICOREYOY-26NOV-T2.6"
  question_raw: "Will the rate of core CPI inflation be above 2.6% for the year ending in November 2026?"
  current_price: 0.99
  volume_24h_usd: 19871.98
  volume_cumulative_usd: 67240.09
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-17T15:00:00Z"
bullets:
  - "Kalshi prices core CPI for the year ending November above 2.6% at 99%, the market treats this as a near-foregone conclusion."
  - "24h volume of $20K is 30% of all-time, suggesting fresh capital deploying to lock in what amounts to a near-riskless position."
  - "November CPI data is imminent or just released, and traders are likely closing out cheap residual uncertainty ahead of official confirmation."
  - "Resolution hinges on the BLS November CPI print; at 99%, the contract offers minimal upside but attracts volume as a capital-parking trade."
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
      kalshi_vol_24h_usd: 19871.98
sources:
  - label: "ClearMarket market record: Will core inflation in November 2026 be measured by Cor"
    url: "https://clearmarket.fyi/events/kxcpicoreyoy-26nov"
    retrieved_at: "2026-12-04T07:48:22+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Volume at 99% pricing signals desks using this contract to park capital in a near-certain payout ahead of the BLS print, or closing short positions before data eliminates remaining uncertainty.
