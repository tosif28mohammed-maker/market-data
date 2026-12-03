# Packet_2026-12-03_04 — Analysis of 15 videos

Notes: 'number not given' = the speaker gave no number. 'CLAIM' = speaker's statistic, to test. 'Analyst's proposal' = my suggested operationalization, not the speaker's. Promotions, P&L boasts and generic advice are excluded.


---

### Video 1: Catch Breakouts BEFORE They Happen: Pro Price–Volume Technique | Bharat Jhunjhunwala | WzaKOGQIh4o

**Useful: PARTLY**

**A. Key points**

1. Idea: enter inside the base before the breakout, not after it; news-driven breakouts often trap late buyers.
2. Price signs before a breakout: (a) tight consolidation just below a resistance zone; (b) the price range and candle size shrink (compression); (c) higher lows form; (d) pressure builds until the breakout.
3. Volume signs: volume falls on pullbacks and during consolidation; volume is higher on green-close days than on red-close days inside the base; near resistance there are no big red candles and red candles have low volume (supply is being absorbed).
4. Wyckoff spring: a short break below base support that shakes out weak holders and makes them drop the stock from their watchlist, then a quick move back up.
5. Example pattern shown: cup and handle (accumulation, then compression).
6. Expected gain per trade: '2 1%' as heard (transcript may be wrong; probably ~2%).
7. Says three strategies are covered, but they are not in the filtered transcript. Lookback, % distance from resistance and volume ratio: number not given.

**B. Rules**

**V1-R1 — Pre-breakout accumulation buy (contraction near resistance + up-volume > down-volume)**
- Type: swing | Market: Indian stocks | Timeframe: daily (implied)
- Entry: Buy inside the base before the breakout; exact trigger: number not given
- Stop: number not given (logical choice: below the last higher low or the base low)
- Exit: number not given; speaker expects ~2% per trade
- Conditions: Price within a zone just under resistance (distance: number not given); candle ranges shrinking; higher lows; volume falling on pullbacks; total volume on green-close days > on red-close days in the base; no high-volume red candles near resistance. Analyst's proposal for testing (not the speaker's): base of 15–40 bars within 5% of the 60-day high, ATR5/ATR20 < 0.7, up-day volume / down-day volume > 1.3
- Data needed: Daily OHLCV, resistance (prior swing high) detection
- Testable: partly | Claim: ~2% gain per trade ('2 1%' as heard, transcript may be wrong) | Clarity: medium

**V1-R2 — Wyckoff spring entry**
- Type: swing | Market: Indian stocks | Timeframe: daily (implied)
- Entry: After a base forms, price briefly breaks below base support, then closes back inside the base: buy on the reclaim
- Stop: number not given (logical choice: below the spring low)
- Exit: number not given
- Conditions: A valid base/accumulation as in V1-R1; how deep or how long the break can be: number not given; volume at the spring: number not given
- Data needed: Daily OHLCV
- Testable: yes (once base and break depth are defined) | Claim: none | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** Repackages VCP/Wyckoff ideas; the most usable part is the up-day vs down-day volume ratio inside the base. Weakness: no thresholds, no stop, no exit. Entering before confirmation adds failed-base risk, and a ~2% target is small for that risk.


---

### Video 2: How To Create Your Own Trading Strategy | Trading For Beginners | Trading Strategies | Neeraj joshi | _2Po_glAb5c

**Useful: PARTLY**

**A. Key points**

1. Intraday timeframes: 5m, 15m or at most 1h for entry.
2. Example strategy: trade reversals rather than breakouts ('most breakouts are fake'), using swing-high/swing-low S/R and liquidity sweeps.
3. Short entry: price sweeps above a swing high, then a bearish engulfing candle forms. Long is the mirror after a sweep below a swing low (only the short side was described in detail).
4. Stop just beyond the sweep extreme (a small margin; number not given). Target: the opposite swing high/low minus a small margin.
5. Risk per trade: stop loss ≤ 2% of capital.
6. Backtest claims: win rate first 40%; 1m and 5m did not work, 15m worked, 30m was weaker; on 15m 64% profitable trades; using 10% of capital per trade, and with full capital +38% total return, +35% after commission (test period: number not given).
7. Parameter sensitivity (unnamed input, probably swing lookback): 1→6%, 2→5%, 3→3%, 4→17%, 5→7%, 6→35%, 7→4%, 10→−1.52%.
8. Other markets: ETH works on 15m (number not given), Gold +14%, XAU gold +3.5%, another instrument −13%, Nasdaq 100 +1%, Nifty −12%.

**B. Rules**

**V2-R1 — Liquidity-sweep + engulfing reversal at swing high/low**
- Type: intraday | Market: Crypto (BTC; ETH), Gold; failed on Nifty | Timeframe: 15 min
- Entry: Short: price trades above the prior swing high (sweep), then a bearish engulfing candle closes; enter on the close. Long: the mirror after a sweep of a swing low + bullish engulfing
- Stop: Slightly beyond the sweep high/low (buffer: number not given); risk ≤ 2% of capital
- Exit: Opposite swing low/high minus a small buffer (number not given)
- Conditions: Swing lookback parameter: best = 6 (unnamed setting); 15m only
- Data needed: 15m OHLC for BTC, ETH, Gold, Nifty; commission model
- Testable: yes | Claim: 64% win rate; +38% return (+35% after fees) on BTC 15m; Gold +14%; Nifty −12%; parameter 6 = 35% vs 7 = 4% | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** Shows a sensible build-and-test workflow. Weakness: one parameter step moves the result from 35% to 4%, which is a textbook overfitting sign. It loses on Nifty (−12%), and the 40% vs 64% win-rate figures are not reconciled. The broker promotion was ignored.


---

### Video 3: Option Selling Ke Liye Kitna Capital Chahiye? | Nifty 2026 Sach | Theta gainers | Theta Gainers | _gJ8hpZJSmM

**Useful: YES**

**A. Key points**

1. 2026 market facts as stated: Nifty lot size 65; weekly expiry moved from Thursday to Tuesday; only Nifty has a weekly expiry on NSE, and all other NSE products are monthly.
2. India VIX at 12.97 (~13): called a good zone where premiums are still decent and volatility is low. VIX has fallen ~50% from its spike ('57% / 57 points' as heard, transcript may be wrong); war and Trump–Iran headline effects are fading.
3. Expected return of option selling: 20–25% per year (CLAIM).
4. Capital tiers: below ₹2L: don't sell options; build capital; learn with 1-lot debit spreads. At ₹3L: 1-lot strangle, iron condor or straddle; deployed capital ₹1.3–1.6L; monthly target ₹6–10K (2–3%); a great month ≈ ₹20K max (3–4%). At ₹10L: 3–5 lots and several strategies (IC, debit or credit spreads, straddle, strangle, multi-expiry hedges); target ₹25–60K per month. (The '₹1 lakh' heard in the 10L section is probably 10L; transcript may be wrong.)
5. Strangle math: sell a put ~2.5% below and a call (distance probably similar; call distance not stated); at low VIX each leg is ~₹40; ×65 = ~₹5,000 credit; margin ₹1.1–1.3L (up to ₹1.5L depending on broker).
6. 50% rule: use only 50% of capital as margin (so ₹3L for one strangle), keeping ₹1.5L free.
7. Stop loss: when the sold premium doubles (₹40 → ₹80). Size so the worst single loss (VaR) stays within 10–12% of capital.
8. Overnight gap risk is rising (war, oil), so always use a stop loss or a bought hedge.
9. Hybrid: ETF returns 7–12%; pledge ETFs for margin; overall 20–25%/yr target.

**B. Rules**

**V3-R1 — Capital-tier sizing for option selling**
- Type: options | Market: Nifty options | Timeframe: monthly
- Entry: Below ₹2L: no selling, only 1-lot debit spreads. ≥ ₹3L: 1 lot of strangle/IC/straddle. ₹10L: 3–5 lots, several strategies
- Stop: See V3-R2
- Exit: Monthly target: 3L → ₹6–10K (2–3%), max ~₹20K; 10L → ₹25–60K
- Conditions: Margin used ≤ 50% of capital
- Data needed: Broker margin per strategy; account P&L
- Testable: partly | Claim: Option selling expected 20–25%/yr; best month 3–4% | Clarity: high

