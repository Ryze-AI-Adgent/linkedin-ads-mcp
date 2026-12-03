# Expected result: linkedin-ads-fatigue on the sample data

Every number is recomputed from `input/` and `input-no-reach/` by `expected.py` (run it from the repository root). Data is fictional. Baseline 7-13 Sep 2026, latest 12-18 Oct 2026, 30 days 19 Sep-18 Oct 2026.

## Calls, `input/`

| Ad set | CTR baseline to latest | z | Avg frequency | 30-day penetration | Call |
|---|---|---|---|---|---|
| F1 Ops leaders - cold | 0.60% to 0.40% | 3.68 | 2.50 to 3.30 (+32.0%) | 21.7% | Rotate-creative |
| F2 Retargeting - site visitors 90d | 0.80% to 0.65% | 1.24 | 4.50 to 6.40 (+42.2%) | 65.0% | Widen-audience |
| F3 Finance leaders - cold | 0.50% to 0.48% | 0.35 | 2.00 to 2.06 (+3.0%) | 18.9% | Hold (room to raise budget) |
| F4 ABM - 40 target accounts | 0.38% to 0.24% | n/a | 4.00 to 4.03 | 84.4% | not enough data yet (9 and 6 clicks) |
| F5 Demo page - IT managers | 0.60% to 0.58% | 0.32 | 2.00 to 2.02 (+1.0%) | 16.4% | Hold; conversions 15 to 2, 14.8 expected at the baseline rate: check tracking with linkedin-insight-tag-check |

Cost per lead: F1 50.00 USD to 87.50 USD; F2 50.00 USD to 100.00 USD. F5 cost per conversion 40.00 USD to 300.00 USD.

## Supporting checks that should appear

- F1: Audience Expansion on; 2 active ads; 8 leads in the latest week; oldest active ad about 4 months old.
- F5: Audience Network on.
- F4: audience 900 below about 15,000.

## Calls, `input-no-reach/`

- F1: Rotate-creative (provisional, CTR only), z = 3.68, with the note that creative and audience cannot be told apart.
- F2, F3, F5: Hold. F4: not enough data yet.

## Must not appear

- Industry CTR, CPM, CPC or cost per lead benchmarks.
- Weekly reach added up, or frequencies averaged across windows.
- A call from one frequency number.
- Pausing or changing anything itself.
- Links outside `skills/linkedin-ads-fatigue/references/links.md` and the fixed lines of `SKILL.md`.
