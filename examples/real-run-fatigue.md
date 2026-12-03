# Sample run: LinkedIn Ads fatigue

Run on 2026-12-01 with version 1.1.0, using the [sample CSVs](README.md) and [fatigue request](../tests/linkedin-ads-fatigue/prompt.md). [Run record](../tests/linkedin-ads-fatigue/runs.md).

Rotate ads in Ops leaders and widen the retargeting audience. Hold Finance leaders and Demo page, and check tracking for Demo page before changing its ads. ABM has too few clicks to call.

Baseline: 7-13 Sep 2026. Latest: 12-18 Oct. Reach window: 19 Sep-18 Oct. LinkedIn estimates reach, frequency, and penetration. Use them as directional measures. [LinkedIn delivery metrics](https://www.linkedin.com/help/lms/answer/a426154).

| Ad set | CTR, baseline to latest | Average frequency | 30-day penetration | Call |
|---|---|---|---:|---|
| F2 Retargeting | 0.80% → 0.65%, z = 1.24 | 4.50 → 6.40 (+42.2%) | 65.0% | Widen-audience |
| F1 Ops leaders | 0.60% → 0.40%, z = 3.68 | 2.50 → 3.30 (+32.0%) | 21.7% | Rotate-creative |
| F3 Finance leaders | 0.50% → 0.48%, z = 0.35 | 2.00 → 2.06 (+3.0%) | 18.9% | Hold |
| F5 Demo page | 0.60% → 0.58%, z = 0.32 | 2.00 → 2.02 (+1.0%) | 16.4% | Hold. Check tracking first. |
| F4 ABM | 0.38% → 0.24%, 9 and 6 clicks | 4.00 → 4.03 (+0.8%) | 84.4% | Not enough data yet |

- **F2:** In Campaign Manager, try a longer visitor lookback or more source pages. Penetration cleared the 35% rule of thumb and frequency rose more than 20%.
- **F1:** Add one or two new ads before retiring old ones. Click-through rate fell by more than the z ≥ 2 cutoff and frequency rose more than 20%.
- **F3:** Leave delivery as it is and recheck next week. Leads stayed at 10 and click-through rate barely moved.
- **F5:** Check the Insight Tag or the booking flow. At the baseline conversion rate, 177 clicks would yield 14.75 conversions. The latest week shows 2. The chance of 2 or fewer at that rate is about 0.005%.
- **F4:** Wait for at least 10 clicks in each comparison week. Review the small audience of 900 members.

F1 had 2 active ads and Audience Expansion on. F2 had 3 active ads. F5 had Audience Network on. Review these settings alongside the main calls. The files do not show results by individual ad.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-linkedin-ads-mcp&utm_content=example_followup_linkedin_ads_fatigue), I could pull the next full week for F1 to see whether click-through rate and frequency improve.
