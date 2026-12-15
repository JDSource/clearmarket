---
signal_id: "CMSIG2026121508"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-0-2026-12-15"
headline: "Hormuz traffic normal by Dec 31: Polymarket 0%"
semantic_title: "Strait of Hormuz traffic returning to normal by year-end near zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T07:09:27.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.005
  volume_24h_usd: 20590.360953
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket prediction market prices 0% on Strait of Hormuz traffic returning to normal by December 31, 2026."
  - "An LNG carrier strike in the Strait on December 15 is fully consistent with the market's floor pricing on a near-term normalization."
  - "With 16 days remaining in 2026 and active Houthi missile activity continuing, the market sees no realistic path to full normalization."
  - "Resolves via UMA oracle; 'normal' traffic levels likely require cessation of active interdiction, which markets price as essentially impossible before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Saudi Arabia intercepted a Houthi missile headed for Riyadh, and a Qatar-linked LNG carrier was hit in the Strait of Hormuz."
    publisher: "Samy Magdy"
    published_at: "2026-12-15T07:09:27.000Z"
    source_url: "https://apnews.com/article/saudi-arabia-yemen-houthis-strait-hormuz-december-15-2026-eb82c77adf0e1bda46ce251a1779ed60"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Samy Magdy"
        source_url: "https://apnews.com/article/saudi-arabia-yemen-houthis-strait-hormuz-december-15-2026-eb82c77adf0e1bda46ce251a1779ed60"
        retrieved_at: "2026-12-15T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 0% treats the Hormuz disruption as a structural condition through year-end, not a near-term resolvable event."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Samy Magdy: Saudi Arabia intercepts a Houthi missile headed for Riyadh, and other"
    url: "https://apnews.com/article/saudi-arabia-yemen-houthis-strait-hormuz-december-15-2026-eb82c77adf0e1bda46ce251a1779ed60"
    published_at: "2026-12-15T07:09:27.000Z"
    retrieved_at: "2026-12-15T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
