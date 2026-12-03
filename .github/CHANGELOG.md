# Changelog

## 1.2.0

- Add a local main-conversion check for spend, known reporting, and rule attachment.
- Replace the README demo links with a reproducible offline first run on synthetic data.

## [1.1.0] - 2026-12-01

- Added LinkedIn Ads budget pacing and ad copy. Pacing projects spend and shows which budget moves fit the account's targets. Ad copy checks delivery and text length, then drafts copy and a test.
- Updated all five skills with a Ryze data table, an export path, and read-only follow-up checks. Each skill writes out changes for the user to make.
- Clarified CRM cohort dates in the audit, repeat spend in conversion reports, and signs of fatigue when reach or frequency is missing.
- Kept shared campaign budgets out of ad set transfers and applied the weekly cap to both sides of a transfer.
- Added Campaign Manager's split-audience A/B test to the copy workflow and clarified when a statistical comparison is usable.
- Shortened the README and rebuilt the comparison animation. Refreshed all five sample answers from the included CSVs.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `linkedin-ads-audit`: LinkedIn Ads audit for Claude from Campaign Manager exports: spend without leads, cost per lead, Lead Gen Form completion and cost per qualified lead from your CRM counts. Read only.
- `linkedin-insight-tag-check`: LinkedIn Insight Tag and conversion tracking check for Claude: why LinkedIn shows zero or doubled website conversions, in eight steps. Read only.
- `linkedin-ads-fatigue`: LinkedIn Ads creative fatigue and audience saturation check for Claude: Rotate-creative, Widen-audience or Hold per ad set. Read only.

### Added
- `linkedin-insight-tag-check`: walks the eight known causes of missing or doubled LinkedIn conversions (tag missing, wrong Partner ID, Exact URL rules, rules attached to no ad set, testing traps, overlapping rules, blocked or duplicate tags, single-page apps), with expected against reported conversions. Adapted from coreyhaines31/marketingskills (MIT); see NOTICE.
- `linkedin-ads-fatigue`: compares each ad set's latest full week with its first full week (click-through rate with a two-proportion check, average frequency, 30-day audience penetration) and gives one call per ad set. Method adapted from aaron-he-zhu/aaron-marketing-skills (Apache-2.0), LinkedIn rules of thumb from coreyhaines31/marketingskills (MIT); see NOTICE.
- Sample data, expected results with scripts, eval cases and recorded runs for both new skills; `NOTICE` with third-party credits.
- Plugin icon (`assets/icon.png`, made from the Ryze mark).

### Changed
- `linkedin-ads-audit`: title and description name LinkedIn Ads and Claude; check C adds a rule of thumb (1.5 times the target with at least 10 leads is "well above target"); check E hands a steady slide to `linkedin-ads-fatigue`; tracking questions go to `linkedin-insight-tag-check`; the live-mode step and the answer about Ryze are rewritten without unverified claims; Ryze links carry their own labels.
- `linkedin-ads-audit`: check E cut to one line (a jump on one date; a steady slide goes to `linkedin-ads-fatigue`); numbers for checks A, F and G, z ≥ 2 in check D, a 21-day default for lead age, "cheapest" compared only among ad sets with enough CRM matches (the 1.0.0 run missed the small L6 ad set), criteria for confidence and a 20% weekly limit for budget moves.
- `linkedin-ads-fatigue`: Widen-audience advice per audience type, a note for used-up audiences with flat frequency, audience size bands restated, a Poisson rule for "far fewer conversions".
- `linkedin-insight-tag-check`: a 20% margin before calling conversions too high.
- All three skills: titles end with "- Claude skill"; money in worked examples, sample answers and tests is written with the currency code after the number, as in "20 USD" (same numbers).
- The Claude Code plugin is now `linkedin-ads` (was `linkedin-ads-audit`) because it holds three skills: install with `/plugin install linkedin-ads@linkedin-ads-mcp`.
- LinkedIn help links were opened and dated in each `references/links.md`; the link to the conversion tracking skills points to the repository's current name.
- README rewritten to be shorter and plainer: title and first lines name the skills and the MCP connector; one install section for Claude Code and Claude.ai; the "skill alone vs skill + Ryze" animation sits above the comparison table, which now lists only real differences; short FAQ; "More from Ryze AI" without duplicates or old names.
- The validator's known-bad test repositories are written in CI by `.github/fixtures/make_fixtures.py` instead of being kept as 432 files.

### Removed
- Owner notes in Russian and the publishing checklist from `.github/`; images the README did not show; the eval case for a reply the skill no longer gives.

## [1.0.0] - 2026-11-28

Short description for the Claude.ai archive: Audits LinkedIn Ads from Campaign Manager exports, with cost per qualified lead from your CRM counts. Read only.

### Added
- The `linkedin-ads-audit` skill: where LinkedIn spend goes, ad sets that spend without leads (with the chance that zero is luck), cost per lead against your target, Lead Gen Form completion with a two-proportion check, Audience Network and Professional Demographics.
- Lead quality from CRM counts: match coverage first, cost per qualified lead per ad set, and two scenarios for leads the CRM could not match.
- Findings ranked by the spend they cover, with the exact step in Campaign Manager.
- Sample exports (fictional), the expected result and a script that recomputes every number in `tests/linkedin-ads-audit/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
