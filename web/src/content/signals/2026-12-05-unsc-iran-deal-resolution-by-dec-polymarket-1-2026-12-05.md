---
signal_id: "CMSIG2026120507"
signal_slug: "unsc-iran-deal-resolution-by-dec-polymarket-1-2026-12-05"
headline: "UNSC Iran deal resolution by Dec: Polymarket 1%"
semantic_title: "UN Security Council Iran deal resolution by December stays near zero"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-05T14:19:34.000Z"
event_id: "CM-EVT-1B57MJ14Q5"
event_slug: "will-the-unsc-adopt-a-resolution-endorsing-the-final-us-iran-deal-by-date"
event_question: "Will the UN Security Council pass a resolution endorsing a final U.S.-Iran deal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0c7245047183848e41555dc9a5ccc14c970a0711a3591bebc8310119cbae64c0"
  question_raw: "UNSC Resolution Endorsing Final U.S.-Iran Deal by December 31?"
  current_price: 0.007
  volume_24h_usd: 1139.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract prices just 1% probability on the UN Security Council passing a resolution endorsing a final US-Iran deal by December, resolved via uma_oracle."
  - "A paralyzed Security Council unable to agree on a Secretary-General appointment signals the kind of P5 dysfunction that makes an Iran deal resolution by month-end implausible."
  - "Trading volume on this contract is up 4,295% day over day, a 44x surge, suggesting the Iran war news cycle is drawing significant fresh attention to this market."
  - "The Congress approve Iran deal Polymarket contract also sits at 2%, a consistent read across two separate venues and resolution mechanisms pointing to near-zero diplomatic progress."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Deep divisions among Security Council members have stalled selection of a new UN Secretary-General, with the body described as paralyzed amid ongoing geopolitical fractures."
    publisher: "UN"
    published_at: "2026-12-05T14:19:34.000Z"
    source_url: "https://news.un.org/en/story/2026/12/1168937"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "UN"
        source_url: "https://news.un.org/en/story/2026/12/1168937"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% with volume up 44x day over day; a sharp volume signal on a near-zero probability contract highlights Iran deal attention amid active conflict reporting."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "UN: ‘Paralysed’ Security Council stalls UN chief selection"
    url: "https://news.un.org/en/story/2026/12/1168937"
    published_at: "2026-12-05T14:19:34.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
