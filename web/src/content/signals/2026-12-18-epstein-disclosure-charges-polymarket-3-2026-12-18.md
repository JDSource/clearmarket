---
signal_id: "CMSIG2026121807"
signal_slug: "epstein-disclosure-charges-polymarket-3-2026-12-18"
headline: "Epstein disclosure charges: Polymarket 3%"
semantic_title: "Charges from Epstein disclosure remain a long shot at 3 percent"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-18T12:02:24.000Z"
event_id: "CM-EVT-VM582LLVW9"
event_slug: "will-anyone-be-charged-over-epstein-disclosures"
event_question: "Will anyone be charged in connection with Epstein disclosures?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xd65525f918d9957f6d72f34fe19b0819ca011207e4913d8a8f3855ab2b10ffd7"
  question_raw: "Will anyone be charged over Epstein disclosures?"
  current_price: 0.026
  volume_24h_usd: 1976.63
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on anyone being charged in connection with Epstein disclosures sits at 3%, placing actual legal consequences firmly in long-shot territory."
  - "The congressional veto override is a major political moment, but the market is not translating legislative action into a meaningful probability of criminal charges."
  - "The gap between the political drama and the 3% contract price signals the market views disclosure and prosecution as very different outcomes."
  - "Polymarket resolves via UMA oracle; the contract's 3% price reflects that document release historically has not reliably triggered criminal proceedings."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Congress overrode President Trump's veto of the Epstein Files Transparency Act, a historic rebuke signaling a weakening grip on his own party."
    publisher: "Nadja Lovadinov"
    published_at: "2026-12-18T12:02:24.000Z"
    source_url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Nadja Lovadinov"
        source_url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
        retrieved_at: "2026-12-20T07:48:02+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via UMA oracle; the 3% price implies legal accountability from the Epstein files remains a tail event despite the veto override."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Nadja Lovadinov: Trump’s defeat over the Epstein files may signal a weakening grip on h"
    url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
    published_at: "2026-12-18T12:02:24.000Z"
    retrieved_at: "2026-12-20T07:48:02+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
