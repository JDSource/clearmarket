---
signal_id: "CMSIG2026123006"
signal_slug: "10-yr-yield-below-1-before-2027-kalshi-ladder-near-0-2026-12-30"
headline: "10-yr yield below 1% before 2027: Kalshi ladder near 0%"
semantic_title: "10-year Treasury yield dropping below 1 percent stays near zero"
telemetry: "Polymarket ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-30T05:58:37.000Z"
event_id: "CM-EVT-BD6QB5GC44"
event_slug: "how-low-will-10-year-treasury-yield-get-before-2027"
event_question: "10-year Treasury yield floor before 2027"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0828a02d7e64a7f79fde3e895356b6b102629344f801d930cb748a1e3a566c15"
  question_raw: "Will the 10-year Treasury yield dip below 1.0% before 2027?"
  current_price: 0.034
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Kalshi ladder prices 3% at the 1.0% strike, falling to 0% by the 3.5% strike, implying near-zero chance the 10-year yield drops below 1% before 2027."
  - "Rising Treasury yields are cited as a direct headwind for Bitcoin below $49K; the ladder confirms the market sees yields staying well above 1%."
  - "With the Fed at 4.00-4.25% and signaling more hikes, the sub-1% 10-year scenario would require a dramatic recessionary dislocation the market is not pricing."
  - "The ladder distribution puts implied probability mass concentrated at current yield levels, with the sharp drop to 0% above 3.5% indicating traders see the 10-year staying in a range above that level."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Bitcoin fell below $49,000 as rising US Treasury yields, spot ETF outflows, and rising Binance deposits weighed on crypto sentiment."
    publisher: "Olivia Stephanie"
    published_at: "2026-12-30T05:58:37.000Z"
    source_url: "https://crypto.news/why-bitcoin-price-down-today/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Olivia Stephanie"
        source_url: "https://crypto.news/why-bitcoin-price-down-today/"
        retrieved_at: "2026-12-30T07:47:36+00:00"
  - type: "pm_response"
    notes: "Kalshi's ladder on 10-year yield floors puts sub-1% probability at 3% and sub-3.5% at 0%, consistent with an active Fed hiking cycle."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Olivia Stephanie: 3 factors keeping Bitcoin price below $49K"
    url: "https://crypto.news/why-bitcoin-price-down-today/"
    published_at: "2026-12-30T05:58:37.000Z"
    retrieved_at: "2026-12-30T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
