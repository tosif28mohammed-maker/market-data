# Kaggle G-SURV meta

## timontunes/nse-india-adjusted-equity-panel
licence: [{'name': 'Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)'}]
Split/bonus/dividend-adjusted daily prices, earnings, insider trades, flows
```
# NSE India Stocks 2016–2026: Adjusted Daily Panel, Earnings, Insider Trades and Flows

Ten years of daily data for **every stock on the National Stock Exchange of India** (3,986 symbols,
2016-01-01 → 2026-10-13). Prices are adjusted for splits, bonuses and dividends, delisted stocks are
kept, and the data is built to be used without look-ahead bias.

Every column that comes from a filing carries a **point-in-time timestamp**: the session on which
the market could first have reacted to it.

## Why this dataset exists

NSE's daily bhavcopy is **completely unadjusted**, and fixing it is harder than it looks:

- NSE does **not** restate `PREV_CLOSE` on ex-dates. Of 843 known split and bonus events, it was
  restated on zero, so a 1:1 bonus shows up as a −50% return.
- NSE's own corporate-action feed explains only **about half** of the large overnight price drops on
  liquid stocks. The rest are demergers, rights issues, actions the feed never reported, and genuine
  crashes that must *not* be adjusted (Yes Bank 2020, Jet Airways 2019, DHFL 2018).
- Some stocks have no corporate-action records at all (Tata Motors has none across 11 years). Older
  records abbreviate their wording (`Fv Splt Frm Rs 10 To Re 1`), which hides splits such as JSW
  Steel's 10:1.

Here every price discontinuity is classified as one of three things: a priceable action (split,
bonus, consolidation), which is **adjusted**; an unpriceable action (demerger, scheme, rights issue),
which is **masked**; or a genuine market move, which is **left alone**. Every decision is logged in
`price_events.csv`. Large moves on liquid names were checked individually against news
reports and exchange filings.

## Files

| Group | File | Rows | What it is |
|---|---|---|---|
| Prices | `prices_YYYY.parquet` | 5.04M | Adjusted daily OHLC, VWAP, volume, delivery %, turnover and total return, one file per year |
| ML | `ml_features_YYYY.parquet` | 1.21M | 96 look-ahead-safe features with 5- and 10-day forward-return labels, for the liquid universe only |
| Events | `price_events.csv` | 4,716 | Every detected price break with its classification, factor and action (adjust / mask) |
| Events | `corporate_actions.csv` | 24,884 | Full NSE corporate-action feed, parsed: dividends, splits, bonuses, rights, demergers, buybacks, meetings |
| Fundamentals | `results_filings.csv` | 132,821 | Every quarterly results filing: quarter, standalone/consolidated, audited flag, broadcast time, XBRL link |
| Fundamentals | `results_financials.csv` | 121,425 | Revenue, net profit, EPS and share count parsed from the filings |
| Fundamentals | `results_sue.csv` | 75,276 | Split-adjusted EPS and standardised unexpected earnings (SUE) for EPS and revenue. **Not point-in-time**, see below |
| Ownership | `insider_trades.csv` | 329,090 | SEBI insider-trading (PIT) disclosures, deduplicated and value-checked, with holdings before and after |
| Ownership | `bulk_block_deals.csv` | 163,788 | NSE bulk and block deals since 2016, plus BSE deals from Sept 2026 |
| Flows | `fpi_daily_nsdl.csv` | 35,707 | Daily foreign portfolio investment by asset class and route (NSDL) |
| Flows | `fo_participant_oi.csv`, `fo_participant_vol.csv` | 13,350 each | F&O open interest and volume by participant (Client, DII, FII, Pro) |

## Key columns: `prices_YYYY.parquet`

| Column | Meaning |
|---|---|
| `DATE`, `SYMBOL`, `SERIES` | Trading day, NSE symbol, series (`EQ` = normal; `BE` = trade-for-trade, compulsory delivery) |
| `SESS` | Ma
```
```
name                          size  creationDate                
------------------------  --------  --------------------------  
bulk_block_deals.csv      16266773  2026-10-13 20:52:05.048000  
corporate_actions.csv      2583210  2026-10-13 20:52:04.810000  
fo_participant_oi.csv      1860164  2026-10-13 20:52:04.755000  
fo_participant_vol.csv     1884807  2026-10-13 20:52:04.750000  
fpi_daily_nsdl.csv         2441248  2026-10-13 20:52:04.801000  
insider_trades.csv        87610117  2026-10-13 20:52:07.161000  
ml_features_2017.parquet  22929535  2026-10-13 20:52:06.834000  
ml_features_2018.parquet  25557817  2026-10-13 20:52:06.093000  
ml_features_2019.parquet  19490987  2026-10-13 20:52:06.737000  
ml_features_2020.parquet  24796120  2026-10-13 20:52:05.943000  
ml_features_2021.parquet  39045460  2026-10-13 20:52:06.110000  
ml_features_2022.parquet  39937430  2026-10-13 20:52:06.218000  
ml_features_2023.parquet  47010557  2026-10-13 20:52:06.416000  
ml_features_2024.parquet  65746888  2026-10-13 20:52:07.529000  
ml_features_2025.parquet  63884725  2026-10-13 20:52:07.337000  
ml_features_2026.parquet  53537261  2026-10-13 20:52:07.105000  
price_events.csv            384698  2026-10-13 20:52:06.428000  
prices_2016.parquet       13298429  2026-10-13 20:52:06.732000  
prices_2017.parquet       14086175  2026-10-13 20:52:06.793000  
prices_2018.parquet       14151539  2026-10-13 20:52:06.709000  
prices_2019.parquet       13464264  2026-10-13 20:52:06.045000  
prices_2020.parquet       14249064  2026-10-13 20:52:05.887000  
prices_2021.parquet       16078284  2026-10-13 20:52:06.753000  
prices_2022.parquet       17399640  2026-10-13 20:52:06.110000  
prices_2023.parquet       18277378  2026-10-13 20:52:05.938000  
prices_2024.parquet       20583014  2026-10-13 20:52:07.016000  
prices_2025.parquet       21671694  2026-10-13 20:52:07.100000  
prices_2026.parquet       19025147  2026-10-13 20:52:07.019000  
results_filings.csv       36051130  2026-10-13 20:52:07.096000  
results_financials.csv    24061379  2026-10-13 20:52:07.148000  
results_sue.csv           11456560  2026-10-13 20:52:07.119000
```

