---
signal_id: "CMSIG2026121108"
signal_slug: "hegseth-out-as-secdef-by-dec-31-polymarket-6-2026-12-11"
headline: "Hegseth out as SecDef by Dec 31: Polymarket 6%"
semantic_title: "Pete Hegseth out as Defense Secretary by Dec 31 stays unlikely"
telemetry: "Polymarket 6%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-11T19:12:57.000Z"
event_id: "CM-EVT-JWSH7Q94S8"
event_slug: "pete-hegseth-out-as-secretary-of-defense-by-december-31"
event_question: "Will Pete Hegseth be out as Secretary of Defense by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0fcfcfc35d71424c0693c717d2e3bc9b8992910835d124d80cd2f01498f1d3dc"
  question_raw: "Pete Hegseth out as Secretary of Defense by December 31?"
  current_price: 0.06
  volume_24h_usd: 39720.470672
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices 6% on Defense Secretary Pete Hegseth leaving his role by December 31, via contract CM-EVT-JWSH7Q94S8."
  - "The shutdown drama did not directly implicate Hegseth; the 6% price reflects a low but nonzero tail risk of departure in the remaining weeks of 2026."
  - "With fewer than 20 days left in the year and no reported immediate pressure on Hegseth in this news cycle, the market is not treating Congressional volatility as a Hegseth-specific threat."
  - "Resolution via UMA oracle; requires Hegseth to formally cease serving as Secretary of Defense on or before December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The Senate passed a short-term spending bill to avert a government shutdown, with ongoing Congressional turbulence forming the backdrop for Trump administration personnel stability questions."
    publisher: "Robert Mackey"
    published_at: "2026-12-11T19:12:57.000Z"
    source_url: "https://www.theguardian.com/us-news/live/2026/dec/11/senate-shutdown-bill-funding-donald-trump-latest-news-updates?page=with%3Ablock-6b1c17668f08e3c6e09fe911"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Robert Mackey"
        source_url: "https://www.theguardian.com/us-news/live/2026/dec/11/senate-shutdown-bill-funding-donald-trump-latest-news-updates?page=with%3Ablock-6b1c17668f08e3c6e09fe911"
        retrieved_at: "2026-12-12T07:47:39+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-JWSH7Q94S8 at 6% prices Hegseth departure as a slim tail risk, not a near-term base case."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Robert Mackey: Senate advances short-term funding bill to avert shutdown; Trump and P"
    url: "https://www.theguardian.com/us-news/live/2026/dec/11/senate-shutdown-bill-funding-donald-trump-latest-news-updates?page=with%3Ablock-6b1c17668f08e3c6e09fe911"
    published_at: "2026-12-11T19:12:57.000Z"
    retrieved_at: "2026-12-12T07:47:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