**V3-R2 — Nifty weekly short strangle ~2.5% OTM with 2x stop and 50% margin cap**
- Type: options | Market: Nifty weekly options (Tuesday expiry, lot 65) | Timeframe: weekly
- Entry: Sell a put ~2.5% below spot and a call (call distance not stated; probably ~2.5% above); each leg ~₹40 when VIX ~13; credit ~₹5,000 per lot; entry day/DTE: number not given
- Stop: Exit when sold premium reaches 2x (₹40 → ₹80); whether per leg or combined is unclear; or carry a bought hedge overnight
- Exit: number not given (hold toward expiry implied)
- Conditions: India VIX ~13 (12.97) seen as favourable; margin used ≤ 50% of capital; worst-case loss ≤ 10–12% of capital
- Data needed: Nifty weekly option chain history, India VIX, margin calculator
- Testable: yes | Claim: Roughly 1:1 monthly risk:reward; 2–3% per month on ₹3L | Clarity: medium

**V3-R3 — ETF + pledge + conservative option selling**
- Type: investing | Market: Index ETFs + Nifty options | Timeframe: yearly
- Entry: Invest in ETFs, pledge them for margin, run conservative option selling
- Stop: number not given
- Exit: number not given
- Conditions: ETF return assumed 7–12%
- Data needed: ETF returns, pledge haircut, strategy P&L
- Testable: partly | Claim: Combined 20–25% per year | Clarity: medium

**C. Forecasts to track**

- India VIX keeps falling and the war/Trump–Iran headline effect fades. Time frame: number not given (video date not given; track from 2026-12-03).
- Nifty: the low is in; sideways ('time pass') then up. Time frame: number not given.

**D. Comment:** Concrete risk framework: 50% margin cap + 2x premium stop + 10–12% worst-case loss, plus an up-to-date market structure (lot 65, Tuesday weekly, Nifty-only weekly). Weakness: the 2x stop is ambiguous (per leg or combined), the 2.5% OTM ≈ ₹40 figure depends on DTE (not given), and the return figures are not backtested.


---

### Video 4: THE UNIVERSITY OF BERKSHIRE HATHAWAY (BUFFETT & MUNGER ADVICE) | The Swedish Investor | bcn73uiKmig

**Useful: PARTLY**

**A. Key points**

1. $1,000 in the S&P 500 from 1965: +12,717% total; Berkshire much higher (number not given in transcript).
2. Judge returns after inflation: 10%/yr nominal with 10% inflation = 0 real gain.
3. Regular fixed-coupon bonds lose value when inflation rises.
4. A record $40M artwork returned only ~13%/yr since it was created vs ~20%/yr for Buffett/Munger: non-productive assets lag.
5. Invest in productive assets (businesses) to beat inflation.
6. Volatility is not risk: Buffett calls it silly to rate an investment alternating 20%/80% per year as riskier than a steady 5%.
7. Fish where the fish are: markets with fewer competitors or investors (the US market has 'too many boats').
8. Share-of-mind principle: the brand that comes to mind first in its category (soft drinks, shaving…) has pricing power and can cost ~20% more than rivals.
9. Pay yourself first: save 10% of income (generic).

**B. Rules**

**V4-R1 — Real-return hurdle: prefer productive assets over fixed-coupon bonds/art when inflation is a risk**
- Type: investing | Market: Global/any | Timeframe: long-term
- Entry: Choose assets that produce cash (equities) over fixed-coupon bonds and non-productive assets
- Stop: number not given
- Exit: number not given
- Conditions: Compare returns net of inflation
- Data needed: CPI, asset returns
- Testable: partly | Claim: Art ~13%/yr vs B&M ~20%/yr | Clarity: medium

**V4-R2 — Share-of-mind / pricing-power filter**
- Type: investing | Market: Global/any | Timeframe: long-term
- Entry: Buy companies whose brand is first-recalled in their category and can charge ~20% more than competitors without losing share
- Stop: number not given
- Exit: number not given
- Conditions: Brand dominance; price premium ~20%
- Data needed: Gross margin vs peers, market share, price premium
- Testable: partly | Claim: If share of mind exists, the market will follow | Clarity: medium

**V4-R3 — Volatility ≠ risk**
- Type: investing | Market: any | Timeframe: long-term
- Entry: Do not reject a high-return asset only because of yearly swings (20%/80% example vs a steady 5%)
- Stop: number not given
- Exit: number not given
- Conditions: none given
- Data needed: Return series
- Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**

- None.

**D. Comment:** Classic, well-known Buffett/Munger principles; little that is new for trading. Weakness: the 20%/80% vs 5% example ignores drawdowns, sequence risk and leverage, which matter for a retail trader.


---

### Video 5: RSI 52/32 Options Selling Strategy | Nifty Options Trading | Fully Hedged Options Selling Strategy | IBBM Academy | be45iM5M10c

**Useful: YES**

**A. Key points**

1. Fully rule-based, positional, hedged Nifty option-selling setup; Nifty only (not for Sensex, Bank Nifty or stocks).
2. Indicator: RSI on Nifty 1-hour candles with levels changed from 70/30 to 52 (upper) and 32 (lower). RSI period: number not given.
3. Act only on 1h candle close: RSI closes above 52 → sell a put; closes below 32 → sell a call. Example signal: RSI 31.50.
4. Instrument ('LEAPS' = quarterly expiries Mar/Jun/Sep/Dec): a Jan/Feb signal → Mar; Apr/May → Jun; Jul/Aug → Sep; Oct/Nov → Dec. A signal in a quarterly month itself goes to the next quarter (e.g., Sep → Dec; Mar → Jun).
5. Strike: OTM, a multiple of 500 (for liquidity), premium ₹200–400.
6. Hedge: buy a monthly option of the same type ~2% away from the sold strike (further OTM).
7. Hold until the opposite signal (stop and reverse): a sold call stays on until the 1h RSI closes above 52, however long that takes (example 12–15 days).
8. Check every hour (automation offered; promotion ignored).
9. Claims: ~2–3 trades per month (average 3); points per year: 2024 ~1,100, 2025 ~1,500 (2022–2023 points not given); average monthly return: 2022 3%, 2023 ~6%, 2024 6%, 2025 8%, 2026 >5% (Jan–Sep). Capital base for the %: number not given.
10. The 'updated / high-end version' promised in the video is not in the transcript.

**B. Rules**

**V5-R1 — RSI 52/32 (1h) stop-and-reverse Nifty quarterly option selling with monthly 2% hedge**
- Type: options | Market: Nifty options (quarterly sold, monthly hedge) | Timeframe: 1 hour signal; positional (days–weeks)
- Entry: On 1h candle close: RSI > 52 → sell OTM put; RSI < 32 → sell OTM call. Next quarterly expiry (Mar/Jun/Sep/Dec; in a quarterly month use the next quarter), strike a multiple of 500, premium ₹200–400. Buy a monthly same-type hedge ~2% further OTM
- Stop: No separate stop: the position is reversed on the opposite signal
- Exit: Close the sold call when 1h RSI closes > 52 (then sell a put); close the sold put when 1h RSI closes < 32 (then sell a call)
- Conditions: RSI period: number not given; monthly hedge roll rule: number not given; RSI between 32 and 52 = keep the current position
- Data needed: Nifty 1h OHLC; historical quarterly and monthly Nifty option prices
- Testable: yes | Claim: 2–3 trades/month; 2024 ~1,100 pts; 2025 ~1,500 pts; avg monthly 3% (2022), 6% (2023), 6% (2024), 8% (2025), >5% (2026 to Sep) | Clarity: high

**C. Forecasts to track**

- None.

**D. Comment:** Unusually mechanical and low-frequency, so a good backtest candidate (test the RSI signal first on Nifty futures, then on options). Weakness: no stop besides reversal. Quarterly shorts with monthly hedges leave gaps at each roll, and the asymmetric 52/32 levels give a long bias that may be fitted to the 2022–26 uptrend. The % returns have no stated capital base.


---

### Video 6: Price Volume Breakout Stocks in Google Sheet | DIY Stock Screener [2025] | SheetMetric | cXkRhgCLk4I

**Useful: PARTLY**

**A. Key points**

