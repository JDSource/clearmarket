---
signal_id: "CMSIG2026123004"
signal_slug: "congress-approves-iran-deal-by-2026-polymarket-2-2026-12-30"
headline: "Congress approves Iran deal by 2026: Polymarket 2%"
semantic_title: "Congress approving an Iran deal by 2026 stays near zero"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-30T00:00:00.000Z"
event_id: "CM-EVT-PB2TWNBNL3"
event_slug: "congress-approves-iran-deal-in-2026-20260616005217959"
event_question: "Will Congress approve an Iran deal by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0665610d8a06655edb83376e45fd8d2dd78889d2b3a1b2668efe398514cf87ae"
  question_raw: "Congress approves Iran deal in 2026?"
  current_price: 0.022
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Polymarket prices 2% on Congress approving an Iran deal by 2026, with active fighting ongoing."
  - "Trump claims Iran is seeking a deal, but the market prices near-zero probability of Congressional approval materializing before year-end."
  - "Democrats take Congress January 3 and Trump cites their 'retribution' threats as a complicating factor; the market treats Congressional approval as structurally blocked."
  - "A companion unpriced candidate on Hormuz fee charges has seen volume spike 42,573% day-over-day, flagging intense trader interest in the Hormuz escalation angle."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran war fighting continues with tankers ablaze in the Strait of Hormuz and Trump claiming Tehran is desperate for a deal while warning of Democratic opposition once Congress flips."
    publisher: "Mariamne Everett"
    published_at: "2026-12-30T00:00:00.000Z"
    source_url: "https://www.aljazeera.com/news/liveblog/2026/12/30/iran-war-live-trump-says-tehran-desperate-for-deal-yemen-fighting-rages"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Mariamne Everett"
        source_url: "https://www.aljazeera.com/news/liveblog/2026/12/30/iran-war-live-trump-says-tehran-desperate-for-deal-yemen-fighting-rages"
        retrieved_at: "2026-12-30T07:47:36+00:00"
  - type: "pm_response"
    notes: "Polymarket holds the Congressional Iran deal approval at 2% with two days left in the year, consistent with no deal framework being publicly tabled."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Mariamne Everett: Iran war live: Trump says Tehran ‘desperate’ for deal; Yemen fighting"
    url: "https://www.aljazeera.com/news/liveblog/2026/12/30/iran-war-live-trump-says-tehran-desperate-for-deal-yemen-fighting-rages"
    published_at: "2026-12-30T00:00:00.000Z"
    retrieved_at: "2026-12-30T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
