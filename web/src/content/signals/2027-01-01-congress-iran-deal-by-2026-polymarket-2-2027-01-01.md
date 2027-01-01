---
signal_id: "CMSIG2027010107"
signal_slug: "congress-iran-deal-by-2026-polymarket-2-2027-01-01"
headline: "Congress Iran deal by 2026: Polymarket 2%"
semantic_title: "Congress approving an Iran deal by 2026 stays near zero"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2027-01-01T00:00:00.000Z"
event_id: "CM-EVT-PB2TWNBNL3"
event_slug: "congress-approves-iran-deal-in-2026-20260616005217959"
event_question: "Will Congress approve an Iran deal by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0665610d8a06655edb83376e45fd8d2dd78889d2b3a1b2668efe398514cf87ae"
  question_raw: "Congress approves Iran deal in 2026?"
  current_price: 0.022
  volume_24h_usd: 49.0
  arbitration_model: "uma_oracle"
  resolution_source: "https://congress.gov"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Polymarket prices Congressional approval of an Iran deal by 2026 at 2%, a near-zero reading even as diplomatic contacts accelerate."
  - "Trump's 'no imminent strike' signal and Iran hosting talks are diplomatic positives, yet Polymarket does not move from its near-floor level on a Congressional deal."
  - "Markets are distinguishing executive-level diplomacy from the much higher bar of Congressional approval, explaining the persistent near-zero price."
  - "Resolves via congress.gov; requires both chambers to formally approve a deal with Iran, a threshold far beyond a diplomatic framework."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Tehran announced it would host diplomatic talks as President Donald Trump said a US attack on Iran is not imminent, with regional diplomatic efforts intensifying."
    publisher: "Federica Marsi, Shola Lawal"
    published_at: "2027-01-01T00:00:00.000Z"
    source_url: "https://www.aljazeera.com/news/liveblog/2027/1/1/iran-war-live-tehran-warns-of-immediate-response-as-trump-mulls-strikes"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Federica Marsi, Shola Lawal"
        source_url: "https://www.aljazeera.com/news/liveblog/2027/1/1/iran-war-live-tehran-warns-of-immediate-response-as-trump-mulls-strikes"
        retrieved_at: "2027-01-01T07:47:36+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 2% via congress.gov resolution; the price reflects the structural difficulty of Congressional ratification, not just executive intent."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Federica Marsi, Shola Lawal: Iran war live: Tehran to host talks as Trump says no attack ‘imminent’"
    url: "https://www.aljazeera.com/news/liveblog/2027/1/1/iran-war-live-tehran-warns-of-immediate-response-as-trump-mulls-strikes"
    published_at: "2027-01-01T00:00:00.000Z"
    retrieved_at: "2027-01-01T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
