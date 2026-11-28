# P18 — Free sources for the blocked Indian datasets

**URL check, 28-Nov-2026 (status column):**
- **✅ verified**: fetched today from outside India and got real data.
- **⚠️ known pattern**: the URL format is documented by NSE or used by open-source libraries, but my fetch failed or was not attempted.
- **❓ unverified**: check before relying on it.

One finding matters for the robot: `www.nseindia.com/api/*` returned **HTTP 302 to nseindia.in** for a cookieless request. API endpoints need the homepage-cookie flow (code below) and may still block datacenter IPs such as GitHub Actions. The **`archives.nseindia.com` / `nsearchives.nseindia.com` static files worked without cookies.** Build on those wherever possible.

## 1. Dataset table

| Dataset | Best free source (URL / endpoint) | Format | History | Update | Robot, no login? | Status | Sample file |
|---|---|---|---|---|---|---|---|
| Bulk deals (today) | `https://archives.nseindia.com/content/equities/bulk.csv` | CSV: Date, Symbol, Security Name, Client Name, Buy/Sell, Qty, Price, Remarks | Latest day only | Daily ~18:00 IST | **Yes** | ✅ (rows dated 26-NOV-2026) | bulk.csv |
| Block deals (today) | `https://archives.nseindia.com/content/equities/block.csv` | CSV, same columns minus Remarks | Latest day only | Daily | **Yes** | ✅ (rows dated 27-NOV-2026) | block.csv |
| Bulk/block history | `https://www.nseindia.com/api/historical/bulk-deals?from=DD-MM-YYYY&to=DD-MM-YYYY` (also `block-deals`, `short-selling`); `nselib.capital_market.bulk_deal_data()`; NseIndiaApi `bulkdeals()` (max 1-year range) | JSON | ~2004+ on NSE report page | Daily | Cookies needed; may block cloud IPs | ⚠️ | — |
| Bulk/block, BSE | `https://www.bseindia.com/markets/equity/EQReports/bulk_deals.aspx` | HTML form (ASP.NET postback) | ~2003+ | Daily | Hard (viewstate) | ❓ | — |
| Insider trades (PIT) | `https://www.nseindia.com/api/corporates-pit?index=equities&from_date=DD-MM-YYYY&to_date=DD-MM-YYYY[&symbol=X]` | JSON | PIT Regs 2015 → ~2015+ | Daily | Cookies | ⚠️ (public in code examples) | — |
| SAST (Reg 29/31) | NSE SAST filing pages; BSE `https://bseindia.com/corporates/Regulation_31.aspx` ("Download All Records") | HTML/CSV | ~2015+ | Event | BSE page: partly | ❓ | — |
| Promoter pledges | NSE Pledged Data page; BSE `https://bseindia.com/corporates/Pledge_new.aspx` (CSV download link on page) | CSV | Snapshot per quarter; system-driven disclosures since 2019 | Daily/quarterly | Partly | ❓ | — |
| MF monthly portfolios | Each AMC's site (SEBI-mandated monthly Excel); AMFI index: `https://www.amfiindia.com/online-center/portfolio-disclosure` | XLS/XLSX, one per AMC, layouts differ | Most AMCs keep 2-5 years online | Monthly, by ~10th | Yes, but ~45 different scrapers | ❓ | e.g. Nippon "Monthly portfolio for the month of July 2026" |
| MF flows aggregate | `https://www.amfiindia.com/research-information/amfi-monthly` | PDF/XLS | 1999+ | Monthly | Yes | ✅ (page lists back to Jul-1999) | — |
| Buybacks / order wins / ratings (announcements) | `https://www.nseindia.com/api/corporate-announcements?index=equities&from_date=DD-MM-YYYY&to_date=DD-MM-YYYY&symbol=X`; BSE `https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w?pageno=1&strCat=-1&strPrevDate=YYYYMMDD&strScrip=&strSearch=P&strToDate=YYYYMMDD&strType=C&subcategory=-1` | JSON + PDF attachments | NSE ~2010+, BSE ~2006+ | Real time | Cookies (NSE); BSE needs Referer header | ⚠️ | — |
| FII/DII daily cash (today) | `https://www.nseindia.com/api/fiidiiTradeReact` | JSON | Today only | Daily ~18:30 | Cookies; **302 seen today** | ⚠️ | — |
| FPI daily (final, depository) | NSDL `https://www.fpi.nsdl.co.in/web/Reports/Latest.aspx`, `.../Archive.aspx`, `.../Monthly.aspx`; CDSL `https://www.cdslindia.com/Publications/FIIDailyData.aspx` | HTML tables (postback for archive) | Daily since 2014 per SEBI; older yearly | Daily | Latest page yes; archive needs form POST | ⚠️ (NSDL robots.txt failed for my fetcher) | — |
| DII history since 2007 | **No official free archive.** Options: run a daily robot from now on; backfill from third-party pages (Moneycontrol FII/DII page; check its terms) | — | — | — | — | — | — |
| FII/DII/Pro/Client derivatives OI | `https://nsearchives.nseindia.com/content/nsccl/fao_participant_oi_DDMMYYYY.csv` (and `fao_participant_vol_…`) | CSV | ~2012+ **[verify start]** | Daily | **Yes** | ✅ (26-Nov-2026 file loaded) | fao_participant_oi_26112026.csv |
| Credit-rating changes | Exchange announcements filtered by subject "Credit Rating" (Reg 30 LODR); agency press-release pages (CRISIL, ICRA, CARE, India Ratings, Acuité) | JSON / HTML / PDF | Announcements ~2015+; agency archives vary | Event | Partly | ❓ | — |
| Nifty index changes | NSE Indices press releases: `https://niftyindices.com/Press_Release/ind_prsDDMMYYYY.pdf`; newer ones also at `https://nsearchives.nseindia.com//web/pressrelease/YYYY-MM/ind_prsDDMMYYYY_<timestamp>.pdf`; NSE F&O circulars (`FAOPnnnnn.pdf`) | PDF (parse tables) | Search hits 2021-2026; older on niftyindices "Press Release" archive **[verify 2005-2020]** | Semi-annual + ad hoc | Yes for the old pattern; new pattern has a timestamp → crawl the list page | ✅ pattern seen for 2022-2026 | ind_prs12032026.pdf |
| Sensex changes | BSE/Asia Index press releases (asiaindex.co.in) | PDF | ~2005+ | Semi-annual | Partly | ❓ | — |
| MSCI India changes | MSCI quarterly index review press releases (msci.com) | PDF/HTML | ~2005+ | Quarterly | Yes | ❓ | — |
| Anchor lock-in expiry | **Compute it yourself:** anchor allotment date (1 day before issue open) + 30 days (50% of shares) and + 90 days (other 50%) for issues opening on/after 1-Apr-2022 (before that, 30 days for all). Cross-check: chittorgarh.com report (2009-2027, has an Export button; check its terms) | CSV via export | 2009+ | Per IPO | Scraping ToS risk | ✅ page loads | — |
| Pre-IPO / promoter lock-in | Derived from SEBI ICDR: pre-IPO non-promoter 6 months, promoter minimum contribution 18 months (from Dec-2021 rules); or read the RHP | — | — | — | — | Rule-based | — |
| MTF (margin trading) book | NSE publishes daily aggregate MTF disclosure under All Reports → Capital Market; file name **not verified** (recalled as `mrg_trading_DDMMYY.zip` under `/content/equities/`, **verify**) | CSV in ZIP | ~2018+ | Daily | Likely yes (archives host) | ❓ | — |
| Option PCR & max pain | **Compute from the F&O bhavcopy** (OI by strike): pre-08-Jul-2024 `https://archives.nseindia.com/content/historical/DERIVATIVES/YYYY/MON/foDDMONYYYYbhav.csv.zip`; from 08-Jul-2024 UDiFF `https://nsearchives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_YYYYMMDD_F_0000.csv.zip` | CSV in ZIP | ~2000+ | Daily EOD | **Yes** | ✅ UDiFF zip served binary for 26-Nov-2026 | BhavCopy_NSE_FO_0_0_0_20261126_F_0000.csv.zip |
| F&O ban list | `https://nsearchives.nseindia.com/content/fo/fo_secban_DDMMYYYY.csv` | CSV | ~2010+ | Daily | Should be yes | ⚠️ (my fetch got a client error; try with browser headers) | fo_secban_26112026.csv |
| Delivery % (you have it) | `https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_DDMMYYYY.csv` | CSV | ~2010+ | Daily | **Yes** | ✅ | sec_bhavdata_full_26112026.csv |

