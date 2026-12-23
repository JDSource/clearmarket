---
signal_id: "CMSIG2026122308"
signal_slug: "us-national-bitcoin-reserve-before-2027-polymarket-1-2026-12-23"
headline: "US national Bitcoin reserve before 2027: Polymarket 1%"
semantic_title: "US national Bitcoin reserve before 2027 priced out"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-23T00:00:00.000Z"
event_id: "CM-EVT-0F2G0B8X49"
event_slug: "us-national-bitcoin-reserve-before-2027"
event_question: "Will the United States establish a national Bitcoin reserve before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x953b1439569eef0a0e639566acd35d32ebadee8ab70dbb2f8e00bb936a277aa2"
  question_raw: "US national Bitcoin reserve before 2027?"
  current_price: 0.01
  volume_24h_usd: 76.88
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on the United States establishing a national Bitcoin reserve before 2027 sits at 1%."
  - "The executive order establishing the reserve was signed in March 2025, making the near-zero probability on this contract likely reflect definitional or scope uncertainty around 'national reserve' versus the existing executive action."
  - "A companion Polymarket contract on the US establishing a national Ethereum reserve before 2027 sits at 0%, showing crypto reserve expansion beyond Bitcoin is priced out entirely."
  - "Resolution: Polymarket UMA oracle settles on whether a formal national Bitcoin reserve, as defined by the contract terms, is established before the 2027 cutoff."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "A DD News recap noted Trump's March 2025 executive order establishing a strategic Bitcoin reserve, now resurfacing as context for current Bitcoin price action near $45,000-$48,000."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-23T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% despite the existing executive order suggests the contract has a narrow definitional bar that the current reserve structure may not meet."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump signs order to establish strategic bitcoin reserve | DD News"
    url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    published_at: "2026-12-23T00:00:00.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
