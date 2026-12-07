---
signal_id: "CMSIG2026120706"
signal_slug: "bitcoin-min-price-above-100k-by-jan-1-kalshi-35-2026-12-07"
headline: "Bitcoin min price above $100K by Jan 1: Kalshi 35%"
semantic_title: "Bitcoin above $100K by January 2027 stays a long shot"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T01:41:12.000Z"
event_id: "CM-EVT-NHW1YL14S9"
event_slug: "kxbtcminy-27jan01"
event_question: "Bitcoin minimum price, January 1, 2027"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMINY-27JAN01-40000.00"
  question_raw: "Will Bitcoin be below $40000.00 by Jan 1, 2027 at 12:00am ET?"
  current_price: 0.35
  volume_24h_usd: 38382.92
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T05:00:00Z"
bullets:
  - "Kalshi prices 35% odds that Bitcoin's minimum price reaches $100K before January 1, 2027, with trading volume up 5,192% day over day on the National Bitcoin Reserve contract signaling broad crypto attention."
  - "Bitcoin trading near $48,000 makes the $100K threshold require more than a doubling in under four weeks; the 35% price reflects that as a long shot."
  - "A companion Kalshi ladder (CM-EVT-0MWN62PNG9) puts only 2% on Bitcoin above $99,999 by Dec 31, tighter framing that is more consistent with the current spot level."
  - "Resolves via CF Benchmarks minimum price data; the gap between 35% (Kalshi) and 2% (ladder) may reflect differing question mechanics around 'minimum' vs. 'closing' price."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin hovered near three-year lows around $48,000 after AI encryption fears triggered a sharp sell-off, before steadying on reassurances from AI labs."
    publisher: "reuters.com"
    published_at: "2026-12-07T01:41:12.000Z"
    source_url: "https://www.reuters.com/5f374b32b07b/world/china/bitcoin-hovers-lowest-almost-3-years-hurt-by-ai-threat-encryption-2026-12-07/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "reuters.com"
        source_url: "https://www.reuters.com/5f374b32b07b/world/china/bitcoin-hovers-lowest-almost-3-years-hurt-by-ai-threat-encryption-2026-12-07/"
        retrieved_at: "2026-12-07T07:47:57+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via CF Benchmarks; the 5,192% volume surge on the National Bitcoin Reserve contract (at 2%) confirms AI-quantum fears are driving fresh prediction market activity across crypto claims."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "reuters.com: Bitcoin hovers at lowest in almost 3 years, hurt by AI threat to encry"
    url: "https://www.reuters.com/5f374b32b07b/world/china/bitcoin-hovers-lowest-almost-3-years-hurt-by-ai-threat-encryption-2026-12-07/"
    published_at: "2026-12-07T01:41:12.000Z"
    retrieved_at: "2026-12-07T07:47:57+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
