---
signal_id: "CMSIG2026120506"
signal_slug: "hormuz-7-day-avg-transit-below-40-ships-ladder-96-2026-12-05"
headline: "Hormuz 7-day avg transit below 40 ships: ladder 96%+"
semantic_title: "Strait of Hormuz daily transit traffic priced well below 40 ships"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-05T12:04:55.000Z"
event_id: "CM-EVT-JR1WTQ5JH0"
event_slug: "kxhormuzavg-27jan01"
event_question: "7-day moving average of Strait of Hormuz transit calls"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXHORMUZAVG-27JAN01-A40"
  question_raw: "Will the 7-day moving average of transit calls through the Strait of Hormuz as reported by the IMF PortWatch be above 40 after July 6, 2026 and before Jan 1, 2027?"
  current_price: 0.04
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "the Statistical Review of World Energy"
  resolves_at: "2027-04-05T14:00:00Z"
bullets:
  - "Ladder prices 96% odds the 7-day moving average of Strait of Hormuz transit calls stays below 40, with all higher strikes at 3% or below."
  - "Market is consistent with the news: tanker explosions and a fighter jet incident reinforce deep disruption to Hormuz passage."
  - "A companion Polymarket contract (CM-EVT-LCPV825X09) puts only 2% on Strait traffic returning to normal by December 31, 2026, both markets align on prolonged closure."
  - "Resolution source unspecified; the ladder's near-unanimous sub-40 pricing reflects accumulated evidence of sustained traffic collapse."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Iran claimed five oil tankers exploded near the Strait of Hormuz while a US fighter jet crashed nearby, deepening maritime disruption fears."
    publisher: "Sally Abou Aljoud and Abby Sewell"
    published_at: "2026-12-05T12:04:55.000Z"
    source_url: "https://apnews.com/article/saudi-houthis-f16-doha-forum-gaza-december-5-2026-9e75a295d3fb01036a73ab0c8fd96e6c"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Sally Abou Aljoud and Abby Sewell"
        source_url: "https://apnews.com/article/saudi-houthis-f16-doha-forum-gaza-december-5-2026-9e75a295d3fb01036a73ab0c8fd96e6c"
        retrieved_at: "2026-12-06T07:47:37+00:00"
  - type: "pm_response"
    notes: "Ladder contract; near-unanimous sub-40 pricing across all strikes confirms markets see no near-term Hormuz recovery."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Sally Abou Aljoud and Abby Sewell: Iran claims 5 oil tankers have exploded, and other Mideast news"
    url: "https://apnews.com/article/saudi-houthis-f16-doha-forum-gaza-december-5-2026-9e75a295d3fb01036a73ab0c8fd96e6c"
    published_at: "2026-12-05T12:04:55.000Z"
    retrieved_at: "2026-12-06T07:47:37+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
