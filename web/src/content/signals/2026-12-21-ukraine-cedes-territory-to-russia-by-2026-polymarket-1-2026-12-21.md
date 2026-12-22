---
signal_id: "CMSIG2026122108"
signal_slug: "ukraine-cedes-territory-to-russia-by-2026-polymarket-1-2026-12-21"
headline: "Ukraine cedes territory to Russia by 2026: Polymarket 1%"
semantic_title: "Ukraine agreeing to cede territory to Russia by 2026 near zero"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-21T00:00:00.000Z"
event_id: "CM-EVT-XP7FFT2MC9"
event_slug: "will-ukraine-agree-to-cede-territory-to-russia-before-2027"
event_question: "Will Ukraine agree to cede territory to Russia by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x21bf9a7dae81b6bd51acae73185686ab8997b81b1401e4be10e114d472599c26"
  question_raw: "Will Ukraine agree to cede territory to Russia before 2027?"
  current_price: 0.009
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices Ukraine agreeing to cede territory to Russia by end of 2026 at 1%, effectively ruling out a territorial concession before the year closes."
  - "The restoration of US military aid and intelligence sharing with Ukraine is directly at odds with any imminent Ukrainian capitulation, consistent with the 1% price."
  - "A companion Polymarket contract on the US granting Ukraine a security guarantee by December 31 sits at 2%, suggesting markets also put near-zero odds on a full diplomatic resolution in either direction."
  - "Resolution via UMA oracle by December 31, 2026; requires a formal Ukrainian government announcement of territorial concession."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "CFR's daily brief reports the US restored military aid and intelligence sharing with Ukraine following US-Ukraine talks, alongside new tariffs on aluminum and steel."
    publisher: "link.cfr.org"
    published_at: "2026-12-21T00:00:00.000Z"
    source_url: "https://link.cfr.org/public/45649854"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/45649854"
        retrieved_at: "2026-12-22T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% reflects the near-impossibility of a territorial deal materializing in nine days given renewed US military support and active Ukrainian offensive operations."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/45649854"
    published_at: "2026-12-21T00:00:00.000Z"
    retrieved_at: "2026-12-22T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
