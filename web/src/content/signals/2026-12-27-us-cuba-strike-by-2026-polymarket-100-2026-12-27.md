---
signal_id: "CMSIG2026122701"
signal_slug: "us-cuba-strike-by-2026-polymarket-100-2026-12-27"
headline: "US Cuba strike by 2026: Polymarket 100%"
semantic_title: "US military strike on Cuba fully priced in"
telemetry: "Polymarket 100%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-27T23:27:31.000Z"
event_id: "CM-EVT-BF5TXDDWX0"
event_slug: "us-strike-on-cuba-by"
event_question: "Will there be US military action against Cuba by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x3de0f3d7d7efb40cde68e814d40a0b232832083653c8e78260eb999baa967de0"
  question_raw: "US strike on Cuba by December 31?"
  current_price: 0.999
  volume_24h_usd: 1230590.422024
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on US military action against Cuba by 2026 sits at 100%, a full pricing of the event."
  - "The Indian Express reports the US has launched a strike on Cuba, the market is fully consistent with the confirmed news."
  - "Trading volume on companion Cuba-tension markets is elevated; the Polymarket contract has no remaining probability to move, indicating the event is considered resolved."
  - "Resolution is via UMA oracle; any dispute over whether the action meets 'military action' criteria is the only remaining settlement risk."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The United States launched a precision strike against Cuba targeting its offensive drone and missile program, per Indian Express live updates dated Dec 28, 2026."
    publisher: "Express Global Desk"
    published_at: "2026-12-27T23:27:31.000Z"
    source_url: "https://indianexpress.com/article/world/us-israel-iran-war-bangladesh-sheikh-hasina-return-live-updates-trump-warns-tehran-strike-hormuz-shipping-india-oil-prices-11023347/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Express Global Desk"
        source_url: "https://indianexpress.com/article/world/us-israel-iran-war-bangladesh-sheikh-hasina-return-live-updates-trump-warns-tehran-strike-hormuz-shipping-india-oil-prices-11023347/"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "The Polymarket contract resolves via UMA oracle and sits at 100%, consistent with confirmed reporting of an actual US strike."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Express Global Desk: US-Iran War Live Updates: US Iran Tensions, Brent Crude Oil Prices,  S"
    url: "https://indianexpress.com/article/world/us-israel-iran-war-bangladesh-sheikh-hasina-return-live-updates-trump-warns-tehran-strike-hormuz-shipping-india-oil-prices-11023347/"
    published_at: "2026-12-27T23:27:31.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
