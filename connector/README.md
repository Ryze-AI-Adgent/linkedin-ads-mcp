# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. It contains no skill and no code: only the server address.

Ryze AI connects Claude by MCP to LinkedIn Ads, Google Ads, Meta Ads, Microsoft Ads, TikTok Ads, Reddit Ads, Google Analytics 4, Google Search Console, Google Business Profile and Shopify. Through the connector, your agent reads the platforms you connected in Ryze when you ask. For LinkedIn Ads, that includes campaign results and available Lead Gen Form metrics. You connect LinkedIn Ads in Ryze once. The tools you see are the ones for the platforms you connected.


## Install

Inside Claude Code, after adding this repository's marketplace:

```
/plugin install ryze-connector@linkedin-ads-mcp
```

Claude.ai and Claude Desktop use a custom connector instead (Settings > Connectors > Add custom connector, same URL); the steps are in the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=connector_readme_claude). For your own agent or scripts, create an API key in Ryze (Workspace Settings > Profile > API keys) and send it as `Authorization: Bearer rk_live_...`.

Start a new chat after connecting. If you connect another platform in Ryze later, remove the connector, add it again and start a new chat, so the new tools show up.

## Permissions

Ryze splits its tools into read-only tools, which change nothing in your accounts, and write or delete tools, which can change live campaigns. The five LinkedIn Ads skills in this repository change nothing on their own: they only read, and every change is written out for you to make in Campaign Manager, on your site or in Tag Manager. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=connector_readme_permissions)). Disconnect Ryze in Claude to remove its access through that connector.

To remove the plugin: `/plugin uninstall ryze-connector@linkedin-ads-mcp`.
