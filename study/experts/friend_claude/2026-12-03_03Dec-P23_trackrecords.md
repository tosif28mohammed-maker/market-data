# 03Dec_P23 — Public track-record audit of 6 Indian YouTube strategies

Audit date: 2026-12-03. Role: sceptical auditor. This is not buy/sell advice.

**Labels**
- **CONFIRMED**: seen directly on a primary or official page, or on several independent sources.
- **REPORTED**: stated by one secondary source (a transcript summary, viewer comment, search snippet or vendor page), not independently checked.
- **UNSURE**: possible match or inference, not verified.
- Blank or "not found" means nothing public was located. No figures were invented.

**Method.** Web search, about 25 queries, plus page fetches. YouTube pages could not be opened directly, so evidence on video content comes from titles, descriptions, viewer comments in search metadata, and third-party transcript summaries. A Tickertape connector is available, but its tools cover stocks, mutual funds, screens and portfolios. It has no historical option-chain or intraday option data, so it could not verify any of the five option strategies. It also has no point-in-time quarterly history, so it could not backtest strategy 5.

---

## 1. Summary table

| # | Strategy | evidence_found | period | costs_included | red_flags | verdict | links |
|---|---|---|---|---|---|---|---|
| 1 | IBBM RSI 52/32 Nifty quarterly LEAPS option selling | Vendor videos only. A transcript summary (REPORTED) says the video shows backtest results for 2023, 2024 and 2025, with trade data "in the IBBM app". No independent log or audit. One viewer reports losses after following it from mid-Nov (REPORTED). | Shown: 2023–2025 (REPORTED). Claimed: 2022–2026. The two do not match. | Not quantified (REPORTED) | Webinar/course funnel; data gated in app; rule moved from monthly to quarterly LEAPS in Jan 2026 (viewer comment); "2 red zones" with no depth given; 3–8%/month figure not located in the LEAPS video | **WEAK** | [RSI 52/32 video](https://www.youtube.com/watch?v=wcO5SyvJeEo) · [RSI 52-32 hedged](https://www.youtube.com/watch?v=mA1xCQxsDaY) · [LEAPS version](https://www.youtube.com/watch?v=ArFhxqA13T8) · [transcript summary](https://you-tldr.com/transcript/ArFhxqA13T8) · [viewer comment video](https://www.youtube.com/watch?v=Dym8mjCV3n4) |
| 2 | IBBM Nifty intraday weekly option selling (9:30 entry, SL 18 pts, exit 3:15) | The specific video and the "published trade data" were not located. IBBM sells a paid "Intraday Dynamic Setup" for Nifty weekly intraday selling that claims a multi-year backtest. It is UNSURE whether this is the same rule. | Claimed: 1 Aug 2025 – Jul 2026 | Not found | Paid program; "data is published" claim unverified; period spans the Tuesday-expiry switch (Sep 2025), the lot change to 65 (Jan 2026) and the closing auction (Aug 2026); the 3:15 exit now coincides with the start of the closing auction | **NONE** | [IBBM Intraday Dynamic Setup (paid)](https://www.ibbm.co.in/program-details/intraday-dynamic-setup) · [IBBM playlist](https://www.youtube.com/playlist?list=PLRRlSjWCZEPkWR2wUclWasfqAIe4ddG2a) |
| 3 | A&A Trading Blog 9:30 Nifty option buying (₹180 trigger, SL 160, TGT 220, exit 9:45) | The source video exists (CONFIRMED, 13 Aug 2025, about 296K views). A follow-up "live trade" video of 19 Aug 2025 shows a discretionary deviation from the rule (REPORTED). No trade log or backtest file was found. The 70–75% claim was not found in any text source. | From Aug 2025 (launch); no stated backtest window | Not found | Discretion added after launch; private paid community; the accuracy figure has no denominator; a one-video live example is not a track record | **NONE** (only anecdotes) | [vidIQ channel stats](https://vidiq.com/youtube-stats/channel/UCqCuHlewag_cTtI5Q-YZMGw/) · [Telegram channel](https://t.me/s/aatradingblog?before=20309) |
| 4 | Sanket Thakar CMT BankNifty ₹10K BTST (9:20, ₹100 option, +50% trigger, exit next day 9:25) | Presenter credentials CONFIRMED (CMT 2019, Alpha Bot Capital founder, paid courses). The specific BTST video and any yearly P&L were not found. A recent "Nifty BTST … 50% premium trigger, overnight exit" video exists; its author and its link to Thakar are UNSURE. | Claimed: every year since 2017 | Not found | The claim spans three different BankNifty regimes, including the end of BankNifty weeklies on 13 Nov 2024; the "₹100 option" after Nov 2024 is a monthly contract with different decay; BankNifty lot size changed several times; paid courses | **NONE** | [YouTube channel](https://www.youtube.com/channel/UCqnnYEIB1u3y5XN4yLr4RlQ) · [Upsurge instructor page](https://www.upsurge.club/instructor/sanket-thakar) · [possible related video (UNSURE)](https://www.youtube.com/watch?v=9IADhg-bMSg) |
| 5 | Deepak Khatwani earnings-inflection screen (EBITDA YoY >70% or EPS >140%, 13-quarter-high OP, first trigger, RS ≥80) | Could not identify the presenter or the source video. Searches return unrelated people, plus a Medium "stock investor" blogger with no link to this screen (UNSURE). No public backtest found. | Not stated | n/a (equity screen; impact and slippage not found) | No point-in-time data disclosed; survivorship risk; the "first trigger only" rule needs exact report dates; the RS rating definition is not given | **NONE** | [Medium profile (UNSURE same person)](https://medium.com/@deepakkhatwani) |
| 6 | Lemonn "intraday option selling 2× in 1 year" (9:16 OTM2 strangle → 13:35 ATM straddle) | Lemonn is a broker app whose strategy videos carry affiliate referral codes (CONFIRMED). A 30 Oct 2026 Lemonn livestream with Darshan Rathod on "zero-adjustment" intraday selling uses an ATM straddle in two time windows, and a viewer says the backtest shown includes charges, brokerage and slippage (REPORTED). It is UNSURE whether this is the same strategy. The MDD 13.41% and >100%/yr figures were not found. | Not stated (1 year claimed) | Possibly yes (REPORTED by viewer) | Broker-sponsored content with referral links (conflict of interest); presenter sells a course; one-year window; no downloadable trade log; the 15:25 exit falls at the post-Aug-2026 auto-square-off time | **WEAK** | [Livestream, 30 Oct 2026](https://www.youtube.com/watch?v=zkUEGpl4rZU) · [Lemonn channel](https://www.youtube.com/@lemonnhq) · [Lemonn referral example](https://www.youtube.com/watch?v=_L743tDC6m8) |

**Bottom line.** None of the six has strong public evidence: an independently audited or broker-verified P&L, or a downloadable trade-by-trade log with costs. The best available is vendor backtests with self-reported results (strategies 1 and 6). Plan your own backtests as the primary evidence, and treat every headline claim as unverified.

---

## 2. Regulatory and market-structure changes that every backtest must split on (CONFIRMED)

| Date | Change | Affects |
|---|---|---|
| 13 Nov 2024 | Last BankNifty weekly expiry. NSE discontinued weeklies for BankNifty, FinNifty and Midcap Select; only Nifty 50 keeps weeklies. | #4 (BankNifty BTST) |
| 20 Nov 2024 | SEBI circular of 1 Oct 2024 takes effect: one weekly benchmark per exchange, minimum contract value raised to ₹15–20 lakh, 2% extra ELM on short options on expiry day | #1, #2, #3, #4, #6 |
| Dec 2024 / Jan 2025 | Nifty lot 25 → 75 (last weekly on old size 19 Dec 2024; first on new size 2 Jan 2025, per Zerodha) | P&L per lot, capital per trade |
| Jul 2025 | BankNifty lot 30 → 35 (monthly) | #4 |
| 1 Sep 2025 | NSE expiry moves from Thursday to Tuesday; 28 Aug 2025 is the last Thursday Nifty expiry; monthly and quarterly contracts expire on the last Tuesday | #1 (quarterly), #2, #3, #6 (weekday mix of trades) |
| 6 Jan 2026 | First Nifty weekly with lot 65 (from 75). BankNifty 35 → 30. | All Nifty and BankNifty rules |
| 3 Aug 2026 | Closing Auction Session for F&O stocks starts at 3:15 pm; F&O trading extended to 3:40 pm. One broker news site reports F&O auto square-off at 3:25 pm (REPORTED). | #2 (3:15 reference and exit), #6 (15:25 exit) |

Context (CONFIRMED, SEBI): about 91% of individual F&O traders made a net loss in FY25, and aggregate losses after costs were about ₹1.06 lakh crore.

Sources: [Zerodha, weekly discontinuation](https://zerodha.com/marketintel/bulletin/392870/discontinuation-of-weekly-derivatives-contracts-from-november-2024) · [Angel One, BankNifty last weekly date](https://www.angelone.in/news/nse-ends-weekly-expiry-for-key-index-derivatives) · [Fyers, SEBI measures](https://fyers.in/notice-board/sebi-announces-significant-reforms-in-equity-index-derivatives-framework/) · [Zerodha, Nov 2024 lot change](https://zerodha.com/z-connect/business-updates/sebis-new-rules-for-index-derivatives-heres-whats-changing) · [Fyers, Jul 2025 BankNifty lot](https://fyers.in/notice-board/revision-in-market-lot-for-index-derivative-contracts-from-25th-april-2025/) · [Business Standard, Tuesday expiry](https://www.business-standard.com/markets/capital-market-news/sebi-clears-derivatives-expiry-day-shift-for-nse-and-bse-125061700904_1.html) · [Zerodha, lot 65 schedule](https://zerodha.com/marketintel/bulletin/429705/revision-in-lot-size-of-index-derivative-contracts-from-december-30-2025) · [Value Research, closing auction](https://www.valueresearchonline.com/stories/229255/nse-closing-auction-how-it-works-and-what-it-means-for-investors/) · [Goodreturns, 3:40 close](https://www.goodreturns.in/news/nse-announces-new-f-o-trading-timings-from-august-3-equity-derivatives-market-to-trade-till-3-40-pm-1525167.html) · [Goodreturns, 3:25 square-off](https://www.goodreturns.in/news/nse-new-rule-from-today-closing-auction-session-begins-for-f-o-stocks-check-new-closing-price-rule-1525791.html) · [SEBI FY25 study (PDF)](https://www.sebi.gov.in/sebi_data/attachdocs/jul-2025/1751900271726.pdf)

---

## 3. Per-strategy detail

### 1. IBBM Academy — RSI 52/32 Nifty quarterly (LEAPS) option selling

**Where the evidence is**
- Original RSI 52/32 video, about May 2025 by page age (CONFIRMED that it exists): https://www.youtube.com/watch?v=wcO5SyvJeEo
- Hedged RSI 52-32 video, about Jul 2025: https://www.youtube.com/watch?v=mA1xCQxsDaY
- LEAPS version, uploaded 14 Jan 2026 (CONFIRMED): https://www.youtube.com/watch?v=ArFhxqA13T8
- Third-party transcript summary (REPORTED): https://you-tldr.com/transcript/ArFhxqA13T8

**Rules as described in the summary (REPORTED)**
- Signal: RSI on 1-hour candles, read at candle close. Below 32 → sell call; above 52 → sell put. Stay in the position until the opposite signal.
- Expiries: quarterly only (Mar, Jun, Sep, Dec). Roll to the next quarter if the signal comes after about the 15th of the month before expiry.
- Strikes: multiples of 500 or 1,000, premium roughly ₹300–400.
- Hedge: a long monthly option about 2% beyond the sold strike, rolled around the 18th of each month.

This is a hedged structure, not a naked put or call sale, so your backtest must include the monthly hedge leg.

**Period covered.** The summary says results are shown for 2023, 2024 and 2025 as a backtest, with no live record mentioned (REPORTED). Your brief cites 2022–2026; that span was not found.

**Costs and slippage.** The video discusses slippage and illiquidity as risks, but brokerage, taxes and transaction costs are not quantified (REPORTED).

**Post-Nov-2024 rule changes.** The example uses lot size 65. SEBI changes are not discussed (REPORTED). Viewer comments (REPORTED) show that IBBM moved its strategies from monthly to LEAPS in Jan 2026. One viewer asks whether to keep the "existing RSI 52 32 which is monthly". Another says they started RSI 52-32 and Golden Goose from mid-November and are still in loss.

**Return claims.** The LEAPS video gives no specific return figure. It says there were only two red zones in three years, without depth or duration (REPORTED). An older IBBM positional video advertises about 8% monthly returns, but it is unclear whether that is the same strategy (UNSURE): https://m.youtube.com/watch?v=KKQHTgWpFZE

**Red flags**
- Every video links a free webinar that leads to paid programs.
- Trade data is only "in the IBBM app", with no public file or URL.
- The rule set changed (monthly → LEAPS) while a live track record was supposedly being built.
- There is independent anecdotal evidence against it (the one viewer loss report).

**Verdict: WEAK.** Vendor backtest only, no costs, no independent verification. Ask IBBM for the app export (trade-by-trade, with timestamps) and reconcile it against NSE bhavcopy prices.

### 2. IBBM Academy — Nifty intraday weekly option selling (9:30 entry, exit 3:15)

**Where the evidence is.** The specific video and the "published trade data" were not located. The closest public item is IBBM's paid "Intraday Dynamic Setup", described as a hedged Nifty weekly intraday selling strategy backtested over multiple years. A PDF is offered behind enrolment. https://www.ibbm.co.in/program-details/intraday-dynamic-setup
Whether the 9:30 CE/PE rule is this product is UNSURE. Your brief's rule mentions no hedge; the product page says "fully hedged".

**Period covered.** Claimed 1 Aug 2025 onward for 12 months. That window has closed (31 Jul 2026), so a complete 12-month log should exist if it was published.

**Costs and slippage.** Not found.

**Post-Nov-2024 rule changes.** The whole window is after Nov 2024, but it spans three further changes:
- Tuesday expiry from 1 Sep 2025, which changes days-to-expiry on each weekday and therefore premium levels at 9:30.
- Lot 75 → 65 from Jan 2026.
- From 3 Aug 2026, the closing auction begins at 3:15 pm, which affects both the "previous 3:15 price" reference and the 3:15 exit.

A fixed ₹30–42 premium band and a fixed 18-point SL mean different things at different days-to-expiry.

**Red flags.** "Profitable every month" is unverified; "data is published" was not found; the product is paid.

**Verdict: NONE.** Ask IBBM for the link to the published sheet. If one exists, check it month by month against NSE 1-minute data. Check especially Sep 2025 (first Tuesday expiries) and Aug 2026 (first closing-auction month).

### 3. A&A Trading Blog — 9:30 AM Nifty option buying

**Where the evidence is**
- The source video is "Simple 9:30 AM Nifty Option Buying Strategy for Beginners and Busy Professionals", 13 Aug 2025, about 296K views per vidIQ (CONFIRMED). It has an outlier score above 100× the channel's typical video. https://vidiq.com/youtube-stats/channel/UCqCuHlewag_cTtI5Q-YZMGw/
- A follow-up video, "Live Trade Example (19 Aug 2025)" (REPORTED via a now-closed summary site, Recapio). It discusses what to do when premium is already above 180 at the start, stresses a "fair price entry" even if that means waiting until 9:35, and picks strikes by judgement. These are discretionary deviations from the stated rule.

**Period covered.** The strategy was published in Aug 2025. No backtest window or forward-test log was found.

**Costs and slippage.** Not found.

**Post-Nov-2024 rule changes.** The strategy was created after Nov 2024, so there are no old-regime claims. But the Sep 2025 Tuesday-expiry switch came about 3 weeks after launch, which changes which weekday carries the near-expiry option.

**Accuracy claim.** The 70–75% figure was not found in any text source (UNSURE whether stated). The channel separately markets a different breakout strategy at "72.33% accuracy" (REPORTED).

Arithmetic check, computed by the auditor and not from any source: SL is −20 points and target is +40 points on a ₹180 premium. Before costs, any win rate above about 33% breaks even, but time exits at 9:45 that hit neither level make the real distribution unknown. A 70%+ hit rate would therefore be a strong claim that needs a full log.

**Red flags.** The rule is already being adjusted ("fair price", 9:35); the channel runs a Private Community; the evidence is single-day live examples; the accuracy figure has no denominator.

**Verdict: NONE** (anecdotal only). The rule is fully mechanical, so it is easy to test yourself on NSE 1-minute option data from Jan 2025 onward. Split the test at 1 Sep 2025.

### 4. Sanket Thakar CMT — BankNifty ₹10K BTST

**Where the evidence is.** The presenter's profile is CONFIRMED:
- CMT charter in 2019, trading since 2007, founder of Alpha Bot Capital (prop trading plus teaching).
- Sells courses on Upsurge.

https://www.youtube.com/channel/UCqnnYEIB1u3y5XN4yLr4RlQ · https://tradersgurukul.com/speaker/443371/view · https://www.upsurge.club/instructor/sanket-thakar

The specific BankNifty BTST video and any year-by-year results were not found. A recent video (about Nov 2026) teaches a Nifty BTST option-buying rule with "a 50% option premium movement trigger and an overnight exit approach". It matches the structure, but the channel and author were not verified, and it is Nifty, not BankNifty (UNSURE). https://www.youtube.com/watch?v=9IADhg-bMSg

**Period covered.** Claimed 2017 to now. Not found.

**Costs and slippage.** Not found.

**Post-Nov-2024 rule changes.** This is the biggest structural problem of the six:
- BankNifty weekly options ended on 13 Nov 2024 (CONFIRMED). Any "option nearest ₹100 at 9:20" since then is on a monthly contract, which has slower decay and a different gamma than the weeklies the earlier years used.
- BankNifty weekly expiry also moved to Wednesday in Sep 2023 (CONFIRMED), changing the overnight-hold economics again.
- BankNifty lot size changed in Nov 2024, Jul 2025 and Jan 2026 (CONFIRMED). So "₹10K capital" buys a different number of lots in different periods.

"Profitable every year since 2017" therefore pools at least three different instruments.

**Red flags.** Long multi-regime claim with no log; paid courses; BTST means overnight gap risk, and both SL and target are fixed percentages.

**Verdict: NONE.** In your own test, report results separately for 2017–Aug 2023, Sep 2023–13 Nov 2024 (weekly, Wednesday), and 14 Nov 2024 onward (monthly only).

### 5. Deepak Khatwani — earnings-inflection screen

**Where the evidence is.** The presenter could not be identified. Searches returned several unrelated people with the same name, and a Medium blogger who calls himself a "Stock Investor", with no posts on this screen found (UNSURE same person). No video, screen link (Screener.in, Trendlyne, Tickertape) or backtest was located.

**Period covered.** Not found. **Costs and slippage.** Not found.

**Post-Nov-2024 rule changes.** Not applicable; this is an equity screen.

**Red flags for your own backtest (methodology, not findings)**
- "First trigger only" and "13-quarter high" need point-in-time results dates. Most free screeners show restated or current-consolidated figures, which creates look-ahead risk.
- EBITDA YoY >70% fires often after a weak base quarter (base effects).
- RS rating ≥80 is a proprietary-style metric (IBD-like); its exact formula must be fixed in advance.
- Delisted and merged names must be included to avoid survivorship bias.

**Verdict: NONE.** Ask the presenter for the exact screen URL and the definitions. The Tickertape connector here cannot supply point-in-time quarterly history, so it is not suitable for this backtest.

### 6. Lemonn — "intraday option selling 2× in 1 year"

**Where the evidence is**
- Lemonn is a broking app (CONFIRMED). Its option-strategy videos carry "Download Lemonn app using my referral code" text. https://www.youtube.com/watch?v=_L743tDC6m8 · https://www.youtube.com/watch?v=y-0mRAkVImo
- A possible match is the livestream "Zero-Adjustment Strategy: Rethinking Intraday Options Selling | Ft. Darshan Rathod", 30 Oct 2026. https://www.youtube.com/watch?v=zkUEGpl4rZU
  - A viewer comment says the backtest results were shown with charges, brokerage and slippage (REPORTED).
  - The same comment describes the strategy as "creating an ATM straddle in 2 different timeframes", which fits the two-leg structure in your brief (UNSURE same strategy).
- The same channel also has "This Option Selling Strategy Has Never Lost Money in a Year! (5-Year Backtest)" with Rathod (CONFIRMED title; contents not checked).

**Period covered.** One year is claimed. The exact dates were not found.

**Costs and slippage.** Possibly included (REPORTED by viewer). Not verified.

**Drawdown and return figures.** MDD 13.41% and >100%/yr were not found in any text source.

**Post-Nov-2024 rule changes.** The claim is recent, so it is mostly post-regime. But a 15:25 exit after 3 Aug 2026 falls at the reported F&O auto square-off time (3:25 pm, REPORTED), and the closing auction now runs from 3:15 pm. Results before and after 3 Aug 2026 should be compared.

**Red flags**
- Conflict of interest: a broker promotes high-turnover intraday selling with affiliate codes.
- The presenter sells a course on Upsurge (CONFIRMED).
- A one-year window is short for a short-volatility strategy.
- A precise MDD (13.41%) without a published equity curve or trade list cannot be checked.

**Verdict: WEAK.** A cost-inclusive vendor backtest is plausible, but it is unverified and conflicted. The rule is mechanical, so test it yourself from Jan 2025 onward. Split at 1 Sep 2025 and 3 Aug 2026, and model Tuesday (expiry-day) trades separately because of the 2% extra ELM and gamma.

---

## 4. Evidence requests to send before backtesting

| # | Ask for |
|---|---|
| 1 | IBBM app export of every RSI 52/32 trade, with timestamps, strikes, hedge legs and P&L, from the first live date. State whether it is live or backtest. |
| 2 | The URL of the "published" 12-month trade data for the 9:30 intraday rule, Aug 2025 – Jul 2026 |
| 3 | A&A: a full log since 13 Aug 2025 covering every 9:30–9:45 window, including no-trigger days and time exits |
| 4 | Thakar: the exact video link plus a yearly P&L table, with the instrument used each year (weekly or monthly) |
| 5 | Khatwani: the screen link, data source, RS formula, and the list of past triggers with announcement dates |
| 6 | Lemonn/Rathod: the backtest file (CSV) with cost assumptions, slippage per leg, and dates |

---

**Sources** (all accessed 2026-12-03): links are inline above. Third-party transcript summaries (you-tldr, Recapio) are secondary and are marked REPORTED.
