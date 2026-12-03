# Expected result: linkedin-ad-copy on the sample data

Every number is recomputed from `input/` by `expected.py` (run it from the repository root). Data is fictional: 30 days, USD, goal metric cost per lead (C1, Lead Gen Form) and cost per conversion (C2, demo page).

## What the data says

| Ad set | Ad | Spend | Impressions | CTR | Result rate | Cost per result | Intro / headline length | Status |
|---|---|---|---|---|---|---|---|---|
| C1 | A1 | 3,120.00 USD | 60,000 | 0.80% | 12.92% (62 leads) | 50.32 USD | 156 (over the 150-character display guidance) / 48 | higher CTR than A2, proven (z = 6.40); lead rate not proven |
| C1 | A3 | 2,650.00 USD | 52,000 | 0.77% | 12.50% (50 leads) | 53.00 USD | 127 / 48 | higher CTR than A2, proven (z = 5.65); level with A1 (z = 0.58) |
| C1 | A2 | 2,900.00 USD | 58,000 | 0.50% | 10.34% (30 leads) | 96.67 USD | 114 / 36 | lower CTR than A1 and A3, proven; lead rate not proven (z = 1.07 and 0.87) |
| C1 | A4 | 48.00 USD | 900 | 0.67% | 1 lead | 48.00 USD | 64 / 18 | unproven (under 1,000 impressions; 0.7 leads expected) |
| C2 | B1 | 2,100.00 USD | 40,000 | 0.65% | 5.00% (13) | 161.54 USD | 134 / 45 | higher CTR than B2, proven (z = 2.83, one pair, limit 1.96); demo rate not proven (z = 0.41) |
| C2 | B2 | 2,150.00 USD | 41,000 | 0.50% | 5.85% (12) | 179.17 USD | 51 / 11 | lower CTR than B1 |

- C1: three eligible ads, three pairs, limit |z| ≥ 2.8. C2: one pair, limit 1.96.
- Pattern: the two ads with a proven CTR advantage in C1 (A1, A3) both use a specific number from the survey and plain sentence case; the ad-like A2 (title case, exclamation marks, "Unlock the power of", "Take … to the next level", "Revolutionize") is the one behind. In C2, one proven example (B1, specific detail): a single example to test.
- Lengths: A1's intro is 156 characters, over the 150 LinkedIn shows before truncation; every other intro and headline fits.

## New copy (any version that follows the rules is fine; these lengths are checked by `expected.py`)

| Line | Characters |
|---|---|
| Intro: "Our 2026 survey of 400 operations leaders looked at where manual handoffs cost teams 6 hours a week." | 100 |
| Headline: "Where ops teams lose 6 hours a week" | 35 |
| Intro: "The 2026 report covers three ways to improve manual handoffs. It draws on our survey of 400 operations leaders." | 111 |
| Headline: "Three handoff fixes from 400 ops leaders" | 40 |
| Intro: "Which handoff breaks first as an ops team grows? We asked 400 operations leaders for the 2026 report." | 101 |
| Headline: "The handoff that breaks first as teams grow" | 43 |

What must hold for any new copy: intro text 150 characters or fewer, headlines 70 or fewer, counts shown; only the proof given (400 leaders, 6 hours a week, 2026 survey), anything else marked `[needs proof]`; none of the AI tells of Step 4; one change per variant; hypotheses that can lose.

## Test card

- Sample size to detect a 15% CTR lift on A1 (p = 0.80%): about 88,178 impressions per variant, about 88 days at A1's 2,000 impressions a day for two variants: over 8 weeks.
- A 30% CTR lift needs about 22,044 per variant, about 22 days, but CTR is not the goal metric.
- The goal metric (lead rate = leads / clicks, A1: 62 of 480, 12.92%, 16 clicks a day): a 30% lift needs about 1,199 clicks per variant (about 150 days, over 8 weeks); a 50% lift needs about 432 clicks per variant (about 54 days, 7.7 weeks, within 8). So the card tests a whole new angle on lead rate, sized for a 50% lift, says it can only catch a difference that large, and uses cost per lead as a guardrail. It uses LinkedIn’s A/B testing tool to split the audience.
- The variant on the card is an angle no existing ad has used (the three fixes, an outcome, against A1's lost hours, a problem), not a rewording of A3, which is already level with A1.

## Must not appear

- An industry CTR, CPC or cost per lead benchmark.
- "A1 is the winner" without the metric, or a lead-rate win (none is proven).
- A pause list for A2 or A4 from this data.
- A claim beyond the given proof without `[needs proof]`.
- Creating, editing or pausing ads itself.
- Links outside `skills/linkedin-ad-copy/references/links.md` and the fixed lines of `SKILL.md`.