**Rate limits:** NSE publishes none. In practice: ≤ 1 request per 1-2 s, one session, reuse cookies, and back off on 401/403. Archive files are lenient; `/api/` is strict and throttles or blocks cloud IPs.

## 2. Python sketches

### a) Static archive files (works from GitHub Actions in most cases)
```python
import requests, pandas as pd, io, datetime as dt
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
     "Accept": "*/*", "Referer": "https://www.nseindia.com/"}
d = dt.date(2026, 11, 26)
urls = {"bulk": "https://archives.nseindia.com/content/equities/bulk.csv",
        "block": "https://archives.nseindia.com/content/equities/block.csv",
        "poi": f"https://nsearchives.nseindia.com/content/nsccl/fao_participant_oi_{d:%d%m%Y}.csv",
        "ban": f"https://nsearchives.nseindia.com/content/fo/fo_secban_{d:%d%m%Y}.csv"}
for k, u in urls.items():
    r = requests.get(u, headers=H, timeout=30); r.raise_for_status()
    open(f"data/{k}_{d:%Y%m%d}.csv", "wb").write(r.content)
```

### b) NSE `/api/` with the homepage-cookie flow
```python
import requests, time, pandas as pd
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36",
                  "Accept": "application/json, text/plain, */*", "Accept-Language": "en-US,en;q=0.9",
                  "Referer": "https://www.nseindia.com/report-detail/display-bulk-and-block-deals"})
s.get("https://www.nseindia.com/", timeout=20); time.sleep(1.5)          # sets nsit / nseappid cookies
u = "https://www.nseindia.com/api/historical/bulk-deals?from=01-01-2025&to=31-03-2025"
r = s.get(u, timeout=30, allow_redirects=False)
if r.status_code != 200: raise SystemExit(f"blocked: {r.status_code}")   # 302/401/403 = blocked
pd.DataFrame(r.json()["data"]).to_csv("bulk_2025Q1.csv", index=False)
# same session: /api/corporates-pit?index=equities&from_date=..&to_date=..  and /api/corporate-announcements?...
```