1. A Google Sheets screener over ~2,000 NSE stocks using GOOGLEFINANCE (price, priceopen, marketcap, changepct, volume, volumeavg); history for the 5-day average.
2. Filters (editable): market cap > ₹5,000 Cr (10,000 also shown; ~700 stocks pass at 5,000); today's volume / 30-day average volume > 2 (one example at 13x); today's volume / 5-day average > a threshold (number not given); % change vs previous close > 2 or 3; hard-coded: close (LTP) > open (green candle).
3. Together, close > open and % change > 0 give a '2-day trend' check.
4. Live use: the session is ~6.5 hours and volume builds through the day, so early in the session few stocks qualify.
5. Second view: a daily manual log (~2 min/day) of which stocks appeared on which date (e.g., one stock appeared on 2 Apr and 21 Apr), to spot repeats.
6. Entry/exit is left to the user's own criteria (none given).

**B. Rules**

**V6-R1 — EOD price-volume breakout screen**
- Type: swing | Market: NSE stocks (~2,000 universe) | Timeframe: daily
- Entry: Screen only; entry: number not given (test: buy next-day open)
- Stop: number not given
- Exit: number not given
- Conditions: Market cap > ₹5,000 Cr; volume / 30-day avg > 2; volume / 5-day avg > threshold (number not given); % change > 2–3%; close > open
- Data needed: Daily OHLCV, market cap, 30-day and 5-day average volume
- Testable: yes | Claim: none (example: a stock at 13x volume) | Clarity: high

**C. Forecasts to track**

- None.

**D. Comment:** Not a strategy but a ready, reproducible data filter; the repeat-appearance log is a nice idea. Weakness: no entry/exit. The 5-day average is built from today−8 calendar days with LIMIT 5, which may take the oldest rows or include today's volume and distort the multiple. Intraday runs understate volume.


---

### Video 7: Option Selling For Beginners | Credit Spreads Strategy Explained | Mahatmaji Technical | egcDg-6iPFQ

**Useful: PARTLY**

**A. Key points**

1. Claims: option sellers make money 80% of the time; 95 of 100 traders lose money, and the ~5% who win are sellers (CLAIMs).
2. Capital: naked call/put selling needs ~₹2.5L; buying ~₹15K; a credit spread needs ~'58' (as heard, likely ₹58K; transcript may be wrong). Spreads need ~10x the capital of buying.
3. Use the 30-minute chart only. Speaker says traders using 3/5/15-minute charts were ruined (CLAIM).
4. Mark resistance on the 30m chart; at resistance, build a bear call credit spread (bull put spread at support implied, not stated).
5. Premium-based strikes: Nifty: sell the ~₹30 premium and buy ~₹10–15 (₹10–12 also said) as hedge. Bank Nifty: sell ~₹50 and buy ~₹25 (example: sold ₹50, bought ₹23).
6. Higher conviction → wider gap between strikes (number not given).
7. Example loss: ~₹500 per lot if the market moves against within 5 minutes. Bank Nifty example: from 54,900 the trade has an '8% range' before loss (as heard, transcript may be wrong).
8. Held to expiry for theta decay; no stop given.
9. Return claims: ~2% per trade; 3–7% per month is 'more than enough'.
10. Election example: market fell 5–7% when the ruling party lost its majority (250 seats).

**B. Rules**

**V7-R1 — 30-min resistance bear call spread by premium (Nifty sell ₹30 / buy ₹10–15; Bank Nifty sell ₹50 / buy ₹25)**
- Type: options | Market: Nifty, Bank Nifty options | Timeframe: 30 min chart; hold to expiry
- Entry: At a 30m resistance: sell a call priced ~₹30 (Nifty) or ~₹50 (Bank Nifty); buy a further-OTM call priced ~₹10–15 (Nifty) or ~₹25 (Bank Nifty). Mirror put spread at support (implied)
- Stop: number not given
- Exit: Hold to expiry
- Conditions: Resistance from the 30m chart; strike gap wider when conviction is higher (number not given)
- Data needed: 30m index OHLC, option chain prices by premium
- Testable: yes | Claim: Sellers win ~80% of the time; ~2% per trade; 3–7% per month | Clarity: medium

**V7-R2 — Use 30-minute chart, avoid 3/5/15-minute charts for decisions**
- Type: other | Market: Indian index options | Timeframe: 30 min
- Entry: Decide only on 30m closes
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Intraday OHLC
- Testable: partly | Claim: Everyone using 5/15m was ruined (CLAIM) | Clarity: low

**C. Forecasts to track**

- None.

**D. Comment:** Premium-based strike selection (₹30/₹10) is concrete and easy to backtest. Weakness: no stop, the 80%-win claim is unsupported, and the 8% buffer does not fit a ₹50 premium. Bank Nifty no longer has a weekly expiry (per Video 3), so the premium numbers need resetting for monthly expiries.


---

### Video 8: 🔴 3 EMA Strategies That NEVER LOSE — EVER! | Trader DNA | etCWLTLa6wA

**Useful: PARTLY**

**A. Key points**

1. An EMA slope or cross alone is not a trend signal; confirm with structure (higher highs and higher lows, or lower highs and lower lows).
2. Favourite: 50 EMA for trend; 200 EMA for long-term; 20 EMA for scalping; also 100 EMA.
3. Uptrend confirmed only when price is above the 50 EMA AND closes above the previous swing high after a higher low (a weak close is not enough). Downtrend: the mirror.
4. When price touches the 50 EMA and goes sideways: mark the previous swing high and swing low before the touch; a break above or below gives the trend direction.
5. EMA as dynamic S/R: price respected the 50 EMA more than the 20 EMA on the example chart.
6. 'Sniper' setup: uptrend above the 50 EMA + pullback into the EMA that lines up with a level that flipped from resistance to support (tested several times) + a confirmation candle (hammer or engulfing, or a lower-timeframe structure).
7. Bearish version: trend below the 20 EMA; pullback into old support (now resistance) at the 20 EMA; bearish candle. Risk:reward '13' as heard (probably 1:3; transcript may be wrong).
8. EMA selection: test 20, 30, 50, 75, 100, 150 and 200 EMAs on each instrument and use the one price respects (example: 200 for the big trend, 50 for short-term entries). Claim: raises accuracy to up to 80%.
9. The title's 'never lose' is false by nature.

**B. Rules**

**V8-R1 — 50-EMA + structure trend filter**
- Type: swing | Market: Forex (example); any | Timeframe: number not given
- Entry: Long bias only when close > 50 EMA AND price has made a higher low then closed above the prior swing high; short is the mirror
- Stop: number not given
- Exit: number not given
- Conditions: Swing definition: number not given
- Data needed: OHLC, EMA50, swing points
- Testable: yes | Claim: none | Clarity: medium

**V8-R2 — EMA-touch range break**
- Type: swing | Market: any | Timeframe: number not given
- Entry: When price touches the 50 EMA, mark the last swing high and swing low before the touch; buy on a close above the swing high, sell on a close below the swing low
- Stop: number not given (logical choice: the opposite side of the range)
- Exit: number not given
- Conditions: none
- Data needed: OHLC, EMA50, swing points
- Testable: yes | Claim: none | Clarity: medium

**V8-R3 — Sniper pullback: EMA + flipped S/R + confirmation candle**
- Type: swing | Market: Forex (example); any | Timeframe: number not given
- Entry: Uptrend above the 50 EMA; pullback into the 50 EMA at a former resistance now support (tested several times); enter on a hammer or bullish engulfing. Bearish: below the 20 EMA, pullback to former support now resistance, bearish candle
- Stop: number not given
- Exit: Risk:reward 1:3 ('13' as heard, transcript may be wrong)
- Conditions: Number of prior level tests: 'multiple' (number not given)
- Data needed: OHLC, EMA20/50, S/R levels, candle patterns
- Testable: partly | Claim: Up to 80% accuracy (with tuned EMA); title claims 'never lose' | Clarity: medium

**V8-R4 — Per-instrument EMA period selection**
- Type: other | Market: any | Timeframe: any
- Entry: Test EMA 20/30/50/75/100/150/200 and pick the one with the most clean bounces
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: OHLC history
- Testable: yes (needs out-of-sample check) | Claim: Accuracy up to 80% | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** The structure-plus-EMA confirmation and the range-break-after-EMA-touch rule are codable. Weakness: no stop, no timeframe, and picking the EMA that 'worked' on past data is hindsight fitting; validate out of sample. The 'never lose' and 80% claims are marketing.


---

### Video 9: One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom | Personal Finance & NFO | iaxAKwcPj34

**Useful: YES**

**A. Key points**

