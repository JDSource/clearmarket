---
signal_id: "CMSIG20270102VS06"
signal_slug: "us-announces-end-of-iranian-blockade-by-vol-306879"
headline: "Hormuz blockade end by Jan 31: 15% on $307K"
semantic_title: "Odds stay low on a US-Iran blockade end call by Jan 31"
telemetry: "15% · $307K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-ZPY930NRD7"
event_slug: "us-announces-end-of-iranian-blockade-byptptpt-20260713152715080"
event_question: "US announces end of Iranian blockade by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xeb52ebb2cab7ea7e27c4baa2a924566a8fe2cba8c69486b103f0fba4c2073e76"
  question_raw: "US announces end of Iranian blockade by January 31, 2027?"
  current_price: 0.15
  volume_24h_usd: 306879.844732
  volume_cumulative_usd: 1024203.299728
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Polymarket prices a US announcement ending the Iranian blockade by January 31, 2027 at 15%, market sees it as unlikely near-term."
  - "24h volume of $307K is 30% of all-time on a $1.02M market, a meaningful single-session share for a geopolitical resolution contract."
  - "Volume surge likely ties directly to the parallel Iran leadership change cluster, regime uncertainty makes a blockade resolution a linked catalyst."
  - "Resolves January 31, 2027."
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
      poly_vol_24h_usd: 306879.844732
sources:
  - label: "ClearMarket market record: US announces end of Iranian blockade by...?"
    url: "https://clearmarket.fyi/events/us-announces-end-of-iranian-blockade-byptptpt-20260713152715080"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Co-movement between this contract's volume and the Iran leadership term structure tells desks the market is pricing blockade resolution as contingent on a leadership event, the 15% is effectively a conditional probability, not an independent one.
