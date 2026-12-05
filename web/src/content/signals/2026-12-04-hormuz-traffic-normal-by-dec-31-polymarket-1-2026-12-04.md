---
signal_id: "CMSIG2026120405"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-1-2026-12-04"
headline: "Hormuz traffic normal by Dec 31: Polymarket 1%"
semantic_title: "Strait of Hormuz traffic recovery stays near zero odds"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T06:52:00.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.014
  volume_24h_usd: 17227.919224
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract CM-EVT-LCPV825X09 prices normal Strait of Hormuz traffic returning by December 31 at just 1%."
  - "A U.S. F-16 going down over the Strait underscores active military presence and unresolved tensions that are consistent with the near-zero pricing."
  - "Companion contract CM-EVT-QWPGKVKH10, covering a U.S.-Iran Hormuz agreement by 2026, would need to resolve YES first as a precondition for traffic normalization."
  - "Resolution via UMA oracle requires verifiable traffic data showing normal transit levels by December 31, 2026, fewer than four weeks remain."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "An F-16 fighter jet went down over the Strait of Hormuz, with the pilot rescued, as regional tensions persisted in one of the world's most critical shipping chokepoints."
    publisher: "Bridget Brown, Nell Clark, Anjalie Tandon"
    published_at: "2026-12-04T06:52:00.000Z"
    source_url: "https://apnews.com/live/trump-politics-news-updates-12-4-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Bridget Brown, Nell Clark, Anjalie Tandon"
        source_url: "https://apnews.com/live/trump-politics-news-updates-12-4-2026"
        retrieved_at: "2026-12-05T07:47:46+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-LCPV825X09 resolves via UMA oracle; at 1%, the market prices Hormuz normalization as essentially off the table for 2026."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Bridget Brown, Nell Clark, Anjalie Tandon: Live updates: Trump signs 63 pardons and commutations | AP News"
    url: "https://apnews.com/live/trump-politics-news-updates-12-4-2026"
    published_at: "2026-12-04T06:52:00.000Z"
    retrieved_at: "2026-12-05T07:47:46+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
