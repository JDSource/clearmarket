---
signal_id: "CMSIG2026120105"
signal_slug: "strait-of-hormuz-normal-traffic-by-dec-31-polymarket-2-2026-12-01"
headline: "Strait of Hormuz normal traffic by Dec 31: Polymarket 2%"
semantic_title: "Strait of Hormuz traffic returning to normal by year-end stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-01T03:44:58.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.022
  volume_24h_usd: 38256.493372
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 2% on Strait of Hormuz commercial traffic returning to normal by December 31, 2026."
  - "Record-high attack rates on vessels reported by ABC News are consistent with the market's near-zero probability of normalization by year-end."
  - "Iran's navy commander separately warned of new actions 'soon' to counter the US blockade, reinforcing the market's bearish read on near-term reopening."
  - "Resolution via UMA oracle; the contract likely requires a credible return to pre-conflict transit volumes, which the current threat environment makes highly unlikely."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Attacks on commercial vessels in the Strait of Hormuz have risen to record highs amid the US naval blockade of Iran, raising questions about whether a return to open transit is possible in 2026."
    publisher: "Caitlin Kelly"
    published_at: "2026-12-01T03:44:58.000Z"
    source_url: "https://www.abc.net.au/news/2026-12-01/middle-east-strait-of-hormuz-shipping-attacks-record-levels/107441886"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Caitlin Kelly"
        source_url: "https://www.abc.net.au/news/2026-12-01/middle-east-strait-of-hormuz-shipping-attacks-record-levels/107441886"
        retrieved_at: "2026-12-01T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket at 2% is directionally consistent with escalating Hormuz attack frequency; no price movement data available to quantify any shift."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Caitlin Kelly: With attacks in Strait of Hormuz at record highs, could we see a retur"
    url: "https://www.abc.net.au/news/2026-12-01/middle-east-strait-of-hormuz-shipping-attacks-record-levels/107441886"
    published_at: "2026-12-01T03:44:58.000Z"
    retrieved_at: "2026-12-01T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
