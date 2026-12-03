# Runs: linkedin-ads-fatigue

## 2026-12-01, Codex, version 1.1.0

Model: GPT-6 (Codex). Ran the manual workflow on the sample CSVs in examples/ using Python for arithmetic, then compared with expected.md. The fixtures and prior runs were visible during QA.

- Matched all five calls. F1: Rotate-creative, z = 3.68, frequency up 32.0%. F2: Widen-audience, 65.0% penetration. F3: Hold. F4: 9 and 6 clicks, too few for a call.
- F5: Hold and check tracking. At the baseline rate, 14.75 conversions were expected and 2 were reported.

[Run output](../../examples/real-run-fatigue.md). Live data and automatic skill selection were outside this run.

## Earlier runs

### 2026-11-30, the build agent, export mode, `input/`, version 1.0.1

- **Model:** a Claude model in Claude Code; the exact model name is kept out of this repository.
- **What was run:** expected-result run by the same agent that wrote `SKILL.md`, the sample data and `expected.py`. **Not blind.** The agent followed the steps in order and computed with Python. The `input-no-reach/` variant was computed by `expected.py` only, not written up as an answer.
- **Earlier answer location:** [examples/real-run-fatigue.md](../../examples/real-run-fatigue.md).

| Ad set | Expected call | Run | Numbers equal? |
|---|---|---|---|
| F1 | Rotate-creative | Rotate-creative | yes (z = 3.68, +32.0%, 21.7%) |
| F2 | Widen-audience | Widen-audience | yes (+42.2%, 65.0%, z = 1.24) |
| F3 | Hold | Hold | yes |
| F4 | not enough data yet | not enough data yet | yes (9 and 6 clicks) |
| F5 | Hold, tracking first | Hold, tracking first | yes (14.8 expected, 2 reported) |

- "Must not" items: none. Links: LinkedIn's delivery-metrics page from `links.md` and the closing Ryze line (`skill_offer_repeat_linkedin_ads_fatigue`).
- Not checked: whether a real Campaign Manager CSV carries the Reach, Average Frequency and Audience Penetration columns under these names; a blind run by another agent; the trigger test; the product-mention test; the `claude plugin eval` cases; live mode. One run, so nothing is known about the spread between repeats.
