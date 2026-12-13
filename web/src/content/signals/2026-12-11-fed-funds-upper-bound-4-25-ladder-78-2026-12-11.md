---
signal_id: "CMSIG2026121102"
signal_slug: "fed-funds-upper-bound-4-25-ladder-78-2026-12-11"
headline: "Fed funds upper bound >=4.25%: ladder 78%"
semantic_title: "Fed funds upper bound stays heavily favored above 4.25 percent"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-11T17:59:09.000Z"
event_id: "CM-EVT-5P6C5JFKT9"
event_slug: "kxfed-27jan"
event_question: "Federal funds rate upper bound"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27JAN-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Jan 27, 2027 meeting?"
  current_price: 0.78
  volume_24h_usd: 383.01
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-02-03T19:05:00Z"
bullets:
  - "The ladder prices 97-99% above every strike from 0% through 4.00%, dropping to 78% at the 4.25% threshold, implying the market sees 4.25% as the live upside question."
  - "Hawkish commentary from Fed policymakers is consistent with elevated odds of at least one more hike pushing the ceiling above 4.25%."
  - "The 78% read at 4.25% leaves meaningful room for the market to price in additional hikes if inflation data deteriorates further."
  - "A companion ladder (CM-EVT-KWX3HB7XG9) puts 85% on the upper bound clearing 4.25%, suggesting slight divergence across ladder series worth monitoring."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed policymakers including Chicago Fed President Austan Goolsbee and Fed Governor Christopher Waller voiced concern about the inflation path following the Dec. 9 hike to 4.00%-4.25%."
    publisher: "investing.com"
    published_at: "2026-12-11T17:59:09.000Z"
    source_url: "https://www.investing.com/news/economy-news/fed-policymakers-express-concerns-about-inflation-path-5082488"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "investing.com"
        source_url: "https://www.investing.com/news/economy-news/fed-policymakers-express-concerns-about-inflation-path-5082488"
        retrieved_at: "2026-12-13T07:47:41+00:00"
  - type: "pm_response"
    notes: "Ladder resolves via Federal Reserve policy decision; the sharp probability drop from 97% at 4.00% to 78% at 4.25% marks the key inflection level the market is debating."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "investing.com: Fed policymakers express concerns about inflation path By Reuters"
    url: "https://www.investing.com/news/economy-news/fed-policymakers-express-concerns-about-inflation-path-5082488"
    published_at: "2026-12-11T17:59:09.000Z"
    retrieved_at: "2026-12-13T07:47:41+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
