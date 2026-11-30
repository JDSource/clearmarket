---
signal_id: "CMSIG2026112808"
signal_slug: "trump-national-bitcoin-reserve-in-2026-kalshi-5-2026-11-28"
headline: "Trump national Bitcoin reserve in 2026: Kalshi 5%"
semantic_title: "Odds on a US national Bitcoin reserve in 2026 stay near long-shot lows"
telemetry: "Kalshi 5%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-28T15:00:22.000Z"
event_id: "CM-EVT-JQRXSG4ZX9"
event_slug: "kxbtcreserve-27"
event_question: "Will Trump create a National Bitcoin Reserve in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCRESERVE-27-JAN01"
  question_raw: "Will Trump create a National Bitcoin Reserve before Jan 1, 2027?"
  current_price: 0.047
  volume_24h_usd: 93.35
  arbitration_model: "kalshi_staff"
  resolution_source: "The New York Times"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi contract puts 5% odds on President Trump creating a national Bitcoin reserve in 2026."
  - "Record Bitcoin ETF outflows and the World Liberty token collapse reflect a risk-off posture in crypto that is consistent with the near-zero probability of a formal reserve announcement."
  - "With Congress focused on a government shutdown fight and Democratic leadership transition, there is no visible legislative path for a Bitcoin reserve before year-end."
  - "Kalshi resolves via The New York Times confirmation; an executive order or congressional act formally establishing a reserve would be required for YES settlement."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Trump-backed World Liberty's crypto coin lost half its value after a dispute with Binance, while Bitcoin ETFs recorded their worst monthly outflows since launch at $5.39 billion."
    publisher: "seekingalpha.com"
    published_at: "2026-11-28T15:00:22.000Z"
    source_url: "https://seekingalpha.com/market-news/cryptocurrency"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "seekingalpha.com"
        source_url: "https://seekingalpha.com/market-news/cryptocurrency"
        retrieved_at: "2026-11-30T07:47:58+00:00"
  - type: "pm_response"
    notes: "Kalshi holds at 5%, a long-shot read that the market has not revised despite repeated Trump-adjacent crypto activity in November 2026."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "seekingalpha.com: Latest Cryptocurrency & Bitcoin (BTC) News | Seeking Alpha"
    url: "https://seekingalpha.com/market-news/cryptocurrency"
    published_at: "2026-11-28T15:00:22.000Z"
    retrieved_at: "2026-11-30T07:47:58+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