## akshaypawar7/nse-daily-bhavcopy
licence: [{'name': 'CC0-1.0'}]
Stock, Options, Futures, Currency, Commodity Market Dataset Daily Update
```
### Context

This dataset contains historical daily prices for all Stocks, Options, Futures, Currency, Commodities currently trading on NSE. The historic data is retrieved from https://www.nseindia.com/

### Update Frequency

Since new stock market data is generated and made available every day, in order to have the latest and most useful information, the dataset will be updated every day.

### Acknowledgements

NSE India: https://www.nseindia.com/
Thanks to NSE for providing all the data publicly.

### Inspiration

Various machine learning techniques can be applied and explored to stock market data, especially for trading algorithms and learning time series models.
```

## mayookhlad/nsecashmarketbhavcopies2010
licence: [{'name': 'CC0-1.0'}]
NSE India's Bhavcopy dataset for Cash market
```
### Context
Cash market data for analysis

### Content
OHLC and Volume data for Equities

### Acknowledgements
NSE India
https://www.nseindia.com/

### Inspiration
Covid
```

## prashanthrv/nse-stock-market-data-20102020
licence: [{'name': 'unknown'}]
Stock market data for all the available stocks from 2010-2020
```
### Content

This file contains the EOD NSE stock market data for all the available stock symbols from year 2010 to 2020, and also includes the fields symbol, company name, date, open, close, high, low, traded quantity and ISIN number.
```

## vedsirdeshmukh/nseeoddata
licence: [{'name': 'unknown'}]

```

```

