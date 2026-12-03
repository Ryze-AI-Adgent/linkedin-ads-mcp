<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-linkedin-ads-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - LinkedIn Ads MCP and Claude Skills</h1>

<p align="center">Compare LinkedIn Campaign Manager reports with conversion rules and target costs to triage Insight Tag problems.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-linkedin-ads-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - LinkedIn Ads MCP and Claude Skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Review lead costs and Lead Gen Form completion | ✅ | ✅ |
| Inspect conversion evidence using exported reports | ✅ | ✅ |
| Draft edits or next steps for review | ✅ | ✅ |
| Pull performance from a connected LinkedIn Ads account | ❌ | ✅ |
| Read connected creative delivery without new exports | ❌ | ✅ |
| Read available LinkedIn Ads conversion metrics directly | ❌ | ✅ |

These skills review LinkedIn Ads and Insight Tag evidence from your files without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling delivery data from a connected LinkedIn Ads account.

## Quick start

Run the command below from the extracted v1.2.0 source package with Python 3.9 or later. It uses three sample files: a [campaign report](examples/data/insight-tag/conversions-by-ad-set.csv), [target costs](examples/data/insight-tag/targets-and-site-counts.csv), and [conversion rules](examples/data/insight-tag/conversion-rules.csv).

```bash
python -B skills/linkedin-insight-tag-check/scripts/main_conversion_check.py examples/data/insight-tag/conversions-by-ad-set.csv examples/data/insight-tag/targets-and-site-counts.csv examples/data/insight-tag/conversion-rules.csv
```

**Expected result.** At the target cost, W1 spent enough for 12.00 conversions and W3 for 4.00. Both reported zero. W2 spent enough for 30.00 conversions, but its main conversion row is missing (JSON `null`) and its rule is not attached.

Use an export for one account. The check compares Account ID when present and requires every row to carry the same ID. Without IDs, it uses Account Name, which cannot distinguish accounts that share a name. Use the report currency for targets. When several conversion rows repeat the same spend, the check counts it once per ad set. For diagnosis, use the [full example](examples/real-run-insight-tag.md), including the saved page check and known reporting lag.

