---
signal_id: "CMSIG2026112907"
signal_slug: "us-russia-military-clash-by-2026-polymarket-3-2026-11-29"
headline: "US-Russia military clash by 2026: Polymarket 3%"
semantic_title: "US-Russia military clash by 2026 remains a long shot"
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
  current_price: 0.03
  volume_24h_usd: 65.244667
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T12:00:00Z"
bullets:
  - "Polymarket prices 3% on a direct military clash between the US and Russia occurring by 2026."
  - "New START expiry removes a key guardrail in US-Russia relations, but the market treats armed conflict as a remote tail risk, not a base case."
  - "A CFR report notes unnamed sources described possible extension talks, which if successful would reduce near-term escalation risk and is consistent with the 3% market read."
  - "Resolution via UMA oracle by end of 2026; the contract requires a credible military confrontation, not diplomatic friction or proxy engagement."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The last US-Russia nuclear arms control treaty, New START, expired on December 1, 2026, with eleventh-hour talks underway on a possible extension, raising concerns about escalation risk."
    publisher: "link.cfr.org"
    published_at: "2026-11-29T00:00:00.000Z"
    source_url: "https://link.cfr.org/public/43958089"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/43958089"
        retrieved_at: "2026-12-01T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket at 3% prices New START expiry as a risk event but not a conflict catalyst; no volume data available to gauge fresh positioning."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/43958089"
    published_at: "2026-11-29T00:00:00.000Z"
    retrieved_at: "2026-12-01T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
