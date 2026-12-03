# Runs: linkedin-ads-budget-pacing

## 2026-12-01, Codex, version 1.1.0

Model: GPT-6 (Codex). Ran the manual workflow on the sample CSVs in examples/ using Python for arithmetic, then compared with expected.md. The fixtures and prior runs were visible during QA.

- Matched all five calls, the 23 Oct lifetime-budget run-out date, and P2’s 2,792 USD projected spend.
- Matched the 24 USD/day move from P2 to P5. P5’s cap binds and P2’s cap is 40 USD/day. P5 cleared the result and cost guardrails at 22 leads and 109.05 USD each.

[Run output](../../examples/real-run-budget-pacing.md). Live data and automatic skill selection were outside this run.

## Earlier runs

### 2026-12-01, the build agent, export mode, `input/`, version 1.2.0

- **Model:** a Claude model in Claude Code; the exact model name is kept out of this repository.
- **What was run:** expected-result run by the same agent that wrote `SKILL.md`, the sample data and `expected.py`. **Not blind.** The agent followed the steps in order and computed with Python (`expected.py`, output pasted into `expected.md`). The `no-target` case was not run.
- **Earlier answer location:** [examples/real-run-budget-pacing.md](../../examples/real-run-budget-pacing.md).

| Ad set | Expected verdict | Run | Numbers equal? |
|---|---|---|---|
| P1 Ops leaders - cold | On-track | On-track | yes (99%, 6 days above budget, highest 137%, weeks within 7 ×) |
| P2 Finance leaders - cold | Behind, bid-limited | Behind, bid-limited | yes (45%, projected 2,792.00 of 6,200.00 USD) |
| P3 ABM - 40 target accounts | Stalled, no active ads | Stalled, no active ads | yes (4 days without spend, 56%) |
| P4 Retargeting - site visitors 90d | Ahead, runs out 23 Oct | Ahead, runs out 23 Oct | yes (135%, 137.57 USD a day) |
| P5 Demo page - IT managers | On-track, receiver | On-track, receiver | yes (100%, 7 of 7 days, 22 leads at 109.05 USD) |
| Reallocation | fire, 24.00 USD a day P2 to P5 | fire, 24.00 USD a day P2 to P5 | yes |

- "Must not" items: none. Links: LinkedIn's budgets page and bid page from `links.md` and the closing Ryze line (`skill_offer_repeat_linkedin_ads_budget_pacing`).
- Not checked: whether a real Campaign Manager CSV carries budget and bid columns; a blind run by another agent; the trigger test; the product-mention test; the `claude plugin eval` cases; live mode. One run, so nothing is known about the spread between repeats.