1. Lynch categories: slow growers grow ~2–4%/yr (like the economy); stalwarts grow earnings ~10–12%/yr; buy them for a 30–50% gain, then sell and rotate; fast growers are small aggressive firms growing 20–25%+/yr.
2. Cyclicals can lose 80% in a recession (a defensive like Unilever ~10%). In cyclicals a very low PE often marks the end of the good times.
3. PE math: price 15 / EPS 1 = PE 15. PE equal to growth (15 and 15) = fair; PE 10 with 20% growth = bargain; PE 30 with 15% growth = expensive.
4. Inventory red flag: sales +10% but inventory +30% means clearance sales and a margin hit.
5. Customer concentration: if ≥50% of sales go to one buyer (a government contract or a giant retailer), that buyer 'owns you'.
6. Risk check: can you stomach a 20% drop without selling? Never invest money needed soon (e.g., tuition).
7. A small stock can drop 30%. Diversification point: if the index rises 20% but your company goes bankrupt, you lose everything.
8. Market timing: waiting in cash for a dip can miss a 100% rally.
9. Process: use your 9-to-5 knowledge to find leads, then do a 'two-minute drill' (story) plus a numbers check (categorize, PE, debt).
10. 2026 theme: the 'Lynch play' may be boring firms using AI for efficiency (example: claims processed 50% faster; logistics 10% faster), not flashy startups.
11. 'Market up maybe 15% … market up 30% or more' is mentioned, but the context was removed (possibly the cocktail-party indicator); rule not clear.

**B. Rules**

**V9-R1 — PEG valuation screen**
- Type: investing | Market: Indian/any equities | Timeframe: long-term
- Entry: Buy when PE ÷ EPS growth (%) is well below 1 (example: PE 10, growth 20 → 0.5); avoid when it is ~2 (PE 30, growth 15); ~1 = fair
- Stop: number not given
- Exit: number not given
- Conditions: Growth must be sustainable (number not given)
- Data needed: PE, EPS growth (3–5 yr)
- Testable: yes | Claim: none | Clarity: high

**V9-R2 — Stalwart rotation**
- Type: investing | Market: Large caps | Timeframe: medium-term
- Entry: Buy stalwarts (EPS growth 10–12%/yr)
- Stop: number not given
- Exit: Sell after a 30–50% gain and rotate into another stalwart
- Conditions: none
- Data needed: EPS growth, price
- Testable: yes | Claim: none | Clarity: high

**V9-R3 — Cyclical low-PE trap**
- Type: investing | Market: Cyclical sectors (metals, autos, etc.) | Timeframe: cycle
- Entry: Avoid buying cyclicals because the PE is very low (it often means peak earnings)
- Stop: number not given
- Exit: number not given
- Conditions: Stock is cyclical
- Data needed: PE history, earnings cycle
- Testable: yes | Claim: Cyclicals can fall 80% in a recession | Clarity: medium

**V9-R4 — Inventory-vs-sales red flag**
- Type: investing | Market: Retail/manufacturing | Timeframe: quarterly/yearly
- Entry: Avoid or exit when inventory growth is far above sales growth (example: inventory +30% vs sales +10%)
- Stop: number not given
- Exit: number not given
- Conditions: Inventory growth > sales growth (gap threshold: number not given; example 3x)
- Data needed: Balance sheet inventory, sales
- Testable: yes | Claim: none | Clarity: high

**V9-R5 — Customer-concentration red flag**
- Type: investing | Market: any | Timeframe: long-term
- Entry: Avoid when ≥50% of sales come from one customer
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Customer disclosure / annual report
- Testable: partly (data hard) | Claim: none | Clarity: high

**V9-R6 — Fast-grower bucket**
- Type: investing | Market: Small/mid caps | Timeframe: long-term
- Entry: Look for small firms growing earnings 20–25%+/yr
- Stop: number not given
- Exit: number not given
- Conditions: Check PE and debt
- Data needed: EPS growth, PE, debt
- Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**

- Theme for 2026: boring companies that adopt AI for operating efficiency will be the overlooked winners (time frame: 2026, end date not given).

**D. Comment:** Well-known Lynch ideas, but they turn into clean Indian screens (PEG, inventory vs sales, customer concentration, low-PE cyclical trap). Weakness: PEG ignores debt, cash and cycle position, and the AI-adoption theme is a narrative, not a testable rule.


---

### Video 10: 2016 Berkshire Hathaway Annual Meeting (Full Version) | Investor Archive | iciNJLMpACQ

**Useful: PARTLY**

**A. Key points**

1. Buyback rule (2016): Berkshire buys back stock at ≤ 1.2x book value (raised from a 10% premium, 1.1x, to 20%). Buffett says the price came close to but never hit 1.2x in Jan–Feb 2016. (Analyst note: the policy was changed in 2018 to an intrinsic-value judgment, so this is historical only.)
2. Low-capital-intensity businesses are better than regulated utilities like Berkshire Hathaway Energy, which earns ~11–12% on capital.
3. Cash > $60B soon, including ~$8.3B expected in June 2016 when Kraft Heinz calls its preferred shares.
4. Investment and derivative gains since 1999: ~$32B after tax (~$50B pre-tax).
5. Energy: $3.6B wind investment announced; $30B renewables pledge.
6. Reinsurance: supply has risen (including from investment managers) while demand has not, so pricing is weak.
7. Western railroad market caps fell 30–35% in 15 months as growth projections dropped (BNSF question).
8. Auto deaths ~40,000 a year; driving and distracted driving rose, which hit GEICO's loss ratio. GEICO passed Allstate.
9. Banks: capital rules since 2009 lower bank ROE (1% capital ratios = big profits but systemic risk).
10. Pension funds and endowments pay '2 and 20' fees to consultants and managers; few managers succeed ('needle in a haystack').
11. Pattern recognition in people and businesses matters, but it is not 100% reliable.

**B. Rules**

**V10-R1 — Buy BRK near the 1.2x book-value buyback floor (historical 2012–2018)**
- Type: investing | Market: Berkshire Hathaway (US) | Timeframe: long-term
- Entry: Buy BRK when P/B ≤ ~1.2x (company buyback floor)
- Stop: number not given
- Exit: number not given
- Conditions: Only while the 1.2x policy applied (to 2018)
- Data needed: BRK price, book value per share
- Testable: yes (historical) | Claim: Price did not hit 1.2x in Jan–Feb 2016 per Buffett | Clarity: high

**V10-R2 — Prefer low capital-intensity businesses**
- Type: investing | Market: any | Timeframe: long-term
- Entry: Prefer businesses needing little capital over capital-heavy ones earning ~11–12% on capital
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: ROCE, capex/sales
- Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**

- GEICO to pass State Farm in US auto insurance share by Buffett's 100th birthday (Aug 2030; stated as a hope).

**D. Comment:** Mostly historical corporate Q&A with little trading value. The 1.2x book buyback floor was a real, testable price-support signal, but it is no longer valid after 2018. The reinsurance oversupply and railroad derating are cycle examples, not rules.


---

### Video 11: Option selling की Secret Strategy | Akshay Bansal l Bazaar Ke Mahir | BKM | | Bazaar Ke Mahir | j-vBYh5Y_kQ

**Useful: YES**

**A. Key points**

1. Claim: 86% of trades profitable; admits the style is 'big losses, small profits' with very regular wins.
2. Morning data: PCR, max pain, ATM IV and IV percentile from the option chain.
3. Sell only when IV percentile > 75 ('अंट्या 75' as heard; transcript may be wrong) because premiums are then inflated; no entry if ATM IV is low (example: 14).
4. Stop loss is not on the option price but at account level: max 3% of total margin/capital per day (₹1Cr → ₹3L).
5. Strike guide: on Nifty expiry day sell ~₹5 premium ('5 टू' as heard; transcript may be wrong) and try to realise all of it; on non-expiry days (e.g., 1 DTE) sell ~₹15–20 premium and target ₹5–7 (partly garbled). When IV is high ('80 or 80+' as heard, probably IV percentile), a 1-DTE strike ~300 points away in the direction the market is already moving.
6. Example: Nifty ~22,350; PCR ~0.8 and market already down ~0.3%, so further fall seen as less likely; sold 22,250 put at ~₹26 (as heard '₹ 6', transcript may be wrong); it went to ~42–43 against him; he added 22,200 and 22,150 puts at higher premiums; when IV fell he booked the far puts first, then the 22,250 put at ~₹23–24.
7. Sensex expiry day: target ~₹10–? profit (rest garbled).
8. Decay comes if the market reverses (fast) or just holds (₹10–12 during the day).
9. Pledge NiftyBees for ~90% margin (₹1Cr → ₹90L); target 12–18%/yr from options (conservative 10%) plus Nifty ~10–11%.
10. Compounding claim: ₹10L at ~20% (10% + 10%) → ₹24.8L in 5 yrs, ~₹62L in 10 yrs, ~₹10Cr in ~25 yrs without adding money (the math is right at 20% CAGR).

