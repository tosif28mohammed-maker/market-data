# 03Dec_P24: Free, legal data sources to replace NSE website scraping

*Researched 03-Dec-2026 (Kuwait time). Each fact is labelled **CONFIRMED** (seen on the provider's own page or tested live with the connected Tickertape tool), **REPORTED** (seen on a third-party site, forum or news article) or **UNSURE** (not verified, or sources conflict). A blank cell means the fact was not found. Prices are as published; check them again before you pay. This is not legal advice and not investment advice.*

---

## 0. The key legal picture (read first)

| Topic | Finding | Label |
|---|---|---|
| NSE website terms | NSE's terms ask users "not to aggregate, copy or duplicate in any manner any of the content". The clause starts "Unless the information or Content is available for download". So files offered as downloads (bhavcopy and other reports) may sit in a grey zone, but bulk robotic pulling of the site is not allowed. Link: https://www.nseindia.com/static/nse-terms-of-use | CONFIRMED (from the search snippet; the full page could not be fetched because it redirects) |
| NSE Data & Analytics historical portal | Users agree not to conduct "any systematic or automated data collection activities" and not to resell the data. Link: https://dotexdata.nseindia.com/TermsAndConditions/TermsofUse.pdf | CONFIRMED |
| BSE website | BSE disclaimer text: no part may be "reproduced, stored in a retrieval system… without the prior written permission" of BSE. Free downloads (bhavcopy, deals, disclosures) are offered, but no clause found that allows robots. Paid feeds: https://www.bseindia.com/market_data_products.html | CONFIRMED (disclaimer text, on BSE's FPI page https://bseindia.com/static/fpi/Disclaimer.aspx); automation permission UNSURE |
| Broker APIs | This is the cleanest legal route. You sign an API agreement as an account holder, and automation is the whole purpose of the API. Data is for personal use. Most brokers forbid redistributing the data. | CONFIRMED that the APIs exist; the redistribution limits are REPORTED |
| Government open data (data.gov.in) | Data is under GODL-India, a "worldwide, royalty-free, non-exclusive license" to use and adapt with attribution. Very little stock-market data is published there. | License CONFIRMED (Gazette, 2017); market-data coverage UNSURE |
| NSDL / CDSL / SEBI statistics | These are public regulator and depository statistics, linked from SEBI's site. SEBI allows linking without permission. No automation clause was found. | REPORTED / UNSURE |
| Yahoo (yfinance) | yfinance itself says the Yahoo Finance API "is intended for personal use only". Yahoo's ToS reportedly bans "robots, spiders, crawlers, scrapers, or other automated means" not provided by Yahoo. | yfinance text CONFIRMED; the Yahoo ToS quote is REPORTED (secondary source) |
| Libraries that scrape NSE (nsepython, jugaad-data, nselib, nsepy and similar) | They call NSE website endpoints, so they carry the same terms risk as your current robots. Avoid them for a "legal" setup. | REPORTED (inferred from how they work) |

**Bottom line:** For prices, intraday and F&O data, use a broker API you hold an account with (Fyers or Angel are free; Dhan is ₹499/month; Zerodha Kite Connect is ₹500/month). For flows use NSDL/CDSL. For fundamentals, deals and corporate actions use Tickertape (connected here) or Screener, plus BSE disclosure pages downloaded by hand or at a gentle rate. **There is no fully free, clearly licensed source of NSE-specific delivery quantity or full NSE F&O EOD bhavcopy history except NSE itself.** The licensed alternative is NSE Data & Analytics (paid).

---

## NRI / Kuwait-resident usability of broker APIs

| Broker | NRI account? | API for NRIs? | Notes | Label |
|---|---|---|---|---|
| Zerodha (Kite Connect) | Yes, PIS and Non-PIS; account opening ₹500 | Kite is the same as for residents; no explicit API exclusion found | Free "Personal" API has **no** market data; data plan is ₹500/month per app | CONFIRMED (NRI account, pricing); API-for-NRI UNSURE |
| Dhan (DhanHQ) | Yes, but only **custodian-based NRO accounts, F&O only** | Not stated | Data API ₹499 + GST per month | CONFIRMED (NRI scope); API-for-NRI UNSURE |
| Fyers | Yes, NRE/NRO | **Yes**: Fyers says its API is "available to all NRI account holders" | Standard plan free; Prime is paid and NRI-eligible | CONFIRMED |
| Upstox | Upstox's own page advertises NRI demat (NRE/NRO), but Wise says Upstox discontinued NRI accounts | Not stated | Sources conflict | UNSURE |
| Angel One (SmartAPI) | Not checked | Not checked | API and historical data are free | UNSURE |

Kuwait specifically: no broker page found that excludes Kuwait residents. Some Indian brokers restrict USA/Canada NRIs only (REPORTED). Ask the broker before opening an account. **UNSURE**

---

## Need 1: Daily bhavcopy with delivery quantity, all NSE stocks

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| BSE Bhavcopy + BSE "Gross Deliverables" | https://www.bseindia.com/markets/MarketInfo/BhavCopy.aspx | OHLC/volume for all BSE scrips (UDiFF format since 08-Jul-2024); separate BSE delivery file | Many years (old files back to at least 2010 per R-bloggers code) REPORTED | Evening; one GitHub project schedules it at 18:00 IST (REPORTED) | Free | Unclear (BSE disclaimer requires written permission to reproduce) | requests / pandas | **BSE delivery is not NSE delivery.** About 4,650 BSE companies includes most NSE names. Old file formats were discontinued on 08-Jul-2024 (CONFIRMED). |
| NSE Data & Analytics historical data portal (licensed) | https://dotexdata.nseindia.com | Official NSE historical data products | | | Paid (tariff not found) | Yes, under licence, but no "systematic automated collection" on the portal itself | — | The only fully licensed source of NSE delivery data |
| Broker APIs (Kite, Fyers, Angel, Dhan, Upstox) | see Need 11 | Daily OHLCV for all NSE symbols | Fyers: 20+ yrs daily (REPORTED, older post); Dhan: complete daily (CONFIRMED) | T-1 or end of day | Free to ₹500/month | Yes (account holder, personal use) | kiteconnect, fyers-apiv3, smartapi-python, dhanhq, upstox-python-sdk | **No delivery quantity** found in any broker API docs (UNSURE) |
| Kaggle "India Stock Market (daily updated)" | https://www.kaggle.com/datasets/andrewmvd/india-stock-market | Daily data for NSE stocks | Last updated 31-Jan-2022 (CONFIRMED) | Stale | Free, CC0 licence (CONFIRMED) | Yes (Kaggle API) | kaggle | Upstream source was NSE, so the licence chain is UNSURE. Delivery quantity in the dataset UNSURE. |

**Top recommendation:** BSE bhavcopy plus BSE gross deliverables, downloaded once a day (one request per file). Accept that this is BSE delivery, not NSE. If NSE delivery is essential, buy from NSE Data & Analytics.

---

## Need 2: Bulk and block deals history

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| **Tickertape (connected tool, `in_deals_read`)** | https://www.tickertape.in | NSE+BSE bulk/block deals: client, buy/sell, qty, value, % of equity, avg price | **Tested live: 597,530 deals from 01-Jan-2015 to Dec-2025** (CONFIRMED) | Daily | Free via this connector | Unclear for robots (the connector is for AI chat use; terms page has no API grant) | MCP tool only | Best quality found |
| BSE Bulk Deals / Block Deals pages | https://bseindia.com/markets/equity/EQReports/tra_Bulk_Deals.aspx | BSE deals | Archive length UNSURE | End of day | Free | Unclear | requests | BSE deals only |
| Trendlyne | https://trendlyne.com/alerts/daily-deals-real-time-alerts | NSE & BSE bulk, block, insider, SAST | | End of day | From ₹330/month (REPORTED) | Unclear | — | Alerts product, not a bulk export |

**Top recommendation:** Tickertape deals data (backfill since 2015 is CONFIRMED). For an unattended robot, use BSE pages at a low request rate and check BSE's permission position.

---

## Need 3: Insider (PIT) and SAST disclosures

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| BSE Insider Trading 2015, system-driven disclosure (Reg 7) | https://bseindia.com/corporates/Regulation_7.aspx | Depository-generated PIT disclosures; has a "Download All Records" button | Since the system-based regime started (date UNSURE) | Daily | Free | Unclear | requests | CONFIRMED that the page and download button exist |
| BSE SAST / Pledge / SAST annual / PIT trading plan pages | https://bseindia.com/corporates/direct_list.aspx | SAST, pledge, encumbrance reasons, consolidated pledge | | Daily | Free | Unclear | requests | CONFIRMED that the menu exists |
| BSE Corporate Data feed (licensed) | https://www.bseindia.com/market_data_products.html | Announcements, results, shareholding, insider trading | Large repository | Real time / EOD | Paid (tariff PDF) | Yes, under licence | — | Clean legal route if budget allows |
| Trendlyne | https://trendlyne.com | Insider and SAST across NSE and BSE | | 1–3 day lag (REPORTED) | Paid | Unclear | — | |

**Top recommendation:** BSE Reg-7 "Download All Records", pulled manually or once a day. Companies listed on both exchanges file the same disclosures.

---

## Need 4: Shareholding pattern history (FII/DII/promoter/pledge)

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| Tickertape (`in_stock_ownership_read`, connected) | https://www.tickertape.in | Holding pattern by category | Not tested | Quarterly | Free via connector | Unclear | MCP | Not tested in this session: UNSURE |
| Screener.in | https://www.screener.in | Quarterly shareholding (promoter/FII/DII/public) | Several years (REPORTED) | Quarterly | Free account; Premium ₹4,999/yr (REPORTED) | Unclear (2018 terms; no automation clause found) | — | Screen export is premium-only (CONFIRMED) |
| BSE Shareholding pattern + XBRL + Consolidated Pledge | https://bseindia.com/corporates/direct_list.aspx | Official filings incl. XBRL; daily pledge file in paid product | Since XBRL era | Quarterly / daily pledge | Free web / paid feed | Unclear (web); yes (paid) | requests, lxml for XBRL | Most authoritative source |

**Top recommendation:** BSE XBRL shareholding filings for authority. Tickertape or Screener for convenience.

---

## Need 5: Quarterly results (sales, EBITDA, PAT, EPS), 10+ years

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| Screener.in "Export to Excel" | https://www.screener.in | P&L, balance sheet, cash flow, quarterly | "10+ Years of Data" (CONFIRMED, features page); 13 quarters on a company page (REPORTED) | After filings | Free and Premium (₹4,999/yr REPORTED) | Unclear; manual export only | openpyxl to read exports | Whether company export is free or premium: sources conflict (UNSURE) |
| BSE results / XBRL filings | https://bseindia.com/corporates/direct_list.aspx | Official quarterly results in XBRL; BSE "XBRL to Excel converter" | Since about 2011 (UNSURE) | On filing | Free | Unclear | requests, lxml | Authoritative; needs parsing |
| Tickertape (`in_stock_financials_read`, connected) | https://www.tickertape.in | Income statement etc. | Not tested | Quarterly | Free via connector | Unclear | MCP | UNSURE depth |
| yfinance | https://pypi.org/project/yfinance | Financials | Usually about 4–5 years only (REPORTED) | | Free | No (personal-use only; Yahoo ToS) | yfinance | Not enough for 10+ years |

**Top recommendation:** Screener export, with BSE XBRL to verify figures.

---

## Need 6: Corporate actions (splits, bonus, dividends)

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| **Tickertape (`in_stock_corporate_read`, connected)** | https://www.tickertape.in | Splits, bonus, rights, demergers with ex-date and **adjustment factor**; dividends separately | Tested on RELIANCE: 1:1 bonus ex 28-Oct-2024 (factor 0.5), demerger 20-Jul-2023, rights 1:15 ex 13-May-2020 (CONFIRMED) | Ongoing | Free via connector | Unclear | MCP | Adjustment factors are very useful |
| BSE Corporate Actions / EOD bulletin | https://www.bseindia.com/market_data_products.html | Upcoming corporate actions | | Daily | Free web / paid bulletin | Unclear / yes (paid) | requests | |
| Broker instrument masters / adjusted candles | e.g. Dhan support FAQ | Adjusted history | | | | Yes | broker SDKs | Dhan has an FAQ on whether its data is adjusted; the answer was not read (UNSURE) |
| yfinance `.actions` | — | Dividends and splits | | | Free | No | yfinance | Indian bonus issues are often missing (UNSURE) |

**Top recommendation:** Tickertape corporate actions, checked against BSE.

---

## Need 7: Index constituents history (Nifty 50/100/500 changes)

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| NSE Indices (niftyindices.com) press releases / media | https://niftyindices.com/media | Announcements of index changes with effective dates | Many years (CONFIRMED that the page exists) | Semi-annual reviews plus ad hoc | Free | Unclear (site terms found; no automation clause seen) | requests + PDF parse | Rebuild history by replaying the change notices |
| NSE Indices Data Subscription (licensed) | https://niftyindices.com/offerings/data-subscription | Constituents, weights, identifiers | Historical | Daily | Paid | Yes, under licence | — | Clean route |
| Tickertape (`in_index_constituents_read`, connected) | https://www.tickertape.in | **Current** constituents | Current only (UNSURE) | | Free via connector | Unclear | MCP | Gives the latest snapshot only |
| GitHub kalilurrahman/NIFTY_50_STOCK_DATA | https://github.com/kalilurrahman/NIFTY_50_STOCK_DATA | Nifty 50 prices and constituents files | | | Free | Licence not checked | git | Hobby dataset; verify before use |

**Top recommendation:** Replay the niftyindices change notices into your own history file. Save a monthly snapshot of current constituents from Tickertape.

---

## Need 8: F&O option chain EOD history, including Nifty weekly

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| **Dhan Data API** | https://dhan.co/support/platforms/dhanhq-api/what-are-the-available-api-subscription-plans-and-how-can-i-subscribe-to-them/ | Option chain, **Expired Option Data**, 5 years intraday | Intraday up to 5 yrs (CONFIRMED) | Live; daily data is T-1 (CONFIRMED) | ₹499 + GST/month; about ₹399/month billed yearly (REPORTED) | Yes (API) | dhanhq | Best value for expired options; NRI accounts are F&O-only |
| Fyers API | https://fyers.in/api-docs/v3/getting-started/plans-and-limits/ | Expired F&O candles | Standard: daily 2 yrs (from 2024), intraday 10 calls/day; Prime: 7+ yrs (CONFIRMED) | | Standard free; Prime paid | Yes (API) | fyers-apiv3 | NRI-friendly |
| Upstox API | https://upstox.com/developer/api-documentation/backtesting | Expired option/future contracts and candles | | | Expired APIs need the **Upstox Plus** plan (CONFIRMED) | Yes (API) | upstox-python-sdk | |
| Kite Connect | https://kite.trade | Live option instruments only | **No history for expired options**; only day candles for expired futures (REPORTED, Zerodha staff on forum) | | ₹500/month | Yes (API) | kiteconnect | Weak for this need |
| Angel SmartAPI | https://smartapi.angelone.in | Live/recent options | Expired F&O history not provided (REPORTED, forum) | | Free | Yes (API) | smartapi-python | Save your own snapshots from now on |

**Top recommendation:** Dhan Data API (₹499/month) for expired option history. Fyers Standard is free if 2 years of daily data is enough. In either case, save your own EOD option-chain snapshot every day from now on.

---

## Need 9: India VIX history

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| Broker APIs (India VIX as an index symbol) | Fyers / Angel / Kite / Dhan | Daily and intraday VIX OHLC | Depends on broker | Daily / live | Free (Fyers, Angel) | Yes | broker SDKs | Angel added free historical data for indices (CONFIRMED, forum release note) |
| NSE Indices historical data reports | https://niftyindices.com/reports | Index history incl. VIX (VIX coverage on this page UNSURE) | Since 2008 launch (VIX launch year REPORTED) | Daily | Free | Unclear | manual CSV | |
| Kaggle "Nifty Indices Dataset" (sudalairajkumar) | https://www.kaggle.com/datasets/sudalairajkumar/nifty-indices-dataset | India VIX table, 3,061 rows | Stale | | Free | Yes (Kaggle API) | kaggle | Use as a one-time backfill |

**Top recommendation:** A broker API (Fyers or Angel, both free), with a Kaggle backfill.

---

## Need 10: FII/DII daily flows

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| **NSDL FPI Monitor** | https://www.fpi.nsdl.co.in/web/Reports/Latest.aspx (archive: /web/Reports/Archive.aspx) | Daily FPI gross buy/sell/net (₹ cr and US$) by equity/debt/hybrid; derivative trades; fortnightly sector-wise; yearly totals | Yearly from 2002; daily since 01-Jun-2014 on NSDL/CDSL (CONFIRMED, SEBI page) | Daily (custodian-reported, previous trading day) | Free | Unclear (public statistics; has an "Export to Excel" button) | requests + pandas.read_html | Authoritative FPI data |
| CDSL FII daily data | https://www.cdslindia.com/Publications/FIIDailyData.aspx | Same series as NSDL | Since 2014 | Daily | Free | Unclear | requests | Mirror and cross-check |
| NSDL daily DII data (new) | https://nsdl.com/ddp-custodian/fpi-statistics | Daily DII flows split into MFs, AIFs, insurers, banks | Since June 2026 (REPORTED, news 02-Jun-2026) | Daily | Free | Unclear | requests | New; confirm the exact URL on NSDL |
| SEBI FPI statistics | https://www.sebi.gov.in/statistics/fpi-investment.html | Monthly, calendar-year and financial-year FPI tables | Long | Monthly | Free | Linking allowed; automation not stated | requests | |

**Top recommendation:** NSDL FPI daily plus NSDL daily DII. Note that the popular "provisional FII/DII cash" figure comes from NSE's site, so it stays off-limits.

---

## Need 11: Intraday 1-minute / 5-minute index and stock data

| Source | URL | Gives | History | Update | Cost | Automation allowed? | Python | Notes |
|---|---|---|---|---|---|---|---|---|
| **Fyers API** | https://fyers.in/products/api | 1m–60m candles, live data | Intraday 4+ yrs for equities (REPORTED, older post) | Live | Standard free; Data API 5 req/s from 16-Oct-2026 (CONFIRMED) | Yes | fyers-apiv3 | Free and NRI-friendly; best overall |
| **Angel SmartAPI** | https://smartapi.angelbroking.com/faq | Historical and live data | | Live | Free, "even for historical data" (CONFIRMED) | Yes | smartapi-python | Daily TOTP login needed |
| Dhan Data API | see Need 8 | 1m+ intraday | 5 years (CONFIRMED) | Live | ₹499 + GST/month | Yes | dhanhq | |
| Kite Connect | https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/historical-data-and-live-market-data-payment-plan | Historical candles + WebSocket | Long (REPORTED) | Live | ₹500/month per app; credits rebate from Oct-2026 if brokerage ≥ ₹2,000/month (CONFIRMED) | Yes | kiteconnect | 3 requests/s for historical (REPORTED) |
| Upstox API | https://upstox.com/developer/api-documentation/v3/get-historical-candle-data | Custom minute intervals (V3) | per V3 availability table | Live | Free (REPORTED, community 2024) | Yes | upstox-python-sdk | NRI status UNSURE |
| Kaggle "Nifty 50 Index Minute Data 2015–2024" (debashis74017) | https://www.kaggle.com/datasets/debashis74017/nifty-50-minute-data | 1-min OHLCV for many Nifty indices | 2015–2024 (REPORTED) | Weekly at one time (REPORTED) | Free | Kaggle download yes; upstream licence unclear | kaggle | Backfill only |
| GitHub NSE-Data | https://github.com/ShabbirHasan1/NSE-Data | Minute data, Nifty 50 + Next 100 + 9 indices | 2017–2020 (REPORTED) | Stale | Free | Licence unclear | git | Backfill only |

**Top recommendation:** Fyers API (free, NRI-supported). Use Angel SmartAPI as a free backup.

---

## Sources checked but not recommended

| Source | Why | Label |
|---|---|---|
| Yahoo Finance via yfinance | Personal use only; Yahoo ToS reportedly bans automated means; frequent breakage; Indian fundamentals are shallow | CONFIRMED (yfinance text) / REPORTED (ToS) |
| Stooq | Free CSV downloads, but no programmatic API ("Stooq does not offer programmatic access", MSSQLTips) and no terms found; Indian coverage UNSURE | REPORTED |
| Investing.com | Terms are with Fusion Media; users report HTTP 403 blocks on scripted history pulls (2025 forum); no automation permission found | REPORTED / UNSURE |
| data.gov.in | Licence is excellent (GODL), but no daily market datasets were found | UNSURE |
| NSE-scraping Python libraries | Same terms risk as your current robots | REPORTED |

## Legal cautions

1. **Personal use only.** Every free broker API and the Yahoo/Screener data are for the account holder's own use. Do not publish raw prices or redistribute derived files publicly. GitHub repo visibility matters: keep data repos **private**.
2. **Secrets in GitHub Actions.** Broker logins need API keys and usually a daily TOTP or access token. Store them as encrypted repository secrets. Check each broker's policy on automated login (UNSURE for all brokers).
3. **Exchange data in public repos.** NSE/BSE/MSEI jointly restrict licensing of Indian market data, especially offshore uses (2018 joint release). Pushing exchange data to a public GitHub repo is redistribution.
4. **Rate limits.** Even where automation is allowed, respect published limits (e.g. Fyers 5 req/s for data; Kite 3 req/s for historical as reported).
5. **BSE pages.** Free to view, but the disclaimer requires prior written permission to reproduce. Use a low, polite rate, or email BSE's data team (datafeed@bseindia.com) for permission or pricing.
6. **Terms change.** Recheck before relying on them; several prices changed in 2025–2026 (Zerodha, Dhan, Fyers).
7. Not legal advice. If the project ever becomes public or commercial, get a data licence.
