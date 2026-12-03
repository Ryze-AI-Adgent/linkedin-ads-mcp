# Sample run: LinkedIn Insight Tag check

Run on 2026-12-01 with version 1.1.0, using the [sample CSVs](README.md) and [tracking request](../tests/linkedin-insight-tag-check/prompt.md). [Run record](../tests/linkedin-insight-tag-check/runs.md).

## Bottom line

From 21 Sep to 18 Oct 2026, the export shows zero demo bookings and the guide rule is attached to no ad set. The demo confirmation route does not send an event. Two rules also count the same contact form on W1 and W3.

## Page check

| Page | Insight Tag and collect request | Partner IDs | Finding |
|---|---|---|---|
| `/` | Tag loaded, 302 | 1234567 | L1 and L2 clear |
| `/product-tour` | No tag or request | - | L1 found |
| `/demo` | Initial load returned 302 | 1234567 | L8 found. The confirmation route sends no tracking call. |
| `/thank-you/guide` | Tag loaded, 302 | 1234567 | L1 and L2 clear |
| `/thank-you/contact` | Tag loaded, 302 | 1234567 and 7654321 | L2 and L7 found. Two snippets appear on the page. |

## Rules and reported results

| Rule | Match | Attached ad sets | Reported and expected | Finding |
|---|---|---|---|---|
| Demo booked | Page load, Exact on the demo confirmation URL | W1, W3 | W1: 0 vs 12 expected. W3: 0 vs 4 expected. | L4 clear. L3 likely if a real visit adds URL parameters. L8 found. |
| Guide download | Page load, Contains `/thank-you/guide` | None | W2: 30 expected. No rule row in the export. The request reports zero account-wide. | L4 found |
| Contact form (page) | Page load, Contains `/thank-you` | W1, W2, W3 | 9, 4, and 6 | L6 found. The match can include other thank-you pages. |
| Contact form (event) | Event-specific, ID 5550001 | W1, W3 | 9 and 6 | L6 found. The same contact action can trigger both rules. |

Each ad set’s spend is counted once. W1 spent 1,440 USD at a 120 USD target, and W3 spent 480 USD at the same target. If the target rates held, the chance of zero would be about 0.0006% and 1.8%, respectively. W2 spent 900 USD at a 30 USD target.

## Fixes to try

1. **Guide download.** In Campaign Manager’s conversion settings, attach the guide rule to W2. Then complete a guide download from a real ad click.
2. **Demo booked.** On successful booking, send one event for the demo rule. If you keep the page-load rule, check the actual URL and collect request on the confirmation route, including any query parameters.
3. **Contact form.** Keep one rule for the action or narrow the page match to the contact-only path. W1 reports 18 versus 9 in your form tool. W3 reports 12 versus 6. W2 reports 4 versus 0 and has no event rule attached, so check which URLs matched before assigning a cause.
4. **Tag coverage.** Add the account’s tag to `/product-tour` and inspect the second snippet on `/thank-you/contact`. Confirm ownership before removing it.

Confirm fixes from a real ad click and allow up to 24 hours for LinkedIn status to update. The files do not show whether anyone already ran that test or whether consent settings block other visitors. [LinkedIn tag troubleshooting](https://www.linkedin.com/help/lms/answer/a425696).

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=example_followup_linkedin_insight_tag_check), I could recheck conversion counts for W1, W2, and W3 after the fixes.
