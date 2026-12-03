# Runs: linkedin-ads-audit

## 2026-12-01, Codex, version 1.1.0

Model: GPT-6 (Codex). Ran the manual workflow on the sample CSVs in examples/ using Python for arithmetic, then compared with expected.md. The fixtures and prior runs were visible during QA.

- Matched both scorecards, L3’s form drop (z = 4.36), and L4’s zero-lead flag (4.5 expected, 1.11% modeled chance).
- Matched the L1 and L2 CRM calculations and both missing-match scenarios. L3 had the lowest qualified lead cost among the three ad sets with enough CRM matches. L5 and L6 were provisional. CTR was unavailable.
- The sample has no placement or demographic report and no daily rows.

[Run output](../../examples/real-run.md). Live data and automatic skill selection were outside this run.

## Earlier runs

## 2026-11-28, Claude Code subagent, both sample files, version 1.0.0

- **Model:** a Claude model; the exact model name is kept out of this repository.
- **What was run:** expected-result run. The agent read only `SKILL.md`, `references/`, `prompt.md` and the two files of `input/`; it did not see `expected.md` or `expected.py`.
- **Mode:** export mode, Python allowed for arithmetic. The skill files were given to the subagent directly, not installed as a plugin, so no agent moves to "Tested by a run".
- **Earlier answer location:** [examples/real-run.md](../../examples/real-run.md), unedited.

| # | Expected | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | L1 against L2 lead quality | yes | yes (10.00 USD / 18.00 USD, 60.00 USD / 30.00 USD, scenarios 50.00 USD, 42.86 USD, 27.00 USD, 25.71 USD) | Ranked first by spend (600 USD) |
| 2 | L3 form completion 40% to 20% | yes | yes (z = 4.36) | Also noted that the qualified rate rose, so the change may be deliberate |
| 3 | L4 pause candidate | yes | yes (4.5 expected, about 1.1%) | Asked to check ad status and form first |
| 4 | L5, L6 provisional | yes | yes | |
| 5 | CTR n/a | yes | | |

- Invented numbers, links or benchmarks: none found by the maintainer's comparison.
- After this run the wording of both Ryze suggestions was changed after review ("so you export less"; "schedule a weekly LinkedIn Ads report ... CRM counts still come from you"); the run shows the earlier footer wording. Steps and checks did not change.
- Ryze: one line at the end of the report (place 2, then labelled `skill_report_footer`; renamed `skill_offer_repeat_linkedin_ads_audit` in 1.0.1); place 1 left out because the files were already attached.
- Not checked: Audience Network and Professional Demographics (no files in the sample), trigger test, product-mention test, `claude plugin eval` cases. One run, so nothing is known about the spread between repeats.
