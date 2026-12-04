---
signal_id: "CMSIG2026120308"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-1-2026-12-03"
headline: "Hormuz traffic normal by Dec 31: Polymarket 1%"
semantic_title: "Strait of Hormuz traffic returning to normal by year-end stays near zero"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-03T23:04:38.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.013
  volume_24h_usd: 22557.035733
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices 1% on Strait of Hormuz traffic returning to normal by December 31, 2026."
  - "UN warnings of escalating attacks on at least 150 commercial vessels this year are fully consistent with near-zero probability of normalized transit within weeks."
  - "The story notes Iranian naval mines hitting tankers in Hormuz, reinforcing the structural barrier to any near-term normalization."
  - "Resolution: Polymarket UMA oracle; requires Strait of Hormuz commercial transit to return to pre-disruption normal levels by December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The UN Secretary-General warned that Middle East shipping disruptions from tanker attacks and naval mines in the Strait of Hormuz could lead to new conflicts."
    publisher: "Adla Massoud"
    published_at: "2026-12-03T23:04:38.000Z"
    source_url: "https://www.thenationalnews.com/news/us/2026/12/04/hormuz-shipping-iran-un/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Adla Massoud"
        source_url: "https://www.thenationalnews.com/news/us/2026/12/04/hormuz-shipping-iran-un/"
        retrieved_at: "2026-12-04T07:47:49+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% reflects deep market skepticism that Hormuz shipping disruptions can be resolved before year-end given active naval conflict."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Adla Massoud: UN chief warns Middle East shipping disruptions could lead to new conf"
    url: "https://www.thenationalnews.com/news/us/2026/12/04/hormuz-shipping-iran-un/"
    published_at: "2026-12-03T23:04:38.000Z"
    retrieved_at: "2026-12-04T07:47:49+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