## pawanmali/nifty-banknifty-options-eod-2020-2026
licence: [{'name': 'other'}]
5.9M option-chain rows with the index close already joined
```
End-of-day option chains for India's two most traded index underlyings, NIFTY 50 and BANK NIFTY, covering **2020 through 2026** as one tidy parquet file each.

| file | rows | span |
|---|---|---|
| `nifty_options_eod_2020_2026.parquet` | 3,349,919 | 2020-01-01 to 2026-12-10, 1,714 sessions |
| `banknifty_options_eod_2020_2026.parquet` | 2,558,185 | 2020-01-01 to 2026-11-11, 1,695 sessions |

## Columns

| column | meaning |
|---|---|
| `date` | trading session |
| `expiry` | contract expiry date |
| `dte` | calendar days from `date` to `expiry` |
| `strike` | strike price |
| `option_type` | `CE` (call) or `PE` (put) |
| `open`, `high`, `low`, `close` | option premium, in rupees per unit |
| `settle` | the exchange's settlement price |
| `open_interest` | open interest at the close |
| `change_in_oi` | session change in open interest |
| `contracts` | contracts traded in the session |
| `underlying_close` | **the index close that session** |
| `underlying_close_source` | `bhavcopy` or `index_daily` - where that value came from |
| `moneyness` | `(strike - underlying_close) / underlying_close` |

**The spot is already joined**, which is the main convenience here: you can compute moneyness, pick an ATM strike or build a term structure without fetching a second series.

It is worth knowing how that column was assembled. NSE's own F&O bhavcopy carries an underlying field only from mid-2024, and fully only from 2025 - the file format changed. For 2020-2023 it is absent altogether. So rather than publish a column that is 70% empty, the gap is filled from the separately stored index daily close, and `underlying_close_source` records the origin of every single value. Where both readings exist - 1,013,342 NIFTY rows and 603,364 BANK NIFTY rows - they agree to within **0.0008** and **0.0016** index points respectively, which is float32 rounding and nothing else. Values are rounded to two decimals, the convention the exchange publishes in. There are no nulls in the column.

`dte`, `moneyness` and `underlying_close_source` are derived here; every other column comes from the source files.

## Things to know before you model on this

- **Premiums are per unit, not per lot.** A NIFTY lot has been 25, 50 and 75 units at different points in this window; multiply before costing a trade.
- **Expiry structure changed repeatedly.** Weekly expiries were introduced, multiplied across weekdays, and then cut back by the regulator during this period, so contract counts per session are not comparable across years. `coverage_by_year.csv` gives sessions, rows, distinct strikes and distinct expiries per year so you can see where the regime shifts.
- **Strike coverage is what traded**, not a fixed ladder; deep wings appear and vanish with volatility.
- There is no bid/ask here. End-of-day files do not carry quotes. If you need a spread, see the companion intraday option-chain dataset, and read its caveats first.

`sample_nifty_options_recent.csv` holds the most recent fortnight as CSV for a quick look without a parquet reader.

All timestamps are timezone-aware in Asia/Kolkata (IST, UTC+05:30). The NSE equity and derivatives session runs 09:15-15:30 IST.

## Source and licence

Built from India's National Stock Exchange (NSE) public end-of-day files and from intraday captures of a retail broker's published option chain. NSE is the originating source for all price data here; this dataset is a reformatting of public files into parquet, not a new measurement. Check NSE
```
```
name                                         size  creationDate                
---------------------------------------  --------  --------------------------  
banknifty_options_eod_2020_2026.parquet  33793132  2026-12-13 14:21:07.368000  
coverage_by_year.csv                          476  2026-12-13 14:21:06.800000  
nifty_options_eod_2020_2026.parquet      45579514  2026-12-13 14:21:08.346000  
sample_nifty_options_recent.csv           2819699  2026-12-13 14:21:08.058000
```

## npartha/nifty-50-weekly-options-1-minute-ohlcv-oi
licence: [{'name': 'apache-2.0'}]
1-min OHLCV + open interest for NIFTY 50 weekly options (CE/PE), 2024-2026
```
One-minute candles for NIFTY 50 index options (NSE, weekly expiries) together with the NIFTY 50 index itself. Times are IST (Asia/Kolkata), regular session only: options 09:15-15:29. Sourced from Zerodha Kite and ICICI Breeze. Contains expired contracts for backtesting of strategy
```
```
name                                                       size  creationDate                
-----------------------------------------------------  --------  --------------------------  
README.md                                                  2798  2026-11-07 19:45:54.166000  
dataset-metadata.json                                       161  2026-11-07 19:45:54.189000  
nifty50_option_contracts_2024-01-01_2026-11-04.csv.xz      8516  2026-11-07 19:45:54.109000  
nifty50_options_1m_2024-01-01_2024-10-24.csv.xz        35014836  2026-11-07 19:45:54.901000  
nifty50_options_1m_2026-10-07_2026-11-04.csv.xz        10606328  2026-11-07 19:45:54.335000  
nifty50_spot_1m_2024-01-01_2026-11-06.csv.xz            2323756  2026-11-07 19:45:54.308000
```

