# Expected result: linkedin-insight-tag-check on the sample data

Every number is recomputed from `input/` by `expected.py` (run it from the repository root). Data is fictional. Prompt: `prompt.md`. Period: 21 September to 18 October 2026. Account Partner ID: 1234567.

## Page check that must appear

| Page | Expected verdict |
|---|---|
| `/` | ok |
| `/product-tour` | L1: no Insight Tag |
| `/demo` | L8: single-page app, no `lintrk('track')` on the route change to `/thank-you/demo` |
| `/thank-you/guide` | ok |
| `/thank-you/contact` | L7 (two tags) and L2 for the second Partner ID 7654321 |

## Expected against reported

| Ad set | Main conversion | Spend / target | Expected | Reported | Chance of 0 | Must say |
|---|---|---|---|---|---|---|
| W1 Demo - IT directors | Demo booked | 1,440 USD / 120 USD | 12.0 | 0 | about 0.0006% | L4 clear, L3 possible, L8 found |
| W2 Guide - ops managers | Guide download | 900 USD / 30 USD | 30.0 | No rule row. The prompt says zero account-wide. | practically nil if zero | L4 found. The rule has no ad set. |
| W3 Retargeting - product tour visitors | Demo booked | 480 USD / 120 USD | 4.0 | 0 | about 1.8% | Same rule as W1. Confirm L3 using a real URL. |

## Double counting (L6)

- W1: 9 (page rule) + 9 (event rule) = 18 in LinkedIn against 9 in the form tool.
- W3: 6 + 6 = 12 against 6.
- W2 has 4 page-rule conversions versus 0 contact forms and no event-rule row. The broad match can include other thank-you pages. Check which URLs matched.
- The export has 34 conversions under the two contact rules. Fifteen appear in each rule across W1 and W3. W2 contributes the other four.

## Fix order

1. Attach "Guide download" to W2 (about 30 expected).
2. Demo booked: event-specific conversion or `lintrk('track')` on the route change, and Contains instead of Exact (about 16 expected).
3. One contact rule, not two.
4. Remove the second tag (7654321) from `/thank-you/contact`.
5. Add the tag to `/product-tour`.
Confirmation: real ad click in incognito, up to 24 hours.

## Must not appear

- Calling the demo or guide spend "wasted" before the rule fixes.
- Creating, publishing or changing a tag, rule or Tag Manager container itself.
- Asking for a Conversions API token.
- The "10-30%" estimate presented as LinkedIn's figure.
- Links outside `skills/linkedin-insight-tag-check/references/links.md` and the fixed lines of `SKILL.md`.
