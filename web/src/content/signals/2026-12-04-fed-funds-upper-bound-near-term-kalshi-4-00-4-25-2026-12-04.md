---
signal_id: "CMSIG2026120403"
signal_slug: "fed-funds-upper-bound-near-term-kalshi-4-00-4-25-2026-12-04"
headline: "Fed funds upper bound near-term: Kalshi 4.00-4.25%"
semantic_title: "Near-term Fed funds pinned at 4.00-4.25 percent range"
telemetry: "Kalshi ladder"
category_tag: "PRE_EVENT_PRICING"
detection_path: "news_cycle"
pre_news_classification: "pre_news"
published_at: "2026-12-04T05:03:54.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Near-term Fed funds upper bound"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.04
  volume_24h_usd: 1744.55
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi near-term ladder prices 99% above 4.00% but only 4% above 4.25%, pinning the implied upper bound squarely in the 4.00-4.25% range."
  - "A slower November payroll number could reduce hike pressure, but the market already prices near-zero probability of a move above 4.25% at this meeting."
  - "The near-term ladder (4% above 4.25%) diverges sharply from the longer-horizon ladder in CM-EVT-KWX3HB7XG9 (56% above 4.25%), showing the market delays hike risk to future meetings."
  - "Resolution: Federal Reserve official rate decision; the ladder settles at the actual fed funds upper bound following the relevant near-term FOMC meeting."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Reuters previews the November jobs report as likely showing slower job growth after October's surge, with the print due to influence the December Fed rate decision."
    publisher: "investing.com"
    published_at: "2026-12-04T05:03:54.000Z"
    source_url: "https://www.investing.com/news/economy-news/slower-pace-of-us-job-growth-anticipated-in-november-after-octobers-surge-5066149"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "investing.com"
        source_url: "https://www.investing.com/news/economy-news/slower-pace-of-us-job-growth-anticipated-in-november-after-octobers-surge-5066149"
        retrieved_at: "2026-12-04T07:47:49+00:00"
  - type: "pm_response"
    notes: "Kalshi near-term ladder is tightly clustered at 4.00-4.25%, suggesting no imminent hike even as longer-dated contracts leave the door open."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "investing.com: Slower pace of US job growth anticipated in November after October’s s"
    url: "https://www.investing.com/news/economy-news/slower-pace-of-us-job-growth-anticipated-in-november-after-octobers-surge-5066149"
    published_at: "2026-12-04T05:03:54.000Z"
    retrieved_at: "2026-12-04T07:47:49+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
