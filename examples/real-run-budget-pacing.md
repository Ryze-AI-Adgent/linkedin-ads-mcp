# Sample run: LinkedIn Ads budget pacing

Run on 2026-12-01 with version 1.1.0, using the [sample CSVs](README.md) and [pacing request](../tests/linkedin-ads-budget-pacing/prompt.md). [Run record](../tests/linkedin-ads-budget-pacing/runs.md).

Through 20 Oct 2026, two ad sets are on track, one is behind, one has stalled, and one is ahead. Finance leaders is projected to leave 3,408 USD unspent. Retargeting could exhaust its lifetime budget on 23 Oct, eight days before the flight ends.

| Ad set | Budget | Spent | Expected by 20 Oct | Pace | Projected to 31 Oct | Call |
|---|---:|---:|---:|---:|---:|---|
| P3 ABM | 100 USD/day | 1,123.00 USD | 2,000.00 USD | 56% | 1,446.71 USD | Stalled. No spend for four days and no active ads. |
| P2 Finance leaders | 200 USD/day | 1,802.00 USD | 4,000.00 USD | 45% | 2,792.00 USD | Behind. The 90 USD cost cap is below the suggested 120-160 USD range. |
| P4 Retargeting | 3,000 USD lifetime | 2,618.00 USD | 1,935.48 USD | 135% | 3,000.00 USD | Ahead. At 137.57 USD/day, 382 USD remains, or just under three days. |
| P1 Ops leaders | 150 USD/day | 2,968.00 USD | 3,000.00 USD | 99% | 4,586.57 USD | On-track |
| P5 Demo page | 120 USD/day | 2,399.00 USD | 2,400.00 USD | 100% | 3,723.71 USD | On-track |

The expected column uses your even spending target. Projections use the average of the last seven complete days. P3’s projection will be too high if it stays stopped.

P1 spent above its daily budget on six days, peaking at 137%. Its two full weeks cost 1,034 and 1,046 USD against a 1,050 USD weekly limit. P5 exceeded its daily budget on seven days, peaking at 102.5%, with both full weeks at 840 USD. Both ad sets stayed within LinkedIn’s weekly limit. [LinkedIn budget rules](https://www.linkedin.com/help/linkedin/answer/a422101).

**Suggested changes in Campaign Manager**

1. For P3, check rejected or paused ads and restore delivery before moving budget. The 4,000-member audience also merits a review.
2. For P2, first consider testing the cost cap within LinkedIn’s suggested range. Its current cost per lead is 150.17 USD against your 150 USD target, so watch lead cost if you do.
3. If you prefer a budget move, P5 spent at least 95% of its daily budget on seven of seven days and delivered 22 leads at 109.05 USD each. Move 24 USD/day from P2 to P5 for seven days, then recheck. That is the smallest of P2’s 309.82 USD/day projected shortfall, P2’s 40 USD/day move cap, and P5’s 24 USD/day move cap. Set P2 to 176 USD/day and P5 to 144 USD/day. P2 was averaging 90 USD/day recently, so this shifts spending capacity and P5 may increase actual spend.
4. For P4, accept the early finish or review the lifetime budget if you want delivery through 31 Oct.

The files do not show whether P2 would stay near target after a bid change or whether P5 can use the full increase.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=example_followup_linkedin_ads_budget_pacing), I could check the next seven days of spend and lead cost for P2 and P5 after your change.