**In Claude.** [Install](#install) the [linkedin-insight-tag-check skill](skills/linkedin-insight-tag-check/SKILL.md), attach the same files, and ask: “Check each ad set's main conversion against spend and the supplied target. Distinguish an explicit zero from an absent report row and check rule attachment. Use these files only.”

## Install

**Claude Code from an unpacked source ZIP.** In your terminal, run:

```bash
claude plugin marketplace add "/absolute/path/to/ryze-ai-agent-linkedin-ads-mcp" --scope user --json
claude plugin install linkedin-ads@linkedin-ads-mcp --scope user --json
claude plugin list --json
```

Use the full path to the folder containing `.claude-plugin/marketplace.json`. These commands were verified with Claude Code 2.1.333 on an unpacked v1.2.0 candidate.

**Claude Code from GitHub.** Run these commands at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-linkedin-ads-mcp
/plugin install linkedin-ads@linkedin-ads-mcp
```

**Claude.ai or Claude Desktop.** Zip a folder from `skills/`. Keep `<skill>/SKILL.md` inside the ZIP. Enable code execution, then open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill.

<details>
<summary>Update the skills</summary>

In Claude Code, run `/plugin marketplace update linkedin-ads-mcp`, then update the plugin in `/plugin`. For Claude.ai or Claude Desktop, upload the new ZIPs. See the [changelog](.github/CHANGELOG.md).

</details>

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [LinkedIn Ads audit](skills/linkedin-ads-audit/SKILL.md) | “Audit my LinkedIn Ads.” | Spend without leads, cost per lead, form completion, and lead quality with CRM counts |
| [LinkedIn Insight Tag check](skills/linkedin-insight-tag-check/SKILL.md) | “Why does LinkedIn show zero conversions?” | Eight checks for missing or duplicate conversions, with fixes to try |
| [LinkedIn Ads fatigue](skills/linkedin-ads-fatigue/SKILL.md) | “Should I rotate ads or widen the audience?” | A call for each ad set based on click-through rate, frequency, and reach |
| [LinkedIn Ads budget pacing](skills/linkedin-ads-budget-pacing/SKILL.md) | “Will my LinkedIn Ads spend hit its target this month?” | Projected spend, likely causes of underspend, and suggested budget moves |
| [LinkedIn ad copy](skills/linkedin-ad-copy/SKILL.md) | “Which of my LinkedIn ads work?” | Ad comparisons, text length checks, new copy, and a test outline |

## What to export

Use CSV reports from LinkedIn Campaign Manager. Keep the date ranges and currency visible. Send CRM counts without names or email addresses.

| Check | Start with |
|---|---|
| Audit | Ad set results for two periods, including Leads and Lead Form Opens |
| Insight Tag | Conversions by ad set, conversion rule settings, and a browser check of the pages |
| Fatigue | Ad set results for the first full week, latest full week, and last 30 days |
| Budget pacing | Daily ad set results and budget settings for the period you want to check |
| Ad copy | Ad results for the last 30 days and the intro text and headline for each ad |

## Files and hosted connector

Run the file examples without connecting an account. Each skill lists the other exports or screenshots it needs.

### Connect [Ryze AI](https://www.get-ryze.ai/)

The optional hosted MCP connector lets Claude work with accounts you authorize. The offline examples use files only. Before using a connected account, check the tools and permissions in your client.

In Claude Code, run `/plugin install ryze-connector@linkedin-ads-mcp`. In Claude.ai or Claude Desktop, add `https://connector.get-ryze.ai/mcp` as a custom connector under **Connectors**. Connect LinkedIn Ads in [Ryze](https://www.get-ryze.ai/) and start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=readme_connect_help).

## Trust

**You stay in control of changes.** The skills read your exports or the accounts you connect. They write out changes for you to make in Campaign Manager, on your site, or in Tag Manager. Set [Ryze](https://www.get-ryze.ai/) write and delete tools to **Needs approval** in Claude. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=readme_permissions).

Upload exports to Claude and leave out personal details. When you use [Ryze](https://www.get-ryze.ai/), the connector reads data from the ad account you authorize.

## Limits

Provide CRM counts to assess lead quality. For tracking checks, include a saved page check and the conversion rule settings. Treat reach and frequency as estimates, especially for small samples. See the [sample runs](tests/README.md) for examples.

## FAQ

<a name="what-is-the-linkedin-ads-mcp-connector-for-claude"></a>

<details>
<summary>What is the LinkedIn Ads MCP connector for Claude?</summary>

[Ryze](https://www.get-ryze.ai/) hosts an MCP server that gives Claude access to data from the LinkedIn Ads account you connect. The five skills can also analyze Campaign Manager exports in Claude.

</details>

<a name="why-does-linkedin-report-zero-conversions-when-people-convert"></a>

<details>
<summary>Why does LinkedIn report zero conversions when people convert?</summary>

Start by checking whether the Insight Tag loads on the right page, whether the conversion rule matches the URL, and whether the rule is attached to the right ad sets.

</details>

<a name="how-do-i-tell-if-a-linkedin-ad-is-fatigued"></a>

<details>
<summary>How do I tell if a LinkedIn ad is fatigued?</summary>

Compare the latest full week with the first comparable week. A meaningful drop in click-through rate alongside rising frequency can point to fatigue. The skill uses 30-day reach to check for audience saturation.

</details>

<a name="why-is-my-lowest-cost-linkedin-ad-set-bringing-expensive-qualified-leads"></a>

<details>
<summary>Why is my lowest-cost LinkedIn ad set bringing expensive qualified leads?</summary>

Campaign Manager counts form submissions. The audit matches form submissions to CRM counts by ad set. Once the sales team has had time to qualify the leads, the audit compares cost per lead with cost per qualified lead.

</details>

<a name="can-i-use-the-skills-without-connecting-an-ad-account"></a>

<details>
<summary>Can I use the skills without connecting an ad account?</summary>

Yes. Upload your Campaign Manager exports to Claude. The skill will ask for any other inputs it needs, such as a target or CRM counts.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/) builds and maintains these skills. Support the project by starring it, sharing it, or [using it with Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=readme_sponsor_connect).

## Contributing

If a result looks wrong, send a small sample export with account details removed. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - Meta Ads Claude Skills for Facebook and Instagram Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills): Meta Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for Facebook and Instagram audits, creative fatigue, overlap, and A/B tests.
- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for third-party credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
