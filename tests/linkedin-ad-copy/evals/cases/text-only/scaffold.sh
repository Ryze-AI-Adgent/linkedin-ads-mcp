#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold` (pattern from trailofbits/skills code-improver evals).
# Writes only the ad text of ad set C1 into the temporary workspace: no numbers, so the skill must
# skip the tests and still check lengths and write variants.
# Not verified: that the harness runs this script with the workspace as the current directory.
set -euo pipefail
mkdir -p input
cat > input/ad-text.csv <<'CSV'
Ad Set ID,Ad ID,Introductory Text,Headline
C1,A1,"Most ops teams lose 6 hours a week to manual handoffs. Our 2026 survey of 400 operations leaders shows where those hours go and the three fixes that worked.",Where ops teams lose 6 hours a week: 2026 report
C1,A2,Unlock the power of automation! Take your operations to the next level with our all-in-one platform. Download now!,Revolutionize Your Operations Today!
CSV
