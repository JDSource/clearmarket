---
signal_id: "CMSIG2026121801"
signal_slug: "lutnick-out-by-dec-31-polymarket-4-2026-12-18"
headline: "Lutnick out by Dec 31: Polymarket 4%"
semantic_title: "Lutnick removal by Dec 31 stays a long shot"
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
  current_price: 0.038
  volume_24h_usd: 6449.586206
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Lutnick's exit by December 31 sits at just 4%, resolving via UMA oracle."
  - "Despite a bruising Senate hearing on Nvidia, the market is not pricing meaningful removal risk in the remaining days of 2026."
  - "The 4% read suggests traders see the hearing as political noise, not a resignation or firing catalyst."
  - "A separate unpriced contract tracks Lutnick removal on a multi-deadline 2026-2027 series, offering a longer horizon view on accumulated political pressure."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Commerce Secretary Howard Lutnick faced a rough Senate hearing over Nvidia policy, with Congress also overriding Trump's Epstein veto in the same week."
    publisher: "Elizabeth Robinson, Josephine Murphy"
    published_at: "2026-12-18T12:01:30.000Z"
    source_url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Elizabeth Robinson, Josephine Murphy"
        source_url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
        retrieved_at: "2026-12-21T07:47:21+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; contract expires December 31, leaving very little time for the scenario to play out."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Elizabeth Robinson, Josephine Murphy: Congress challenges Trump twice and Howard Lutnick diverts blame in Se"
    url: "https://www.nbcnews.com/news/us-news/congress-defies-trump-epstein-howard-lutnick-senate-morning-rundown-rcna615303"
    published_at: "2026-12-18T12:01:30.000Z"
    retrieved_at: "2026-12-21T07:47:21+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
