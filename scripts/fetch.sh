#!/bin/sh
# Download the sources into archive/ (all US federal works).
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
get() { curl -fsSL -A "$ua" "$1" -o "archive/$2"; }
# DHS Yearbook of Immigration Statistics FY2023, enforcement tables (Table 39: repatriations 1892-2023)
get https://ohss.dhs.gov/system/files/2026-08/2026_0806_ohss_yearbook_enforcement_fy2023.xlsx yearbook-enforcement-fy2023.xlsx
# OHSS Key Homeland Security Metrics, repatriations (monthly Oct 2009 - Nov 2024; last edition published)
get "https://ohss.dhs.gov/sites/default/files/2025-01/KHSM%20Repatriations%20fy25m11.xlsx" khsm-repatriations-fy25m11.xlsx
# ICE detention statistics (ICE removals by fiscal year)
for f in FY22-detentionStats FY23_detentionStats FY24_detentionStats FY25_detentionStats09242025 FY26_detentionStats07202026; do
  get "https://www.ice.gov/doclib/detention/$f.xlsx" "$f.xlsx"
done
