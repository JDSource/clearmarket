---
signal_id: "CMSIG2026123008"
signal_slug: "vance-2028-withdrawal-announcement-in-2027-polymarket-1-2026-12-30"
headline: "Vance 2028 withdrawal announcement in 2027: Polymarket 1%"
semantic_title: "Vance announcing he won't run in 2028 stays near zero this year"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-30T22:00:00.000Z"
event_id: "CM-EVT-Q16SDF41Z3"
event_slug: "vance-announces-he-wont-run-for-president-in-2028-this-year"
event_question: "Will Vance announce he won't run for President in 2028 this year?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x82141371409da1f4b21c5da853ee821c1acbb5c542a52ababc920df9546ec932"
  question_raw: "Vance announces he won't run for President in 2028 this year?"
  current_price: 0.01
  volume_24h_usd: 49.0
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Polymarket prices the probability that Vice President JD Vance announces he will not run for president in 2028 during 2027 at just 1%."
  - "Political reporting frames Vance as a frontrunner; a 1% probability of a withdrawal declaration is fully consistent with that narrative."
  - "The near-zero reading implies markets see no credible reason for Vance to exit the race before the primary season heats up."
  - "Resolves via UMA oracle on a clear public announcement by Vance that he will not seek the 2028 Republican presidential nomination."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Vice President JD Vance and Secretary of State Marco Rubio are identified as the leading Republican contenders to succeed President Donald Trump in 2028."
    publisher: "The Politics Desk"
    published_at: "2026-12-30T22:00:00.000Z"
    source_url: "https://www.nbcnews.com/politics/politics-news/what-to-watch-for-2027-politics-desk-rcna615203"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "The Politics Desk"
        source_url: "https://www.nbcnews.com/politics/politics-news/what-to-watch-for-2027-politics-desk-rcna615203"
        retrieved_at: "2027-01-01T07:47:36+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 1% via UMA oracle; pricing is consistent with Vance's frontrunner status and gives no signal of an impending exit."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "The Politics Desk: What we’re watching for in 2027: From the Politics Desk"
    url: "https://www.nbcnews.com/politics/politics-news/what-to-watch-for-2027-politics-desk-rcna615203"
    published_at: "2026-12-30T22:00:00.000Z"
    retrieved_at: "2027-01-01T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
