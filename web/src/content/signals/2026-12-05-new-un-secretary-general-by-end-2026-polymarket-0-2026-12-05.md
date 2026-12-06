---
signal_id: "CMSIG2026120505"
signal_slug: "new-un-secretary-general-by-end-2026-polymarket-0-2026-12-05"
headline: "New UN Secretary-General by end-2026: Polymarket 0%"
semantic_title: "New UN Secretary-General by year-end priced as a near certainty to fail"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-05T14:19:34.000Z"
event_id: "CM-EVT-CWWBW14962"
event_slug: "next-secretary-general-of-the-united-nations"
event_question: "Will there be a new Secretary-General of the United Nations by the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xce112692e25bd2e7e6f80e9435e5e49a5bff3f2ff6808c2023020d9e9686adde"
  question_raw: "Will Macky Sall be the next Secretary-General of the United Nations?"
  current_price: 0.004
  volume_24h_usd: 35.20000000000001
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices 0% on a new UN Secretary-General being installed by end of 2026."
  - "Market is fully consistent with the news: a deadlocked Security Council has no clear path to endorsing a successor before year-end."
  - "With under four weeks to December 31, the 0% reading reflects resolution mechanics, a Security Council endorsement and General Assembly vote cannot realistically clear in time."
  - "Polymarket contract resolves via uma_oracle; the year-end deadline is the binding constraint making this a near-certain no-resolution."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Deep Security Council divisions have stalled the UN chief election process, with Guterres remaining in post amid a 'paralysed' body."
    publisher: "UN"
    published_at: "2026-12-05T14:19:34.000Z"
    source_url: "https://news.un.org/en/story/2026/12/1168937"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "UN"
        source_url: "https://news.un.org/en/story/2026/12/1168937"
        retrieved_at: "2026-12-06T07:47:37+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 0%; the news confirms what the market already priced, institutional deadlock forecloses any 2026 outcome."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "UN: ‘Paralysed’ Security Council stalls UN chief election"
    url: "https://news.un.org/en/story/2026/12/1168937"
    published_at: "2026-12-05T14:19:34.000Z"
    retrieved_at: "2026-12-06T07:47:37+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
