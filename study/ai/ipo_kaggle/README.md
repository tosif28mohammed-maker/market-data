# India Mainboard IPOs: 20 Years of Data

NSE/BSE **mainboard** IPOs from 2005 onward — issue structure, category-wise
subscription, listing-day prices, KPIs, market context and post-listing price
paths out to 24 months. Refreshed daily from a self-updating pipeline
(https://github.com/rohanbeingsocial/ipo-radar) that pulls Chittorgarh's IPO
archives, SEBI's Red-Herring Prospectus filings, and Yahoo Finance daily and
commits the results.

## Files

| File | What it is |
|---|---|
| `finalipodata.xlsx` | **The main table**, one row per IPO, newest first. **Sheet1**: 47 columns: dates, NIFTY 50 at listing (10:00 level, previous close, change, monthly mood), sector, cap, face value, offer / GMP / estimated price, listing-day open and close with gains, LTP and LTP gain, category subscription (QIB / bNII / sNII / Retail), net worth, EBITDA margin, ROE, ROCE, D/E, PAT margin, RoNW, P/B, shares offered per category, lot size, pre/post-issue EPS and P/E, and each category's % of the issue. **Cleaned**: listed IPOs, 36 modelling columns. **Sources**: which values were computed rather than published. **ReadMe**: column definitions. |
| `finalipodata.csv` | Sheet1 of the workbook as CSV. |
| `finalipodata_expanded_20yr.xlsx` | The joined dataset, one row per IPO. Sheets: **Expanded** (all columns), **Original** (source template), **ReadMe** (column dictionary). |
| `cg_issue.csv` | Issue structure: dates, price band, issue size, fresh/OFS split, ISIN, NSE/BSE codes. |
| `cg_subs.csv` | Final subscription multiples by category: QIB, bNII, sNII, Retail, Total. |
| `cg_listing.csv` | Listing-day open/high/low/close and listing gain vs offer price. |
| `ipo_outcomes.csv` | Post-listing outcomes from daily price paths: returns vs offer at 6m/12m/24m, drawdown bottom (depth and session), peak, sessions to each. Returns are anchored to the unadjusted day-1 close to neutralise split adjustments. |
| `cg_details.csv` | Per-IPO sector (Yahoo profile) and the reserved offer split: % QIB / % Retail / % NII, with anchor = 60% of the QIB portion. |
| `cg_gmp.csv` | Grey-market premium captured while an IPO was open, and the implied estimated listing price (offer + GMP). GMP is third-party and pre-listing only. |

Key columns are documented row-by-row in the workbook's **ReadMe** sheet.

## Sources & method

- **Chittorgarh.com** IPO archives (issue structure, subscription, listing-day prices).
- **SEBI** Red-Herring Prospectus filings (document-level features scored by the
  open-source pipeline in the repo above).
- **NSE** official NIFTY 50 history; **Dhan** 1-minute NIFTY 50 (10:00 level on
  listing day) and last traded prices; **ipowatch** grey-market premium.
- **Yahoo Finance** daily closes for post-listing paths; long-horizon coverage
  skews to survivors (delisted names drop out), so treat 24m columns accordingly.

## License

© 2026 Rohan Deogaonkar. This compilation (the selection, cleaning, joins and computed
columns such as post-listing outcomes, NIFTY context and category shares) is licensed under
**CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/): use it for anything, including
commercially, as long as you credit *Rohan Deogaonkar, "India Mainboard IPOs: 20 Years of
Data", Kaggle*. The licence covers this compilation only: the underlying facts and material
from the sources credited above stay with them, under their own terms.

## Disclaimer

Verify against primary sources before relying on any figure. **This dataset is for research
and education. It is not investment advice and not a recommendation.**

rohandeogaonkar/india-mainboard-ipos-20yr (Kaggle), CC BY 4.0 — attribution: Rohan Deogaonkar. Download 2026-12-23 rc 0
