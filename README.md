Is Donald Trump deporting more people than his predecessors? This dataset gives the official counts behind that argument: how many times the US government sent someone out of the country each fiscal year since 1892, split into formal removals, returns without a removal order and Title 42 expulsions, monthly from October 2009 to November 2024, and ICE's own removal counts to July 2026.

## What stands out

- **Formal deportations peaked under Obama, in a record that runs to 2024.** Removals, departures under a court or immigration order, reached 432,000 in fiscal 2013. Fiscal 2009 to 2016 saw about 3.1 million removals, or 380,000 a year; fiscal 2017 to 2020 about 1.2 million, or 300,000 a year.
- **For most of the past century, most people left without an order.** Every year from 1942 to 2010, and again from 2021 to 2024, more people were returned than formally removed. Returns peaked at 1.7 million in 2000, against 190,000 removals.
- **The pandemic brought a third kind.** Title 42 expulsions on public-health grounds sent out 1.1 million people in each of fiscal 2021 and 2022, more than removals and returns together.
- **Since the DHS count stopped, there is only ICE's.** ICE reported 356,000 removals in fiscal 2026 up to 11 July, against 320,000 for nearly all of fiscal 2025 and 271,000 in fiscal 2024. Part of the rise is changes in counting: from May 2023 ICE includes expedited removals the Border Patrol hands over for ICE flights, from fiscal 2025 expedited removals and voluntary returns handed to it without detention, and from March 2025 Title 50 expulsions. ICE's figures cover only cases ICE carries out and include voluntary returns and expulsions as well as removals under an order, so they are not comparable with the DHS-wide totals.

## Data

- `data/repatriations-by-year.csv`: one row per fiscal year, 1892 to 2024: administrative and enforcement returns, removals, Title 42 expulsions and totals.
- `data/repatriations-by-month.csv`: the same by month, October 2009 to November 2024.
- `data/ice-removals-by-year.csv`: ICE removals for fiscal 2022 to 2026, with the date each count runs to.

A fiscal year runs from October to September (July to June before 1977; fiscal 1976 has 15 months). DHS's repatriation figures are rounded to the nearest ten, so totals may not equal the sum of their parts; ICE's counts are exact.

## Method and caveats

Fiscal years 1892 to 2023 come from Table 39 of the DHS Yearbook of Immigration Statistics 2023, and fiscal 2024 and the monthly figures from the Office of Homeland Security Statistics' Key Homeland Security Metrics, a second DHS series whose figures for overlapping years differ: by up to 3% in recent years (fiscal 2023 removals are 183,360 in the Yearbook and 177,540 in the metrics) and by 13% in fiscal 2010, so the fiscal 2024 row may change when the Yearbook reaches it. DHS stopped publishing these metrics after the November 2024 edition, and the Yearbook's enforcement tables have not yet reached fiscal 2024, so these series have no DHS-wide count for the second Trump administration. Since then the only official count of removals we found is in ICE's detention statistics; in December 2026 the latest was from July. It covers ICE alone, including people the Border Patrol hands to ICE but not those the Border Patrol or port officers send back themselves. Customs and Border Protection publishes [monthly figures](https://www.cbp.gov/newsroom/stats/custody-and-transfer-statistics) on how it processes people at the south-west border, but says these don't necessarily reflect final removals. A person sent out twice in a year counts twice. Returns are not recorded before 1927, and until 2008 all returns are counted as enforcement returns.

## Source and licence

DHS Office of Homeland Security Statistics, [Yearbook of Immigration Statistics 2023, enforcement tables](https://ohss.dhs.gov/system/files/2026-08/2026_0806_ohss_yearbook_enforcement_fy2023.xlsx) and [Key Homeland Security Metrics: Repatriations](https://ohss.dhs.gov/khsm/dhs-repatriations); US Immigration and Customs Enforcement, [detention statistics](https://www.ice.gov/detain/detention-management). Retrieved 18 December 2026 and archived in `archive/`. Works of the US federal government, in the public domain in the United States (17 U.S.C. 105).

## Upkeep

Frozen snapshot of 18 December 2026. `scripts/fetch.sh` downloads the sources and `scripts/build.py` (Python with openpyxl) rebuilds the CSVs. New Yearbook tables or ICE releases need a new snapshot.
