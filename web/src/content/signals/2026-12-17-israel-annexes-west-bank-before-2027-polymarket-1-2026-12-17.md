---
signal_id: "CMSIG2026121705"
signal_slug: "israel-annexes-west-bank-before-2027-polymarket-1-2026-12-17"
headline: "Israel annexes West Bank before 2027: Polymarket 1%"
semantic_title: "Israeli West Bank annexation before 2027 priced as a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-17T07:14:16.000Z"
event_id: "CM-EVT-FZLNPNYSY4"
event_slug: "will-israel-annex-west-bank-territory-before-2027"
event_question: "Will Israel annex West Bank territory before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x794fbb668b14dacd636ff47a39e2294148420577e38278e11adf14655ad6cfe0"
  question_raw: "Will Israel annex West Bank territory before 2027?"
  current_price: 0.01
  volume_24h_usd: 98.73525
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Israel annexing West Bank territory before 2027 sits at 1%, a near-certain no."
  - "Settlement expansion approval and simultaneous outpost evacuations signal incremental policy, not formal annexation, consistent with the 1% pricing."
  - "The dual action of building approvals plus outpost removals reflects political balancing that stops well short of the unilateral legal step annexation requires."
  - "Polymarket resolves via UMA oracle; formal annexation requires a Knesset vote and international recognition threshold, making a two-week window essentially impossible."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Israel's Defense Ministry advanced approval for thousands of settler homes in the West Bank while also ordering evacuation of some illegal outposts."
    publisher: "Elena Becatoros, Melanie Lidman and Natalie Melzer"
    published_at: "2026-12-17T07:14:16.000Z"
    source_url: "https://apnews.com/article/saudi-arabia-houthi-yemen-iran-hormuz-december-17-2026-fe52ff71767eec4d6bbf1ddc672993aa"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Elena Becatoros, Melanie Lidman and Natalie Melzer"
        source_url: "https://apnews.com/article/saudi-arabia-houthi-yemen-iran-hormuz-december-17-2026-fe52ff71767eec4d6bbf1ddc672993aa"
        retrieved_at: "2026-12-18T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; settlement construction approvals are distinct from annexation under international law, explaining the near-zero contract price."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Elena Becatoros, Melanie Lidman and Natalie Melzer: Israel advances approval for more settler homes in the West Bank, and"
    url: "https://apnews.com/article/saudi-arabia-houthi-yemen-iran-hormuz-december-17-2026-fe52ff71767eec4d6bbf1ddc672993aa"
    published_at: "2026-12-17T07:14:16.000Z"
    retrieved_at: "2026-12-18T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
