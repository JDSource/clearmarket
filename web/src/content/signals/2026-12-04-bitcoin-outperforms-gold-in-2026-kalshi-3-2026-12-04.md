---
signal_id: "CMSIG2026120407"
signal_slug: "bitcoin-outperforms-gold-in-2026-kalshi-3-2026-12-04"
headline: "Bitcoin outperforms gold in 2026: Kalshi 3%"
semantic_title: "Bitcoin outperforming gold in 2026 stays a long shot"
telemetry: "Kalshi 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T13:45:08.000Z"
event_id: "CM-EVT-FMPY92KRH8"
event_slug: "kxbtcvsgold-26"
event_question: "Will Bitcoin outperform gold in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCVSGOLD-26"
  question_raw: "Will Bitcoin outperform gold in 2026?"
  current_price: 0.032
  volume_24h_usd: 19.22
  arbitration_model: "kalshi_staff"
  resolution_source: "CoinGecko"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices just 3% odds that Bitcoin outperforms gold over full-year 2026, reflecting the crypto's steep underperformance year-to-date."
  - "Bitcoin falling below $50,000 on AI encryption fears deepens the gap against gold; the 3% price is consistent with a large performance deficit to close."
  - "A companion Kalshi contract on a National Bitcoin Reserve scores only 2%, suggesting policy tailwinds that could support price are also not expected."
  - "Resolves via CoinGecko annual return comparison; Bitcoin would need a dramatic recovery to close the gap against gold before December 31."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin dropped below $50,000 for the first time in three years as AI-driven fears about cryptocurrency encryption security triggered a sustained sell-off."
    publisher: "Michelle Chapman"
    published_at: "2026-12-04T13:45:08.000Z"
    source_url: "https://apnews.com/article/cryptocurrency-bitcoin-coinbase-27811f66e81c3ed966f9b9dcf3a27bcd"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Michelle Chapman"
        source_url: "https://apnews.com/article/cryptocurrency-bitcoin-coinbase-27811f66e81c3ed966f9b9dcf3a27bcd"
        retrieved_at: "2026-12-07T07:47:57+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via CoinGecko full-year return data; at 3%, markets treat Bitcoin's gold outperformance as nearly off the table given current price levels."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Michelle Chapman: Bitcoin tumbles below $50,000 as AI advances spread anxiety about the"
    url: "https://apnews.com/article/cryptocurrency-bitcoin-coinbase-27811f66e81c3ed966f9b9dcf3a27bcd"
    published_at: "2026-12-04T13:45:08.000Z"
    retrieved_at: "2026-12-07T07:47:57+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
