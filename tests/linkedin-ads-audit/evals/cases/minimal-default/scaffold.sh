#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold`: only the Campaign Manager export, no CRM counts.
# Not verified: that the harness runs this script with its own location reachable via $0.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src"/campaign-manager-ad-sets.csv input/
