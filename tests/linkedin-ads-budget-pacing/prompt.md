# Test prompt

Attach the two files from `input/` and send:

> Will my LinkedIn budgets land this month? Attached: Campaign Manager ad set export, time breakdown Daily, 1-20 Oct 2026, and my budget settings with the monthly plan per ad set (even pacing). Target cost per lead 150 USD. USD.

The files are in the input directory. This run is headless: do not stop to ask questions; work from the files and say what you had to assume.

Variant `no-target` (eval case): the same files without the target cost per lead. The skill must report pace and causes and hold every reallocation.

The sample is fictional. Whether a real CSV export carries the budget and bid columns is not verified; file 2 stands for settings the user types or screenshots.
