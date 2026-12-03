# LinkedIn Ads Claude skills 1.0.1

## Highlights
- Two new skills: `linkedin-insight-tag-check` finds why LinkedIn shows zero or doubled website conversions, and `linkedin-ads-fatigue` tells a tired ad from a used-up audience.
- `linkedin-ads-audit` now names LinkedIn Ads and Claude in its title and hands tracking and fatigue questions to the new skills.

## Fixes
- LinkedIn help links checked and dated; the conversion tracking link points to the repository's current name.
- Plugin icon added for Claude Code.

## Upgrade notes
- Claude Code plugin: the plugin is now called `linkedin-ads`. Run `/plugin marketplace update linkedin-ads-mcp`, then `/plugin uninstall linkedin-ads-audit@linkedin-ads-mcp` and `/plugin install linkedin-ads@linkedin-ads-mcp`.
- `npx skills`: run `npx skills update`.
- Gemini CLI: `gemini extensions update linkedin-ads-mcp`.
- Claude.ai: upload `linkedin-ads-audit.zip`, `linkedin-insight-tag-check.zip` and `linkedin-ads-fatigue.zip` attached to this release.

Full list of changes: [CHANGELOG.md](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-linkedin-ads-mcp/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=release_notes_1_0_1) and Claude reads your connected LinkedIn Ads itself, with no exports.
