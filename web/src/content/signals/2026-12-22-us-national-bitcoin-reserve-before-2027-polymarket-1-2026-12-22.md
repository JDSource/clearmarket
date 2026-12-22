---
signal_id: "CMSIG2026122207"
signal_slug: "us-national-bitcoin-reserve-before-2027-polymarket-1-2026-12-22"
headline: "US national Bitcoin reserve before 2027: Polymarket 1%"
semantic_title: "US national Bitcoin reserve before 2027 remains near zero"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-22T00:00:00.000Z"
event_id: "CM-EVT-0F2G0B8X49"
event_slug: "us-national-bitcoin-reserve-before-2027"
event_question: "Will the United States establish a national Bitcoin reserve before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x953b1439569eef0a0e639566acd35d32ebadee8ab70dbb2f8e00bb936a277aa2"
  question_raw: "US national Bitcoin reserve before 2027?"
  current_price: 0.01
  volume_24h_usd: 100.65
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices the US establishing a national Bitcoin reserve before 2027 at 1%, treating the event as essentially resolved NO with nine days left in 2026."
  - "The March 2025 executive order cited in the story apparently did not satisfy the Polymarket contract's resolution criteria, leaving the market at near zero."
  - "A companion Polymarket contract on a US national Ethereum reserve before 2027 also sits at 0%, reflecting consistent market skepticism across the crypto-reserve thesis."
  - "Resolution via UMA oracle; contract language likely requires a formal national reserve designation beyond an executive order holding existing seized BTC."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "A March 2025 DD News story recaps Trump signing an executive order establishing a strategic Bitcoin reserve, resurfaced in the feed dated December 22, 2026."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-22T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
        retrieved_at: "2026-12-22T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% suggests the market distinguishes between Trump's 2025 executive order and a formally constituted national Bitcoin reserve meeting the contract's resolution standard."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump signs order to establish strategic bitcoin reserve | DD News"
    url: "https://ddnews.gov.in/en/trump-signs-order-to-establish-strategic-bitcoin-reserve/"
    published_at: "2026-12-22T00:00:00.000Z"
    retrieved_at: "2026-12-22T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
