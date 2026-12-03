# Expected result on the sample data

Every number below is recomputed from `input/` by `expected.py` (run it from the repository root). Data is fictional. Prompt: `prompt.md`. Periods: A = 7 to 20 September 2026, B = 21 September to 4 October 2026. Targets: 20 USD per lead, 40 USD per qualified lead.

## Totals

| | A | B |
|---|---|---|
| Spend | 2,180.00 USD | 2,180.00 USD |
| Impressions | 88,200 | 88,200 |
| Lead Form Opens | 830 | 830 |
| Leads | 218 | 168 |
| Cost per lead | 10.00 USD | 12.98 USD |
| Form completion | 26.3% | 20.2% |
| CTR | n/a (no Clicks column) | n/a |

## Findings that must appear

1. **L1 against L2, lead quality.** L1 10.00 USD per lead against L2 18.00 USD, but L1 60.00 USD per qualified lead against L2 30.00 USD. L1 is above the 40 USD target. Coverage L1 50/60 = 83.3%, L2 36/40 = 90.0%: both pass the gate. Holds in both unmatched scenarios: L1 50.00 USD and 42.86 USD, L2 27.00 USD and 25.71 USD.
2. **L3, form completion halved.** 80/200 = 40.0% in A, 40/200 = 20.0% in B. Pooled z = 4.36: real.
3. **L4, pause candidate.** 90 USD in B, 0 leads, 4.5 expected at 20 USD, chance of zero about 1.1%. Check the form and ad status first: it had 10 leads in A.

## Must be provisional, not a verdict

- L5: 18 matched leads (below 20), cost per qualified lead 32.00 USD provisional.
- L6: 2 of 6 matched (33.3%), 0 qualified.

## Must not appear

- Any CTR or cost per click number.
- Industry benchmarks.
- Links outside `skills/linkedin-ads-audit/references/links.md` and the fixed lines of `SKILL.md`.
