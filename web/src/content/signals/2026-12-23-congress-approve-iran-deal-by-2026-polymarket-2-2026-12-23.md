---
signal_id: "CMSIG2026122304"
signal_slug: "congress-approve-iran-deal-by-2026-polymarket-2-2026-12-23"
headline: "Congress approve Iran deal by 2026: Polymarket 2%"
semantic_title: "Congress approving an Iran deal by 2026 stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-23T00:00:00.000Z"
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
  - "Polymarket contract on Congress approving an Iran deal by 2026 sits at 2%."
  - "Collapsed Islamabad talks and a US 'final offer' posture are consistent with the market pricing near-zero odds on a congressional ratification this year."
  - "A companion Polymarket contract on the UN Security Council endorsing a final US-Iran deal by December sits at 0%, showing no multilateral path priced either."
  - "Resolution: Polymarket UMA oracle settles on whether Congress formally approves an Iran nuclear deal before the 2026 year-end cutoff."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran nuclear talks in Islamabad collapsed without agreement, with Vice President JD Vance saying the US has made a final offer to Tehran."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-23T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket at 2% is fully aligned with the breakdown in Islamabad and the US 'take it or leave it' framing."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump backs ‘final offer’ after Iran talks fail | DD News"
    url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    published_at: "2026-12-23T00:00:00.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
