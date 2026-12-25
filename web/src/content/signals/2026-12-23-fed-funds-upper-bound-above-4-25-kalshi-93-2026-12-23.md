---
signal_id: "CMSIG2026122301"
signal_slug: "fed-funds-upper-bound-above-4-25-kalshi-93-2026-12-23"
headline: "Fed funds upper bound above 4.25%: Kalshi 93%"
semantic_title: "Fed funds above 4.25 percent stays heavily favored"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-23T13:32:30.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Federal funds rate upper bound"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.93
  volume_24h_usd: 99.51
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 93% odds on the federal funds upper bound clearing 4.25%, with 98% above 4.00%, the distribution implies the market expects rates well above current target."
  - "November PCE at 3.8% year-over-year is hotter than forecasters expected, consistent with the Kalshi ladder pricing sustained elevated rates."
  - "The ladder drops sharply at 4.25%, from 98% at 4.00% to 93% at 4.25%, signaling the market sees 4.25% as the near-term ceiling zone, not a floor."
  - "A companion Kalshi ladder (CM-EVT-5P6C5JFKT9) shows near-identical structure at 88% above 4.25%, confirming cross-contract consensus on the rate ceiling."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "November PCE inflation came in at 3.8% year-over-year, above the Fed's 2% target, reinforcing expectations of further rate hikes."
    publisher: "Paul Wiseman"
    published_at: "2026-12-23T13:32:30.000Z"
    source_url: "https://apnews.com/article/consumer-spending-inflation-tariff-layoffs-0024a851f47057354a90936febbffbc7"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Paul Wiseman"
        source_url: "https://apnews.com/article/consumer-spending-inflation-tariff-layoffs-0024a851f47057354a90936febbffbc7"
        retrieved_at: "2026-12-25T07:47:51+00:00"
  - type: "pm_response"
    notes: "The Kalshi ladder resolves via the Federal Reserve's stated upper bound; distribution is tightly clustered below 4.25%, consistent with one-more-hike pricing."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Paul Wiseman: Fed's favored inflation measure shows prices climbed 3.8% last month,"
    url: "https://apnews.com/article/consumer-spending-inflation-tariff-layoffs-0024a851f47057354a90936febbffbc7"
    published_at: "2026-12-23T13:32:30.000Z"
    retrieved_at: "2026-12-25T07:47:51+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
