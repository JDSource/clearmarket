---
signal_id: "CMSIG20270101VS06"
signal_slug: "cuban-regime-falls-by-march-31-2027-vol-24278"
headline: "Cuban regime falls by Mar 31: 10% on $24K surge"
semantic_title: "Buyers back the Cuban regime falling by March at 10%"
telemetry: "10% · $24K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-K00J14V385"
event_slug: "cuban-regime-falls-in-2026"
event_question: "Will the Cuban regime fall by 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x57e812377ea38f173f1a99df51dacddb038e375f9521f0246caf9aab4c4df6c6"
  question_raw: "Cuban regime falls by March 31, 2027?"
  current_price: 0.1
  volume_24h_usd: 24278.796279
  volume_cumulative_usd: 90250.478389
  arbitration_model: "uma_oracle"
  resolves_at: "2027-04-01T03:59:00Z"
bullets:
  - "Market prices 10%, non-trivial odds on regime collapse within 90 days, elevated versus baseline."
  - "24h volume of $24K is 27% of all-time handle, notable for a contract with a March 2027 horizon."
  - "Parallel surge with the Díaz-Canel contract (Spike 3) indicates coordinated Cuba risk repricing on January 1."
  - "Resolves March 31, 2027, longer runway than the Jan 31 contract, supporting slightly higher probability."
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
      poly_vol_24h_usd: 24278.796279
sources:
  - label: "ClearMarket market record: Will the Cuban regime fall by 2027?"
    url: "https://clearmarket.fyi/events/cuban-regime-falls-in-2026"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should treat the simultaneous Cuba volume spikes as a coordinated signal: new information or year-start scenario analysis is prompting fresh capital into Cuban political risk across multiple contract horizons.
