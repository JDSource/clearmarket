---
signal_id: "CMSIG2026121008"
signal_slug: "senate-crypto-bill-yea-votes-below-50-kalshi-ladder-2026-12-10"
headline: "Senate crypto bill yea votes below 50: Kalshi ladder"
semantic_title: "Senate crypto market structure bill yea votes priced below 50"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-10T11:20:36.000Z"
event_id: "CM-EVT-CSYS5KPXK6"
event_slug: "kxvoteclarity-26may16"
event_question: "Senate yea votes on crypto market structure bill"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXVOTECLARITY-26MAY16-T50"
  question_raw: "How many Senate members will vote Yea on a crypto market structure bill (as defined in KXCRYPTOSTRUCTURE)?"
  current_price: 0.03
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "Library of Congress"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi ladder prices just 3% odds of reaching 50 Senate yea votes on a crypto market structure bill, with all higher strikes at 1-3%."
  - "The Lummis quantum-safety bill adds a new crypto legislative push but the ladder implies the market sees passage of a broader crypto market structure bill as a long shot."
  - "The market-implied yea count stays well below 50 across the entire distribution, suggesting this is priced as a minority-support outcome regardless of new bill introductions."
  - "The companion Kalshi contract on Trump creating a National Bitcoin Reserve (CM-EVT-JQRXSG4ZX9) sits at 1%, consistent with a broader picture of low-probability crypto legislative outcomes in 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Senator Cynthia Lummis introduced legislation requiring spot cryptocurrency ETFs to hold quantum-safe Bitcoin, adding a new legislative push to the crypto policy calendar."
    publisher: "Olivia Stephanie"
    published_at: "2026-12-10T11:20:36.000Z"
    source_url: "https://crypto.news/lummis-bitcoin-etf-hold-act-quantum-fork/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Olivia Stephanie"
        source_url: "https://crypto.news/lummis-bitcoin-etf-hold-act-quantum-fork/"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder; entire distribution below the 50-vote threshold, reflecting low consensus on crypto legislation passing the Senate."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Olivia Stephanie: Lummis introduces bill to protect Bitcoin ETF investors from potential"
    url: "https://crypto.news/lummis-bitcoin-etf-hold-act-quantum-fork/"
    published_at: "2026-12-10T11:20:36.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