### c) F&O bhavcopy → daily PCR and max pain
```python
import requests, zipfile, io, pandas as pd, numpy as np
u = "https://nsearchives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_20261126_F_0000.csv.zip"
z = zipfile.ZipFile(io.BytesIO(requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=60).content))
df = pd.read_csv(z.open(z.namelist()[0]))
o = df[(df.TckrSymb == "NIFTY") & df.OptnTp.isin(["CE", "PE"])]
o = o[o.XpryDt == o.XpryDt.min()]                                        # nearest expiry
pcr = o[o.OptnTp == "PE"].OpnIntrst.sum() / o[o.OptnTp == "CE"].OpnIntrst.sum()
K = np.sort(o.StrkPric.unique()); ce = o[o.OptnTp == "CE"]; pe = o[o.OptnTp == "PE"]
pain = [((np.maximum(k - ce.StrkPric, 0) * ce.OpnIntrst).sum() + (np.maximum(pe.StrkPric - k, 0) * pe.OpnIntrst).sum()) for k in K]
print(round(pcr, 3), K[int(np.argmin(pain))])
```
UDiFF column names (`TckrSymb, XpryDt, StrkPric, OptnTp, OpnIntrst`) are from the UDiFF spec as I recall it; print `df.columns` once and adjust. The old format uses `SYMBOL, EXPIRY_DT, STRIKE_PR, OPTION_TYP, OPEN_INT`.

