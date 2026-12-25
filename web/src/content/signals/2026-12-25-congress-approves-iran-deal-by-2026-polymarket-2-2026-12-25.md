---
signal_id: "CMSIG2026122505"
signal_slug: "congress-approves-iran-deal-by-2026-polymarket-2-2026-12-25"
headline: "Congress approves Iran deal by 2026: Polymarket 2%"
semantic_title: "Congress approving an Iran deal in 2026 stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-25T00:00:00.000Z"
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
  - "The Polymarket contract prices 2% odds on Congress approving an Iran nuclear deal by end-2026, resolving via UMA oracle."
  - "Talks collapsing in Islamabad with no agreement is consistent with this near-zero pricing, a congressional approval would require a completed deal first."
  - "A companion Polymarket contract (CM-EVT-1B57MJ14Q5) sits at 0% on the UN Security Council endorsing a final US-Iran deal by December 31, reinforcing no-deal consensus."
  - "Resolution requires both a completed deal and congressional approval before year-end, with only six days remaining in 2026, the procedural bar alone makes YES nearly impossible."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran nuclear talks collapsed in Islamabad after the US backed a 'final and best offer,' with Vice President JD Vance citing failure to reach agreement."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-25T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
        retrieved_at: "2026-12-25T07:47:51+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; two sequential conditions (deal completion, then congressional vote) must both occur before December 31, 2026."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump backs ‘final offer’ after Iran talks fail | DD News"
    url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    published_at: "2026-12-25T00:00:00.000Z"
    retrieved_at: "2026-12-25T07:47:51+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
