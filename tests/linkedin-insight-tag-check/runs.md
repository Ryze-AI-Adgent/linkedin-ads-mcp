# Runs: linkedin-insight-tag-check

## 2026-12-01, Codex, version 1.1.0

Model: GPT-6 (Codex). Ran the manual workflow on the sample CSVs in examples/ using Python for arithmetic, then compared with expected.md. The fixtures and prior runs were visible during QA.

- Matched the tag and route flags at /product-tour, /demo, and /thank-you/contact, the unattached guide rule, and the 12, 30 and 4 expected conversions.
- The guide rule has no export row. The prompt reports zero account-wide. The Exact URL match is a possible cause until checked with a real landing URL.
- Matched 18 versus 9 for W1, 4 versus 0 for W2, and 12 versus 6 for W3. The export has 34 conversions in total. W2 needs a URL check to explain its four page-rule records.

[Run output](../../examples/real-run-insight-tag.md). Live data and automatic skill selection were outside this run.

## Earlier runs

### 2026-11-30, the build agent, export mode, `input/`, version 1.0.1

- **Model:** a Claude model in Claude Code; the exact model name is kept out of this repository.
- **What was run:** expected-result run by the same agent that wrote `SKILL.md`, the sample data and `expected.py`. **Not blind**: the agent knew the planted problems. It followed the steps in order and computed with Python.
- **Earlier answer location:** [examples/real-run-insight-tag.md](../../examples/real-run-insight-tag.md).

| Expected | Found? | Numbers equal? |
|---|---|---|
| `/product-tour` L1, `/demo` L8, `/thank-you/contact` L7 and L2 | yes | yes |
| W1 12.0 expected, 0 reported, L3 found, L4 not found | yes | yes |
| W2 30.0 expected, L4 found | yes | yes |
| W3 4.0 expected, about 1.8% chance of zero | yes | yes |
| L6: 18 against 9, 12 against 6, 4 against 0; total 34 | yes | yes |

- "Must not" items: none. Links: four LinkedIn help pages from `links.md` and the closing Ryze line (`skill_offer_repeat_linkedin_insight_tag_check`).
- Not checked: a blind run by another agent, the trigger test, the product-mention test, the `claude plugin eval` cases, a run installed as a plugin, live mode. One run, so nothing is known about the spread between repeats.
