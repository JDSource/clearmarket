---
signal_id: "CMSIG2026120705"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-1-2026-12-07"
headline: "Hormuz traffic normal by Dec 31: Polymarket 1%"
semantic_title: "Strait of Hormuz traffic returning to normal by year-end stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T13:32:51.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.013
  volume_24h_usd: 32472.879416
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract puts just 1% probability on Strait of Hormuz traffic returning to normal by December 31, 2026, resolved via uma_oracle."
  - "Three tankers struck by mines in the Strait is consistent with the market's near-zero odds of normalization before year-end; the news reinforces, not surprises, the pricing."
  - "The Congress approve Iran deal contract on Polymarket is at 2%, suggesting markets see no diplomatic resolution that could reopen the waterway before 2027."
  - "Resolves via uma_oracle assessment of Hormuz traffic conditions; the mine incident raises the bar further for any claim of normalization by December 31."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran's Revolutionary Guard reported three oil tankers caught fire after striking naval mines in the Strait of Hormuz, while Israel's parliament prepares to vote on a new government."
    publisher: "Sally Abou Aljoud and Heba Farouk Mahfouz"
    published_at: "2026-12-07T13:32:51.000Z"
    source_url: "https://apnews.com/article/iran-israel-eisenkot-houthis-december-7-2026-beb844aaa3dc06103923d0bf7f5aec91"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Sally Abou Aljoud and Heba Farouk Mahfouz"
        source_url: "https://apnews.com/article/iran-israel-eisenkot-houthis-december-7-2026-beb844aaa3dc06103923d0bf7f5aec91"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1%; tanker mine strikes reinforce the market's view that Hormuz normalization before 2027 is effectively priced out."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Sally Abou Aljoud and Heba Farouk Mahfouz: Iran says 3 oil tankers struck mines in the Strait of Hormuz, and othe"
    url: "https://apnews.com/article/iran-israel-eisenkot-houthis-december-7-2026-beb844aaa3dc06103923d0bf7f5aec91"
    published_at: "2026-12-07T13:32:51.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
