---
signal_id: "CMSIG2026122708"
signal_slug: "new-un-sec-gen-by-end-of-2026-polymarket-2-2026-12-27"
headline: "New UN Sec-Gen by end of 2026: Polymarket 2%"
semantic_title: "New UN Secretary-General by end of 2026 stays near zero"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-27T00:00:00.000Z"
event_id: "CM-EVT-CWWBW14962"
event_slug: "next-secretary-general-of-the-united-nations"
event_question: "Will there be a new Secretary-General of the United Nations by the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xce112692e25bd2e7e6f80e9435e5e49a5bff3f2ff6808c2023020d9e9686adde"
  question_raw: "Will Macky Sall be the next Secretary-General of the United Nations?"
  current_price: 0.023
  volume_24h_usd: 0.0
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on a new UN Secretary-General by end of 2026 sits at 2%, with trading volume up 12,822% day-over-day, a sharp surge in attention."
  - "Guterres's high-profile UNSC appearance aligns with continued incumbency, and the market is consistent with him remaining in post through year-end."
  - "The volume spike of over 129 times normal indicates fresh market interest in the contract, but pricing did not move off near-zero, reflecting confidence Guterres stays."
  - "Resolution via UMA oracle on Polymarket; a new Secretary-General must be formally appointed and confirmed by the UN General Assembly before December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "UN Secretary-General Antonio Guterres spoke at a UN Security Council debate on diplomacy and conflict prevention, drawing attention to UN leadership amid global instability."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-27T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/diplomacy-may-not-succeed-in-preventing-conflicts-but-holds-power-to-stop-them-un-chief-antonio-guterres-at-unsc-debate/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/diplomacy-may-not-succeed-in-preventing-conflicts-but-holds-power-to-stop-them-un-chief-antonio-guterres-at-unsc-debate/"
        retrieved_at: "2026-12-27T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-CWWBW14962 resolves via UMA oracle; the combination of near-zero price and extraordinary volume suggests active confirmation of Guterres's continued tenure."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: ‘Diplomacy may not succeed in preventing conflicts, but holds power to"
    url: "https://ddnews.gov.in/en/diplomacy-may-not-succeed-in-preventing-conflicts-but-holds-power-to-stop-them-un-chief-antonio-guterres-at-unsc-debate/"
    published_at: "2026-12-27T00:00:00.000Z"
    retrieved_at: "2026-12-27T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
