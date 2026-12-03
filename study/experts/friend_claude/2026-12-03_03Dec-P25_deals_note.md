# 03Dec_P25: Bulk/block deals and insider trades export (Tickertape)

Pulled on 2026-12-03 from the connected Tickertape tool (`in_deals_read`, search mode). Web search was not needed: every row comes from the Tickertape feed and no figures were added by hand. This is raw data only, with no buy or sell advice.

## Files
| File | Rows | Contents |
|---|---|---|
| 03Dec_P25_deals.csv | 3,757 | Part A: 391 rows (8 stocks, 2023-01-01 to 2026-12-02). Part B: 3,366 rows (Nifty 100 + Midcap 150, 2025-01-01 to 2026-12-02) |
| 03Dec_P25_insider.csv | 178 | Part C: insider (PIT) trades for the 8 stocks, 2024-01-01 to 2026-12-02, one row per person per trade |

## Coverage
**Part A is complete.** Every row the feed holds for the 8 stocks was fetched, then filtered to dates on or after 2023-01-01.

| Symbol | Bulk/block rows | First date | Last date | Insider rows (2024+) |
|---|---|---|---|---|
| GCSL | 228 | 2023-01-12 | 2026-11-13 | 6 |
| SANSERA | 80 | 2023-06-22 | 2024-11-25 | 2 |
| WELCORP | 40 | 2024-01-25 | 2026-08-26 | 7 |
| AJANTPHARM | 21 | 2023-10-20 | 2026-06-09 | 39 |
| NAVINFLUOR | 9 | 2024-02-07 | 2025-05-14 | 17 |
| KARURVYSYA | 8 | 2023-12-12 | 2026-07-21 | 33 |
| SHYAMMETL | 3 | 2023-09-12 | 2023-09-22 | 59 |
| MAHABANK | 2 | 2025-07-03 | 2025-07-03 | 15 |

**Part B is complete, so nothing had to stop early.** The tool's index filter was used with the current constituents of Nifty 100 (`.NIFTY100`) and Nifty Midcap 150 (`.NIMI150`). One page of 5,000 rows per index, sorted newest first, reached back to late August 2024, so it covers all of 2025 onward. AJANTPHARM and MAHABANK are current Midcap 150 members. They appear only under Part A, which covers a longer period, so they are not listed twice.
- Nifty 100: 1,249 rows across 89 stocks
- Midcap 150: 2,117 rows across 104 stocks
- The other current members (about 55) have no bulk or block rows in the feed since 2025-01-01.
- Membership is the current list as of 2026-12-03, not the list at the time of each deal.

**Part C has raw rows with names.** The same feed carries PIT disclosures with the categories "Insider - Promoter", "Designated Person", "Director", "Employee" and so on. This made monthly totals unnecessary.

## Labels (in the `source` column)
- **REPORTED** applies to most rows. The figure is as published in the Tickertape feed and was not checked against the NSE or BSE filings.
- **UNSURE** applies to 334 rows:
  - 331 deal rows are exact duplicates in the feed: same symbol, date, client, side, quantity and price, but a different record ID. These are likely the same deal reported on both NSE and BSE, or a feed duplicate. Do not add them up without removing the duplicates first.
  - 3 insider rows have an average price far below the stock's usual deal price, which suggests face value, an ESOP or allotment, or an off-market transfer:
    - AJANTPHARM, 2024-08-07, ₹2 (two rows)
    - MAHABANK, 2025-12-03, "President of India" selling 461.6M shares at ₹10. The quantity matches a stake sale by the government, but the price is face value, not the sale price.
- **CONFIRMED** is used for no rows, because nothing was cross-checked against the exchange archives.

## Data gaps and caveats
1. **`exchange` is blank on every row.** The Tickertape feed does not say whether a deal was on NSE or BSE, and this is probably why identical rows appear twice.
2. **Bulk and block rows are not independent.** The same trade often appears once as "bulk" and once as "block" (for example, AJANTPHARM on 2026-06-09, where Ravi Agrawal Trust sold 34.5 lakh shares). Promoter sales also show up a third time in the insider file. Adding value_cr across rows will overstate volumes. For Part B the raw sum is about ₹9.3 lakh crore, which is not meaningful.
3. **January 2025 looks thin.** The feed has no bulk or block rows for these indices from 1 to 22 January 2025, and fewer insider rows than in nearby months. This is probably a gap in the feed, not a real lull.
4. **The tool's filters are buggy:**
   - Passing `endDate` returns 0 rows, and `startDate` is ignored.
   - Asking for several stocks in one call returns 0 rows.
   - The `categories` filter returns 0 rows.

   So the data was pulled without filters and filtered by date and category afterwards.
5. **The history goes back further than stated.** Rows go back to 2012 (for KARURVYSYA), not just 2015. Only the requested windows were exported.
6. **`pct_equity`** is Tickertape's `pctTransacted`, which appears to be a percentage of total shares (0.42 means 0.42%). It is blank where Tickertape has no value.
7. **SHYAMMETL employee "buys" at ₹221 and ₹326.06** (March 2025, January, June and November 2026) are well below the market price. They look like ESOP exercises rather than market purchases. They are labelled REPORTED, but treat them with care.
8. **Transcription:** the rows for SANSERA, SHYAMMETL, KARURVYSYA and MAHABANK were copied from tool output that came back as plain text. Every row passed a qty × avg_price ≈ value check, to within 1%. The rows for NAVINFLUOR, WELCORP, AJANTPHARM, GCSL and all of Part B were parsed by script directly from the saved tool output. A spot-check of copied against script-parsed rows for NAVINFLUOR and AJANTPHARM matched exactly.
9. `value_cr` is the value in rupees divided by 10,000,000, rounded to 4 decimal places. `avg_price` is in rupees.
