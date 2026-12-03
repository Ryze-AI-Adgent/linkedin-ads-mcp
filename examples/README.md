# LinkedIn Ads skills for Claude: examples and sample data

All data here is fictional: a made-up B2B company in USD, no real ad account. Use the files to try each skill before exporting anything.

| Skill | Request | Sample files | Sample run |
|---|---|---|---|
| `linkedin-ads-audit` | "Audit my LinkedIn Ads ..." ([full prompt](../tests/linkedin-ads-audit/prompt.md)) | [ad set export, 4 weeks](data/campaign-manager-ad-sets.csv), [CRM counts](data/crm-counts.csv) | [real-run.md](real-run.md) |
| `linkedin-insight-tag-check` | "LinkedIn shows 0 demo bookings ..." ([full prompt](../tests/linkedin-insight-tag-check/prompt.md)) | [page check](data/insight-tag/page-check.csv), [conversion rules](data/insight-tag/conversion-rules.csv), [conversions by ad set](data/insight-tag/conversions-by-ad-set.csv), [targets and form counts](data/insight-tag/targets-and-site-counts.csv) | [real-run-insight-tag.md](real-run-insight-tag.md) |
| `linkedin-ads-fatigue` | "Is any of my LinkedIn ads fatigued ..." ([full prompt](../tests/linkedin-ads-fatigue/prompt.md)) | [baseline week](data/fatigue/adsets-baseline-week.csv), [latest week](data/fatigue/adsets-latest-week.csv), [30 days](data/fatigue/adsets-30-days.csv), [settings](data/fatigue/adset-settings.csv) | [real-run-fatigue.md](real-run-fatigue.md) |
| `linkedin-ads-budget-pacing` | "Will my LinkedIn budgets land this month? ..." ([full prompt](../tests/linkedin-ads-budget-pacing/prompt.md)) | [daily ad set export](data/budget-pacing/adsets-daily.csv), [budget settings and spending targets](data/budget-pacing/budget-settings.csv) | [real-run-budget-pacing.md](real-run-budget-pacing.md) |
| `linkedin-ad-copy` | "Which of my LinkedIn ads actually work ..." ([full prompt](../tests/linkedin-ad-copy/prompt.md)) | [ad export with ad text, 30 days](data/ad-copy/ads-30-days.csv) | [real-run-ad-copy.md](real-run-ad-copy.md) |

Codex ran each version 1.1.0 skill on these files on 2026-12-01 and used Python for the calculations. Each test folder records the comparison with its expected results. The sample runs used exports.
