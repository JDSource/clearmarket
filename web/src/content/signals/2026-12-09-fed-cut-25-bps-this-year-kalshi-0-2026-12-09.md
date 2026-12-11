---
signal_id: "CMSIG2026120902"
signal_slug: "fed-cut-25-bps-this-year-kalshi-0-2026-12-09"
headline: "Fed cut >25 bps this year: Kalshi 0%"
semantic_title: "A year-end Fed rate cut stays a long shot at zero percent"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-09T05:29:37.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.004
  volume_24h_usd: 0.5
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices the probability of a Fed cut greater than 25 basis points in 2026 at exactly 0%."
  - "The unanimous hike and hawkish forward guidance from Chair Warsh are fully consistent with this zero pricing; no cut scenario is currently entertained by the market."
  - "Trump's public pressure for rate reductions drew no market response on this contract, which the Kalshi market treats as a resolved non-event."
  - "Resolution is via the Federal Reserve's own policy announcement; any intra-year emergency cut of more than 25 bps would be required to move this off zero."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed Chair Kevin Warsh led a unanimous vote to hike rates 25 bps and signaled further increases, brushing off President Donald Trump's demands for cuts."
    publisher: "Christopher Rugaber"
    published_at: "2026-12-09T05:29:37.000Z"
    source_url: "https://apnews.com/article/inflation-federal-reserve-rates-trump-0fc218e17a32a2ec3a4d9d17aee0137b"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Christopher Rugaber"
        source_url: "https://apnews.com/article/inflation-federal-reserve-rates-trump-0fc218e17a32a2ec3a4d9d17aee0137b"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via Federal Reserve announcement; priced at 0%, consistent with the confirmed hike path."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Christopher Rugaber: Federal Reserve lifts key interest rate, signals more hikes to come, d"
    url: "https://apnews.com/article/inflation-federal-reserve-rates-trump-0fc218e17a32a2ec3a4d9d17aee0137b"
    published_at: "2026-12-09T05:29:37.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
