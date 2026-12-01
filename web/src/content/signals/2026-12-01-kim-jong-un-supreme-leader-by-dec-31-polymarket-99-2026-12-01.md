---
signal_id: "CMSIG2026120104"
signal_slug: "kim-jong-un-supreme-leader-by-dec-31-polymarket-99-2026-12-01"
headline: "Kim Jong Un Supreme Leader by Dec 31: Polymarket 99%"
semantic_title: "Kim Jong Un remaining Supreme Leader by year-end stays near certain"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-01T06:37:36.000Z"
event_id: "CM-EVT-HR6HRVY940"
event_slug: "kim-jong-un-out-as-supreme-leader-of-north-korea-before-2027"
event_question: "Will Kim Jong Un no longer be the Supreme Leader of North Korea by December 31, 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x9ed2a24391123c685db5c48ea043ee9bd714a144be4a9a0c48d146d521cf9f93"
  question_raw: "Kim Jong Un out as Supreme Leader of North Korea by December 31, 2026?"
  current_price: 0.012
  volume_24h_usd: 355.80425
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract puts 99% odds on Kim Jong Un remaining Supreme Leader of North Korea through December 31, 2026."
  - "Kim's high-profile state visit to Beijing is consistent with continued stable leadership and does not challenge the Polymarket consensus."
  - "The visit follows a trilateral Trump-Xi-Putin summit Kim was excluded from, raising geopolitical questions about North Korea's positioning but not its domestic leadership."
  - "Resolution via UMA oracle by December 31, 2026; contract would resolve NO only on credible evidence Kim is no longer Supreme Leader."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "North Korean leader Kim Jong Un arrived in China for his first state visit, two weeks after a historic US-China-Russia trilateral summit he did not attend."
    publisher: "Mithil Aggarwal, Janis Mackey Frayer, Stella Kim"
    published_at: "2026-12-01T06:37:36.000Z"
    source_url: "https://www.nbcnews.com/world/asia/kim-jong-un-north-korea-state-visit-china-xi-jinping-trump-rcna611927"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Mithil Aggarwal, Janis Mackey Frayer, Stella Kim"
        source_url: "https://www.nbcnews.com/world/asia/kim-jong-un-north-korea-state-visit-china-xi-jinping-trump-rcna611927"
        retrieved_at: "2026-12-01T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket prices 99% on Kim remaining in power; the state visit to Beijing provides no catalyst to move this contract."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Mithil Aggarwal, Janis Mackey Frayer, Stella Kim: North Korea’s Kim arrives in China on his first state visit"
    url: "https://www.nbcnews.com/world/asia/kim-jong-un-north-korea-state-visit-china-xi-jinping-trump-rcna611927"
    published_at: "2026-12-01T06:37:36.000Z"
    retrieved_at: "2026-12-01T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
