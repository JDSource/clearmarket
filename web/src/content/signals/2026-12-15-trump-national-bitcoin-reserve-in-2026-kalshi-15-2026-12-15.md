---
signal_id: "CMSIG2026121507"
signal_slug: "trump-national-bitcoin-reserve-in-2026-kalshi-15-2026-12-15"
headline: "Trump National Bitcoin Reserve in 2026: Kalshi 15%"
semantic_title: "Trump national Bitcoin reserve in 2026 stays a long shot"
telemetry: "Kalshi 15%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T00:00:00.000Z"
event_id: "CM-EVT-JQRXSG4ZX9"
event_slug: "kxbtcreserve-27"
event_question: "Will Trump create a National Bitcoin Reserve in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCRESERVE-27-JAN01"
  question_raw: "Will Trump create a National Bitcoin Reserve before Jan 1, 2027?"
  current_price: 0.15
  volume_24h_usd: 3137.23
  arbitration_model: "kalshi_staff"
  resolution_source: "The New York Times"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi prediction market prices 15% on Trump announcing a U.S. National Bitcoin Reserve in 2026."
  - "Russia's move to legitimize BTC on domestic exchanges adds geopolitical momentum to the Bitcoin-as-reserve narrative, but the Kalshi contract still assigns long-shot odds."
  - "With only 16 days left in 2026, the 15% pricing implies a meaningful but minority chance Trump acts before year-end."
  - "Resolves via The New York Times reporting a formal Trump announcement; executive order or proclamation language would likely be required for YES."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Russia's central bank proposed allowing Bitcoin, Ethereum, and Tether USDT to circulate on Russian exchanges, adding sovereign legitimacy to crypto."
    publisher: "AK&M"
    published_at: "2026-12-15T00:00:00.000Z"
    source_url: "https://www.akm.ru/eng/news/the-central-bank-proposes-to-allow-the-circulation-of-bitcoin-ethereum-and-tether-usdt-on-russian-ex/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "AK&M"
        source_url: "https://www.akm.ru/eng/news/the-central-bank-proposes-to-allow-the-circulation-of-bitcoin-ethereum-and-tether-usdt-on-russian-ex/"
        retrieved_at: "2026-12-15T07:47:29+00:00"
  - type: "pm_response"
    notes: "Kalshi at 15% prices the reserve idea as plausible but not imminent, with Russia's crypto move providing context rather than a direct trigger."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "AK&M: The Central Bank proposes to allow the circulation of Bitcoin, Ethereu"
    url: "https://www.akm.ru/eng/news/the-central-bank-proposes-to-allow-the-circulation-of-bitcoin-ethereum-and-tether-usdt-on-russian-ex/"
    published_at: "2026-12-15T00:00:00.000Z"
    retrieved_at: "2026-12-15T07:47:29+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