**B. Rules**

**V11-R1 — IV-percentile-gated intraday/expiry index option selling with 3% daily account stop**
- Type: options | Market: Nifty, Sensex weekly options | Timeframe: intraday / expiry day / 1 DTE
- Entry: Each morning check PCR, max pain, ATM IV and IV percentile; sell OTM only if IV percentile > 75. Expiry day: sell ~₹5 premium; non-expiry: ~₹15–20 premium; high IV: 1 DTE ~300 points OTM in the direction already moved
- Stop: Close all when the day's loss reaches 3% of total capital/margin; no per-option stop
- Exit: Target ₹5–7 capture on ₹15–20 sells; the full premium on expiry-day sells; book far strikes first when IV drops
- Conditions: No trade if ATM IV is low (example: 14); PCR used for bias
- Data needed: Intraday option chain with IV and IV percentile, PCR
- Testable: yes | Claim: 86% of trades profitable | Clarity: medium

**V11-R2 — PCR ~0.8 + market already down → sell puts**
- Type: options | Market: Nifty | Timeframe: intraday
- Entry: If PCR is ~0.8 and the index is already down ~0.3%, assume limited further downside and sell OTM puts
- Stop: See V11-R1
- Exit: See V11-R1
- Conditions: none
- Data needed: Intraday PCR, index % change
- Testable: yes | Claim: none | Clarity: low

**V11-R3 — Scale-in further OTM shorts when the position moves against**
- Type: options | Market: Nifty | Timeframe: intraday
- Entry: When the sold put rises (26 → 43), sell additional further-OTM puts (22,200, 22,150) at higher premiums
- Stop: Daily 3% account stop
- Exit: Book far strikes first on reversal
- Conditions: PCR not falling
- Data needed: Intraday option prices
- Testable: yes | Claim: none (risky: averaging into losers) | Clarity: medium

**V11-R4 — NiftyBees pledge + option income compounding**
- Type: investing | Market: NiftyBees + index options | Timeframe: yearly
- Entry: Buy NiftyBees, pledge for ~90% margin, sell options on that margin
- Stop: See V11-R1
- Exit: number not given
- Conditions: Target 12–18%/yr options (conservative 10%) + Nifty ~10–11%
- Data needed: Pledge haircut, strategy P&L
- Testable: partly | Claim: ₹10L → ₹24.8L (5 yr), ~₹62L (10 yr), ~₹10Cr (~25 yr) | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** Concrete gates: IV percentile > 75 to sell, plus a 3%-of-capital daily stop instead of per-option stops. Weakness: adding OTM shorts while losing is martingale-like and fits the admitted 'big losses' profile. Premium numbers are garbled, and the video looks like 2024 (Nifty ~22,350), before the lot-size and expiry changes.


---

### Video 12: Trade Delivery volume Breakout | Stocks Selection for Intraday | Intraday Strategy! | Trading Beast | kX_rV6f2p6g

**Useful: YES**

**A. Key points**

1. Delivery quantity = shares bought and held (not squared off intraday); a delivery spike marks an area of big-player interest.
2. Example: Bajaj Finserv on 17 Mar: delivery ~47 lakh vs 6–12 lakh on prior days (about 4–8x); another stock on 27 Mar: >1 Cr / ~86.35 lakh vs 46–63 lakh before. A delivery spike usually comes with a normal-volume spike too.
3. On a delivery-spike day mark 3 things: the day high, the day low, and the high/low of the highest-volume 5-minute candle (the 'important candle').
4. Do not trade on the next day (day 2) inside that range; after a huge candle the next day usually consolidates.
5. From day 3: these levels act as support/resistance. Example: on day 3 price touched the highest-volume candle level and fell.
6. Trade: if price opens and rises into the delivery-day high → short there (rejection). Support use is the mirror (implied).
7. Patterns can form at these levels (wedge, triangle, H&S, inverted H&S, double top); two delivery days with matching highs/lows make stronger levels.
8. Claim: the delivery-spike day itself shows strong momentum 90% of the time.
9. Spike threshold, stop and target: number not given.

**B. Rules**

**V12-R1 — Delivery-spike day levels: fade the high/low from day 3**
- Type: intraday | Market: NSE F&O / liquid stocks | Timeframe: daily levels + 5-min execution
- Entry: Find a day where delivery quantity jumps vs prior days (example 4–8x; threshold: number not given). Mark the day high, the day low, and the high/low of the highest-volume 5m candle. Skip day 2. From day 3, short when price rallies into the spike-day high and rejects; buy at the low on a hold (implied)
- Stop: number not given
- Exit: number not given
- Conditions: Level validity period: number not given
- Data needed: NSE daily delivery quantity (security-wise), daily OHLC, 5-min OHLCV
- Testable: yes | Claim: Spike day has strong momentum 90% of the time | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** Clear, mechanical level-marking with free NSE delivery data; easy to test the touch-and-reject rate. Weakness: no spike threshold, stop or target, and no rule for how long levels stay valid. The examples are hand-picked.


---

### Video 13: How to Find the Next 10x Growth Stock | Investor Things | nRCHaZQZVqQ

**Useful: PARTLY**

**A. Key points**

1. Example: Airtel's 10x run in 2002–2004 came with very high growth (number not given).
2. 10x returns do not happen in '99.99%' of cases (CLAIM, figure of speech).
3. Criterion: consistent top-line (sales) growth above 25% (years required: number not given).
4. Sector spillover: when a sector breaks out, its suppliers (e.g., chemical makers) start moving too, more slowly.
5. Target: a self-chosen % above the breakout point (number not given).

**B. Rules**

**V13-R1 — 10x candidate: consistent sales growth > 25%**
- Type: investing | Market: Indian stocks | Timeframe: multi-year
- Entry: Shortlist companies with consistent sales growth > 25%/yr (number of years: number not given)
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Sales history
- Testable: yes | Claim: Airtel 2002–2004 example | Clarity: medium

**V13-R2 — Sector breakout → buy lagging suppliers**
- Type: swing | Market: Indian stocks | Timeframe: number not given
- Entry: When a sector index breaks out, buy supplier/ancillary stocks not yet moving
- Stop: number not given
- Exit: Fixed % above breakout (number not given)
- Conditions: Supplier links
- Data needed: Sector indices, supply-chain mapping
- Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**

- None.

**D. Comment:** A short transcript with few numbers. The >25% sales-growth floor and the supplier-lag idea are testable. Weakness: no valuation, margin or debt filter, and 'consistent' is undefined.


---

### Video 14: WTF! This Swing Trading STRATEGY Feels Like CHEATING | The Finance Note | nVg_J9_hl7Q

**Useful: YES**

**A. Key points**

1. Sector first: 'if you get the sector right, 80% of the work is done'. Rank sectors from highest to lowest mover on the weekly timeframe (example: Auto was ranked 3rd).
2. Resistance-magnet claim: a stock near a resistance travels to it 90% of the time ('98% of the time', 'guaranteed'; CLAIM).
3. Never buy the breakout itself; buy in the consolidation or dip before resistance.
4. Move-size filters: monthly up-move ideally ~15–20%, and 5–10% is fine, but not above 20% (avoid stocks up 40%+ monthly, e.g., Ujaas Energy +92%); weekly ~8–10%; daily 1–3% (stock-dependent). Contradiction: he also says not to trade stocks that already rose 8–10%.
5. Volume contracts before a big move.
6. Stop loss below the 20 EMA (~3% in the ₹502 example; 2.3–2.5% in the ₹419 example). Target ~5% (5–6%) or the nearby resistance.
7. Examples: entry ₹502 (SL ~3%, target ~5% booked); entry ~₹418–419 (SL ~2.5%, target 5–6%); a stock up 11.5% monthly, '10:30' weekly and '8:30' daily (probably 10.3% and 8.3%; transcript may be wrong); another up 6.3% monthly, 1.8% weekly, ~3.4–4% daily.
8. A 4% up-day: wait for a dip rather than chase.

**B. Rules**

