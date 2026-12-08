---
signal_id: "CMSIG2026120704"
signal_slug: "hegseth-out-as-secdef-by-dec-31-polymarket-8-2026-12-07"
headline: "Hegseth out as SecDef by Dec 31: Polymarket 8%"
semantic_title: "Hegseth out as Defense Secretary by year-end stays a long shot"
telemetry: "Polymarket 8%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T19:18:00.000Z"
event_id: "CM-EVT-JWSH7Q94S8"
event_slug: "pete-hegseth-out-as-secretary-of-defense-by-december-31"
event_question: "Will Pete Hegseth be out as Secretary of Defense by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0fcfcfc35d71424c0693c717d2e3bc9b8992910835d124d80cd2f01498f1d3dc"
  question_raw: "Pete Hegseth out as Secretary of Defense by December 31?"
  current_price: 0.08
  volume_24h_usd: 90813.96237200001
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract puts 8% probability on Pete Hegseth leaving as Secretary of Defense by December 31, 2026, resolved via uma_oracle."
  - "Hegseth's draft order using Ukraine aid as shutdown leverage is aggressive but markets treat it as a political tactic, not a resignation or firing trigger."
  - "The government funding deadline is Friday; if a deal is struck, the order becomes moot and any associated political pressure on Hegseth dissipates."
  - "Resolution via uma_oracle requires confirmed departure; drafting an order does not constitute removal, keeping the 8% price anchored at a low risk level."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Defense Secretary Pete Hegseth drafted an order to halt Ukraine aid and withdraw US troops from Europe if Congress fails to fund the government before Friday's deadline."
    publisher: "Lara Seligman, Meridith McGraw, Siobhan Hughes"
    published_at: "2026-12-07T19:18:00.000Z"
    source_url: "https://www.wsj.com/politics/policy/trump-government-shutdown-military-foreign-aid-35ef9d70"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Lara Seligman, Meridith McGraw, Siobhan Hughes"
        source_url: "https://www.wsj.com/politics/policy/trump-government-shutdown-military-foreign-aid-35ef9d70"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 8%; markets treat the Ukraine aid gambit as leverage, not an event likely to cost Hegseth his position."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Lara Seligman, Meridith McGraw, Siobhan Hughes: Exclusive | Hegseth Drafts Order to Halt Ukraine Aid, Pull Troops From"
    url: "https://www.wsj.com/politics/policy/trump-government-shutdown-military-foreign-aid-35ef9d70"
    published_at: "2026-12-07T19:18:00.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
