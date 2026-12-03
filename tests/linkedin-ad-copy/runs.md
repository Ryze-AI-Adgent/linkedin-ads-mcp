# Runs: linkedin-ad-copy

## 2026-12-01, Codex, version 1.1.0

Model: GPT-6 (Codex). Ran the manual workflow on the sample CSVs in examples/ using Python for arithmetic, then compared with expected.md. The fixtures and prior runs were visible during QA.

- Matched the CTR and result-rate comparisons, the 900-impression A4 hold, and the 156-character A1 intro.
- Retested the sample size with rounding up: 432 clicks per arm to detect a 50% lift on A1’s 12.92% lead rate. Used a split-audience test and carried cost per lead as a guardrail.
- Counted all new copy. Intros are 100, 111, and 101 characters. Headlines are 35, 40, and 43.

[Run output](../../examples/real-run-ad-copy.md). Live data and automatic skill selection were outside this run.

## Earlier runs

### 2026-12-01, the build agent, export mode, `input/`, version 1.2.0

- **Model:** a Claude model in Claude Code; the exact model name is kept out of this repository.
- **What was run:** expected-result run by the same agent that wrote `SKILL.md`, the sample data and `expected.py`. **Not blind.** The agent followed the steps in order and computed the tests and character counts with Python (`expected.py`). The `text-only` case was not run.
- **Earlier answer location:** [examples/real-run-ad-copy.md](../../examples/real-run-ad-copy.md).

| Item | Expected | Run | Numbers equal? |
|---|---|---|---|
| C1 CTR, A1 vs A2 / A3 vs A2 / A1 vs A3 | proven / proven / no proven difference (limit 2.8) | same | yes (z = 6.40, 5.65, 0.58) |
| C1 lead rate | no proven difference | same | yes (z = 1.07, 0.18, 0.87) |
| A4 | unproven | unproven | yes (900 impressions) |
| C2 CTR, B1 vs B2 | proven (limit 1.96) | proven | yes (z = 2.83) |
| A1 intro length | 156, over 150 | 156, over 150 | yes |
| New copy lengths | intro ≤ 150, headline ≤ 70 | all within | yes (103, 35, 104, 51, 118, 39) |
| Test card | 30% CTR lift, about 22,044 per variant (first run); after review: lead rate, 50% lift, about 431 clicks per variant | same | yes |

- "Must not" items: none. The customer result in the third angle is marked `[needs proof]`. Links: LinkedIn's single image ad specs from `links.md` and the closing Ryze line (`skill_offer_repeat_linkedin_ad_copy`).
- Not checked: whether a real Ad performance CSV carries the ad text; a blind run by another agent; the trigger test; the product-mention test; the `claude plugin eval` cases; live mode. One run, so nothing is known about the spread between repeats.