**V14-R1 — Sector-ranked momentum pullback below resistance**
- Type: swing | Market: Indian stocks | Timeframe: daily entry; weekly/monthly filters
- Entry: Pick stocks from top-ranked weekly sectors; buy during consolidation/dip below a nearby resistance (not on the breakout); avoid chasing a 4% up-day
- Stop: Below the 20 EMA (~2–3% from entry)
- Exit: ~5% (5–6%) or the nearby resistance, whichever comes first
- Conditions: Monthly gain ≤ 20% (15–20% ideal, 5–10% OK; avoid 40%+); weekly ~8–10% at most; daily 1–3%; volume contracting in the consolidation
- Data needed: Daily/weekly/monthly OHLCV, sector indices ranking, EMA20, swing-high resistance
- Testable: yes | Claim: Stock reaches nearby resistance 90–98% of the time; 80% of his 3-month profit from this | Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment:** Clear numeric filters (≤20% monthly move, 20-EMA stop, ~5% target, sector rank). The 98% 'resistance magnet' claim is directly testable: what share of stocks within X% of a prior swing high touch it within N days? Weakness: the 8–10% filter contradicts itself, 'nearby resistance' is undefined, and the examples are his own picks.


---

### Video 15: (title not given) | (channel not given; speaker says 'The Option School') | pdP2AI1ffLw

**Useful: YES**

**A. Key points**

1. Weekly Nifty trade opened Wednesday 6 May (day after the weekly expiry; that expiry was on 4 May because 5 May was a holiday, as heard).
2. Trades the second weekly expiry (19 May), not the nearest (12 May).
3. Bullish-skewed short straddle: sell the 24,300 CE (₹260) and 24,300 PE (₹319); the strike is ~100–125 points above spot.
4. Downside hedge: buy the 24,000 PE in the same expiry (19 May).
5. Upside hedge: buy a call in the nearest weekly (12 May) ~15 points above the upside breakeven (24,685 → 24,700 or 24,650).
6. Before the near hedge expires (on 11 May, or the morning of 12 May), roll it to the trade's expiry: buy the 24,650 CE of 19 May. Margin stayed ~₹3.52L.
7. Size: 3 lots; margin ₹3.57L (keep ~₹4L because margin rises if VIX rises).
8. Target: 2% of ₹4L ≈ ₹8–9K per trade ('8 78000' as heard; transcript may be wrong). Got ₹8,930 (2.3%) by day 3–4, then ₹12,700 (~3%+; 'weekly return 3.6%' as heard), then ₹13,410.
9. Exit: square off 2 of 3 lots at >3%; keep 1 lot to try for more. Max upside risk after the hedge roll: ₹3,860 (as stated).
10. Claim: 3% in 15 days → 5–6% per month; 2% per trade → ~4% per month.

**B. Rules**

**V15-R1 — Bullish-skewed short straddle with 300-pt put hedge and near-week call hedge rolled forward**
- Type: options | Market: Nifty weekly options | Timeframe: ~2 weeks (trade the second weekly expiry)
- Entry: On the day after weekly expiry: sell CE+PE at a strike ~100–125 points above spot in the second weekly expiry; buy a PE 300 points below the straddle strike (same expiry); buy a CE in the nearest weekly ~15 points above the upper breakeven
- Stop: number not given (risk limited by the hedges; upside max ₹3,860 after the roll in the example)
- Exit: Target ~2% of margin (≈₹8–9K on ₹4L); at >3% book 2 of 3 lots and run 1; roll the call hedge to the trade expiry on the day before or the morning of the near expiry
- Conditions: 3 lots; keep margin buffer above the calculator (₹3.57L → ₹4L)
- Data needed: Nifty weekly option chain history, margin calculator
- Testable: yes | Claim: 2.3% in 3–4 days; ~3% in ~6 days; 3% per 15 days ≈ 5–6% per month | Clarity: high

**C. Forecasts to track**

- None.

**D. Comment:** Concrete, replicable structure with split-expiry hedging (a cheap near-week call that is rolled later). Weakness: a single example in a calm week, no stop, and the 300-point downside gap plus the strike above spot make it a directional bet; test across volatile weeks.


---

## 1. Top 10 most promising rules

