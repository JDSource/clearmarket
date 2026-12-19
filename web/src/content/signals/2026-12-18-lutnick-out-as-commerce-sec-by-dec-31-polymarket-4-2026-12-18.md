---
signal_id: "CMSIG2026121804"
signal_slug: "lutnick-out-as-commerce-sec-by-dec-31-polymarket-4-2026-12-18"
headline: "Lutnick out as Commerce Sec by Dec 31: Polymarket 4%"
semantic_title: "Market puts long odds against Lutnick Commerce exit by year-end"
telemetry: "Polymarket 4%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-18T12:01:30.000Z"
event_id: "CM-EVT-H31QLM4JT3"
event_slug: "howard-lutnick-out-as-secretary-of-commerce-by-december-31"
event_question: "Will Howard Lutnick be out as Secretary of Commerce by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x7978663d03b5c053dcea87b39e06fad5bcdd036b0c7febfa4309502c02f70c2c"
  question_raw: "Howard Lutnick out as Secretary of Commerce by December 31?"
  current_price: 0.044
  volume_24h_usd: 23958.90405
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 4% probability on Howard Lutnick departing as Commerce Secretary before December 31, 2026."
  - "Despite Lutnick's combative Senate appearance and broader Republican friction with the administration, the market is not moved toward a resignation or removal scenario."
  - "With fewer than two weeks until year-end, the short resolution window makes a sub-5% price mechanically reasonable even if sentiment were negative."
  - "Resolved via UMA oracle; contract expires December 31, leaving almost no calendar runway for a triggering event."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Commerce Secretary Howard Lutnick deflected blame at a Senate hearing while Congress separately challenged the Trump administration on multiple fronts."
    publisher: "Elizabeth Robinson, Josephine Murphy"
    published_at: "2026-12-18T12:01:30.000Z"
    source_url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Elizabeth Robinson, Josephine Murphy"
        source_url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
        retrieved_at: "2026-12-19T07:47:51+00:00"
  - type: "pm_response"
    notes: "Polymarket at 4% reflects both political stability and the compressed time horizon to resolution."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Elizabeth Robinson, Josephine Murphy: Congress challenges Trump twice and Howard Lutnick diverts blame in Se"
    url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
    published_at: "2026-12-18T12:01:30.000Z"
    retrieved_at: "2026-12-19T07:47:51+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
