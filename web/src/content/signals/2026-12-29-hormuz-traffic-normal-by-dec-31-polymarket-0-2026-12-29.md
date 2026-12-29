---
signal_id: "CMSIG2026122905"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-0-2026-12-29"
headline: "Hormuz traffic normal by Dec 31: Polymarket 0%"
semantic_title: "Strait of Hormuz traffic returning to normal stays a long shot"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-29T06:49:24.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.003
  volume_24h_usd: 6971.163335
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Strait of Hormuz traffic returning to normal by December 31 is priced at 0%."
  - "Active drone attacks on commercial shipping and a Qatar LNG carrier hit while transiting the strait are consistent with the market's zero-probability read."
  - "Trump's claim of 'total control' and Iran's conditional talk posture suggest no near-term resolution; the market is not crediting diplomatic signals."
  - "The companion contract on a US-Iran agreement on the Strait of Hormuz by 2026 (CM-EVT-QWPGKVKH10) is the next-horizon read on whether talks produce a deal before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "A drone attack killed an Indian sailor on a ship transiting the Strait of Hormuz as Trump claimed total US control and Iran set terms for talks."
    publisher: "thenationalnews.com"
    published_at: "2026-12-29T06:49:24.000Z"
    source_url: "https://www.thenationalnews.com/news/mena/2026/12/29/live-indian-sailor-killed-ship-iran-war/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "thenationalnews.com"
        source_url: "https://www.thenationalnews.com/news/mena/2026/12/29/live-indian-sailor-killed-ship-iran-war/"
        retrieved_at: "2026-12-29T07:47:35+00:00"
  - type: "pm_response"
    notes: "Polymarket hosts the Hormuz normalization contract, resolved via UMA oracle; current price is 0%."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "thenationalnews.com: Iran war latest: Drone attack kills Indian sailor on Antigua and Barbu"
    url: "https://www.thenationalnews.com/news/mena/2026/12/29/live-indian-sailor-killed-ship-iran-war/"
    published_at: "2026-12-29T06:49:24.000Z"
    retrieved_at: "2026-12-29T07:47:35+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
