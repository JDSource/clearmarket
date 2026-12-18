---
signal_id: "CMSIG2026121801"
signal_slug: "strait-of-hormuz-normal-by-dec-31-polymarket-0-2026-12-18"
headline: "Strait of Hormuz normal by Dec 31: Polymarket 0%"
semantic_title: "Strait of Hormuz normal traffic stays a long shot by year-end"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-18T04:10:33.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.003
  volume_24h_usd: 11119.98
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Strait of Hormuz returning to normal traffic by December 31 sits at 0%."
  - "Iran's mass tanker strikes are fully consistent with the near-zero probability, market sees no path to normalization inside two weeks."
  - "Oil prices set for 5% weekly gain per headline; physical market stress aligns with Polymarket's hard zero on near-term Hormuz recovery."
  - "Companion Polymarket contract on Iran agreeing to end uranium enrichment by December 31 also sits at 0%, reinforcing the broader de-escalation picture."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran struck at least eight oil tankers in 24 hours, escalating Strait of Hormuz disruption and pushing oil prices toward a 5% weekly gain."
    publisher: "thenationalnews.com"
    published_at: "2026-12-18T04:10:33.000Z"
    source_url: "https://www.thenationalnews.com/news/mena/2026/12/18/live-us-iran-war-strikes-tankers-basra-uae-fujairah-hormuz/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "thenationalnews.com"
        source_url: "https://www.thenationalnews.com/news/mena/2026/12/18/live-us-iran-war-strikes-tankers-basra-uae-fujairah-hormuz/"
        retrieved_at: "2026-12-18T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; both Hormuz and enrichment contracts at 0% show prediction markets price out any diplomatic or military normalization before year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "thenationalnews.com: Middle East latest: Iran strikes at least eight oil tankers in 24 hour"
    url: "https://www.thenationalnews.com/news/mena/2026/12/18/live-us-iran-war-strikes-tankers-basra-uae-fujairah-hormuz/"
    published_at: "2026-12-18T04:10:33.000Z"
    retrieved_at: "2026-12-18T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
