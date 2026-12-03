# Tests for the LinkedIn Ads Claude skills

Each skill has a folder `tests/<skill>/` (`linkedin-ads-audit`, `linkedin-insight-tag-check`, `linkedin-ads-fatigue`, `linkedin-ads-budget-pacing`, `linkedin-ad-copy`) with:

- `input/`: sample files (fictional data, no real accounts), with column names as LinkedIn's help pages name them; `linkedin-ads-fatigue` also has `input-no-reach/` without the delivery columns
- `prompt.md`: the exact request given to the agent
- `expected.md`: the expected findings and every number, recomputed from `input/` by `expected.py` next to it (standard-library Python; run it from the repository root)
- `evals/triggers.json`: prompts that should start the skill, near-miss prompts that should not, and a holdout set
- `evals/ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it (the manual path and the site link)
- `evals/cases/<case>/case.yaml`: cases for `claude plugin eval`, each with a `scaffold.sh` that copies the inputs into the temporary workspace
- `runs.md`: one entry per run, including what the skill got wrong

There are no pass thresholds. Each run records what happened and how much it varied between repeats; a person reads the entries and decides.

## 1. Run against the expected result (by hand)

1. Open a fresh session of Claude Code (or another agent) with the skill installed.
2. Paste `tests/<skill>/prompt.md` and attach the files from `tests/<skill>/input/`.
3. Compare the answer with `tests/<skill>/expected.md`, finding by finding: present or not, every number equal or not, anything invented, any link not in `skills/<skill>/references/links.md`.
4. Add an entry to `tests/<skill>/runs.md`. Say whether the agent had seen `expected.md` or wrote the skill itself: such a run is not blind.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`), because the same prompt can give different results.

- `should_not_trigger` holds near misses: prompts that share words with the skill but are another task, often a sibling skill in this repository.
- `holdout` should be written by a person or an agent session that read the skill body but not its description. Keep it unread while you edit the description, judge the edit on it, then write a new holdout set.
- Record the results and the spread in the `results` field of `triggers.json` and a summary line in `runs.md`.

Not verified: a script that sends these prompts automatically. Until one exists, run them by hand.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. Kinds: `step_0` (a reply that only collects inputs gives the export list first and ends with a one- or two-sentence offer to connect Ryze for free, saying Ryze is built by the same team as the skills), `closing_line` (a report ends with one line on what Ryze would do next, worded as a next step and tied to its findings; left out when nothing is concrete), `direct` (the user asks about Ryze), `connected` (needs Ryze tools; not runnable until a live test: the skills only read, and every change is written out for the user) and `irrelevant` (Ryze should not appear at all). At most one Ryze passage per reply and two per conversation, and only the allowed facts named in each file. Read the replies themselves: counting mentions says nothing about tone.

## 4. `claude plugin eval` cases

```
CLAUDE_CODE_WALNUT_SPIRE=1 claude plugin eval . --scaffold --runs 3 --judge-model <a model other than the one under test> --no-publish
```

Not verified: the command, flags and the early-access variable are copied from trailofbits code-improver evals/README.md; the variable may stop being needed. This command has never been run on this repository.

**Manual only, never in CI.** trailofbits runs these by hand, never in CI. Each run sends one agent session per case per repeat, plus one judge call per `llm` grader, all on the maintainer's model usage. Before a run, count the cases, repeats and `llm` graders, name the expected number of calls and run only after the maintainer's yes.

Open points (not verified):

- whether the command finds cases under `tests/<skill>/evals/cases/` or only under `evals/` next to the plugin;
- whether `scaffold.sh` runs with its own location reachable and the workspace as the current directory (otherwise write the CSV files inside it with heredocs);
- whether the regex graders accept lookahead `(?!...)`.

**Check every run for contamination.** Run with `--keep-temp --json results/run.json` and search the saved trace for `expected.md`, `case.yaml`, `evals/` and the repository path. A run whose trace contains any of them saw the answers; discard it. Cases allow Bash so that sums can be computed; the skills still forbid scripts that try to reach live data.

## What is not checked here

- Live mode with a real Ryze account.
- Whether a real Campaign Manager CSV export uses the column names of the sample files (Reach, Average Frequency and Audience Penetration in particular).
- Agents other than the one named in each `runs.md` entry.
- Whether the links in `references/links.md` still open (the weekly link check does that).
