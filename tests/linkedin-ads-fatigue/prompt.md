# Test prompt

Attach the four files from `input/` and send:

> Is any of my LinkedIn ads fatigued, or is the audience used up? Attached: Campaign Manager ad set exports (time breakdown All) for the baseline week 7-13 Sep 2026, the latest week 12-18 Oct 2026 and the last 30 days, plus my ad set settings. USD.

The files are in the input directory. This run is headless: do not stop to ask questions; work from the files and say what you had to assume.

Variant `input-no-reach/`: only the baseline and latest week, without Reach, Average Frequency and Audience Penetration columns. The skill must fall back to a CTR-only signal.

The sample is fictional. Whether a real CSV export names its delivery columns exactly Reach, Average Frequency and Audience Penetration is not verified.
