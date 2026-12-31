---
signal_id: "CMSIG2026123106"
signal_slug: "us-iran-final-nuclear-deal-by-2026-polymarket-0-2026-12-31"
headline: "US-Iran final nuclear deal by 2026: Polymarket 0%"
semantic_title: "US-Iran nuclear deal by 2026 stays a long shot at zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-31T00:00:00.000Z"
event_id: "CM-EVT-SNZKZ62FW9"
event_slug: "us-iran-final-nuclear-deal-by-20260621201254412"
event_question: "Will the US and Iran reach a final nuclear deal by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x79b7408f02df2eba4034ca4c06ddf17b8dbeacc5adbe8595969e7573912c4e3b"
  question_raw: "US-Iran Final Nuclear Deal by December 31, 2026?"
  current_price: 0.001
  volume_24h_usd: 6561.801783
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Polymarket contract CM-EVT-SNZKZ62FW9 on the US and Iran reaching a final nuclear deal by 2026 sits at 0%, with today as the resolution deadline."
  - "Talks collapsed in Islamabad with no agreement, and Trump backed a take-it-or-leave-it final offer that Iran declined, fully consistent with the 0% pricing."
  - "Companion Polymarket contract CM-EVT-PB2TWNBNL3 on Congress approving an Iran deal by 2026 also sits at 2%, reflecting the same collapsed-talks backdrop."
  - "Polymarket's UMA oracle resolves the contract; with the year ending today and no deal reached, resolution as no appears certain."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "US-Iran nuclear talks in Islamabad collapsed without agreement, with Vice President JD Vance saying Trump backed a final offer that Tehran rejected."
    publisher: "ddnews.gov.in"
    published_at: "2026-12-31T00:00:00.000Z"
    source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "ddnews.gov.in"
        source_url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
        retrieved_at: "2026-12-31T07:47:35+00:00"
  - type: "pm_response"
    notes: "Polymarket prices this at 0% with same-day resolution; the collapsed Islamabad talks confirm the contract resolves no."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "ddnews.gov.in: Trump backs ‘final offer’ after Iran talks fail | DD News"
    url: "https://ddnews.gov.in/en/trump-backs-final-offer-after-iran-talks-fail/"
    published_at: "2026-12-31T00:00:00.000Z"
    retrieved_at: "2026-12-31T07:47:35+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
