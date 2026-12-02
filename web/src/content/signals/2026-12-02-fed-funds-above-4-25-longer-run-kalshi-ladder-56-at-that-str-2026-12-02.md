---
signal_id: "CMSIG2026120203"
signal_slug: "fed-funds-above-4-25-longer-run-kalshi-ladder-56-at-that-str-2026-12-02"
headline: "Fed funds above 4.25% longer-run: Kalshi ladder 56% at that strike"
semantic_title: "Rate hike above 4.25 percent sits near 50-50 on longer horizon"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T06:28:52.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Federal funds upper bound above 4.25% over extended horizon"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.56
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder shows 56% odds the federal funds upper bound eventually exceeds 4.25%, a near coin-flip on further tightening beyond December."
  - "Bitcoin's drop below $60K on rate-hike jitters is directionally consistent with markets pricing meaningful odds of rates moving higher than the December ceiling."
  - "Near-term Kalshi ladder at CM-EVT-MR57HVWJT3 puts only 7% on above 4.25% at the December meeting, so the 56% here reflects a longer-horizon path, not an imminent shock."
  - "Resolves via the Federal Reserve's official rate announcements across future FOMC meetings."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin fell below $60,000 as rate-hike fears stiffened, with investors citing an increasingly hawkish Federal Reserve as the catalyst for the crypto pullback."
    publisher: "Ambar Warrick"
    published_at: "2026-12-02T06:28:52.000Z"
    source_url: "https://www.investing.com/news/cryptocurrency-news/bitcoin-falls-below-60k-as-dec-recovery-stalls-on-rate-hike-jitters-5060428"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ambar Warrick"
        source_url: "https://www.investing.com/news/cryptocurrency-news/bitcoin-falls-below-60k-as-dec-recovery-stalls-on-rate-hike-jitters-5060428"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Kalshi's two ladders together show a December ceiling at 4.0-4.25% but meaningful longer-run odds of a further hike, a classic term-structure divergence."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ambar Warrick: Bitcoin falls below $60k as Dec recovery stalls on rate hike jitters B"
    url: "https://www.investing.com/news/cryptocurrency-news/bitcoin-falls-below-60k-as-dec-recovery-stalls-on-rate-hike-jitters-5060428"
    published_at: "2026-12-02T06:28:52.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