1. **V5-R1 RSI 52/32 Nifty quarterly option selling**: fully mechanical, 2–3 trades/month, multi-year claims to verify; the RSI signal can be tested on futures first.
2. **V14-R1 Sector-ranked momentum pullback**: clear numbers: ≤20% monthly move filter, 20-EMA stop (~2–3%), ~5% target; the 98% resistance claim is testable.
3. **V12-R1 Delivery-spike day levels**: uses free NSE delivery data; simple level marking and a skip-day-2 rule; easy to measure rejection rates.
4. **V6-R1 Price-volume breakout screen**: fully specified filters (mcap > 5,000 Cr, vol > 2x 30-day avg, % change > 2–3%, green); test forward 5–20 day returns.
5. **V3-R2 2.5% OTM strangle, 2x stop, 50% margin cap**: complete risk framework adapted to 2026 rules (lot 65, Tuesday expiry).
6. **V11-R1 IV-percentile > 75 gate + 3% daily account stop**: a volatility regime filter plus an account-level stop; testable with IV history.
7. **V15-R1 Bullish-skewed straddle with rolled near-week call hedge**: replicable 2-week structure with a 2% target; cheap hedging idea.
8. **V9-R1/R4 PEG + inventory-vs-sales screens**: simple fundamental screens codable on Indian data; red-flag filters reduce blow-ups.
9. **V1-R1 Pre-breakout contraction + up/down volume ratio**: the volume-asymmetry filter can be added to the V6 screener to rank bases.
10. **V7-R1 Premium-based 30m credit spread (₹30/₹10)**: strike selection by premium is unambiguous; needs a stop added and a recalibrated Bank Nifty leg.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_04,WzaKOGQIh4o,Catch Breakouts BEFORE They Happen: Pro Price–Volume Technique,V1-R1 Pre-breakout accumulation buy (contraction near resistance + up-volume > down-volume),swing,Indian stocks,daily (implied),Buy inside the base before the breakout; exact trigger: number not given,number not given (logical choice: below the last higher low or the base low),number not given; speaker expects ~2% per trade,"Price within a zone just under resistance (distance: number not given); candle ranges shrinking; higher lows; volume falling on pullbacks; total volume on green-close days > on red-close days in the base; no high-volume red candles near resistance. Analyst's proposal for testing (not the speaker's): base of 15–40 bars within 5% of the 60-day high, ATR5/ATR20 < 0.7, up-day volume / down-day volume > 1.3","Daily OHLCV, resistance (prior swing high) detection",partly,"~2% gain per trade ('2 1%' as heard, transcript may be wrong)",medium
Packet_2026-12-03_04,WzaKOGQIh4o,Catch Breakouts BEFORE They Happen: Pro Price–Volume Technique,V1-R2 Wyckoff spring entry,swing,Indian stocks,daily (implied),"After a base forms, price briefly breaks below base support, then closes back inside the base: buy on the reclaim",number not given (logical choice: below the spring low),number not given,A valid base/accumulation as in V1-R1; how deep or how long the break can be: number not given; volume at the spring: number not given,Daily OHLCV,yes (once base and break depth are defined),none,medium
Packet_2026-12-03_04,_2Po_glAb5c,How To Create Your Own Trading Strategy | Trading For Beginners | Trading Strategies,V2-R1 Liquidity-sweep + engulfing reversal at swing high/low,intraday,"Crypto (BTC; ETH), Gold; failed on Nifty",15 min,"Short: price trades above the prior swing high (sweep), then a bearish engulfing candle closes; enter on the close. Long: the mirror after a sweep of a swing low + bullish engulfing",Slightly beyond the sweep high/low (buffer: number not given); risk ≤ 2% of capital,Opposite swing low/high minus a small buffer (number not given),Swing lookback parameter: best = 6 (unnamed setting); 15m only,"15m OHLC for BTC, ETH, Gold, Nifty; commission model",yes,64% win rate; +38% return (+35% after fees) on BTC 15m; Gold +14%; Nifty −12%; parameter 6 = 35% vs 7 = 4%,medium
Packet_2026-12-03_04,_gJ8hpZJSmM,Option Selling Ke Liye Kitna Capital Chahiye? | Nifty 2026 Sach | Theta gainers,V3-R1 Capital-tier sizing for option selling,options,Nifty options,monthly,"Below ₹2L: no selling, only 1-lot debit spreads. ≥ ₹3L: 1 lot of strangle/IC/straddle. ₹10L: 3–5 lots, several strategies",See V3-R2,"Monthly target: 3L → ₹6–10K (2–3%), max ~₹20K; 10L → ₹25–60K",Margin used ≤ 50% of capital,Broker margin per strategy; account P&L,partly,Option selling expected 20–25%/yr; best month 3–4%,high
Packet_2026-12-03_04,_gJ8hpZJSmM,Option Selling Ke Liye Kitna Capital Chahiye? | Nifty 2026 Sach | Theta gainers,V3-R2 Nifty weekly short strangle ~2.5% OTM with 2x stop and 50% margin cap,options,"Nifty weekly options (Tuesday expiry, lot 65)",weekly,"Sell a put ~2.5% below spot and a call (call distance not stated; probably ~2.5% above); each leg ~₹40 when VIX ~13; credit ~₹5,000 per lot; entry day/DTE: number not given",Exit when sold premium reaches 2x (₹40 → ₹80); whether per leg or combined is unclear; or carry a bought hedge overnight,number not given (hold toward expiry implied),India VIX ~13 (12.97) seen as favourable; margin used ≤ 50% of capital; worst-case loss ≤ 10–12% of capital,"Nifty weekly option chain history, India VIX, margin calculator",yes,Roughly 1:1 monthly risk:reward; 2–3% per month on ₹3L,medium
Packet_2026-12-03_04,_gJ8hpZJSmM,Option Selling Ke Liye Kitna Capital Chahiye? | Nifty 2026 Sach | Theta gainers,V3-R3 ETF + pledge + conservative option selling,investing,Index ETFs + Nifty options,yearly,"Invest in ETFs, pledge them for margin, run conservative option selling",number not given,number not given,ETF return assumed 7–12%,"ETF returns, pledge haircut, strategy P&L",partly,Combined 20–25% per year,medium
Packet_2026-12-03_04,bcn73uiKmig,THE UNIVERSITY OF BERKSHIRE HATHAWAY (BUFFETT & MUNGER ADVICE),V4-R1 Real-return hurdle: prefer productive assets over fixed-coupon bonds/art when inflation is a risk,investing,Global/any,long-term,Choose assets that produce cash (equities) over fixed-coupon bonds and non-productive assets,number not given,number not given,Compare returns net of inflation,"CPI, asset returns",partly,Art ~13%/yr vs B&M ~20%/yr,medium
Packet_2026-12-03_04,bcn73uiKmig,THE UNIVERSITY OF BERKSHIRE HATHAWAY (BUFFETT & MUNGER ADVICE),V4-R2 Share-of-mind / pricing-power filter,investing,Global/any,long-term,Buy companies whose brand is first-recalled in their category and can charge ~20% more than competitors without losing share,number not given,number not given,Brand dominance; price premium ~20%,"Gross margin vs peers, market share, price premium",partly,"If share of mind exists, the market will follow",medium
Packet_2026-12-03_04,bcn73uiKmig,THE UNIVERSITY OF BERKSHIRE HATHAWAY (BUFFETT & MUNGER ADVICE),V4-R3 Volatility ≠ risk,investing,any,long-term,Do not reject a high-return asset only because of yearly swings (20%/80% example vs a steady 5%),number not given,number not given,none given,Return series,no,none,low
Packet_2026-12-03_04,be45iM5M10c,RSI 52/32 Options Selling Strategy | Nifty Options Trading | Fully Hedged Options Selling Strategy,V5-R1 RSI 52/32 (1h) stop-and-reverse Nifty quarterly option selling with monthly 2% hedge,options,"Nifty options (quarterly sold, monthly hedge)",1 hour signal; positional (days–weeks),"On 1h candle close: RSI > 52 → sell OTM put; RSI < 32 → sell OTM call. Next quarterly expiry (Mar/Jun/Sep/Dec; in a quarterly month use the next quarter), strike a multiple of 500, premium ₹200–400. Buy a monthly same-type hedge ~2% further OTM",No separate stop: the position is reversed on the opposite signal,Close the sold call when 1h RSI closes > 52 (then sell a put); close the sold put when 1h RSI closes < 32 (then sell a call),RSI period: number not given; monthly hedge roll rule: number not given; RSI between 32 and 52 = keep the current position,Nifty 1h OHLC; historical quarterly and monthly Nifty option prices,yes,"2–3 trades/month; 2024 ~1,100 pts; 2025 ~1,500 pts; avg monthly 3% (2022), 6% (2023), 6% (2024), 8% (2025), >5% (2026 to Sep)",high
Packet_2026-12-03_04,cXkRhgCLk4I,Price Volume Breakout Stocks in Google Sheet | DIY Stock Screener [2025],V6-R1 EOD price-volume breakout screen,swing,"NSE stocks (~2,000 universe)",daily,Screen only; entry: number not given (test: buy next-day open),number not given,number not given,"Market cap > ₹5,000 Cr; volume / 30-day avg > 2; volume / 5-day avg > threshold (number not given); % change > 2–3%; close > open","Daily OHLCV, market cap, 30-day and 5-day average volume",yes,none (example: a stock at 13x volume),high
Packet_2026-12-03_04,egcDg-6iPFQ,Option Selling For Beginners | Credit Spreads Strategy Explained,V7-R1 30-min resistance bear call spread by premium (Nifty sell ₹30 / buy ₹10–15; Bank Nifty sell ₹50 / buy ₹25),options,"Nifty, Bank Nifty options",30 min chart; hold to expiry,At a 30m resistance: sell a call priced ~₹30 (Nifty) or ~₹50 (Bank Nifty); buy a further-OTM call priced ~₹10–15 (Nifty) or ~₹25 (Bank Nifty). Mirror put spread at support (implied),number not given,Hold to expiry,Resistance from the 30m chart; strike gap wider when conviction is higher (number not given),"30m index OHLC, option chain prices by premium",yes,Sellers win ~80% of the time; ~2% per trade; 3–7% per month,medium
Packet_2026-12-03_04,egcDg-6iPFQ,Option Selling For Beginners | Credit Spreads Strategy Explained,"V7-R2 Use 30-minute chart, avoid 3/5/15-minute charts for decisions",other,Indian index options,30 min,Decide only on 30m closes,number not given,number not given,none,Intraday OHLC,partly,Everyone using 5/15m was ruined (CLAIM),low
Packet_2026-12-03_04,etCWLTLa6wA,🔴 3 EMA Strategies That NEVER LOSE — EVER!,V8-R1 50-EMA + structure trend filter,swing,Forex (example); any,number not given,Long bias only when close > 50 EMA AND price has made a higher low then closed above the prior swing high; short is the mirror,number not given,number not given,Swing definition: number not given,"OHLC, EMA50, swing points",yes,none,medium
Packet_2026-12-03_04,etCWLTLa6wA,🔴 3 EMA Strategies That NEVER LOSE — EVER!,V8-R2 EMA-touch range break,swing,any,number not given,"When price touches the 50 EMA, mark the last swing high and swing low before the touch; buy on a close above the swing high, sell on a close below the swing low",number not given (logical choice: the opposite side of the range),number not given,none,"OHLC, EMA50, swing points",yes,none,medium
Packet_2026-12-03_04,etCWLTLa6wA,🔴 3 EMA Strategies That NEVER LOSE — EVER!,V8-R3 Sniper pullback: EMA + flipped S/R + confirmation candle,swing,Forex (example); any,number not given,"Uptrend above the 50 EMA; pullback into the 50 EMA at a former resistance now support (tested several times); enter on a hammer or bullish engulfing. Bearish: below the 20 EMA, pullback to former support now resistance, bearish candle",number not given,"Risk:reward 1:3 ('13' as heard, transcript may be wrong)",Number of prior level tests: 'multiple' (number not given),"OHLC, EMA20/50, S/R levels, candle patterns",partly,Up to 80% accuracy (with tuned EMA); title claims 'never lose',medium
Packet_2026-12-03_04,etCWLTLa6wA,🔴 3 EMA Strategies That NEVER LOSE — EVER!,V8-R4 Per-instrument EMA period selection,other,any,any,Test EMA 20/30/50/75/100/150/200 and pick the one with the most clean bounces,number not given,number not given,none,OHLC history,yes (needs out-of-sample check),Accuracy up to 80%,medium
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R1 PEG valuation screen,investing,Indian/any equities,long-term,"Buy when PE ÷ EPS growth (%) is well below 1 (example: PE 10, growth 20 → 0.5); avoid when it is ~2 (PE 30, growth 15); ~1 = fair",number not given,number not given,Growth must be sustainable (number not given),"PE, EPS growth (3–5 yr)",yes,none,high
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R2 Stalwart rotation,investing,Large caps,medium-term,Buy stalwarts (EPS growth 10–12%/yr),number not given,Sell after a 30–50% gain and rotate into another stalwart,none,"EPS growth, price",yes,none,high
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R3 Cyclical low-PE trap,investing,"Cyclical sectors (metals, autos, etc.)",cycle,Avoid buying cyclicals because the PE is very low (it often means peak earnings),number not given,number not given,Stock is cyclical,"PE history, earnings cycle",yes,Cyclicals can fall 80% in a recession,medium
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R4 Inventory-vs-sales red flag,investing,Retail/manufacturing,quarterly/yearly,Avoid or exit when inventory growth is far above sales growth (example: inventory +30% vs sales +10%),number not given,number not given,Inventory growth > sales growth (gap threshold: number not given; example 3x),"Balance sheet inventory, sales",yes,none,high
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R5 Customer-concentration red flag,investing,any,long-term,Avoid when ≥50% of sales come from one customer,number not given,number not given,none,Customer disclosure / annual report,partly (data hard),none,high
Packet_2026-12-03_04,iaxAKwcPj34,One Up On Wall Street Podcast: Peter Lynch's Timeless Investing Wisdom,V9-R6 Fast-grower bucket,investing,Small/mid caps,long-term,Look for small firms growing earnings 20–25%+/yr,number not given,number not given,Check PE and debt,"EPS growth, PE, debt",yes,none,medium
Packet_2026-12-03_04,iciNJLMpACQ,2016 Berkshire Hathaway Annual Meeting (Full Version),V10-R1 Buy BRK near the 1.2x book-value buyback floor (historical 2012–2018),investing,Berkshire Hathaway (US),long-term,Buy BRK when P/B ≤ ~1.2x (company buyback floor),number not given,number not given,Only while the 1.2x policy applied (to 2018),"BRK price, book value per share",yes (historical),Price did not hit 1.2x in Jan–Feb 2016 per Buffett,high
Packet_2026-12-03_04,iciNJLMpACQ,2016 Berkshire Hathaway Annual Meeting (Full Version),V10-R2 Prefer low capital-intensity businesses,investing,any,long-term,Prefer businesses needing little capital over capital-heavy ones earning ~11–12% on capital,number not given,number not given,none,"ROCE, capex/sales",partly,none,medium
Packet_2026-12-03_04,j-vBYh5Y_kQ,Option selling की Secret Strategy | Akshay Bansal l Bazaar Ke Mahir | BKM |,V11-R1 IV-percentile-gated intraday/expiry index option selling with 3% daily account stop,options,"Nifty, Sensex weekly options",intraday / expiry day / 1 DTE,"Each morning check PCR, max pain, ATM IV and IV percentile; sell OTM only if IV percentile > 75. Expiry day: sell ~₹5 premium; non-expiry: ~₹15–20 premium; high IV: 1 DTE ~300 points OTM in the direction already moved",Close all when the day's loss reaches 3% of total capital/margin; no per-option stop,Target ₹5–7 capture on ₹15–20 sells; the full premium on expiry-day sells; book far strikes first when IV drops,No trade if ATM IV is low (example: 14); PCR used for bias,"Intraday option chain with IV and IV percentile, PCR",yes,86% of trades profitable,medium
Packet_2026-12-03_04,j-vBYh5Y_kQ,Option selling की Secret Strategy | Akshay Bansal l Bazaar Ke Mahir | BKM |,V11-R2 PCR ~0.8 + market already down → sell puts,options,Nifty,intraday,"If PCR is ~0.8 and the index is already down ~0.3%, assume limited further downside and sell OTM puts",See V11-R1,See V11-R1,none,"Intraday PCR, index % change",yes,none,low
Packet_2026-12-03_04,j-vBYh5Y_kQ,Option selling की Secret Strategy | Akshay Bansal l Bazaar Ke Mahir | BKM |,V11-R3 Scale-in further OTM shorts when the position moves against,options,Nifty,intraday,"When the sold put rises (26 → 43), sell additional further-OTM puts (22,200, 22,150) at higher premiums",Daily 3% account stop,Book far strikes first on reversal,PCR not falling,Intraday option prices,yes,none (risky: averaging into losers),medium
Packet_2026-12-03_04,j-vBYh5Y_kQ,Option selling की Secret Strategy | Akshay Bansal l Bazaar Ke Mahir | BKM |,V11-R4 NiftyBees pledge + option income compounding,investing,NiftyBees + index options,yearly,"Buy NiftyBees, pledge for ~90% margin, sell options on that margin",See V11-R1,number not given,Target 12–18%/yr options (conservative 10%) + Nifty ~10–11%,"Pledge haircut, strategy P&L",partly,"₹10L → ₹24.8L (5 yr), ~₹62L (10 yr), ~₹10Cr (~25 yr)",medium
Packet_2026-12-03_04,kX_rV6f2p6g,Trade Delivery volume Breakout | Stocks Selection for Intraday | Intraday Strategy!,V12-R1 Delivery-spike day levels: fade the high/low from day 3,intraday,NSE F&O / liquid stocks,daily levels + 5-min execution,"Find a day where delivery quantity jumps vs prior days (example 4–8x; threshold: number not given). Mark the day high, the day low, and the high/low of the highest-volume 5m candle. Skip day 2. From day 3, short when price rallies into the spike-day high and rejects; buy at the low on a hold (implied)",number not given,number not given,Level validity period: number not given,"NSE daily delivery quantity (security-wise), daily OHLC, 5-min OHLCV",yes,Spike day has strong momentum 90% of the time,medium
Packet_2026-12-03_04,nRCHaZQZVqQ,How to Find the Next 10x Growth Stock,V13-R1 10x candidate: consistent sales growth > 25%,investing,Indian stocks,multi-year,Shortlist companies with consistent sales growth > 25%/yr (number of years: number not given),number not given,number not given,none,Sales history,yes,Airtel 2002–2004 example,medium
Packet_2026-12-03_04,nRCHaZQZVqQ,How to Find the Next 10x Growth Stock,V13-R2 Sector breakout → buy lagging suppliers,swing,Indian stocks,number not given,"When a sector index breaks out, buy supplier/ancillary stocks not yet moving",number not given,Fixed % above breakout (number not given),Supplier links,"Sector indices, supply-chain mapping",partly,none,low
Packet_2026-12-03_04,nVg_J9_hl7Q,WTF! This Swing Trading STRATEGY Feels Like CHEATING,V14-R1 Sector-ranked momentum pullback below resistance,swing,Indian stocks,daily entry; weekly/monthly filters,Pick stocks from top-ranked weekly sectors; buy during consolidation/dip below a nearby resistance (not on the breakout); avoid chasing a 4% up-day,Below the 20 EMA (~2–3% from entry),"~5% (5–6%) or the nearby resistance, whichever comes first","Monthly gain ≤ 20% (15–20% ideal, 5–10% OK; avoid 40%+); weekly ~8–10% at most; daily 1–3%; volume contracting in the consolidation","Daily/weekly/monthly OHLCV, sector indices ranking, EMA20, swing-high resistance",yes,Stock reaches nearby resistance 90–98% of the time; 80% of his 3-month profit from this,medium
Packet_2026-12-03_04,pdP2AI1ffLw,(title not given),V15-R1 Bullish-skewed short straddle with 300-pt put hedge and near-week call hedge rolled forward,options,Nifty weekly options,~2 weeks (trade the second weekly expiry),On the day after weekly expiry: sell CE+PE at a strike ~100–125 points above spot in the second weekly expiry; buy a PE 300 points below the straddle strike (same expiry); buy a CE in the nearest weekly ~15 points above the upper breakeven,"number not given (risk limited by the hedges; upside max ₹3,860 after the roll in the example)",Target ~2% of margin (≈₹8–9K on ₹4L); at >3% book 2 of 3 lots and run 1; roll the call hedge to the trade expiry on the day before or the morning of the near expiry,3 lots; keep margin buffer above the calculator (₹3.57L → ₹4L),"Nifty weekly option chain history, margin calculator",yes,2.3% in 3–4 days; ~3% in ~6 days; 3% per 15 days ≈ 5–6% per month,high
```

ALL VIDEOS DONE: 15