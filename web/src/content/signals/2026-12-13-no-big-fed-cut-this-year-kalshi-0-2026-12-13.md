---
signal_id: "CMSIG2026121301"
signal_slug: "no-big-fed-cut-this-year-kalshi-0-2026-12-13"
headline: "No big Fed cut this year: Kalshi 0%"
semantic_title: "Fed rate cut above 25 basis points stays a long shot"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-13T15:00:00.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.002
  volume_24h_usd: 0.1
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi prediction market prices zero probability on a Fed rate cut exceeding 25 basis points in 2026."
  - "News confirms the Fed hiked 25bp to 4.00-4.25% and signaled more increases, fully consistent with the Kalshi contract's floor pricing."
  - "With the funds rate now at 4.00-4.25% and two more hikes projected for 2027, any near-term cut above 25bp is a market non-event."
  - "Resolves via the Federal Reserve's official rate decision announcement; a cut of exactly 25bp or less would still resolve the contract NO."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Federal Reserve raised rates at its December 9 meeting and projected two additional hikes in 2027 under Chair Kevin Warsh."
    publisher: "Enda Curran Bloomberg News"
    published_at: "2026-12-13T15:00:00.000Z"
    source_url: "https://www.newsminer.com/fed-raises-rates-projects-two-additional-hikes-in-2027/article_45d4ab82-558f-4286-a3ea-8246ffff5d17.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Enda Curran Bloomberg News"
        source_url: "https://www.newsminer.com/fed-raises-rates-projects-two-additional-hikes-in-2027/article_45d4ab82-558f-4286-a3ea-8246ffff5d17.html"
        retrieved_at: "2026-12-15T07:47:29+00:00"
  - type: "pm_response"
    notes: "Kalshi at 0% leaves no ambiguity: the market has fully priced out any oversized cut for the remainder of 2026."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Enda Curran Bloomberg News: Fed raises rates, projects two additional hikes in 2027 |  | newsminer"
    url: "https://www.newsminer.com/fed-raises-rates-projects-two-additional-hikes-in-2027/article_45d4ab82-558f-4286-a3ea-8246ffff5d17.html"
    published_at: "2026-12-13T15:00:00.000Z"
    retrieved_at: "2026-12-15T07:47:29+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
