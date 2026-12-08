---
signal_id: "CMSIG2026120706"
signal_slug: "bitcoin-above-100k-by-dec-31-ladder-below-1-2026-12-07"
headline: "Bitcoin above $100K by Dec 31: ladder below 1%"
semantic_title: "Bitcoin above $100K by year-end priced as a long shot"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T22:09:08.000Z"
event_id: "CM-EVT-0MWN62PNG9"
event_slug: "kxbtcmaxy-26dec31"
event_question: "Bitcoin price above $100K by December 31, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMAXY-26DEC31-99999.99"
  question_raw: "Will Bitcoin be above $99,999.99 by Dec 31, 2026 at 11:59 PM ET?"
  current_price: 0.01
  volume_24h_usd: 17.7
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T04:59:00Z"
bullets:
  - "Ladder pricing shows below 1% probability at every strike from $100K to $200K, implying Bitcoin is well below $100K heading into year-end."
  - "A 25% five-day plunge to near-three-year lows is fully consistent with the ladder's near-zero probability of a recovery above $100K before December 31."
  - "The Bitcoin minimum price January 1, 2027 Kalshi contract sits at 37%, suggesting some probability of a floor but no meaningful recovery above six figures."
  - "Resolves based on Bitcoin price at December 31, 2026 11:59 PM ET; from current levels near a multi-year low, the implied move required is substantial."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin has plummeted 25% over the past five days to its lowest level since 2024, driven by fears that AI-led cryptography breakthroughs could undermine its encryption."
    publisher: "Max Zahn"
    published_at: "2026-12-07T22:09:08.000Z"
    source_url: "https://abcnews.com/Business/bitcoin-plunging-experts-explain/story?id=138719836"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Max Zahn"
        source_url: "https://abcnews.com/Business/bitcoin-plunging-experts-explain/story?id=138719836"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Ladder market implies Bitcoin is trading well below $100K; companion Kalshi minimum price contract at 37% hints at floor uncertainty without implying a recovery."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Max Zahn: Why is bitcoin plunging? Experts explain - ABC News"
    url: "https://abcnews.com/Business/bitcoin-plunging-experts-explain/story?id=138719836"
    published_at: "2026-12-07T22:09:08.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