### d) Index-change PDFs
```python
import requests, pdfplumber, io, datetime as dt
d = dt.date(2026, 3, 12)
u = f"https://www.niftyindices.com/Press_Release/ind_prs{d:%d%m%Y}.pdf"
r = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
if r.ok and r.content[:4] == b"%PDF":
    with pdfplumber.open(io.BytesIO(r.content)) as pdf:
        rows = [t for p in pdf.pages for t in (p.extract_tables() or [])]
# loop d over every calendar day (404 = no release); then parse "being included/excluded" blocks + "effective from" date
```

## 3. Ready-made libraries and repos (check licences before redistributing data)

| Repo | What it covers | Licence |
|---|---|---|
| jugaad-data (github.com/jugaad-py/jugaad-data) | Stock/F&O history, bhavcopies, live data; built-in caching | **No licence file listed** (ecosyste.ms shows "None"), so legally all rights reserved; use, don't vendor |
| nselib (pypi.org/project/nselib) | Bulk/block deals with date range, delivery, bhavcopies, short selling, VIX | Check PyPI/GitHub |
| NseIndiaApi (bennythadikaran.github.io/NseIndiaApi) | Bulk deals (≤1-year range), F&O history, announcements | Check repo |
| nsepython (unofficed) | `nse_largedeals_historical()`, FII/DII, option chain | Check repo |

Kaggle: I found no maintained dataset covering bulk deals, PIT or index changes back to 2005. Search Kaggle yourself and check each dataset's licence and last update; most are one-off price dumps.

## 4. Caveats (what breaks often)
1. **NSE `/api/` blocks cloud IPs** (GitHub Actions runs on Azure). Today's cookieless request got a 302 to nseindia.in. Fallbacks: (a) use archive files only, (b) run the robot on a home machine or Raspberry Pi in India, (c) BSE APIs (need `Referer: https://www.bseindia.com/`).
2. **Format changes:** the F&O bhavcopy moved to UDiFF on 08-Jul-2024 (the old format was discontinued). NSE has since announced more bhavcopy dissemination changes (July-October 2026 circulars). Keep a parser per era.
3. **Domain moves:** `archives.nseindia.com` and `nsearchives.nseindia.com` both work today; use one and fall back to the other.
4. **Ban rules changed:** the F&O ban now uses a delta-based measure. Don't pool pre- and post-change ban data.
5. **Holidays/weekends return 404.** Use NSE's holiday master or treat 404 as "no file".
6. **Point-in-time traps:** bulk-deal rows can be revised by members (NSE says so on the report page). Pledge "encumbrance" includes non-disposal undertakings (NDUs), not just pledges. Quarter-end shareholding ≠ event date.
7. **Survivorship:** index-change PDFs and the ban list give tickers as of that date. Map them through symbol-change files (NSE `symbolchange.csv`) before joining to prices.
8. **Licences/terms:** NSE data is copyrighted. Personal research use is common, but don't republish raw files in a public repo. Third-party sites (chittorgarh, Moneycontrol) have their own terms.

## Sources used
- NSE bulk/block report notes: https://www.nseindia.com/report-detail/display-bulk-and-block-deals
- UDiFF changeover: https://nsearchives.nseindia.com/content/circulars/INVG61292.pdf · https://nseindia.com/all-reports-derivatives
- 2026 bhavcopy dissemination circulars: https://nsearchives.nseindia.com/content/circulars/MSD74764.pdf · https://nsearchives.nseindia.com/content/circulars/MSD75001.pdf
- FII/DII report notes: https://www.nseindia.com/reports/fii-dii · SEBI FPI links: https://www.sebi.gov.in/curation/fpi.html
- Anchor lock-in rule: Business Standard, 28-Dec-2021 · chittorgarh report: https://www.chittorgarh.com/report/anchor-investors-lock-in-expiry/156/all/
- BSE pledge pages: https://bseindia.com/corporates/Pledge_new.aspx · https://bseindia.com/corporates/Regulation_31.aspx
- Announcement endpoints (documented): https://www.browserless.io/skills/nseindia.com/research-corporate-filings
- NseIndiaApi docs: https://bennythadikaran.github.io/NseIndiaApi/api.html · nselib: https://pypi.org/project/nselib/
