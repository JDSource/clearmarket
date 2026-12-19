---
signal_id: "CMSIG2026121805"
signal_slug: "epstein-disclosure-charges-polymarket-4-2026-12-18"
headline: "Epstein disclosure charges: Polymarket 4%"
semantic_title: "Charges from Epstein disclosures remain a long shot at 4%"
telemetry: "Polymarket 4%"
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
  current_price: 0.044
  volume_24h_usd: 220.06298
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 4% on anyone being charged in connection with Epstein disclosures, resolved via UMA oracle."
  - "The historic veto override is a political milestone, but the market is not treating disclosure of files as a pathway to criminal charges."
  - "The gap between the high news salience and the 4% market price reflects the market's assessment that disclosure and prosecution are very different thresholds."
  - "Resolution requires an actual criminal charge, not merely disclosure or congressional action, keeping the bar high."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Congress overrode Trump's veto of the Epstein files bill, with Republicans breaking ranks in what analysts called a signal of a weakening presidential grip on his own party."
    publisher: "Nadja Lovadinov"
    published_at: "2026-12-18T12:02:24.000Z"
    source_url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Nadja Lovadinov"
        source_url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
        retrieved_at: "2026-12-19T07:47:51+00:00"
  - type: "pm_response"
    notes: "Polymarket at 4% stays consistent with viewing disclosure as politically significant but legally inconclusive near-term."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Nadja Lovadinov: Trump’s defeat over the Epstein files may signal a weakening grip on h"
    url: "https://apnews.com/newsletter/morning-wire/december-18-2026"
    published_at: "2026-12-18T12:02:24.000Z"
    retrieved_at: "2026-12-19T07:47:51+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
