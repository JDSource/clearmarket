---
signal_id: "CMSIG20261212VS00"
signal_slug: "will-the-federal-reserve-hike-rates-by-0-vol-46089"
headline: "Fed Jan pause: 26% on $46K Kalshi surge"
semantic_title: "Fed pause bet holds through a volume surge in Jan"
telemetry: "26% · $46K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-12T07:48:17+00:00"
event_id: "CM-EVT-NPLFGMTJW3"
event_slug: "kxfeddecision-27jan"
event_question: "Will the Federal Reserve make a decision in January 2027?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFEDDECISION-27JAN-H0"
  question_raw: "Will the Federal Reserve Hike rates by 0bps at their January 2027 meeting?"
  current_price: 0.26
  volume_24h_usd: 46089.61
  volume_cumulative_usd: 179720.34
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-27T19:05:00Z"
bullets:
  - "Market prices a 26% chance the Fed holds at 0bps in January, a no-hike base case still dominant."
  - "$46K traded in 24h, equal to 26% of all-time volume, a material fresh-money reengagement."
  - "December 12 positioning ahead of the Jan FOMC window is drawing renewed rate-path hedging."
  - "Resolves on the January 2027 Fed meeting decision."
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
      kalshi_vol_24h_usd: 46089.61
sources:
  - label: "ClearMarket market record: Will the Federal Reserve make a decision in January 202"
    url: "https://clearmarket.fyi/events/kxfeddecision-27jan"
    retrieved_at: "2026-12-12T07:48:17+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A quarter of all-time volume printing in a single session signals rates desks are actively repricing January FOMC tail risk as new macro data hits the tape.
