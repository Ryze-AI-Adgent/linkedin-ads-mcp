# Sample run: LinkedIn ad copy

Run on 2026-12-01 with version 1.1.0, using the [sample CSV](README.md) and [copy request](../tests/linkedin-ad-copy/prompt.md). [Run record](../tests/linkedin-ad-copy/runs.md).

A1 and A3 pulled more clicks per impression than A2. The export does not show a clear difference in lead rate, so use A1 as the control for a copy test. A1’s intro is 156 characters and may be truncated.

| Ad | Spend | Impressions | CTR | Leads or conversions per click | Cost per result | Intro / headline |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 3,120 USD | 60,000 | 0.80% | 12.92% leads | 50.32 USD | 156 / 48 |
| A2 | 2,900 USD | 58,000 | 0.50% | 10.34% leads | 96.67 USD | 114 / 36 |
| A3 | 2,650 USD | 52,000 | 0.77% | 12.50% leads | 53.00 USD | 127 / 48 |
| A4 | 48 USD | 900 | 0.67% | 16.67% leads | 48.00 USD | 64 / 18 |
| B1 | 2,100 USD | 40,000 | 0.65% | 5.00% conversions | 161.54 USD | 134 / 45 |
| B2 | 2,150 USD | 41,000 | 0.50% | 5.85% conversions | 179.17 USD | 51 / 11 |

In C1, A1 and A3 each beat A2 on click-through rate (z = 6.40 and 5.65, cutoff 2.8). A1 and A3 are too close to call (z = 0.58). No eligible lead-rate comparison cleared 2.8. A4 has only 900 impressions. In C2, B1 beats B2 on click-through rate (z = 2.83, cutoff 1.96). Their conversion rates are too close to call (|z| = 0.41). Campaign Manager chose how to deliver these ads, so the results suggest what to test. They do not establish which copy caused the difference.

Both higher-CTR C1 ads use the survey as proof (2 of 2 versus 0 of 1 among the other eligible ads). Try keeping the survey and changing the angle. The recommended display lengths for single image ads are 150 characters for the intro and 70 for the headline. [LinkedIn ad specs](https://www.linkedin.com/help/lms/answer/a426534/single-image-ads-advertising-specifications).

## Drafts for Ops leaders

Counts include spaces and punctuation. Test one text field at a time against A1.

| Angle | Intro | Headline | What to test |
|---|---|---|---|
| Survey first | Our 2026 survey of 400 operations leaders looked at where manual handoffs cost teams 6 hours a week. (100) | Where ops teams lose 6 hours a week (35) | Move the proof into the first sentence. Test for a 30% relative increase in lead rate. |
| Practical fixes | The 2026 report covers three ways to improve manual handoffs. It draws on our survey of 400 operations leaders. (111) | Three handoff fixes from 400 ops leaders (40) | Lead with what readers get. Test for a 50% relative increase in lead rate. |
| First bottleneck | Which handoff breaks first as an ops team grows? We asked 400 operations leaders for the 2026 report. (101) | The handoff that breaks first as teams grow (43) | Test a question hook for a 30% relative increase in lead rate. |

## First test

Use A1 and the **Practical fixes** intro, keeping A1’s original headline in both arms. Keep audience, image, offer, form, objective, and bid strategy fixed. Use Campaign Manager’s A/B testing tool to split the audience and choose the ad as the test variable. [LinkedIn A/B testing](https://business.linkedin.com/advertise/ads/testing).

A1 converts 62 of 480 clicks (12.92%). A 50% relative lift means about 19.38%. Allow about 432 clicks per arm, or 54 days if the test gets 16 clicks a day split evenly. A 30% lift needs about 1,199 per arm, or 150 days at that rate. Set the test dates after confirming available delivery. At A1’s 6.50 USD per click, 864 clicks would cost about 5,616 USD. Confirm the spend cap before launch. Read the result after both arms reach the sample size or the test cap is hit. Use A1’s 50.32 USD cost per lead as a guardrail, and call the test inconclusive if it ends too early. These export results alone do not justify pausing an ad.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=example_followup_linkedin_ad_copy), I could track clicks and leads for A1 and the Practical fixes variant until both reach the sample size.
