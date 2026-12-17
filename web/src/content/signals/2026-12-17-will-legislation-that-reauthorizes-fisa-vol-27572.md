---
signal_id: "CMSIG20261217VS02"
signal_slug: "will-legislation-that-reauthorizes-fisa-vol-27572"
headline: "FISA 702 reauth: 92% on $28K volume spike"
semantic_title: "FISA 702 reauthorization holds above 90% through a volume test"
telemetry: "92% · $28K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-17T07:48:30+00:00"
event_id: "CM-EVT-820Y1NX5J9"
event_slug: "kxfisaextend-26may"
event_question: "Will FISA be reauthorized again?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFISAEXTEND-26JUN-27"
  question_raw: "Will legislation that reauthorizes FISA Section 702 authority become law before Jan 1, 2027?"
  current_price: 0.92
  volume_24h_usd: 27572.28
  volume_cumulative_usd: 61936.99
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Market prices a 92% probability that FISA Section 702 reauthorization becomes law."
  - "$27.6K in 24h volume represents 45% of all-time handle, a notable late-cycle attention burst."
  - "Near-certainty pricing suggests traders are trimming residual tail risk ahead of an expected floor vote."
  - "Contract resolves upon presidential signature on a bill renewing Section 702 authority."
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
      kalshi_vol_24h_usd: 27572.28
sources:
  - label: "ClearMarket market record: Will FISA be reauthorized again?"
    url: "https://clearmarket.fyi/events/kxfisaextend-26may"
    retrieved_at: "2026-12-17T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should read this as the market treating passage as a near-done deal, with the volume surge reflecting last-mile position cleanup rather than any genuine uncertainty about the outcome.
