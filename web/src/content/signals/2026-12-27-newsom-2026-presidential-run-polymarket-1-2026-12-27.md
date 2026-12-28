---
signal_id: "CMSIG2026122706"
signal_slug: "newsom-2026-presidential-run-polymarket-1-2026-12-27"
headline: "Newsom 2026 presidential run: Polymarket 1%"
semantic_title: "Newsom 2026 presidential run announcement stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-27T15:00:54.000Z"
event_id: "CM-EVT-CWB8PTPCT9"
event_slug: "will-gavin-newsom-announce-presidential-run-by"
event_question: "Will Gavin Newsom announce a presidential run by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x52226ec4393285ffc942019f20e3210e9311fc64cf1c7a9d1e9fbf27237352a6"
  question_raw: "Will Gavin Newsom announce a Presidential run by December 31, 2026?"
  current_price: 0.014
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Newsom announcing a presidential run by 2026 sits at 1%, placing long-shot odds on a year-end declaration."
  - "Newsom explicitly said he will announce 2028 plans in January, after the 2026 deadline, making the Polymarket contract's 1% pricing consistent with the news."
  - "The near-zero price reflects the market reading Newsom's January timeline as effectively ruling out a 2026 announcement."
  - "Resolution via UMA oracle requires a formal presidential run announcement before Dec 31, 2026; a January announcement would resolve this contract NO."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The Guardian reports outgoing California Governor Gavin Newsom plans to announce his 2028 presidential plans in January, sparking national speculation about his role as the Democrats' next standard-bearer."
    publisher: "Lauren Gambino"
    published_at: "2026-12-27T15:00:54.000Z"
    source_url: "https://www.theguardian.com/us-news/2026/dec/28/gavin-newsom-california-politics-democrats"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Lauren Gambino"
        source_url: "https://www.theguardian.com/us-news/2026/dec/28/gavin-newsom-california-politics-democrats"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; Newsom's stated January timeline puts this contract on a clear path to NO resolution."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Lauren Gambino: Gavin Newsom brought liberal California politics to a national stage."
    url: "https://www.theguardian.com/us-news/2026/dec/28/gavin-newsom-california-politics-democrats"
    published_at: "2026-12-27T15:00:54.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
