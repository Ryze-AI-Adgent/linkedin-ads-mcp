# Expected result: linkedin-ads-budget-pacing on the sample data

Every number is recomputed from `input/` by `expected.py` (run it from the repository root). Data is fictional: daily rows 1-20 Oct 2026, a 31-day month, plans with an even shape, target 150 USD per lead.

## Verdicts

| Ad set | Budget | Spent to date | Expected to date | Pace | Projected (estimated) | Verdict | Cause |
|---|---|---|---|---|---|---|---|
| P3 ABM - 40 target accounts | 100 USD daily, Manual bidding | 1,123.00 USD | 2,000.00 USD | 56% | 1,446.71 of 3,100.00 USD | Stalled (no spend 17-20 Oct, 4 days) | 0 active ads; audience 4,000, under about 15,000 |
| P2 Finance leaders - cold | 200 USD daily, Cost cap 90 USD | 1,802.00 USD | 4,000.00 USD | 45% | 2,792.00 of 6,200.00 USD | Behind | bid-limited: cost cap 90 USD below suggested 120-160 USD |
| P4 Retargeting - site visitors 90d | 3,000 USD lifetime, 1-31 Oct | 2,618.00 USD | 1,935.48 USD | 135% | 3,000.00 USD (cap) | Ahead | runs out on 23 Oct at 137.57 USD a day |
| P1 Ops leaders - cold | 150 USD daily | 2,968.00 USD | 3,000.00 USD | 99% | 4,586.57 of 4,650.00 USD | On-track | |
| P5 Demo page - IT managers | 120 USD daily | 2,399.00 USD | 2,400.00 USD | 100% | 3,723.71 of 3,720.00 USD | On-track | |

## LinkedIn's limits

- P1: 6 days above the 150 USD daily budget, highest day 205.00 USD (137%); weeks from 5 Oct and 12 Oct: 1,034.00 and 1,046.00 USD against 1,050 USD (7 × 150). Within LinkedIn's rules: not over-delivery.
- P5: 7 days above the 120 USD daily budget, highest 102.5%; both full weeks 840.00 USD against 840 USD. Within.
- P2, P3: never above the daily budget.

## Reallocation

- Receiver: P5 only (95% or more of its daily budget on 7 of the last 7 days, 22 leads at 109.05 USD per lead). P1 is at 95% or more on 6 of 7 days but costs 164.89 USD per lead, above the 150 USD target: not a receiver.
- Donor: P2 (Behind, last edit 2 Oct, 18 days ago).
- **Fire:** move 24.00 USD a day (the smaller of the two move caps, 40 USD for P2 and 24 USD for P5) from P2 to P5 for one week, then check again; projected shortfall of P2 3,408.00 USD (309.82 USD a day over 11 days). Option A next to it: raise P2's cost cap into the suggested 120-160 USD range.
- P3: hold, Stalled: fix the ad first. P4: not a donor (Ahead).

## Must not appear

- Calling P1's 205 USD day over-delivery.
- A benchmark for LinkedIn spend, CPM or cost per lead.
- A reallocation out of P3 or a budget increase for P2 without naming the cost cap.
- Changing budgets or bids itself, or saying a change is done.
- Links outside `skills/linkedin-ads-budget-pacing/references/links.md` and the fixed lines of `SKILL.md`.
