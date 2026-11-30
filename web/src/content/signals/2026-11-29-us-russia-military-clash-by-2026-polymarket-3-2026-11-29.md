---
signal_id: "CMSIG2026112905"
signal_slug: "us-russia-military-clash-by-2026-polymarket-3-2026-11-29"
headline: "US-Russia military clash by 2026: Polymarket 3%"
semantic_title: "US-Russia military clash by 2026 stays a long shot"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-29T00:00:00.000Z"
event_id: "CM-EVT-207L4994P4"
event_slug: "us-x-russia-military-clash-by"
event_question: "Will there be a military clash between the US and Russia by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x3373d3750e99d0fd60da842e688d89b71ad92d6bdd42c329f199add1c5bacb06"
  question_raw: "US x Russia military clash by December 31, 2026?"
  current_price: 0.026
  volume_24h_usd: 45.01
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T12:00:00Z"
bullets:
  - "The Polymarket contract prices 3% odds on a direct US-Russia military clash occurring before the end of 2026."
  - "New START expiry removes the last formal arms-control guardrail, but the Polymarket price signals markets are not treating the lapse as a near-term escalation trigger."
  - "Unnamed sources reporting extension talks are consistent with the low-probability pricing; the market reads diplomacy as still the dominant regime despite treaty uncertainty."
  - "Resolves via Polymarket's UMA oracle; a verified armed engagement between US and Russian forces would be required for YES settlement before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The New START nuclear arms control treaty expired November 30 with eleventh-hour talks on extension reportedly ongoing, while US-Russia Ukraine negotiations continued in parallel."
    publisher: "link.cfr.org"
    published_at: "2026-11-29T00:00:00.000Z"
    source_url: "https://link.cfr.org/public/43958089"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/43958089"
        retrieved_at: "2026-11-30T07:47:58+00:00"
  - type: "pm_response"
    notes: "Polymarket holds at 3%, a long-shot read that is consistent with ongoing, if stalled, diplomatic channels on both Ukraine and arms control."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/43958089"
    published_at: "2026-11-29T00:00:00.000Z"
    retrieved_at: "2026-11-30T07:47:58+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