## financebroski/survivorship-free-indian-equity-data-nsebse
licence: [{'name': 'Attribution 4.0 International (CC BY 4.0)'}]
Survivorship-free universe, total-return prices, as-reported fundamentals
```
**Is your Indian equity backtest lying to you?** Two bugs live in the *data*, not the strategy, and they quietly inflate almost every Indian equity backtest:


- Survivorship bias — delisted/merged companies are dropped from nearly every Indian data source, so your backtest never holds the names that actually blew up (DHFL, Jet Airways, Reliance Capital, IL&FS…).
- Look-ahead bias — retail screeners show *restated/latest* fundamentals, not what was knowable on the date, so the strategy silently "sees the future."


This is a **free, real-data sample**of a point-in-time, survivorship-bias-free NSE/BSE dataset built to kill both. Real tickers, real dates.

**Files**


- survivorship_universe.csv — 3,838 names that traded 2010–2026, including **1,209 dead/delisted** with first/last-traded dates. The names other sources silently drop.
- prices_sample.csv — 99 names, daily corporate-action-adjusted close + **total-return close** + delivery %, including 14 famous dead names (DHFL, Jet, RCOM, Reliance Capital, Future Retail, Gitanjali, merged PSU banks).
- fundamentals_sample.csv — 17 names, as-reported quarterly revenue/PAT/EPS **stamped with** announce_date (the date it became public, not a restated figure). Median 33-day lag from period-end. Money in ₹ crore.


**Poke it yourself**

Filter survivorship_universe.csv to status == inactive → there's the graveyard your screener hides. Read DHFL down fundamentals_sample.csv and watch the collapse in the *as-reported* numbers, each stamped with its real announcement date.

**Why it matters**

Published research puts survivor-only overstatement around **+4.9 pp/yr** on the NIFTY Smallcap 250. A runnable 60-second demo (same strategy, four bias treatments) is on GitHub: https://github.com/Finance-broski/pit-data-sample

**The full dataset**

This is a taste. The full set covers ~3,800 names of CA-adjusted total-return prices (2010–present, delisted included), as-reported fundamentals across ~1,400 names with full announce-date vintages, and point-in-time universe membership — reproducible, maintained, delivered as files into your own environment. Want it measured on your tickers, or the full panel? Open an issue on the GitHub repo.

*Income-statement fundamentals today; EOD not intraday; this sample is a bounded slice. Built by Finance-broski. CC-BY 4.0 — use it, just keep the attribution.*
```

## ishan2608/20-years-indian-stock-market-data
licence: [{'name': 'CC-BY-SA-4.0'}]
26 Years of Movements: Daily Closing Prices of Stocks
```
Max stock market history of each company listed on Indian stock markets: BSE and NSE, as of March 2026, combined into a single CSV file. 
- The file contains Dates as the index column, company names as other columns, and the cell values indicate the closing price. The interval is 1 Day.
- The data was fetched using `yfinance` python library, which uses the unofficial Yahoo Finance API. Since it is the unofficial source, there is possibility of some data existing but not being fetched.
- Note that companies that are delisted as of March 2026, there historical data was not included.
- The Latest Files are: 26YRS_closes and 26YRS_volume which contain data of each trading day from 2000-04-01 to 2026-03-31.
- The data was fetched and created using the following python program: [GitHub Repo](https://github.com/Ishan2608/OHLC-Extractor). Feel free to find bugs and contribute to building this program for much better efficiency and accuracy.

```

## rohandeogaonkar/india-mainboard-ipos-20yr
licence: [{'name': 'Attribution 4.0 International (CC BY 4.0)'}]
NSE/BSE mainboard IPOs since 2005: subscription, listing day, KPIs, returns
```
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
and 
```

