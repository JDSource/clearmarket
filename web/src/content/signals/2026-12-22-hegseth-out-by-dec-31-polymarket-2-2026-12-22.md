---
signal_id: "CMSIG2026122201"
signal_slug: "hegseth-out-by-dec-31-polymarket-2-2026-12-22"
headline: "Hegseth out by Dec 31: Polymarket 2%"
semantic_title: "Hegseth out by Dec 31 stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-22T09:02:00.000Z"
event_id: "CM-EVT-JWSH7Q94S8"
event_slug: "pete-hegseth-out-as-secretary-of-defense-by-december-31"
event_question: "Will Pete Hegseth be out as Secretary of Defense by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0fcfcfc35d71424c0693c717d2e3bc9b8992910835d124d80cd2f01498f1d3dc"
  question_raw: "Pete Hegseth out as Secretary of Defense by December 31?"
  current_price: 0.025
  volume_24h_usd: 19533.140588
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Pete Hegseth departing as Secretary of Defense by December 31 sits at 2%."
  - "Reed's demand for hearings signals Democratic pressure on Hegseth, but the market puts near-zero odds on removal within days."
  - "Hearings are scheduled for January, after the December 31 resolution date, explaining why the near-term contract stays near zero."
  - "Resolution: Polymarket UMA oracle settles on whether Hegseth formally leaves the SecDef role before midnight December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Incoming Senate Armed Services Chair Jack Reed announced January hearings on the Iran war, demanding Defense Secretary Pete Hegseth account for the conflict."
    publisher: "Mia McCarthy, Leo Shane III, Chris Marquette, Connor O'Brien, Calen Razor"
    published_at: "2026-12-22T09:02:00.000Z"
    source_url: "https://www.politico.com/live-updates/2026/12/22/congress"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Mia McCarthy, Leo Shane III, Chris Marquette, Connor O'Brien, Calen Razor"
        source_url: "https://www.politico.com/live-updates/2026/12/22/congress"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket prices the near-term removal question at 2%, consistent with a congressional challenge that plays out well after the contract expires."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Mia McCarthy, Leo Shane III, Chris Marquette, Connor O'Brien, Calen Razor: Inside Congress Live - Live Updates - POLITICO"
    url: "https://www.politico.com/live-updates/2026/12/22/congress"
    published_at: "2026-12-22T09:02:00.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
