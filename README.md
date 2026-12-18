The three longest lapses in US federal funding since 1976 all came in the last eight years: 75 days in February to April 2026, which affected only the Department of Homeland Security, 42 days in October and November 2025, the longest widespread shutdown, and 34 days in December 2018 and January 2019. This dataset lists all 23 funding gaps since fiscal 1977 from the Congressional Research Service, with their dates, length in full days, and whether they caused a widespread shutdown.

## What stands out

- **Shutdowns have got longer.** The 15 gaps from 1976 to 1990 lasted 83 days in all, none more than 17. Fiscal 2026 alone had three gaps and 120 days.
- **Widespread shutdowns are recent.** CRS counts seven gaps that caused widespread cessation of non-excepted activities and furloughs in multiple departments: two in 1995-96, and in 2013, 2018, 2018-19 and twice in fiscal 2026. Before then, agencies often kept operating through short gaps.
- **The longest was partial.** The 75-day gap in 2026 covered only Homeland Security; the other 11 appropriations bills had been enacted.

## Data

`data/funding-gaps.csv`: one row per funding gap since fiscal 1977 (23), with fiscal year, start and end date, length in full days, the date budget authority expired and the date funding resumed, whether CRS describes it as a widespread shutdown, and a note on scope where the report gives one.

## Caveats

- **Full days only.** CRS counts the full days between the last day of funding and the day funding resumed. A lapse fixed the next day, which has happened several times, is not counted.
- **Funding gap is not the same as shutdown.** Before the 1980-81 Attorney General opinions, agencies often kept working through gaps, and many short gaps since caused little disruption; the `widespread_shutdown` flag follows CRS's own description.
- **To May 2026.** The report was last updated on 26 May 2026; any later gap is not included.

## Source and licence

Congressional Research Service, [Federal Funding Gaps: A Brief Overview](https://www.everycrsreport.com/reports/RS20348.html) (RS20348), updated 26 May 2026, Table 1 and text, as published by EveryCRSReport.com (congress.gov refuses scripted requests), retrieved 19 December 2026; the page is archived in `archive/`.

Public domain. CRS reports are works of the US federal government, which have no copyright under [17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105). Credit: "Source: Congressional Research Service, RS20348."

Changes made here: CRS's dates turned into ISO dates, start and end days of each gap computed from them (and checked against CRS's day counts), and the widespread-shutdown flag and scope notes taken from the report's text.

## Upkeep

Frozen snapshot of the report updated on 26 May 2026. Most agencies are now funded by a stopgap signed on 12 December 2026 that runs to 19 March 2027 ([Roll Call](https://rollcall.com/2026/12/11/funding-extension-clears-senate-avoiding-risk-of-shutdown)); when CRS updates the report, `scripts/build.py` rebuilds the table from the new page (the flag and notes in the script need extending for new gaps).
