---
signal_id: "CMSIG2026122603"
signal_slug: "10-yr-yield-below-1-by-2027-ladder-implies-near-zero-2026-12-26"
headline: "10-yr yield below 1% by 2027: Ladder implies near-zero"
semantic_title: "10-year Treasury yield below 1 percent stays near zero odds"
telemetry: "Polymarket ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-26T20:29:04.000Z"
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
  - "The Polymarket ladder prices probability of 10-year yield dipping below 1.0% at 3%, below 2.0% at 2%, and below 3.0% at just 1%, the distribution collapses fast."
  - "With the 10-year yield reported above 5% and real yields at 2.8%, the ladder's near-zero mass below 3.5-3.6% is fully consistent with current market levels."
  - "The ladder assigns 0% at the 3.5% and 3.6% strikes, implying the market sees essentially no path to a sub-3.5% yield before 2027 given the inflation and hiking backdrop."
  - "Resolution depends on actual observed 10-year Treasury par yield data before Jan 1, 2027; the ladder would only pay at the highest strike cleared."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The 10-year Treasury yield climbed back above 5%, with real yields at 2.8% and TIPS ETFs losing money despite elevated inflation."
    publisher: "ETF.net Research"
    published_at: "2026-12-26T20:29:04.000Z"
    source_url: "https://etf.net/news/treasury-yield-back-above-5-percent-2026-12-26"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ETF.net Research"
        source_url: "https://etf.net/news/treasury-yield-back-above-5-percent-2026-12-26"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "The Polymarket ladder resolves via UMA oracle; the distribution is tightly clustered near zero, consistent with yields well above 3.9% as of this report."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ETF.net Research: U.S. growth estimate sinks to 0.8%, but the 10-year Treasury yield cli"
    url: "https://etf.net/news/treasury-yield-back-above-5-percent-2026-12-26"
    published_at: "2026-12-26T20:29:04.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
