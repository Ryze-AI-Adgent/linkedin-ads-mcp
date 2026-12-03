# Sample run: LinkedIn Ads audit

Run on 2026-12-01 with version 1.1.0, using the [sample CSVs](README.md) and [audit request](../tests/linkedin-ads-audit/prompt.md). [Run record](../tests/linkedin-ads-audit/runs.md).

## Bottom line

Spend stayed at 2,180 USD in both periods, but cost per lead rose from 10.00 to 12.98 USD. From 21 Sep to 4 Oct 2026, Checklist offer cost 60 USD per qualified lead against your 40 USD target. Webinar form cost 20 USD per qualified lead despite a drop in form completion.

## Account scorecard

| UTC period | Spend | Impressions | Leads | Cost per lead | Form completion | CTR |
|---|---:|---:|---:|---:|---:|---|
| 7-20 Sep | 2,180 USD | 88,200 | 218 | 10.00 USD | 26.3% | n/a |
| 21 Sep-4 Oct | 2,180 USD | 88,200 | 168 | 12.98 USD | 20.2% | n/a |

## Ad sets from 21 Sep to 4 Oct

| Ad set | Spend | Leads | Cost per lead | Qualified | Cost per qualified lead | CRM coverage |
|---|---:|---:|---:|---:|---:|---:|
| L2 Demo request | 720 USD | 40 | 18.00 USD | 24 | 30.00 USD | 90.0% |
| L1 Checklist offer | 600 USD | 60 | 10.00 USD | 10 | 60.00 USD | 83.3% |
| L3 Webinar form | 400 USD | 40 | 10.00 USD | 20 | 20.00 USD | 90.0% |
| L5 Industry guide | 320 USD | 22 | 14.55 USD | 10 | 32.00 USD, provisional | 81.8% |
| L4 New prospecting | 90 USD | 0 | n/a | 0 | n/a | n/a |
| L6 Small sample | 50 USD | 6 | 8.33 USD | 0 | n/a, provisional | 33.3% |

## Actions in spend order

1. **Checklist offer, 600 USD.** Review the offer and form in Campaign Manager before moving spend. Sales qualified 10 of 50 matched leads. Even if unmatched leads qualified at the same or twice that rate, cost per qualified lead would be 50.00 or 42.86 USD. Demo request comes in at 27.00 or 25.71 USD under those assumptions. Webinar form comes in at 18.00 or 16.67 USD. The ranking holds in both scenarios.
2. **Webinar form, 400 USD.** Check form history and delivery changes from 21 Sep. Submissions fell from 80 of 200 opens to 40 of 200, with pooled z = 4.36. The change passed the form completion check. The qualified share of matched leads rose from 38.2% to 55.6%, so check what changed before reverting the form.
3. **New prospecting, 90 USD.** Check ad status and the attached form. At your 20 USD target, 90 USD implies 4.5 expected leads. The chance of zero at that rate is 1.1% under the model. Consider pausing in Campaign Manager if the setup is sound and the ad set still brings no leads.

L5 has 18 matched leads and L6 has 2, so both need more CRM matches for a quality verdict. No click counts, placement report, or demographic report were supplied. Weekly data cannot pinpoint the day the change started.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=example_followup_linkedin_ads_audit), I could recheck Webinar form completion after your review without a new Campaign Manager export.
