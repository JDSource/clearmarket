---
signal_id: "CMSIG2026121503"
signal_slug: "fed-funds-upper-bound-above-4-25-ladder-80-2026-12-15"
headline: "Fed funds upper bound above 4.25%: ladder 80%+"
semantic_title: "Fed funds well above 4 percent stays near certain"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T12:13:50.000Z"
event_id: "CM-EVT-5P6C5JFKT9"
event_slug: "kxfed-27jan"
event_question: "Federal funds rate upper bound level"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27JAN-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Jan 27, 2027 meeting?"
  current_price: 0.8
  volume_24h_usd: 3085.3
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-02-03T19:05:00Z"
bullets:
  - "Ladder puts 99% odds on the fed funds upper bound above 0.25% through 4.00%, dropping to 80% at the 4.25% strike."
  - "The 2-year/5-year yield curve inversion and New York Fed President John Williams's rate-hike signals are consistent with the market pricing the upper bound firmly above 4%."
  - "The sharp probability drop from 99% at 4.00% to 80% at 4.25% marks the market's current uncertainty zone around the terminal rate."
  - "Resolution via the Federal Reserve's official rate decision; the 20-point gap at 4.25% reflects residual uncertainty about whether one more hike clears that strike."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Global markets priced in further Fed rate hikes after the 2-year Treasury yield topped the 5-year for the first time since December 2024, ahead of the November PPI release."
    publisher: "Ali Canberk Ozbugutu, Emir Yildirim"
    published_at: "2026-12-15T12:13:50.000Z"
    source_url: "https://www.aa.com.tr/en/economy/global-markets-stay-cautious-over-fed-hike-bets-bond-yield-curve-inversion-amid-us-inflation-fears/4159560"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ali Canberk Ozbugutu, Emir Yildirim"
        source_url: "https://www.aa.com.tr/en/economy/global-markets-stay-cautious-over-fed-hike-bets-bond-yield-curve-inversion-amid-us-inflation-fears/4159560"
        retrieved_at: "2026-12-16T07:47:42+00:00"
  - type: "pm_response"
    notes: "Ladder contract shows near-certain pricing through 4.00% but meaningful doubt at 4.25%, capturing the market's view that the Fed is hiking but the terminal rate is not yet locked."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ali Canberk Ozbugutu, Emir Yildirim: Global markets stay cautious over Fed hike bets, bond yield curve inve"
    url: "https://www.aa.com.tr/en/economy/global-markets-stay-cautious-over-fed-hike-bets-bond-yield-curve-inversion-amid-us-inflation-fears/4159560"
    published_at: "2026-12-15T12:13:50.000Z"
    retrieved_at: "2026-12-16T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