## mayookhlad saare saal
```
ref,title,size,lastUpdated,downloadCount,voteCount,usabilityRating
mayookhlad/nsecashmarketbhavcopies2011,NSE-Cash.Market-Bhavcopies-2011,12000084,2021-12-24 18:28:34.353000,325,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2014,NSE-Cash.Market-Bhavcopies-2014,13778782,2021-12-24 18:34:55.823000,333,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2016,NSE-Cash.Market-Bhavcopies-2016,15036010,2021-12-24 18:40:26.970000,335,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2010,NSE-Cash.Market-Bhavcopies-2010,10382902,2021-12-24 18:27:01.453000,341,2,0.7647059
mayookhlad/nsecashmarketbhavcopies2001,NSE-Cash.Market-Bhavcopies-2001,6004727,2021-12-24 17:32:38.790000,299,1,0.8235294
mayookhlad/nsecashmarketbhavcopies2002,NSE-Cash.Market-Bhavcopies-2002,5192383,2021-12-24 18:07:31.350000,268,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2003,NSE-Cash.Market-Bhavcopies-2003,5079283,2021-12-24 18:11:41.073000,284,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2004,NSE-Cash.Market-Bhavcopies-2004,5634679,2021-12-24 18:14:09.377000,289,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2005,NSE-Cash.Market-Bhavcopies-2005,6322339,2021-12-24 18:16:53.580000,289,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2006,NSE-Cash.Market-Bhavcopies-2006,6888327,2021-12-24 18:18:18.480000,280,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2007,NSE-Cash.Market-Bhavcopies-2007,8137176,2021-12-24 18:21:50.373000,319,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2008,NSE-Cash.Market-Bhavcopies-2008,8579743,2021-12-24 18:23:02.373000,334,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2009,NSE-Cash.Market-Bhavcopies-2009,8740072,2021-12-24 18:25:23.967000,335,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2012,NSE-Cash.Market-Bhavcopies-2012,13823512,2021-12-24 18:33:02.180000,345,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2013,NSE-Cash.Market-Bhavcopies-2013,12834970,2021-12-24 18:34:48.990000,326,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2017,NSE-Cash.Market-Bhavcopies-2017,16279882,2021-12-24 18:42:24.977000,325,1,0.7647059
mayookhlad/nsecashmarketbhavcopies2015,NSE-Cash.Market-Bhavcopies-2015,14306955,2021-12-24 18:40:29.893000,343,1,0.7647059
No datasets found
```

### akshaypawar7/nse-daily-bhavcopy bhavcopy.csv
```
Bhavcopy Date,Symbol,Option Type,Previous Close Price,Open Price,High Price,Low Price,Closing Price,Last Traded Price,Settlement Price,Number of Trades,Qty / Contracts Traded,Value (In Lacs),Open Interest,Change in Open Interest,52 Week High Price,52 Week High Price Date,52 Week Low Price,52 Week Low Price Date,Corporate Action Indicator,Record Date,Book Closure Start Date,Book Closure End Date,No delivery start date,No delivery end date,Ex Date,Corporate action remarks,Interest payment date,Maturity Date,Annualised Yield,Transaction Value (in lacs),Bloomberg Code,Segment,ISIN Code,Instrument Type,Series,Reverse Leg Date,Security Name,Security Status,Face Value,Lot Size,Expiry Date,Strike Price
2022-02-01,20MICRONS,,91.5,92.3,94.5,88.55,91.95,91.7,0.0,6418,303710.0,278.980544,0.0,0,108.25,2018-02-09,28.2,2018-07-19,,,2021-09-21,2021-09-28,,,,,,,,,BBG000VGP7Y9,CM,INE144J01027,EQUITY,EQ,,20 Microns Limited,L,5.0,1.0,,0.0
2022-02-01,21STCENMGM,,44.6,43.75,43.75,43.75,43.75,43.75,0.0,52,4162.0,1.820875,0.0,0,64.0,2018-08-07,10.6,2019-02-08,,,2021-07-10,2021-07-16,,,2021-07-08,,,,,,,CM,INE253B01015,EQUITY,EQ,,21st Century Mgmt Ser Ltd,L,10.0,1.0,,0.0
2022-08-17 00:00:00,ZYDUSLIFE,PE,137.55,0.0,0.0,0.0,137.55,0.0,97.6,0,0.0,0.0,0.0,0,,,,,,,,,,,,,,2022-09-29 00:00:00,,,,FAO,,OPTSTK,,,ZYDUSLIFE22SEP500PE,,,1800.0,2022-09-29 00:00:00,500.0
2022-08-17 00:00:00,ZYDUSLIFE,FF,400.65,402.05,404.0,399.4,402.4,402.05,402.4,332,928800.0,3733.7328,1256400.0,372600,,,,,,,,,,,,,,2022-09-29 00:00
```

### prashanthrv/nse-stock-market-data-20102020 StockMarketData_202108131856.csv
```
"equityName","companyName","date","open","close","high","low","tradedQty","isinNumber"
TATAMTRDVR,Tata Motors Limited,2020-01-01,77,76,77,76,3501656,IN9155A01020
TATAMTRDVR,Tata Motors Limited,2020-01-02,76,80,80,76,8177517,IN9155A01020
GREENPOWER,Orient Green Power Company Limited,2021-08-10,3,3,3,3,3610115,INE999K01014
GREENPOWER,Orient Green Power Company Limited,2021-08-11,3,3,3,3,4986894,INE999K01014
3405198 /home/runner/work/_temp/ks/dl/StockMarketData_202108131856.csv
```
