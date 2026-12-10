# Packet_2026-12-04_07 — Answer

Scope: 27 videos. Gemini notes were checked; numbers Gemini added that are not supported by its own point list are flagged. 'number not given' = source gave no number.

### Video 1: How to use Day's open and VWAP Indicator | Intraday Trading Strategy | ADK WEALTH ( CPR TRADING ) | -DM7BrpLVLs
Useful: PARTLY

**A. Key points**
1. Intraday trend direction is judged from where VWAP sits relative to the Day's Open (DO) line.
2. After the open, VWAP holding below DO and moving away at a steady ('smooth') angle → high chance of a one-way bearish trend day.
3. VWAP holding above DO and moving away at a steady angle → one-way bullish trend day.
4. If VWAP jumps suddenly and very far from DO right after the open, expect consolidation near VWAP and a pullback toward DO (mean reversion), not continuation.
5. No numeric threshold given for 'far' gap, 'smooth angle', or confirmation time (number not given).

**B. Rules**
- **R1. Day's Open vs VWAP trend bias: VWAP below DO and sloping away = short bias; VWAP above DO and sloping away = long bias**  
  Type: intraday | Market: Nifty/BankNifty/F&O stocks (market not specified) | Timeframe: intraday chart (timeframe number not given)  
  Entry: Long when VWAP > DO and VWAP slope steadily rising; short when VWAP < DO and slope steadily falling (confirmation time number not given)  
  Stop: Price close back across Day's Open (Gemini suggestion; video number not given)  
  Exit: Day end or trailing stop (not specified in video)  
  Conditions: 'Smooth angle' must be defined for testing, e.g. VWAP slope over first 30 min > X*ATR; number not given | Data needed: 1-min intraday OHLCV  
  Testable: partly | Claim: High probability of one-way trend day (no % given) | Clarity: medium
- **R2. Opening VWAP-DO extreme distance → mean reversion toward Day's Open**  
  Type: intraday | Market: Nifty/BankNifty/F&O stocks | Timeframe: intraday (timeframe number not given)  
  Entry: After sudden wide VWAP-DO gap at the open and consolidation near VWAP, trade in direction of DO (threshold number not given)  
  Stop: Beyond the opening move extreme high/low (Gemini suggestion)  
  Exit: Price reaches Day's Open  
  Conditions: Avoid continuation breakouts when gap is extreme; gap threshold number not given | Data needed: 1-min intraday OHLCV  
  Testable: partly | Claim: Price tends to retrace to DO (no %) | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
New: simple two-line regime filter (VWAP vs open) that is easy to code. Weakness: early in the day VWAP ≈ price, so 'VWAP far from DO at open' is really a big opening move; all key thresholds missing, so define |VWAP−DO|/ATR before testing.

### Video 2: Is Silver Dead or on Sale? UBS's Forecast explained | Finance Guy Explained | 0J0JDtVLmu4
Useful: YES

**A. Key points**
1. Silver all-time high ~$121.65 (Jan 2026) → crashed ~70% to $38.42 by late Nov 2026.
2. Macro headwinds cited: US 10Y yield ~4.94%, DXY at 22-month high, Core PCE 3.3% → higher opportunity cost of holding non-yielding metals.
3. Silver Institute: 6th straight annual deficit, 35 Moz in 2026 (cumulative 746 Moz since 2021). UBS disagrees: market closer to balance/surplus due to solar & jewellery demand destruction and recycling ~210 Moz.
4. Gold/Silver ratio: 43 in Jan 2026 (bubble top) → 88 in Nov crash. UBS: GSR 88 = silver cheap vs gold; target ~77 by end-2027 ($5,000 gold / $65 silver).
5. UBS CIO (Dominic Schneider): go long silver over coming months; expects Fed hikes to end Q1 2027, then disinflation-led cuts; silver to rebound more than gold (higher beta).
6. Bullish confirmation: reclaim Oct-2025 low $45.55, then back above $50, plus sustained fall in 10Y yield and steady ETF/ETP inflows.
7. Risk triggers: decisive break below $40; hotter inflation pushing Fed hikes beyond 5.25%; faster solar demand slowdown.
8. Execution: no leverage; scale in slowly in tranches over several months. Gemini wrote '26-38% intraday volatility' — likely a misreading of a ~38% single-day peak-to-trough fall (see Video 13); treat as doubtful.
9. Gemini's put-selling example uses spot $74 / $65 strike — inconsistent with $38 silver in Nov 2026 (example probably from an earlier date; may be wrong).

**B. Rules**
- **R1. Gold/Silver ratio extreme: go long silver (or long silver vs gold) when GSR ≥85-88 and Fed hiking cycle expected to end**  
  Type: macro | Market: Silver/Gold (COMEX, MCX, ETFs) | Timeframe: positional (months)  
  Entry: GSR near 88 + expectation that Fed hikes end (UBS: Q1 2027)  
  Stop: Silver decisive daily close < $40  
  Exit: GSR falls to ~77 (silver ~$60-65)  
  Conditions: Avoid leverage; Fed policy condition is qualitative | Data needed: Daily gold & silver prices; Fed funds futures  
  Testable: yes | Claim: UBS forecast GSR ~77 by end-2027 | Clarity: medium
- **R2. Silver stabilisation breakout: long after daily close above $45.55 and then above $50 with falling US 10Y and ETF inflows**  
  Type: swing | Market: Silver (XAG/USD, MCX Silver, silver ETFs) | Timeframe: daily  
  Entry: Daily close > $45.55 (Oct-2025 low) then > $50, while US10Y falling below ~4.94% and multi-day ETF inflows  
  Stop: Daily close < $40  
  Exit: Target zone $60-65  
  Conditions: Yield 'sustained drop' and 'steady inflows' not quantified (number not given) | Data needed: Daily silver price; US10Y; silver ETF holdings  
  Testable: yes | Claim: — | Clarity: medium
- **R3. Sell OTM silver puts when short-term IV ~50%, only if willing to take delivery/own metal**  
  Type: options | Market: Silver options (COMEX/ETF options) | Timeframe: short-dated (expiry number not given)  
  Entry: IV ≈50%: sell put ~12% below spot (example $65 strike with spot $74 — example price looks stale)  
  Stop: Buy back if price breaks key support (~$40 per Gemini; source unclear)  
  Exit: Let premium decay to expiry or take assignment  
  Conditions: Only if willing to own the metal at strike | Data needed: Silver option chain with IV history  
  Testable: yes | Claim: — | Clarity: low
- **R4. No leverage in high-beta metals; scale in over several months in tranches**  
  Type: investing | Market: Silver | Timeframe: multi-month  
  Entry: Split capital into tranches over several months (Gemini '3-6 months' — exact number not given in video)  
  Stop: Position sizing only (number not given)  
  Exit: Long-term target or structural demand collapse  
  Conditions: Applies when volatility is extreme (e.g. ~38% one-day peak-to-trough) | Data needed: Silver daily prices  
  Testable: partly | Claim: — | Clarity: medium
- **R5. Macro filter: avoid leveraged precious-metal longs when US10Y ~4.94%+, DXY at multi-month high and Core PCE ≥3.3%**  
  Type: macro | Market: Gold/Silver | Timeframe: daily/weekly regime  
  Entry: No new leveraged longs while filter active  
  Stop: N/A  
  Exit: Exit existing longs if yields and DXY keep rising (number not given)  
  Conditions: Gemini's '>90% hike odds' not confirmed by the point list | Data needed: US10Y, DXY, Core PCE, Fed funds futures  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- UBS: Fed hikes end Q1 2027, followed by cuts (track Q1-Q2 2027).
- UBS: Gold/Silver ratio ~77 by end-2027 (gold $5,000, silver $65).
- Silver Institute: 2026 deficit 35 Moz (6th year in a row) — check final 2026 World Silver Survey (Apr 2027).
- Bear trigger to watch: silver decisive close below $40; Fed hikes beyond 5.25%.

**D. Comment**
New: explicit GSR-based mean-reversion target and concrete reclaim levels ($45.55/$50/$40). Weakness: thesis hinges on a Fed pivot forecast; Gemini notes contain a stale option example and a doubtful '26-38% intraday volatility' figure.

### Video 3: Risk Management Trading Strategy | Trading for Beginners | Trading Strategies | Neeraj joshi | 0amgP4XU2_k
Useful: PARTLY

**A. Key points**
1. Split capital 50% reserve / 50% active trading capital.
2. Per-trade risk benchmarks (as claimed): hedge funds 0.5-2%, prop firms 2-5%; never above 5% (unclear if per trade or total — Gemini wording ambiguous).
3. Small capital (e.g. ₹25,000 → ₹12,500 active): max risk 5% of active = ₹625 (~$8). Capital >₹2 lakh: max 2% of active.
4. Do not tighten the technical stop; adjust size: Position size = max loss allowed ÷ technical stop distance (e.g. $8 ÷ $16 = 0.5 ETH).
5. 1-hour bullish Fair Value Gap: 3-candle pattern where gap between Candle 1 high and Candle 3 low around a big green Candle 2.
6. Buy on pullback into the FVG; stop just below the FVG; target at least 1:3 R:R (e.g. 16-pt stop → 48-pt target).

**B. Rules**
- **R1. Split capital 50% reserve / 50% active; trade only from the active half**  
  Type: other | Market: Any | Timeframe: N/A  
  Entry: Allocate 50% of capital as active  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Account equity  
  Testable: partly | Claim: — | Clarity: high
- **R2. Risk per trade ≤2% of active capital if capital >₹2 lakh; ≤5% if small account (~₹25,000)**  
  Type: other | Market: Any (example crypto futures) | Timeframe: per trade  
  Entry: Pre-compute ₹ risk before entry  
  Stop: 2% or 5% of active capital  
  Exit: N/A  
  Conditions: Total-risk cap 5% mentioned but unclear if per trade or total | Data needed: Account equity  
  Testable: yes | Claim: — | Clarity: medium
- **R3. Position size = max ₹ risk ÷ technical stop distance; never shrink the stop to fit risk**  
  Type: other | Market: Any | Timeframe: per trade  
  Entry: Enter with computed size (e.g. $8/$16 = 0.5 unit)  
  Stop: Technical stop (structure-based)  
  Exit: Target  
  Conditions: — | Data needed: Price data + stop levels  
  Testable: yes | Claim: — | Clarity: high
- **R4. 1H bullish FVG pullback long: buy retrace into gap between Candle1 high and Candle3 low; stop below gap; target ≥3R**  
  Type: swing | Market: Crypto (ETH example), applicable to any liquid market | Timeframe: 1-hour  
  Entry: After a 3-candle pattern with Candle1 high < Candle3 low (big green Candle2), buy when price retraces into the gap (exact fill point — top or middle of gap — not given)  
  Stop: Just below FVG lower boundary (Candle1 high)  
  Exit: ≥1:3 R:R (16-pt stop → 48-pt target example)  
  Conditions: Minimum gap size number not given | Data needed: 1-hour OHLC  
  Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Mostly standard risk management; the FVG pullback rule is cleanly codable. Weakness: 5% risk per trade on small accounts is very aggressive (ten straight losses ≈ 40% drawdown); 'never above 5%' is ambiguous.

### Video 4: (title not given) | (channel not given) | 12lChlb1y84
Useful: YES

**A. Key points**
1. Trade Nifty monthly options at the start of the monthly cycle ('1st of month / start of monthly series' — exact entry day ambiguous).
2. Leg 1: buy OTM call ~500 pts above spot (e.g. spot 23,000 → buy 23,500 CE).
3. Leg 2: sell call 200 pts higher (23,700 CE) → bull call spread.
4. Leg 3: sell monthly put ~2,000 pts below spot (21,000 PE, Gemini '8-8.5%' — actually ~8.7%) to finance the spread → net credit.
5. Leg 4: buy put 300-400 pts below sold put (20,600/20,700 PE) to cap tail risk; margin drops from ~₹1.65 L to ~₹1.28-1.31 L.
6. Claim: no loss however far the market rises (true only because the whole structure is a net credit).
7. Close the short put early once its premium decays to ~₹6-7.
8. Exit whole trade at ~85-90% of max profit (e.g. ₹13,000-14,000 of ₹15,000) instead of holding to expiry.
9. Max profit ₹15,000 = 200 pts × 75 lot size (+ credit) → implies old lot size 75; recheck with current lot size.

**B. Rules**
- **R1. Monthly financed bull call spread: buy +500 OTM CE, sell +700 CE, sell ~−2,000 (≈8.7% OTM) PE, buy PE 300-400 below that**  
  Type: options | Market: Nifty monthly options | Timeframe: monthly expiry (positional)  
  Entry: At start of monthly cycle: buy CE ~500 pts OTM, sell CE 200 pts higher, sell PE ~2,000 pts OTM, buy PE 300-400 pts below sold PE  
  Stop: Not given in video (Gemini's 'break-even breach' is an inference); max loss ≈ (300-400 pts − net credit) × lot  
  Exit: At 85-90% of max profit or near expiry  
  Conditions: Net credit required; margin ~₹1.28-1.31 L per lot (stated) | Data needed: Nifty monthly option chain history (EOD/intraday)  
  Testable: yes | Claim: Upside: no loss (net credit) | Clarity: high
- **R2. Square off the short put leg when its premium decays to ~₹6-7**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: Multi-leg position open, market moved up  
  Stop: number not given  
  Exit: Buy back sold put at ≤ ₹6-7 (Gemini's ₹6.70 is false precision)  
  Conditions: — | Data needed: Option premium history  
  Testable: yes | Claim: — | Clarity: high
- **R3. Book multi-leg option trade at 85-90% of theoretical max profit rather than holding to expiry**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: Existing profitable position  
  Stop: number not given  
  Exit: Unrealised P&L ≥ 85-90% of max profit  
  Conditions: — | Data needed: Option P&L history  
  Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
New: zero-cost bullish structure financed by a far-OTM put with explicit strike distances — fully backtestable. Weakness: it is a short-put tail bet (an ~8-9% monthly crash costs up to the 300-400-pt hedge width); 'start of month' entry day and stop are not defined.

### Video 5: Nifty Positional Option Selling Strategy | Rule-Based Manual Strategy for Consistent Income | TM Trading | 14ZZYoV4DBc
Useful: YES

**A. Key points**
1. Non-directional Nifty double calendar framework (monthly and bi-weekly versions).
2. Rejects credit spreads (poor R:R) and iron condors (tight break-evens) and weekly-expiry selling (low premium, fast gamma, little time to adjust).
3. Avoid carrying to expiry day: claimed margin rises from ~₹50,000 to ~₹1 lakh per lot on expiry day, and the last 30% profit can wipe out 70% already earned.
4. Monthly setup: enter day after previous monthly expiry; sell current-month ATM straddle, buy next-month ATM straddle; capital ~₹1.2 L per lot.
5. Monthly target ₹3,000/lot; hold 7 days (to next Tuesday), max 10 days (Friday) — exit Friday regardless.
6. Monthly adjustment: if a break-even is breached (close beyond it) within first 7 days → close all and redeploy fresh ATM double calendar; after day 7 → no adjustment, exit.
7. Bi-weekly setup: at 14 DTE, skip nearest weekly; sell 14-DTE ATM straddle, buy 21-DTE ATM straddle; target ₹1,600/lot; max hold 7 days (exit before it becomes the current weekly).
8. Bi-weekly adjustment: break-even breach within 3-4 days (by Friday) → close and redeploy; breach on Monday/Tuesday → exit, no adjustment.
9. Says manual-adjustment strategies cannot be backtested accurately; forward test instead.
10. Inconsistency: Nifty expiry is Tuesday now, so 'next day after monthly expiry = Tuesday' cannot both be true — verify actual entry weekday.

**B. Rules**
- **R1. Monthly ATM double calendar: sell current-month ATM CE+PE, buy next-month ATM CE+PE; target ₹3,000/lot; time stop 7-10 days**  
  Type: options | Market: Nifty monthly options | Timeframe: 7-10 days  
  Entry: Day after previous monthly expiry (weekday inconsistent in notes — verify)  
  Stop: Close beyond either payoff break-even: in first 7 days close & redeploy fresh ATM; after day 7 exit  
  Exit: ₹3,000/lot target, else exit by day 7-10 (Friday) at any P&L  
  Conditions: Capital ~₹1.2 L/lot; lot size affects ₹ target | Data needed: Nifty option chain (two expiries) intraday/EOD  
  Testable: yes | Claim: — | Clarity: high
- **R2. Bi-weekly double calendar: at 14 DTE sell 14-DTE ATM straddle, buy 21-DTE ATM straddle; target ₹1,600/lot; max 7 days**  
  Type: options | Market: Nifty weekly options | Timeframe: ≤7 days  
  Entry: Enter at 14 DTE, skipping nearest weekly expiry  
  Stop: Break-even breach by Friday → close & redeploy; breach Mon/Tue → exit  
  Exit: ₹1,600/lot or exit before position becomes current week (7 days)  
  Conditions: — | Data needed: Nifty weekly option chains (3 expiries)  
  Testable: yes | Claim: — | Clarity: high
- **R3. Avoid 7-DTE weekly selling and never hold positional short options into expiry day**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: Use 14-DTE or monthly expiries only  
  Stop: number not given  
  Exit: Close before 0-1 DTE  
  Conditions: Claim: expiry-day margin ~₹50k → ~₹1 L/lot | Data needed: Margin history, option data  
  Testable: yes | Claim: Last 30% of profit risks 70% booked | Clarity: medium
- **R4. Validate manual-adjustment option strategies by 3-6 months live forward test instead of backtest**  
  Type: other | Market: Any | Timeframe: N/A  
  Entry: N/A  
  Stop: N/A  
  Exit: N/A  
  Conditions: 3-6 months is Gemini's figure; check video | Data needed: Live trade log  
  Testable: no | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
New: explicit time-stops (7/10 days) and 'redeploy only early, exit late' adjustment logic. Weakness: ₹ targets per lot ignore lot-size changes and IV level (better as % of margin, e.g. ₹3,000/₹1.2 L ≈ 2.5%); long-vega calendars lose on IV crush after events.

### Video 6: Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod | Upsurge Club | 1IgiogVjyq0
Useful: YES

**A. Key points**
1. Claims: index sideways ~70% of time (theta kills buyers); F&O stocks move 4-5% daily giving 30-40%+ in near OTM options (CLAIM — likely overstated, test).
2. 9:15 is the retail trap window; professionals trade after 10:15 AM.
3. Stock option buying strictly intraday; never carry overnight.
4. Max 20% of portfolio in option buying, rest in gold/ETFs/debt/stocks; option-buying capital hard cap ₹5 lakh regardless of net worth.
5. Basket: 4-5 different stock options, 1 lot each, not one big position.
6. New strategy: 1.5 months paper trading, then first 3 months live with only 50% of option capital.
7. Daily stop: stop trading at 10-15% profit on deployed capital (₹10-15k on ₹1 L) or ₹8-10k loss (or ₹3,000 per lot).
8. After the 18th of each month, trade next-month stock options; choose liquid far-OTM round-number strikes to avoid high premium.
9. Setup: gap-up open, first hourly candle shows upper-wick rejection and closes below VWAP; after 10:15 on 10-min chart, buy 1-strike OTM put on VWAP retest; stop 2 closes above VWAP; targets pivot S1/S2.

**B. Rules**
- **R1. Gap-up rejection → VWAP retest put buy: first 1H candle upper wick + close below VWAP; after 10:15 buy 1-strike OTM put on 10-min VWAP retest**  
  Type: intraday | Market: NSE F&O stock options | Timeframe: 1-hour + 10-min  
  Entry: Stock gaps up at 9:15; 9:15-10:15 candle has upper shadow and closes below VWAP; after 10:15 price pulls back to VWAP on 10-min → buy next OTM put  
  Stop: 2 consecutive 10-min closes above VWAP  
  Exit: Pivot S1 then S2  
  Conditions: Gap size and wick size numbers not given; mirror long setup not stated | Data needed: Intraday stock OHLCV + stock option prices; daily pivots  
  Testable: yes | Claim: — | Clarity: high
- **R2. Stock options: trade current month only until the 18th; after the 18th shift to next-month expiry (liquid far-OTM round strikes)**  
  Type: options | Market: NSE stock options | Timeframe: monthly  
  Entry: Use next-month contract after the 18th  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Stock option chain, liquidity data  
  Testable: yes | Claim: — | Clarity: high
- **R3. Option-buying capital ≤20% of portfolio and capped at ₹5 lakh absolute**  
  Type: other | Market: Indian options | Timeframe: N/A  
  Entry: Allocate ≤20%, max ₹5 L  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Portfolio value  
  Testable: no | Claim: — | Clarity: high
- **R4. Basket of max 4-5 stock options, 1 lot each; daily stop at +10-15% of deployed capital or −₹8-10k (≈₹3,000 per lot)**  
  Type: intraday | Market: NSE stock options | Timeframe: intraday  
  Entry: Spread across 4-5 names, 1 lot each  
  Stop: Daily loss ₹8-10k or ₹3,000/lot  
  Exit: Stop for the day at +10-15% of deployed capital  
  Conditions: — | Data needed: Trade log, intraday option prices  
  Testable: yes | Claim: — | Clarity: high
- **R5. New strategy ramp-up: 1.5 months paper, then 3 months live at 50% of option capital**  
  Type: other | Market: Any | Timeframe: N/A  
  Entry: N/A  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Trade log  
  Testable: no | Claim: — | Clarity: medium
- **R6. Avoid index options and overnight option buying; exit all buys intraday**  
  Type: options | Market: Nifty/BankNifty vs stock options | Timeframe: intraday  
  Entry: Only stock options, intraday  
  Stop: N/A  
  Exit: Exit before close (Gemini: 3:15 PM — time not confirmed)  
  Conditions: — | Data needed: N/A  
  Testable: no | Claim: Index sideways ~70% of time | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: concrete 10:15 + VWAP-retest + 2-candle-stop reversal, the 18th-of-month roll, and an absolute ₹5 L cap. Weakness: the '4-5% daily move' and '70% sideways' claims are unverified; stock option bid-ask spreads can eat the edge.

### Video 7: Sectoral Analysis | Trading in the Zone | Episode: 16 | GTF - A STOCK MARKET INSTITUTE | 1atgqHaLGvc
Useful: PARTLY

**A. Key points**
1. Nifty direction driven by heavy sectors (Financial Services ~37%) and heavyweights (Reliance ~10%, HDFC Bank, ICICI Bank, Infosys, ITC) — weights as stated, verify current values.
2. Nifty in a monthly/quarterly demand zone lifts even weak stocks.
3. When index + sector index + its heavyweights all sit in monthly/quarterly demand zones at the same time, bad news gets absorbed and a strong reversal follows.
4. Cyclical sectors (metals, realty, PSU banks) rotate between all-time-high and all-time-low regions; a whole sector rarely stays at lows forever. FMCG has shallower corrections.
5. Portfolio: 12-15 stocks; 4-5 from a sector near its lows in a monthly demand zone; only 1-2 laggards from a sector at ATH.
6. Laggard trade: sector at ATH but a top-weight stock (e.g. Sun Pharma) still in its monthly/quarterly demand zone → buy it.
7. Pattern breakdowns (H&S, trendline) landing in deep quarterly/monthly demand zones are traps → buy.

**B. Rules**
- **R1. Multi-level demand-zone confluence: buy when index, its heavy sector and heavyweight stocks are all in monthly/quarterly demand zones**  
  Type: positional | Market: Nifty, Bank Nifty, sector indices, heavyweights | Timeframe: monthly/quarterly  
  Entry: Simultaneous touch of monthly/quarterly demand zones by index + heavyweights  
  Stop: Close below demand-zone distal line  
  Exit: Monthly/quarterly supply zone or ATH  
  Conditions: Demand-zone definition subjective (needs rule: base candles before strong move) | Data needed: Monthly/quarterly OHLC for index, sectors, constituents; index weights  
  Testable: partly | Claim: Bad news gets neutralised | Clarity: medium
- **R2. 12-15 stock portfolio: 4-5 stocks from sector near ATL in monthly demand zone; 1-2 laggards from sector at ATH**  
  Type: investing | Market: NSE equities | Timeframe: monthly/quarterly  
  Entry: Buy in monthly demand zones  
  Stop: Stock close below quarterly demand zone  
  Exit: Rebalance when sector reaches ATH/quarterly supply  
  Conditions: — | Data needed: Sector indices, stock monthly charts  
  Testable: partly | Claim: — | Clarity: medium
- **R3. Sector at ATH but heavyweight constituent in fresh monthly/quarterly demand zone → buy the laggard**  
  Type: positional | Market: NSE sector indices & constituents | Timeframe: monthly/quarterly  
  Entry: Stock enters demand zone while its sector index is at/near ATH  
  Stop: Close below monthly demand-zone distal line  
  Exit: Next monthly supply zone or stock ATH  
  Conditions: — | Data needed: Sector & stock monthly data  
  Testable: partly | Claim: — | Clarity: medium
- **R4. Failed breakdown at higher-timeframe demand zone: ignore H&S/trendline breakdown sell signal if price sits in monthly/quarterly demand zone (+20/50 monthly EMA)**  
  Type: positional | Market: NSE stocks/indices | Timeframe: weekly/monthly/quarterly  
  Entry: Breakdown below neckline/trendline into pristine demand zone  
  Stop: Below demand-zone distal line  
  Exit: Supply zone or 2:1-4:1 R:R  
  Conditions: — | Data needed: Monthly OHLC, 20/50 monthly EMA  
  Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Interesting: top-down confluence (index + sector + heavyweight) and the 'sector-at-ATH laggard' idea. Weakness: demand/supply zones are discretionary, so backtests need a fixed zone definition; 'sectors never stay at lows' has survivorship bias.

### Video 8: Will this be the Next Megatrend in Pharma Sector? | SOIC | 1hKTKUTxtLw
Useful: YES

**A. Key points**
1. Value chain: KSM → intermediates → API → formulations (generic / branded / specialty).
2. 85-90% of the Indian domestic pharma market is branded generics (market structure, not a company threshold) → FMCG-like pricing and stickiness.
3. Commodity API scale leaders keep 25-30%+ EBITDA despite 60%+ fall in realisation over decades (e.g. Divi's in Naproxen) via yield/process gains — CLAIM.
4. Mix-shift trigger: revenue moving from prime/commodity API (75% → 25%) to specialty API + CDMO (25% → 75%) → rapid margin expansion and net-cash balance sheet.
5. Red flag: covenant breach — net leverage above 4.0x limit (observed 4.8x) or equity ratio below 40% target (observed 33%).
6. Capex trap: incremental fixed-asset turnover falling 2.0x → 1.6x with EBITDA margin <15% → ROCE/ROE degrade.
7. Sector timing: Nifty Pharma/Nifty 50 ratio turning up plus Nifty Pharma breaking into all-time highs after multi-year base.

**B. Rules**
- **R1. Accumulate API/CDMO stock when high-margin (specialty API + CDMO) share of revenue reaches ~70-75% and commodity API ≤25%**  
  Type: investing | Market: Indian pharma (API/CDMO) | Timeframe: multi-year (quarterly data)  
  Entry: Mix crosses ~70-75% high-margin (threshold from example shift, not a stated rule)  
  Stop: number not given  
  Exit: Exit if mix stagnates/reverses  
  Conditions: — | Data needed: Segment revenue disclosures  
  Testable: partly | Claim: Margins expand and balance sheet turns net-cash | Clarity: medium
- **R2. Exit/avoid on bank covenant breach: net debt/EBITDA > covenant (example 4.0x limit, 4.8x actual) or equity ratio < target (40% vs 33%)**  
  Type: investing | Market: Any leveraged company | Timeframe: quarterly  
  Entry: Avoid new longs  
  Stop: N/A  
  Exit: Exit on disclosure of breach  
  Conditions: — | Data needed: Annual report/credit notes  
  Testable: partly | Claim: — | Clarity: high
- **R3. Exit capital-heavy CDMO/API when incremental fixed-asset turn falls to ≤1.6x (from 2.0x) and EBITDA margin <15%**  
  Type: investing | Market: Indian pharma API/CDMO | Timeframe: annual/quarterly  
  Entry: Hold while asset turn ≥2.0x (Gemini's '≥18-20% EBITDA buy' is not in source)  
  Stop: N/A  
  Exit: Asset turn ≤1.6x and EBITDA <15%  
  Conditions: — | Data needed: Fixed assets, revenue, EBITDA  
  Testable: yes | Claim: ROCE compresses | Clarity: high
- **R4. Overweight pharma when Nifty Pharma breaks to ATH after multi-year base AND Nifty Pharma/Nifty 50 ratio reverses up from downtrend**  
  Type: positional | Market: Nifty Pharma index/ETF | Timeframe: weekly/monthly  
  Entry: ATH breakout + ratio chart upturn  
  Stop: number not given  
  Exit: Gemini's '20-week EMA close' exit is not from video (number not given)  
  Conditions: Ratio 'reversal' needs definition (e.g. above 40-week MA) | Data needed: Nifty Pharma, Nifty 50 history  
  Testable: yes | Claim: — | Clarity: medium
- **R5. Prefer domestic branded-generics businesses over export/commodity API for moat**  
  Type: investing | Market: Indian pharma | Timeframe: long term  
  Entry: Accumulate on dips (Gemini's '≥75-85% domestic branded mix' threshold is invented — video's 85-90% is market share)  
  Stop: number not given  
  Exit: Exit if business shifts to unbranded/tender  
  Conditions: — | Data needed: Segment revenue  
  Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Useful fundamental filters with hard numbers (covenant levels, asset-turn 2.0→1.6x, EBITDA <15%). Weakness: Gemini added thresholds not in the video (18-20% EBITDA, 20-week EMA, ≥75-85% mix) — removed or flagged.

### Video 9: Swing Trading Without Guessing: The Proven RS Strategy | Vikas Agrawal | 1hkDYG-CyDo
Useful: YES

**A. Key points**
1. Pick a benchmark date on Nifty daily chart where Nifty changed character (topped/turned sideways).
2. While Nifty is flat (0% from benchmark), select sectors/stocks with better returns or that break their benchmark-date high BEFORE Nifty does.
3. Example from 21 April (year not given): Nifty ~0%; Pharma +18%, Realty +13%, Auto broke highs first and led the rally.
4. Example: Nifty −15% (Feb-Apr) while MTAR Technologies stayed flat/+10%; when Nifty recovered ~10%, it rallied fastest.
5. Final 2-3 of ~10 screened stocks: those that already broke the benchmark-date high before Nifty (e.g. Bajaj Finance +24%, Balkrishna Ind., Bajaj Finserv); reject equal/weaker performers.

**B. Rules**
- **R1. RS vs benchmark date: buy stocks/sectors that close above their benchmark-date high before Nifty breaks its own**  
  Type: swing | Market: NSE stocks & sector indices | Timeframe: daily  
  Entry: Daily close above own high at benchmark date while Nifty still below its benchmark high; rank by return since benchmark  
  Stop: number not given  
  Exit: number not given  
  Conditions: Benchmark date choice is discretionary — fix rule (e.g. last Nifty swing high) | Data needed: Daily OHLC stocks, sectors, Nifty  
  Testable: yes | Claim: Example returns: Pharma +18%, Realty +13%, Bajaj Finance +24% | Clarity: medium
- **R2. Correction resilience: stocks flat/positive while Nifty falls ~15% → buy when Nifty starts recovering**  
  Type: swing | Market: NSE stocks | Timeframe: daily  
  Entry: Entry when Nifty turns up from bottom (trigger number not given; Gemini's 'first 10% recovery candle' is a misreading — 10% was the later recovery size)  
  Stop: number not given  
  Exit: number not given  
  Conditions: — | Data needed: Daily data  
  Testable: yes | Claim: Resilient stocks rally fastest after bottom | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Solid classic relative-strength logic with an easy benchmark-date screen. Weakness: picking the 'character change' date in hindsight creates look-ahead bias; no stop or exit given.

### Video 10: Indian Market Smart Money Concept | Powerful ICT Strategy (Backtested Proof) | Trader's Weapon | 1ixspRP2U4Y
Useful: PARTLY

**A. Key points**
1. Three timeframes: 1H for bias/structure (HH/HL, CHOCH/MSS, BOS); 15-min for POIs (FVG, order blocks) and liquidity; 5-min for entry.
2. Entry when price enters a 15-min POI and a 5-min candle closes with rejection, in the 1H trend direction.
3. No counter-trend trades (no buying retracements after bearish CHOCH/BOS).
4. Target: nearest swing, opposing POI or BOS/liquidity level. Stop: beyond the 5-min rejection candle or order block.
5. If an intermediate POI is breached without rejection, drop it and wait for the extreme order block.
6. Title claims 'backtested proof' but no statistics are in the notes (number not given).

**B. Rules**
- **R1. 3-TF ICT: 1H bias + 15-min FVG/OB POI + 5-min rejection close entry**  
  Type: intraday | Market: Nifty 50, intraday stocks | Timeframe: 1H/15m/5m  
  Entry: Price in 15-min POI aligned with 1H bias; 5-min rejection candle close  
  Stop: Beyond 5-min rejection candle extreme or OB boundary  
  Exit: Nearest swing/opposing POI/BOS liquidity  
  Conditions: Definitions of CHOCH/BOS/OB discretionary | Data needed: Intraday OHLC 5m/15m/1H  
  Testable: partly | Claim: Backtested (no numbers given) | Clarity: medium
- **R2. Intermediate POI invalidation: if breached without rejection, wait for extreme order block reaction**  
  Type: intraday | Market: Nifty 50, stocks | Timeframe: 15m/5m  
  Entry: Rejection close at extreme OB  
  Stop: Beyond extreme OB  
  Exit: Next BOS swing  
  Conditions: — | Data needed: Intraday OHLC  
  Testable: partly | Claim: — | Clarity: medium
- **R3. No counter-trend trades after higher-TF CHOCH/BOS**  
  Type: intraday | Market: Nifty 50, stocks | Timeframe: 1H  
  Entry: Only with-trend entries  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: N/A  
  Testable: no | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Standard ICT template applied to Nifty; nothing new beyond the 1H/15m/5m stack. Weakness: highly discretionary definitions; 'backtested' claim without published stats.

### Video 11: Central Banks Keep Buying Gold. Who's Selling? | Kon How | 1u3pjaWvNdw
Useful: PARTLY

**A. Key points**
1. WGC: central banks bought 289 t in Q2 (year not stated — verify), well above prior Q2s.
2. Central banks have bought >1,000 t/year for 5 straight years since 2022.
3. WGC Central Bank Survey 2026: 74% expect lower USD share of reserves in 5 years; 84% expect higher gold share.
4. Institutions sell short term because high yields make gold's zero yield costly; central banks buy for reserve protection.
5. Macro chain: inflation ↑ → rates/yields ↑ → USD attractive → gold & silver fall short term.
6. Tipping point: if US yields rise but USD still falls (fiscal/sovereign risk), gold & silver can rally hard despite high rates.
7. Clash of CB buying and institutional selling → long range-bound phases where range trading works.

**B. Rules**
- **R1. Gold-DXY inverse: buy gold/silver on DXY structural breakdown; book profits on strong DXY recovery**  
  Type: macro | Market: Gold/Silver futures, ETFs, MCX | Timeframe: daily/weekly  
  Entry: DXY breakdown confirmation  
  Stop: Previous major gold swing low (level not given)  
  Exit: DXY support bounce/bullish reversal  
  Conditions: 'Structural breakdown' not quantified | Data needed: DXY, gold daily  
  Testable: yes | Claim: — | Clarity: low
- **R2. In rising-yield phases avoid directional gold longs; switch to range mode (buy support, sell resistance)**  
  Type: macro | Market: Gold | Timeframe: daily  
  Entry: Buy range lows only  
  Stop: number not given  
  Exit: Range highs  
  Conditions: — | Data needed: US10Y, gold daily  
  Testable: partly | Claim: — | Clarity: low
- **R3. CB >1,000 t/yr buying vs ETF selling → treat gold as range-bound; buy support, sell resistance**  
  Type: swing | Market: Gold | Timeframe: daily  
  Entry: At previous-year support/demand zone with reversal candle  
  Stop: number not given (Gemini's '1-2% below support' is its own guess)  
  Exit: Previous swing high/resistance  
  Conditions: — | Data needed: WGC flows, ETF holdings, gold daily  
  Testable: partly | Claim: — | Clarity: low
- **R4. Decoupling trigger: US10Y rising while DXY falling → aggressive long gold/silver breakout**  
  Type: macro | Market: Gold/Silver | Timeframe: daily/weekly  
  Entry: Simultaneous rise in US10Y and fall in DXY (window not given; e.g. 20-day change) + gold breakout candle  
  Stop: number not given  
  Exit: When yield-dollar normal correlation returns  
  Conditions: — | Data needed: US10Y, DXY, gold daily  
  Testable: yes | Claim: Explosive rally despite high rates | Clarity: medium

**C. Forecasts to track**
- Survey view: USD share of reserves down and gold share up over next 5 years (2026-2031) — track IMF COFER/WGC.
- Central bank purchases >1,000 t/year continuing — check WGC 2026 full-year data (Jan-Feb 2027).

**D. Comment**
Most valuable: the yields-up/dollar-down decoupling trigger, which is easy to test. Weakness: Gemini added stop numbers not in the video; DXY-inverse rules are generic.

### Video 12: Top 20 Stocks To Buy Now | How to Invest in Stocks for Beginners | Stock Market Investment Guide | Neeraj joshi | 1utluVRmzsw
Useful: NO
NO: promotion of a paid AI stock-pick tool (InvestingPro ProPicks); stock selection is a black box, so nothing is testable beyond 'rebalance monthly on the 1st' (claim: beats Nifty 50/Smallcap 100 over 5-7 years).

### Video 13: The Uncomfortable Truth About Silver's Supply and Demand | International Investment Forum (IIF) | 2A2V6qtfhds
Useful: PARTLY

**A. Key points**
1. 2025: industrial silver demand −3%; physical coin & bar demand +14% (Silver Institute/Metals Focus).
2. Solar silver use: 197.5 Moz (2024) → 186.6 Moz (2025) → ~151 Moz forecast 2026 (−19% YoY) due to thrifting — panel growth ≠ silver demand growth.
3. Recycling 197.6 Moz in 2025 (13-year high), but refining bottlenecks (longer settlement, rejected scrap) delay its price-capping effect.
4. Silver +147% in 2025, peak $121.60 in Jan 2026; one day saw ~38% peak-to-trough fall.

**B. Rules**
- **R1. Model silver solar demand with thrifting factor, not panel installations**  
  Type: macro | Market: Silver | Timeframe: annual  
  Entry: number not given  
  Stop: number not given  
  Exit: number not given  
  Conditions: Solar silver 197.5→186.6→~151 Moz | Data needed: Silver Institute data  
  Testable: no | Claim: — | Clarity: medium
- **R2. Recycling surge (197.6 Moz) does not quickly cap rallies due to refining bottlenecks**  
  Type: macro | Market: Silver | Timeframe: annual  
  Entry: number not given  
  Stop: number not given  
  Exit: number not given  
  Conditions: — | Data needed: Recycling & refining data  
  Testable: no | Claim: — | Clarity: medium
- **R3. When industrial demand falls (−3%) while coin/bar demand rises (+14%), expect sentiment-driven, high-volatility price action**  
  Type: macro | Market: Silver | Timeframe: annual/daily  
  Entry: number not given  
  Stop: number not given  
  Exit: number not given  
  Conditions: Example 1-day ~38% peak-to-trough | Data needed: Demand breakdown, daily prices  
  Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- Solar silver demand ~151 Moz in 2026 (−19% YoY) — verify in World Silver Survey 2027 (April 2027).

**D. Comment**
Useful as fundamental context for silver trades (thrifting, recycling lag). No tradeable entry/exit; the investment-vs-industrial divergence is a regime marker rather than a rule.

### Video 14: Top 2 Stocks for Data Centre Value Chain in India | Next Big Bull Run? | 360 Investing | 2AHJNP3GPQs
Useful: PARTLY

**A. Key points**
1. Data-centre value chain: gensets (Cummins, Kirloskar Oil Engines), cables, PDUs, optical fibre (Sterlite Tech, HFCL), HPC (Netweb), cooling (Blue Star, Voltas, Thermax, KRN Heat Exchangers), batteries (Exide, Amara Raja).
2. India AI/data-centre power: 1.2-1.5 GW now → ~8 GW by FY30 (forecast).
3. Cummins India: revenue >₹11,000 Cr; >26,000 gensets; power gen >40%, distribution/aftermarket 30-35%, industrial 20%; data-centre share of power-gen orders 23% → >40%; debt-free; ROCE ~39%.
4. KOEL: m-cap ~₹31,000 Cr; power gen 49%, industrial 25%, aftermarket 19%, international 7%; target $2 bn (~₹16,600 Cr) revenue by FY30; ROCE ~14%; D/E '~1.4%' (probably 1.4x on consolidated basis due to its finance arm — verify).
5. Gemini says KOEL 'double-digit EBITDA margins (~19%)' — internally unclear; current margin is 11-13% (verify).
6. Q1 margin squeeze: Cummins OPM 21% → 18%; KOEL EBITDA 13.5% → 11.2% (input/labour costs, export slowdown).
7. Weekly chart for primary trend (HH/HL); daily gap-fill/breakout retests in a weekly uptrend = accumulation zones.
8. Cummins at ₹4,400-4,500: forward P/E ~31x on ~₹4,250 Cr PAT by FY29 vs 55x TTM (source of PAT 'guidance' unclear — may be estimate).

**B. Rules**
- **R1. Data-centre genset pick: >40% DC exposure in orders, CPCB4+ compliant, aftermarket >30%, ROCE >35%**  
  Type: investing | Market: Indian capital goods | Timeframe: long term  
  Entry: Accumulate on margin-compression dips (OPM down ~200-300 bps)  
  Stop: number not given  
  Exit: Exit on market-share loss or DC pipeline slowdown (Gemini's '15-20% CAGR' threshold not in source)  
  Conditions: — | Data needed: Segment orders, ROCE, OPM  
  Testable: partly | Claim: — | Clarity: low
- **R2. Weekly HH/HL uptrend + daily pullback to gap-fill or breakout retest → swing/positional long**  
  Type: positional | Market: NSE stocks | Timeframe: weekly + daily  
  Entry: Buy at daily gap-fill or breakout-retest level while weekly HH/HL intact  
  Stop: Below the gap-fill support/prior daily swing low  
  Exit: Weekly swing low broken  
  Conditions: HH/HL needs a swing definition (e.g. 5-bar pivots) | Data needed: Daily & weekly OHLC  
  Testable: yes | Claim: — | Clarity: medium
- **R3. Accumulate quality compounders (ROCE >35%, debt-free) when 3-4-yr forward P/E falls to ≤30-31x during temporary margin dips**  
  Type: investing | Market: Indian quality stocks (Cummins example) | Timeframe: long term  
  Entry: Price where forward P/E ≈31x (Cummins ~₹4,400)  
  Stop: number not given  
  Exit: Exit on PAT guidance cut (Gemini's 'ROCE <20%' threshold not in source)  
  Conditions: — | Data needed: Earnings estimates, price  
  Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- India data-centre power demand ~8 GW by FY30.
- KOEL revenue $2 bn (~₹16,600 Cr) by FY30.
- Cummins PAT ~₹4,250 Cr by FY29 (implies ~31x forward P/E at ₹4,400-4,500).

**D. Comment**
New: forward-P/E-based accumulation zone and a value-chain map. Weakness: several Gemini thresholds were invented; KOEL D/E and margin figures look garbled; mostly a stock pitch.

### Video 15: Stock screener in Google Colab (Python screener) | Mahesh Chander Kaushik (Mahesh Kaushik) | 2MjnPmUePl0
Useful: YES

**A. Key points**
1. Build a Python (yfinance, pandas) screener in Google Colab on the ~210 NSE F&O stocks.
2. Why F&O list: already filtered for liquidity/size (stated: 6-month average daily delivery value ≥ ₹35 Cr, top 500 m-cap, '>20% free float / >₹1,500 Cr' — the ₹1,500 Cr is really SEBI's market-wide position limit criterion; verify).
3. CAR = cumulative (expanding) average of close starting from the 52-week-high date; accumulation signal when CAR rises 10 consecutive days.
4. Do not compute CAR from the 52-week low (new lows keep resetting it → false signals).
5. Trend filter: CMP above 30, 50 and 200 DMA.
6. Extension filter: (CMP − 200 DMA)/200 DMA ≤ 10%; rank by lowest distance.
7. Buy max 1 stock per day (lowest 200-DMA distance). Target 6.28%.
8. If several holdings are above target, sell only 1 per day (highest gain).
9. No target → hold up to 4 months in delivery/MTF; averaging/exit on CAR breakdown (no stop-loss number).

**B. Rules**
- **R1. Trading universe = NSE F&O stocks (~210) only**  
  Type: swing | Market: NSE F&O stocks | Timeframe: daily  
  Entry: Run screener only on F&O list  
  Stop: N/A  
  Exit: N/A  
  Conditions: Liquidity criteria as stated by speaker | Data needed: NSE F&O list  
  Testable: yes | Claim: — | Clarity: high
- **R2. CAR reversal: expanding mean of close since 52-week-high date rises 10 consecutive days → bullish accumulation**  
  Type: swing | Market: NSE F&O stocks | Timeframe: daily  
  Entry: CAR(t) > CAR(t-1) for 10 straight days  
  Stop: number not given (CAR breakdown → average/exit)  
  Exit: 6.28% target  
  Conditions: Start CAR from 52W-high date, never from 52W low | Data needed: Daily closes (yfinance)  
  Testable: yes | Claim: — | Clarity: high
- **R3. Triple DMA + extension filter: CMP > 30, 50 and 200 DMA and (CMP−200DMA)/200DMA ≤ 10%**  
  Type: swing | Market: NSE F&O stocks | Timeframe: daily  
  Entry: All conditions true; rank by lowest 200-DMA distance  
  Stop: number not given  
  Exit: Entry × 1.0628  
  Conditions: — | Data needed: Daily closes  
  Testable: yes | Claim: — | Clarity: high
- **R4. Rotation: buy max 1 stock/day (top ranked); sell max 1 stock/day among those ≥6.28% (highest gain first); hold up to 4 months**  
  Type: swing | Market: NSE F&O stocks | Timeframe: daily  
  Entry: 1 buy per day  
  Stop: number not given (no stop; up to 4-month hold, MTF/delivery)  
  Exit: 6.28% target, 1 sale/day  
  Conditions: MTF interest cost not counted | Data needed: Daily closes  
  Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Very testable (all rules are code). Weakness: no stop-loss and averaging on breakdown with MTF leverage risks large drawdowns in bear phases; F&O list today has survivorship bias for backtests.

### Video 16: Rajesh Jain Says Trade at 9:15 | We Tested It! | Strategy in minutes | 2atLWrhvP6Y
Useful: YES

**A. Key points**
1. Liquid stock options only (not index).
2. 30-second charts on spot and option.
3. First 30-sec spot candle (9:15:00-9:15:30): green → call, red → put (ATM per Gemini; strike not explicit).
4. Buy when option's first 30-sec candle high is broken.
5. Target 10% of option premium; exit by 9:30 AM latest.
6. Stop = low of option's first 30-sec candle.
7. In high volatility the first candle is large → wide stop, poor R:R.
8. Execution speed matters; trading more than 1-2 lots adds slippage/liquidity risk.
9. Title says 'we tested it' but test results are not in the notes (number not given).

**B. Rules**
- **R1. 9:15 30-second opening candle: spot candle colour picks CE/PE; buy on break of option's first 30-sec high; 10% target; stop at that candle's low; exit by 9:30**  
  Type: intraday | Market: Liquid NSE stock options | Timeframe: 30-second  
  Entry: Green first spot candle → ATM CE; red → ATM PE; buy on break of option candle-1 high  
  Stop: Option candle-1 low  
  Exit: +10% on premium or 9:30 AM time exit  
  Conditions: Max 1-2 lots; skip when first candle range too large (number not given) | Data needed: 30-second tick/candle data for stocks and options  
  Testable: yes | Claim: Tested in video (results not given) | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
New: fully mechanical 15-minute scalp. Weakness: 30-second option data and slippage dominate; a 10% target on a single-candle stop may be negative after costs — test with tick data.

### Video 17: Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian | David Lin | 2cm9nMvQsa4
Useful: PARTLY

**A. Key points**
1. Gold bulls (2002-2011, 2019-now) have sharp mid-cycle pullbacks (like 2008) that hold well above (up to 2x) the pre-rally base, then resume.
2. Gold AISC ~$2,100-2,200/oz; scrap refining ~$3/oz. Claim 'near 100% margin at $3,600' is overstated — ~$1,450/oz ≈ 40% of price (~67% over cost).
3. Rates rising from real growth + rising stocks = bearish gold; rates rising from inflation/debt fears + falling stocks/bonds = bullish gold (~25% of history).
4. Gold correlation with trailing CPI is weak (~7%) but strong with forward inflation expectations (10Y breakeven, leading indices).
5. Silver physical equilibrium (ex-investment demand) ~$25-30/oz.
6. At extreme prices (gold >$3,500, silver >$100) thrifting/substitution cuts fabrication demand.

**B. Rules**
- **R1. Buy gold/silver during mid-cycle bull-market consolidations that hold well above the pre-rally base**  
  Type: positional | Market: Gold/Silver | Timeframe: weekly/monthly  
  Entry: Multi-month pullback holding above starting base  
  Stop: Close below pre-rally base (number not given)  
  Exit: Multi-year hold to cycle peak  
  Conditions: 'Base' and 'mid-cycle' need definitions | Data needed: Monthly gold price  
  Testable: partly | Claim: — | Clarity: low
- **R2. Rate-driver filter: long gold when rates rise with falling stocks/bonds; exit when rates rise with growth and rising stocks**  
  Type: macro | Market: Gold/Silver | Timeframe: monthly  
  Entry: Rising yields + falling equities  
  Stop: number not given  
  Exit: Rising yields + rising equities  
  Conditions: — | Data needed: US10Y, S&P 500/Nifty, gold  
  Testable: yes | Claim: Bullish case ~25% of history | Clarity: medium
- **R3. Trade gold on forward inflation expectations (10Y breakeven) not trailing CPI**  
  Type: macro | Market: Gold | Timeframe: monthly  
  Entry: Breakeven rate spikes up (spike size not given)  
  Stop: number not given  
  Exit: Breakevens peak and roll over  
  Conditions: — | Data needed: 10Y breakeven (FRED T10YIE), gold  
  Testable: yes | Claim: CPI correlation ~7% | Clarity: medium
- **R4. Gold miner margin screen: favour miners when spot is ≥50-100% above AISC $2,100-2,200 but miner stocks lag**  
  Type: investing | Market: Gold miners | Timeframe: quarterly  
  Entry: Spot ≥1.5-2× AISC + miners lagging  
  Stop: number not given  
  Exit: Spot near AISC or miners overvalued  
  Conditions: — | Data needed: AISC, spot, miner prices  
  Testable: partly | Claim: — | Clarity: medium
- **R5. Silver fundamental floor $25-30/oz: accumulate near it; scale out far above**  
  Type: investing | Market: Silver | Timeframe: long term  
  Entry: Price approaches $25-30  
  Stop: number not given (Gemini's $22 is invented)  
  Exit: Scale out above ~$45-50+ (Gemini's figure)  
  Conditions: — | Data needed: Silver price  
  Testable: yes | Claim: — | Clarity: medium
- **R6. Avoid fresh longs when price causes thrifting (gold >$3,500, silver >$100)**  
  Type: macro | Market: Gold/Silver | Timeframe: monthly  
  Entry: No new longs above thresholds  
  Stop: N/A  
  Exit: Book profits as fabrication demand drops  
  Conditions: — | Data needed: Fabrication demand data  
  Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- Gold mid-cycle pause then resumption of secular uptrend (time frame not given).
- Silver long-run physical equilibrium $25-30/oz.

**D. Comment**
New: rate-driver distinction and breakeven-inflation trigger are testable macro filters. Weakness: '100% margin' arithmetic is wrong; Gemini invented the $22 silver stop.

### Video 18: Live Crypto & Gold Analysis || 3 Dec || The Trade Room - Mayank Raj | The Trade Room | 2lOftPcOLx8
Useful: PARTLY

**A. Key points**
1. In strong downtrends 9 and 15 EMA act as dynamic resistance; a brief poke above then a close back below = fake breakout → short.
2. Scale large positions in tranches of 5 lots instead of all at once.
3. December: holiday-thin volume in forex/crypto → tight ranges, more false breakouts; normal liquidity from January.
4. After spotting a 4H channel breakout, require a 15-min candle close above the level before entering.

**B. Rules**
- **R1. Downtrend EMA fake-breakout short: price pokes above 9/15 EMA then closes back below → short**  
  Type: intraday | Market: Crypto, gold (XAU) | Timeframe: 5/15-min  
  Entry: Close back below 9/15 EMA after temporary break above  
  Stop: High of fake-breakout candle  
  Exit: Next support or 1:2 R:R  
  Conditions: 'Strong downtrend' not defined (e.g. 9<15 EMA and both falling) | Data needed: Intraday OHLC  
  Testable: yes | Claim: — | Clarity: medium
- **R2. Scale large intraday positions in 5-lot tranches**  
  Type: intraday | Market: Crypto, gold | Timeframe: intraday  
  Entry: First 5 lots on confirmation, add on follow-through  
  Stop: Confirmation candle low/zone low  
  Exit: Target or trailing stop  
  Conditions: — | Data needed: Trade log  
  Testable: partly | Claim: — | Clarity: medium
- **R3. December seasonality: avoid breakout trades or cut size ~50%**  
  Type: other | Market: Forex, crypto (also test gold/Nifty) | Timeframe: December  
  Entry: Reduce breakout trades in December  
  Stop: number not given  
  Exit: number not given  
  Conditions: 50% size cut is Gemini's figure | Data needed: Volume & breakout outcomes by month  
  Testable: yes | Claim: More false breakouts in December | Clarity: medium
- **R4. 4H channel breakout confirmed only by a 15-min candle body close above the level**  
  Type: intraday | Market: Crypto, gold | Timeframe: 4H + 15-min  
  Entry: 15-min body close above breakout level  
  Stop: 15-min breakout candle low  
  Exit: Next 4H resistance or 1:2 R:R  
  Conditions: — | Data needed: 4H & 15-min OHLC  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The December low-liquidity false-breakout claim is the most testable idea. Rest is standard EMA/breakout practice; 1:2 R:R is generic.

### Video 19: Best Trading Strategy For Beginners - 2027 Hindi | Stock Vale | 2vn3eX7the8
Useful: YES

**A. Key points**
1. 1-minute chart, 100-period MA as trend filter: above → only longs; below → only shorts.
2. Wait for price to tap the 100 MA and reject; ignore breakouts far from the MA.
3. Draw a trendline through ≥2 swing points of the pullback; enter on its break.
4. Stop just beyond recent swing or 100 MA (~20-25 Nifty points).
5. Optional partial at 1:2 or 1:3; trail rest until price re-touches the 100 MA.

**B. Rules**
- **R1. 1-min 100 MA tap + 2-point trendline break**  
  Type: intraday | Market: Nifty (also any liquid instrument) | Timeframe: 1-minute  
  Entry: Price > 100 MA, taps MA and bounces, then breaks pullback trendline (≥2 swings) → long; mirror for short  
  Stop: Beyond recent swing or 100 MA (~20-25 Nifty pts)  
  Exit: Partial at 1:2/1:3; rest when price re-touches 100 MA  
  Conditions: SMA vs EMA not specified; 'tap' tolerance not given | Data needed: 1-min OHLC  
  Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Clear, codable rule. Weakness: 1-minute signals with 20-25 pt stops are cost/slippage heavy; trendline drawing needs an algorithmic swing definition.

### Video 20: Super Simple Intraday and Position Trading Strategy Using Simple Moving Average | Rupee Farming | 337ijXr9Lgc
Useful: PARTLY

**A. Key points**
1. SMA = average of last N closes.
2. Intraday: 5-min chart, 20 SMA — close above → long; close below → short.
3. Positional: daily chart 20 SMA (or 50/200) — buy on close above, exit on close below.

**B. Rules**
- **R1. 5-min 20 SMA stop-and-reverse**  
  Type: intraday | Market: Indian stocks/indices | Timeframe: 5-minute  
  Entry: Close above 20 SMA → long; below → short  
  Stop: Opposite close across 20 SMA  
  Exit: Opposite close across 20 SMA  
  Conditions: — | Data needed: 5-min OHLC  
  Testable: yes | Claim: — | Clarity: high
- **R2. Daily 20 SMA trend-follow: buy on close above, exit on close below**  
  Type: positional | Market: Indian stocks/indices | Timeframe: daily  
  Entry: Daily close > 20 SMA  
  Stop: Daily close < 20 SMA  
  Exit: Daily close < 20 SMA  
  Conditions: 50/200 SMA variants mentioned | Data needed: Daily OHLC  
  Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Textbook MA crossover; useful only as a baseline benchmark for other rules. Weakness: heavy whipsaw in sideways markets; no filter.

### Video 21: Silver Price Forecast: Falling Yields Fuel Rebound — But Sellers Still Loom | FXEmpire | 3SJfo_b1p7s
Useful: PARTLY

**A. Key points**
1. High US real yields pressure silver (bonds give risk-free real return); falling yields cause short-covering bounces.
2. Pre-event positioning/short covering before major macro data (US jobs report).
3. Seller zone $47.50-48.00; $50 is a hard ceiling while real-rate backdrop is unfavourable.

**B. Rules**
- **R1. Short silver on rejection in $47.50-48.00 zone; stop above $50**  
  Type: swing | Market: Silver (XAG/USD, MCX) | Timeframe: daily/intraday  
  Entry: Rejection price action in $47.50-48.00  
  Stop: Close above $50  
  Exit: number not given (support levels)  
  Conditions: — | Data needed: Silver prices  
  Testable: yes | Claim: — | Clarity: medium
- **R2. Bearish silver bias while US real yields rise; drop bias when they fall decisively**  
  Type: macro | Market: Silver | Timeframe: daily/weekly  
  Entry: Avoid longs / sell rallies in rising real-yield phase  
  Stop: Real-yield reversal  
  Exit: Real yields fall decisively (number not given)  
  Conditions: — | Data needed: US 10Y TIPS real yield, silver  
  Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- Silver capped below $50 while real yields stay high; sellers at $47.50-48.00 (video date ~early Dec 2026).

**D. Comment**
Concrete levels but no target. Weakness: purely level-based call; conflicts with Video 2's bullish UBS view, so a good pair to track.

### Video 22: Option chain analysis Basics to Pro - Masterclass | Secret trick on Option chain analysis | Anant Ladha | 5Jw78NCTIPE
Useful: YES

**A. Key points**
1. Use free NSE option chain; focus only on Change in OI (ChgOI) and the price-change column.
2. Centre strike = Nifty pre-open price locked at 9:08 (example 31 Oct: close 25,722, pre-open ~25,850 → centre 25,850). Keep this centre all day; do not re-centre to current price (e.g. at 2 PM).
3. Strike window shrinks with time to weekly expiry (Tuesday): 5 days left (Wed) → ATM ±5 strikes (50-pt steps); Monday → ±2; expiry Tuesday → ±1; Thu/Fri values partly lost (3 strikes mentioned for one of them — transcript may be wrong). Reason: far OTM premiums ~₹2-4 are irrelevant.
4. Step 1 ATM: call ChgOI > put ChgOI → downward pressure (example 10 lakh calls vs 5 lakh puts = bearish).
5. Step 2 window total: combined ChgOI across window (speaker says 'nine strikes' though ATM ±5 = 11 — inconsistency). Example: calls ~3 crore vs puts '180' (transcript may be wrong) → bearish.
6. Real example 31 Oct, 25,850: call ChgOI +113,000 contracts vs put −16,000 → trade the put side.
7. Price-change confirmation: call prices falling while call OI heavy, and put prices rising → puts only. If both call and put prices are negative (typical on expiry) → no trade.
8. Contrarian rationale given: '90% of option traders are wrong' — conventional reading (call writers building resistance) gives the same signal.
9. CLAIM: accuracy >70%; speaker says 10 years using it (also says 15 years elsewhere).
10. Trick 4 on IV promised but not in transcript.

**B. Rules**
- **R1. Option chain centre = 9:08 pre-open Nifty level; window ATM±N with N = days to weekly expiry (5 on Wed … 1 on Tue expiry)**  
  Type: intraday | Market: Nifty weekly options | Timeframe: intraday  
  Entry: Fix centre strike at pre-open price rounded to 50; select N strikes each side  
  Stop: N/A  
  Exit: N/A  
  Conditions: Thu/Fri N partly lost in transcript | Data needed: Pre-open price, NSE option chain snapshots  
  Testable: yes | Claim: — | Clarity: high
- **R2. ChgOI direction: if call ChgOI > put ChgOI at ATM and across window → bearish (trade puts); reverse for bullish**  
  Type: intraday | Market: Nifty weekly options | Timeframe: intraday (check time number not given)  
  Entry: Call ChgOI > put ChgOI at centre strike and in window sum → buy puts/short bias  
  Stop: number not given  
  Exit: number not given  
  Conditions: Sizes of imbalance not given (example 113k vs −16k) | Data needed: Intraday option-chain OI history  
  Testable: yes | Claim: >70% accuracy | Clarity: medium
- **R3. Price-change confirmation: heavy call OI + falling call prices + rising put prices → puts only; both call & put prices negative → no trade**  
  Type: intraday | Market: Nifty weekly options | Timeframe: intraday  
  Entry: Combine ChgOI signal with option LTP change vs previous close  
  Stop: number not given  
  Exit: number not given  
  Conditions: Especially on expiry day both negative = writers capturing both sides | Data needed: Option LTP & OI snapshots  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: fixed pre-open centre strike and DTE-scaled strike window are specific and testable. Weakness: no entry time, stop or target; >70% accuracy is unproven and the speaker's own numbers (9 vs 11 strikes, 10 vs 15 years) are inconsistent.

### Video 23: How to Sell Options Without Taking Unlimited Risk | Credit Spreads Explained | Trading with Groww | 5lNe1V50SL8
Useful: YES

**A. Key points**
1. Two credit spreads: bull put (bullish) and bear call (bearish). Example debit bull call: buy 24,000 CE ₹153, sell 24,250 CE ₹53.
2. Example bull put: sell 24,000 PE, buy 23,750 PE; profit if close above 23,920 (implies ~80 pts credit).
3. Why hedge: gap-down risk (e.g. 5% gap on war news); hedged spread allows more quantity.
4. Strike vs probability (claims): ~2% OTM → high POP; ~1% OTM → 65-70% POP with better credit; ATM/1-2 strikes → ~50% POP but better R:R.
5. Sweet spot: short strike delta 0.25-0.30 (also 0.28-0.32 mentioned) → ~65-70% POP; or place short strike beyond support (e.g. below 24,000 support).
6. Hedge distance = 1.5-2× credit received (₹100 credit → hedge 150-200 pts away).
7. IV rank >50% = good for selling; IV percentile >50-60 good, 20-30 poor.
8. Margin: naked Nifty sell ~₹1.8 L vs hedged ~₹60,000.
9. Sizing: 2% risk per trade (₹5 L → ₹10,000); lots = 10,000 ÷ max loss per lot ((width − credit) × lot), e.g. ₹5,000 → 2 lots. Keep total open max loss ~5-7% (7-8 open positions can lose 10-12% in a gap).
10. Entry trigger for bull put: range breakout, ATH breakout, MA breakout or swing-high breakout.
11. Expiry: monthly with 15-20 DTE; weekly with 7-8 DTE (move to next weekly if only 1-2 days left).
12. Stop: technical (below swing low / MA) or exit when MTM loss = 50% of max loss (₹5,000 of ₹10,000).
13. Target: book at 60-65% of max profit. Time stop: weekly exit 1 day before expiry; monthly 5-6 days before (summary later says 2-5 days — inconsistent).
14. Adjustment triggers: spread value doubles (60 → 120), short strike crossed, or VIX spikes 15%.
15. Adjustments: roll hedge closer (exit 23,750 PE, buy 23,850 PE → loss falls ₹12,000 → ₹7,300); or roll whole spread down (24,000/23,800 → 23,800/23,600).

**B. Rules**
- **R1. Bull put credit spread entry checklist: bullish breakout + IV rank >50% + short delta 0.25-0.30 + hedge 1.5-2× credit away + 15-20 DTE monthly / 7-8 DTE weekly**  
  Type: options | Market: Nifty options | Timeframe: 7-20 DTE  
  Entry: Swing-high/ATH/MA breakout; IVR >50% (IVP >50-60); sell 0.25-0.30 delta put (or below support); buy put 1.5-2× credit further OTM  
  Stop: MTM loss = 50% of max loss, or underlying below swing low/MA  
  Exit: 60-65% of max profit; time exit (weekly 1 day before, monthly 5-6 days before)  
  Conditions: Skip if IVP 20-30 | Data needed: Nifty option chain with IV/delta history, IV rank  
  Testable: yes | Claim: 0.25-0.30 delta ≈ 65-70% POP | Clarity: high
- **R2. Bear call credit spread: mirror of bull put on bearish view**  
  Type: options | Market: Nifty options | Timeframe: 7-20 DTE  
  Entry: Sell 0.25-0.30 delta call above resistance, buy hedge 1.5-2× credit higher  
  Stop: 50% of max loss  
  Exit: 60-65% of max profit / time exit  
  Conditions: Transcript example garbled ('buying 24,250 put' — should be call; transcript may be wrong) | Data needed: Nifty option chain  
  Testable: yes | Claim: — | Clarity: medium
- **R3. Credit spread sizing: risk ≤2% of capital per trade; lots = risk ÷ ((width − credit) × lot size); total open max loss ≤5-7%**  
  Type: options | Market: Nifty options | Timeframe: per trade  
  Entry: Compute lots before entry (₹5 L → ₹10k risk → 2 lots at ₹5k/lot)  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Account equity, spread width  
  Testable: yes | Claim: 7-8 open spreads can lose 10-12% in a gap | Clarity: high
- **R4. Adjust when spread value doubles, short strike is breached, or VIX rises 15%: roll hedge closer or roll spread down/up**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: Trigger: credit 60 → 120, or spot crosses short strike, or VIX +15%  
  Stop: N/A  
  Exit: Roll hedge 23,750 → 23,850 (loss ₹12,000 → ₹7,300) or roll 24,000/23,800 → 23,800/23,600  
  Conditions: — | Data needed: Option chain intraday, India VIX  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Most complete, numeric option-selling rule set in the packet (delta, IVR, DTE, sizing, stop, target, time stop, adjustment triggers). Weakness: POP figures are delta approximations; time-stop numbers are inconsistent (5-6 vs 2-5 days).

### Video 24: Nifty Report For Tomorrow and Banknifty News For 3 December Thursday Market Analysis | FinoShares - Aarush Analysis | 6K3osNIM1RA
Useful: PARTLY

**A. Key points**
1. Gift Nifty broke 25,775 support in the morning and stayed under pressure.
2. Rule: check Gift Nifty 5 min before Indian close; if below 25,775 → expect gap-down/negative open Thursday.
3. Nifty support 25,510 (held twice today, bounce ~25-30 pts above it — '2530' in transcript); resistance 25,700 (broken in morning, now resistance).
4. No long setups while Nifty is below 25,700.
5. Bank Nifty support 63,240, resistance 63,785. Sensex support 83,165, resistance 83,745.

**B. Rules**
- **R1. Pre-close Gift Nifty gap rule: at ~3:25 PM check Gift Nifty vs its broken key level (25,775); below → next-day gap-down expected**  
  Type: intraday | Market: Nifty (via Gift Nifty) | Timeframe: next-day open  
  Entry: At 3:25 PM IST Gift Nifty < key level → prepare for gap-down  
  Stop: N/A  
  Exit: N/A  
  Conditions: Key level is discretionary (here 25,775) | Data needed: Gift Nifty intraday, Nifty open  
  Testable: partly | Claim: — | Clarity: medium
- **R2. Level bias: no long setups while Nifty below broken support-turned-resistance (25,700)**  
  Type: intraday | Market: Nifty | Timeframe: intraday  
  Entry: Longs only above 25,700  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Nifty intraday  
  Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- For Thu 3 Dec 2026: Nifty S 25,510 / R 25,700; Bank Nifty S 63,240 / R 63,785; Sensex S 83,165 / R 83,745; gap-down likely if Gift Nifty < 25,775 near close (date has passed — check against actual 3 Dec data).

**D. Comment**
Daily level video; the generalisable piece is 'Gift Nifty vs key level near Indian close predicts gap'. Weakness: levels are discretionary and one-day only.

### Video 25: Ace Investor Rakesh Jhunjhunwala's Last Exclusive Interview With Shereen Bhan | CNBC TV18 Classics | CNBC-TV18 | 7ANj015ziQI
Useful: PARTLY

**A. Key points**
1. Interview is from 2022 (his last before he died in Aug 2022) — forecasts are old.
2. India GDP in 1947 was ₹2.7 lakh crore (as heard).
3. Expects India to enter a 'golden age' growing at 10%; time frame number not given.
4. Bullish on public-sector banks as a sector.
5. Credits Jio's low-cost data for India's digitisation.
6. Expects something to grow 10-15% (subject lost in transcript — transcript may be wrong).

**B. Rules**
- **R1. Macro view: India ~10% growth → favour PSU banks**  
  Type: investing | Market: Indian equities (PSU banks) | Timeframe: long term  
  Entry: number not given  
  Stop: number not given  
  Exit: number not given  
  Conditions: — | Data needed: GDP, PSU bank index  
  Testable: no | Claim: India grows at 10% | Clarity: low

**C. Forecasts to track**
- India GDP growth ~10% (time frame not given; made in 2022 — compare to actual FY23-FY27 growth).

**D. Comment**
Old (2022) interview; little actionable content beyond a PSU-bank preference. Weakness: no time frame on the 10% forecast.

### Video 26: Monday Entry, Tuesday Exit: A Zero-Adjustment Nifty Option Selling Setup | Ft. Kundan Prajapati | Strategy in minutes | 9xW8VO1GQUo
Useful: YES

**A. Key points**
1. Problem: India VIX swinging (e.g. +8% one day, down next) expands both sides' premiums and hurts short-vega positions.
2. Works best with India VIX 15-25 (also below 15 but best above 15); handles uncertain IV and frequent gaps.
3. Rule-based, no chart analysis. Nifty only (Sensex monthly not liquid enough for his size).
4. Entry Monday 3:16 PM; exit Tuesday (overnight only once); target 1%, stop 1% (of deployed margin — inferred).
5. Expiry: skip the Tuesday 1-DTE weekly; use next weekly (8 DTE).
6. Sell 2 lots each of ~0.23 delta (0.22-0.23) call and put; only 100-multiple strikes (not 50s).
7. Buy 1 lot each 500 pts further OTM in the same weekly expiry.
8. Buy 1 lot each of the same sold strikes in the monthly expiry → net positive vega (calendar), neutralising IV spikes. Total 4 lots sold, 4 bought (6 legs).
9. Live example (Mon 15 Jun): skip 16 Jun, use 23 Jun; sold 23,500 PE & 24,300 CE (2 lots each); bought 23,000 PE & 24,800 CE; bought 23,500 PE & 24,300 CE in 30 Jun monthly. Iron condor alone had vega −12.41.
10. Capital: ~₹1.8 L per set (as stated); speaker trades ~₹10.76 L margin for 6 sets; says ₹1-2 L only for learning.
11. Earlier example 'spot 22,300 with 0.23 delta at 23,100' looks inconsistent (transcript may be wrong).
12. CLAIMS: target hit within ~30 min about 90% of the time; example 1% hit at 10:02 (Tuesday); 3-month week-by-week backtest (results not shown in transcript).

**B. Rules**
- **R1. Monday 3:16 PM vega-hedged strangle: sell 2× 0.23-delta CE & PE (8-DTE weekly, 100-strikes), buy 1× 500 pts further OTM same expiry, buy 1× same strikes monthly; exit Tuesday**  
  Type: options | Market: Nifty options | Timeframe: overnight (Mon→Tue)  
  Entry: Monday 3:16 PM; next-week weekly (skip 1-DTE); 0.22-0.23 delta on 100-multiple strikes  
  Stop: −1% (of margin, inferred)  
  Exit: +1%, else exit Tuesday (exit time if neither hit not given)  
  Conditions: India VIX 15-25 best | Data needed: Nifty option chain (weekly+monthly) with delta at 3:15 PM Mon and Tue intraday  
  Testable: yes | Claim: Target within ~30 min ~90% of time; 3-month backtest | Clarity: high
- **R2. Positive-vega patch: buy monthly options at the same strikes as sold weekly to neutralise IV spikes**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: 1 monthly lot per 2 weekly lots sold  
  Stop: N/A  
  Exit: N/A  
  Conditions: — | Data needed: Greeks/IV history  
  Testable: partly | Claim: IV rise no longer hurts | Clarity: medium
- **R3. Sell only 100-multiple Nifty strikes (skip 50s)**  
  Type: options | Market: Nifty options | Timeframe: N/A  
  Entry: Choose nearest 100-strike at target delta  
  Stop: N/A  
  Exit: N/A  
  Conditions: Reason not stated in transcript (liquidity assumed) | Data needed: Option chain liquidity  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: one-night Monday→Tuesday hold with a calendar long-vega patch and fixed 1%/1% exits — very testable. Weakness: 1% target = 1% stop needs high win rate; overnight gap still hits the 1-lot naked part; exit rule if neither level hits is missing.

### Video 27: Master The Iron Condor | How to Adjust Into An Iron Fly? | Pro Edge | InCred Money Broking | InCred Money Broking | AEab9kDRoSA
Useful: YES

**A. Key points**
1. Claim: indices stay in 5-6% ranges and stocks in 8-10% ranges for several weeks.
2. Iron condor = sell call + buy higher call, sell put + buy lower put; neutral view.
3. Setup conditions: price between clear support/resistance and high implied volatility.
4. Strikes: sell call at range top or 1 strike above, buy next one up; sell put at range bottom or 1 strike below, buy next one down; current or next 1-2 expiries.
5. Example: lower end 23,300; on 20 Jun expiry market touched lower end and closed above → max profit.
6. Example strikes: 23,000/23,400 call spread; 22,000/21,600 put spread (400-pt wings).
7. Adjustment to iron fly: leave the tested side; close the untested spread and re-sell it at the current ATM (same strike as the tested short) with a 400-pt hedge (e.g. market at 23,000 → sell 23,000 PE, buy 22,600 PE; market at 22,000 → sell 22,000 CE, buy 22,400 CE).

**B. Rules**
- **R1. Range iron condor: sell call at range top (or +1 strike) and put at range bottom (or −1 strike), wings ~400 pts; enter when IV high**  
  Type: options | Market: Nifty/stock options | Timeframe: weekly to 2 expiries  
  Entry: Price in identified range (index ~5-6% wide, stock ~8-10%) + high IV (level not given)  
  Stop: number not given  
  Exit: Expiry inside range (target number not given)  
  Conditions: — | Data needed: Option chain, IV history, range detection  
  Testable: yes | Claim: Indices range 5-6% for weeks | Clarity: medium
- **R2. Iron condor → iron fly adjustment: when one short strike is tested, roll the untested spread to the tested strike (ATM) keeping wing width**  
  Type: options | Market: Nifty options | Timeframe: positional  
  Entry: Trigger: spot reaches a short strike  
  Stop: number not given  
  Exit: number not given  
  Conditions: — | Data needed: Intraday option chain  
  Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Clean mechanical adjustment rule (roll untested side to ATM). Weakness: no stop or profit target; rolling into an iron fly doubles exposure at one strike if the trend continues.

## 1. Top 10 most promising rules
1. **V23 Credit spread checklist (0.25-0.30 delta, IVR >50%, hedge 1.5-2× credit, 60-65% target, 50%-of-max-loss stop, time stop)**. Why: every parameter is numeric and backtestable on Nifty option history.
2. **V26 Monday 3:16 PM vega-hedged strangle, exit Tuesday ±1%**. Why: fully rule-based with one overnight exposure; claim (~90% target hits) is easy to verify.
3. **V15 Triple DMA + 200-DMA distance ≤10% + 10-day CAR rise, 6.28% target, 1 buy/1 sell per day**. Why: entire system is code-ready with free daily data.
4. **V22 Pre-open-centred ChgOI imbalance with DTE-scaled strike window**. Why: specific and novel; tests a widely used but rarely defined method (claim >70%).
5. **V5 Monthly / bi-weekly ATM double calendar with 7-10 day time stops**. Why: clear entry, target and adjustment cut-offs.
6. **V4 Financed bull call spread with 8-9% OTM short put and 85-90% profit exit**. Why: strike distances fixed; quantifies tail risk vs credit.
7. **V6 Gap-up rejection → 10:15 VWAP-retest OTM put buy, stop 2 closes above VWAP**. Why: precise time, trigger and stop for stock options.
8. **V16 9:15:00-9:15:30 candle colour → option first-candle-high break, 10% target, exit 9:30**. Why: fully mechanical; good test of opening-auction edge vs slippage.
9. **V9 Relative strength vs Nifty benchmark-date high breaks**. Why: classic robust factor; simple to screen on NSE daily data.
10. **V11 US10Y-up + DXY-down decoupling → long gold/silver**. Why: simple macro regime trigger with free data; distinct from generic DXY-inverse rules.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_07,-DM7BrpLVLs,How to use Day's open and VWAP Indicator | Intraday Trading Strategy,Day's Open vs VWAP trend bias: VWAP below DO and sloping away = short bias; VWAP above DO and sloping away = long bias,intraday,Nifty/BankNifty/F&O stocks (market not specified),intraday chart (timeframe number not given),Long when VWAP > DO and VWAP slope steadily rising; short when VWAP < DO and slope steadily falling (confirmation time number not given),Price close back across Day's Open (Gemini suggestion; video number not given),Day end or trailing stop (not specified in video),"'Smooth angle' must be defined for testing, e.g. VWAP slope over first 30 min > X*ATR; number not given",1-min intraday OHLCV,partly,High probability of one-way trend day (no % given),medium
Packet_2026-12-04_07,-DM7BrpLVLs,How to use Day's open and VWAP Indicator | Intraday Trading Strategy,Opening VWAP-DO extreme distance → mean reversion toward Day's Open,intraday,Nifty/BankNifty/F&O stocks,intraday (timeframe number not given),"After sudden wide VWAP-DO gap at the open and consolidation near VWAP, trade in direction of DO (threshold number not given)",Beyond the opening move extreme high/low (Gemini suggestion),Price reaches Day's Open,Avoid continuation breakouts when gap is extreme; gap threshold number not given,1-min intraday OHLCV,partly,Price tends to retrace to DO (no %),low
Packet_2026-12-04_07,0J0JDtVLmu4,Is Silver Dead or on Sale? UBS's Forecast explained,Gold/Silver ratio extreme: go long silver (or long silver vs gold) when GSR ≥85-88 and Fed hiking cycle expected to end,macro,"Silver/Gold (COMEX, MCX, ETFs)",positional (months),GSR near 88 + expectation that Fed hikes end (UBS: Q1 2027),Silver decisive daily close < $40,GSR falls to ~77 (silver ~$60-65),Avoid leverage; Fed policy condition is qualitative,Daily gold & silver prices; Fed funds futures,yes,UBS forecast GSR ~77 by end-2027,medium
Packet_2026-12-04_07,0J0JDtVLmu4,Is Silver Dead or on Sale? UBS's Forecast explained,Silver stabilisation breakout: long after daily close above $45.55 and then above $50 with falling US 10Y and ETF inflows,swing,"Silver (XAG/USD, MCX Silver, silver ETFs)",daily,"Daily close > $45.55 (Oct-2025 low) then > $50, while US10Y falling below ~4.94% and multi-day ETF inflows",Daily close < $40,Target zone $60-65,Yield 'sustained drop' and 'steady inflows' not quantified (number not given),Daily silver price; US10Y; silver ETF holdings,yes,none,medium
Packet_2026-12-04_07,0J0JDtVLmu4,Is Silver Dead or on Sale? UBS's Forecast explained,"Sell OTM silver puts when short-term IV ~50%, only if willing to take delivery/own metal",options,Silver options (COMEX/ETF options),short-dated (expiry number not given),IV ≈50%: sell put ~12% below spot (example $65 strike with spot $74 — example price looks stale),Buy back if price breaks key support (~$40 per Gemini; source unclear),Let premium decay to expiry or take assignment,Only if willing to own the metal at strike,Silver option chain with IV history,yes,none,low
Packet_2026-12-04_07,0J0JDtVLmu4,Is Silver Dead or on Sale? UBS's Forecast explained,No leverage in high-beta metals; scale in over several months in tranches,investing,Silver,multi-month,Split capital into tranches over several months (Gemini '3-6 months' — exact number not given in video),Position sizing only (number not given),Long-term target or structural demand collapse,Applies when volatility is extreme (e.g. ~38% one-day peak-to-trough),Silver daily prices,partly,none,medium
Packet_2026-12-04_07,0J0JDtVLmu4,Is Silver Dead or on Sale? UBS's Forecast explained,"Macro filter: avoid leveraged precious-metal longs when US10Y ~4.94%+, DXY at multi-month high and Core PCE ≥3.3%",macro,Gold/Silver,daily/weekly regime,No new leveraged longs while filter active,N/A,Exit existing longs if yields and DXY keep rising (number not given),Gemini's '>90% hike odds' not confirmed by the point list,"US10Y, DXY, Core PCE, Fed funds futures",yes,none,medium
Packet_2026-12-04_07,0amgP4XU2_k,Risk Management Trading Strategy | Trading for Beginners | Trading Strategies,Split capital 50% reserve / 50% active; trade only from the active half,other,Any,N/A,Allocate 50% of capital as active,N/A,N/A,—,Account equity,partly,none,high
Packet_2026-12-04_07,0amgP4XU2_k,Risk Management Trading Strategy | Trading for Beginners | Trading Strategies,"Risk per trade ≤2% of active capital if capital >₹2 lakh; ≤5% if small account (~₹25,000)",other,Any (example crypto futures),per trade,Pre-compute ₹ risk before entry,2% or 5% of active capital,N/A,Total-risk cap 5% mentioned but unclear if per trade or total,Account equity,yes,none,medium
Packet_2026-12-04_07,0amgP4XU2_k,Risk Management Trading Strategy | Trading for Beginners | Trading Strategies,Position size = max ₹ risk ÷ technical stop distance; never shrink the stop to fit risk,other,Any,per trade,Enter with computed size (e.g. $8/$16 = 0.5 unit),Technical stop (structure-based),Target,—,Price data + stop levels,yes,none,high
Packet_2026-12-04_07,0amgP4XU2_k,Risk Management Trading Strategy | Trading for Beginners | Trading Strategies,1H bullish FVG pullback long: buy retrace into gap between Candle1 high and Candle3 low; stop below gap; target ≥3R,swing,"Crypto (ETH example), applicable to any liquid market",1-hour,"After a 3-candle pattern with Candle1 high < Candle3 low (big green Candle2), buy when price retraces into the gap (exact fill point — top or middle of gap — not given)",Just below FVG lower boundary (Candle1 high),≥1:3 R:R (16-pt stop → 48-pt target example),Minimum gap size number not given,1-hour OHLC,yes,none,high
Packet_2026-12-04_07,12lChlb1y84,(title not given),"Monthly financed bull call spread: buy +500 OTM CE, sell +700 CE, sell ~−2,000 (≈8.7% OTM) PE, buy PE 300-400 below that",options,Nifty monthly options,monthly expiry (positional),"At start of monthly cycle: buy CE ~500 pts OTM, sell CE 200 pts higher, sell PE ~2,000 pts OTM, buy PE 300-400 pts below sold PE",Not given in video (Gemini's 'break-even breach' is an inference); max loss ≈ (300-400 pts − net credit) × lot,At 85-90% of max profit or near expiry,Net credit required; margin ~₹1.28-1.31 L per lot (stated),Nifty monthly option chain history (EOD/intraday),yes,Upside: no loss (net credit),high
Packet_2026-12-04_07,12lChlb1y84,(title not given),Square off the short put leg when its premium decays to ~₹6-7,options,Nifty options,positional,"Multi-leg position open, market moved up",number not given,Buy back sold put at ≤ ₹6-7 (Gemini's ₹6.70 is false precision),—,Option premium history,yes,none,high
Packet_2026-12-04_07,12lChlb1y84,(title not given),Book multi-leg option trade at 85-90% of theoretical max profit rather than holding to expiry,options,Nifty options,positional,Existing profitable position,number not given,Unrealised P&L ≥ 85-90% of max profit,—,Option P&L history,yes,none,high
Packet_2026-12-04_07,14ZZYoV4DBc,Nifty Positional Option Selling Strategy | Rule-Based Manual Strategy for Consistent Income,"Monthly ATM double calendar: sell current-month ATM CE+PE, buy next-month ATM CE+PE; target ₹3,000/lot; time stop 7-10 days",options,Nifty monthly options,7-10 days,Day after previous monthly expiry (weekday inconsistent in notes — verify),Close beyond either payoff break-even: in first 7 days close & redeploy fresh ATM; after day 7 exit,"₹3,000/lot target, else exit by day 7-10 (Friday) at any P&L",Capital ~₹1.2 L/lot; lot size affects ₹ target,Nifty option chain (two expiries) intraday/EOD,yes,none,high
Packet_2026-12-04_07,14ZZYoV4DBc,Nifty Positional Option Selling Strategy | Rule-Based Manual Strategy for Consistent Income,"Bi-weekly double calendar: at 14 DTE sell 14-DTE ATM straddle, buy 21-DTE ATM straddle; target ₹1,600/lot; max 7 days",options,Nifty weekly options,≤7 days,"Enter at 14 DTE, skipping nearest weekly expiry",Break-even breach by Friday → close & redeploy; breach Mon/Tue → exit,"₹1,600/lot or exit before position becomes current week (7 days)",—,Nifty weekly option chains (3 expiries),yes,none,high
Packet_2026-12-04_07,14ZZYoV4DBc,Nifty Positional Option Selling Strategy | Rule-Based Manual Strategy for Consistent Income,Avoid 7-DTE weekly selling and never hold positional short options into expiry day,options,Nifty options,positional,Use 14-DTE or monthly expiries only,number not given,Close before 0-1 DTE,Claim: expiry-day margin ~₹50k → ~₹1 L/lot,"Margin history, option data",yes,Last 30% of profit risks 70% booked,medium
Packet_2026-12-04_07,14ZZYoV4DBc,Nifty Positional Option Selling Strategy | Rule-Based Manual Strategy for Consistent Income,Validate manual-adjustment option strategies by 3-6 months live forward test instead of backtest,other,Any,N/A,N/A,N/A,N/A,3-6 months is Gemini's figure; check video,Live trade log,no,none,low
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,Gap-up rejection → VWAP retest put buy: first 1H candle upper wick + close below VWAP; after 10:15 buy 1-strike OTM put on 10-min VWAP retest,intraday,NSE F&O stock options,1-hour + 10-min,Stock gaps up at 9:15; 9:15-10:15 candle has upper shadow and closes below VWAP; after 10:15 price pulls back to VWAP on 10-min → buy next OTM put,2 consecutive 10-min closes above VWAP,Pivot S1 then S2,Gap size and wick size numbers not given; mirror long setup not stated,Intraday stock OHLCV + stock option prices; daily pivots,yes,none,high
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,Stock options: trade current month only until the 18th; after the 18th shift to next-month expiry (liquid far-OTM round strikes),options,NSE stock options,monthly,Use next-month contract after the 18th,N/A,N/A,—,"Stock option chain, liquidity data",yes,none,high
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,Option-buying capital ≤20% of portfolio and capped at ₹5 lakh absolute,other,Indian options,N/A,"Allocate ≤20%, max ₹5 L",N/A,N/A,—,Portfolio value,no,none,high
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,"Basket of max 4-5 stock options, 1 lot each; daily stop at +10-15% of deployed capital or −₹8-10k (≈₹3,000 per lot)",intraday,NSE stock options,intraday,"Spread across 4-5 names, 1 lot each","Daily loss ₹8-10k or ₹3,000/lot",Stop for the day at +10-15% of deployed capital,—,"Trade log, intraday option prices",yes,none,high
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,"New strategy ramp-up: 1.5 months paper, then 3 months live at 50% of option capital",other,Any,N/A,N/A,N/A,N/A,—,Trade log,no,none,medium
Packet_2026-12-04_07,1IgiogVjyq0,Intraday Option Buying Strategy using VWAP | Ft. Chirag Rathod,Avoid index options and overnight option buying; exit all buys intraday,options,Nifty/BankNifty vs stock options,intraday,"Only stock options, intraday",N/A,Exit before close (Gemini: 3:15 PM — time not confirmed),—,N/A,no,Index sideways ~70% of time,medium
Packet_2026-12-04_07,1atgqHaLGvc,Sectoral Analysis | Trading in the Zone | Episode: 16,"Multi-level demand-zone confluence: buy when index, its heavy sector and heavyweight stocks are all in monthly/quarterly demand zones",positional,"Nifty, Bank Nifty, sector indices, heavyweights",monthly/quarterly,Simultaneous touch of monthly/quarterly demand zones by index + heavyweights,Close below demand-zone distal line,Monthly/quarterly supply zone or ATH,Demand-zone definition subjective (needs rule: base candles before strong move),"Monthly/quarterly OHLC for index, sectors, constituents; index weights",partly,Bad news gets neutralised,medium
Packet_2026-12-04_07,1atgqHaLGvc,Sectoral Analysis | Trading in the Zone | Episode: 16,12-15 stock portfolio: 4-5 stocks from sector near ATL in monthly demand zone; 1-2 laggards from sector at ATH,investing,NSE equities,monthly/quarterly,Buy in monthly demand zones,Stock close below quarterly demand zone,Rebalance when sector reaches ATH/quarterly supply,—,"Sector indices, stock monthly charts",partly,none,medium
Packet_2026-12-04_07,1atgqHaLGvc,Sectoral Analysis | Trading in the Zone | Episode: 16,Sector at ATH but heavyweight constituent in fresh monthly/quarterly demand zone → buy the laggard,positional,NSE sector indices & constituents,monthly/quarterly,Stock enters demand zone while its sector index is at/near ATH,Close below monthly demand-zone distal line,Next monthly supply zone or stock ATH,—,Sector & stock monthly data,partly,none,medium
Packet_2026-12-04_07,1atgqHaLGvc,Sectoral Analysis | Trading in the Zone | Episode: 16,Failed breakdown at higher-timeframe demand zone: ignore H&S/trendline breakdown sell signal if price sits in monthly/quarterly demand zone (+20/50 monthly EMA),positional,NSE stocks/indices,weekly/monthly/quarterly,Breakdown below neckline/trendline into pristine demand zone,Below demand-zone distal line,Supply zone or 2:1-4:1 R:R,—,"Monthly OHLC, 20/50 monthly EMA",partly,none,medium
Packet_2026-12-04_07,1hKTKUTxtLw,Will this be the Next Megatrend in Pharma Sector?,Accumulate API/CDMO stock when high-margin (specialty API + CDMO) share of revenue reaches ~70-75% and commodity API ≤25%,investing,Indian pharma (API/CDMO),multi-year (quarterly data),"Mix crosses ~70-75% high-margin (threshold from example shift, not a stated rule)",number not given,Exit if mix stagnates/reverses,—,Segment revenue disclosures,partly,Margins expand and balance sheet turns net-cash,medium
Packet_2026-12-04_07,1hKTKUTxtLw,Will this be the Next Megatrend in Pharma Sector?,"Exit/avoid on bank covenant breach: net debt/EBITDA > covenant (example 4.0x limit, 4.8x actual) or equity ratio < target (40% vs 33%)",investing,Any leveraged company,quarterly,Avoid new longs,N/A,Exit on disclosure of breach,—,Annual report/credit notes,partly,none,high
Packet_2026-12-04_07,1hKTKUTxtLw,Will this be the Next Megatrend in Pharma Sector?,Exit capital-heavy CDMO/API when incremental fixed-asset turn falls to ≤1.6x (from 2.0x) and EBITDA margin <15%,investing,Indian pharma API/CDMO,annual/quarterly,Hold while asset turn ≥2.0x (Gemini's '≥18-20% EBITDA buy' is not in source),N/A,Asset turn ≤1.6x and EBITDA <15%,—,"Fixed assets, revenue, EBITDA",yes,ROCE compresses,high
Packet_2026-12-04_07,1hKTKUTxtLw,Will this be the Next Megatrend in Pharma Sector?,Overweight pharma when Nifty Pharma breaks to ATH after multi-year base AND Nifty Pharma/Nifty 50 ratio reverses up from downtrend,positional,Nifty Pharma index/ETF,weekly/monthly,ATH breakout + ratio chart upturn,number not given,Gemini's '20-week EMA close' exit is not from video (number not given),Ratio 'reversal' needs definition (e.g. above 40-week MA),"Nifty Pharma, Nifty 50 history",yes,none,medium
Packet_2026-12-04_07,1hKTKUTxtLw,Will this be the Next Megatrend in Pharma Sector?,Prefer domestic branded-generics businesses over export/commodity API for moat,investing,Indian pharma,long term,Accumulate on dips (Gemini's '≥75-85% domestic branded mix' threshold is invented — video's 85-90% is market share),number not given,Exit if business shifts to unbranded/tender,—,Segment revenue,partly,none,low
Packet_2026-12-04_07,1hkDYG-CyDo,Swing Trading Without Guessing: The Proven RS Strategy,RS vs benchmark date: buy stocks/sectors that close above their benchmark-date high before Nifty breaks its own,swing,NSE stocks & sector indices,daily,Daily close above own high at benchmark date while Nifty still below its benchmark high; rank by return since benchmark,number not given,number not given,Benchmark date choice is discretionary — fix rule (e.g. last Nifty swing high),"Daily OHLC stocks, sectors, Nifty",yes,"Example returns: Pharma +18%, Realty +13%, Bajaj Finance +24%",medium
Packet_2026-12-04_07,1hkDYG-CyDo,Swing Trading Without Guessing: The Proven RS Strategy,Correction resilience: stocks flat/positive while Nifty falls ~15% → buy when Nifty starts recovering,swing,NSE stocks,daily,Entry when Nifty turns up from bottom (trigger number not given; Gemini's 'first 10% recovery candle' is a misreading — 10% was the later recovery size),number not given,number not given,—,Daily data,yes,Resilient stocks rally fastest after bottom,medium
Packet_2026-12-04_07,1ixspRP2U4Y,Indian Market Smart Money Concept | Powerful ICT Strategy (Backtested Proof),3-TF ICT: 1H bias + 15-min FVG/OB POI + 5-min rejection close entry,intraday,"Nifty 50, intraday stocks",1H/15m/5m,Price in 15-min POI aligned with 1H bias; 5-min rejection candle close,Beyond 5-min rejection candle extreme or OB boundary,Nearest swing/opposing POI/BOS liquidity,Definitions of CHOCH/BOS/OB discretionary,Intraday OHLC 5m/15m/1H,partly,Backtested (no numbers given),medium
Packet_2026-12-04_07,1ixspRP2U4Y,Indian Market Smart Money Concept | Powerful ICT Strategy (Backtested Proof),"Intermediate POI invalidation: if breached without rejection, wait for extreme order block reaction",intraday,"Nifty 50, stocks",15m/5m,Rejection close at extreme OB,Beyond extreme OB,Next BOS swing,—,Intraday OHLC,partly,none,medium
Packet_2026-12-04_07,1ixspRP2U4Y,Indian Market Smart Money Concept | Powerful ICT Strategy (Backtested Proof),No counter-trend trades after higher-TF CHOCH/BOS,intraday,"Nifty 50, stocks",1H,Only with-trend entries,N/A,N/A,—,N/A,no,none,medium
Packet_2026-12-04_07,1u3pjaWvNdw,Central Banks Keep Buying Gold. Who's Selling?,Gold-DXY inverse: buy gold/silver on DXY structural breakdown; book profits on strong DXY recovery,macro,"Gold/Silver futures, ETFs, MCX",daily/weekly,DXY breakdown confirmation,Previous major gold swing low (level not given),DXY support bounce/bullish reversal,'Structural breakdown' not quantified,"DXY, gold daily",yes,none,low
Packet_2026-12-04_07,1u3pjaWvNdw,Central Banks Keep Buying Gold. Who's Selling?,"In rising-yield phases avoid directional gold longs; switch to range mode (buy support, sell resistance)",macro,Gold,daily,Buy range lows only,number not given,Range highs,—,"US10Y, gold daily",partly,none,low
Packet_2026-12-04_07,1u3pjaWvNdw,Central Banks Keep Buying Gold. Who's Selling?,"CB >1,000 t/yr buying vs ETF selling → treat gold as range-bound; buy support, sell resistance",swing,Gold,daily,At previous-year support/demand zone with reversal candle,number not given (Gemini's '1-2% below support' is its own guess),Previous swing high/resistance,—,"WGC flows, ETF holdings, gold daily",partly,none,low
Packet_2026-12-04_07,1u3pjaWvNdw,Central Banks Keep Buying Gold. Who's Selling?,Decoupling trigger: US10Y rising while DXY falling → aggressive long gold/silver breakout,macro,Gold/Silver,daily/weekly,Simultaneous rise in US10Y and fall in DXY (window not given; e.g. 20-day change) + gold breakout candle,number not given,When yield-dollar normal correlation returns,—,"US10Y, DXY, gold daily",yes,Explosive rally despite high rates,medium
Packet_2026-12-04_07,2A2V6qtfhds,The Uncomfortable Truth About Silver's Supply and Demand,"Model silver solar demand with thrifting factor, not panel installations",macro,Silver,annual,number not given,number not given,number not given,Solar silver 197.5→186.6→~151 Moz,Silver Institute data,no,none,medium
Packet_2026-12-04_07,2A2V6qtfhds,The Uncomfortable Truth About Silver's Supply and Demand,Recycling surge (197.6 Moz) does not quickly cap rallies due to refining bottlenecks,macro,Silver,annual,number not given,number not given,number not given,—,Recycling & refining data,no,none,medium
Packet_2026-12-04_07,2A2V6qtfhds,The Uncomfortable Truth About Silver's Supply and Demand,"When industrial demand falls (−3%) while coin/bar demand rises (+14%), expect sentiment-driven, high-volatility price action",macro,Silver,annual/daily,number not given,number not given,number not given,Example 1-day ~38% peak-to-trough,"Demand breakdown, daily prices",partly,none,medium
Packet_2026-12-04_07,2AHJNP3GPQs,Top 2 Stocks for Data Centre Value Chain in India | Next Big Bull Run?,"Data-centre genset pick: >40% DC exposure in orders, CPCB4+ compliant, aftermarket >30%, ROCE >35%",investing,Indian capital goods,long term,Accumulate on margin-compression dips (OPM down ~200-300 bps),number not given,Exit on market-share loss or DC pipeline slowdown (Gemini's '15-20% CAGR' threshold not in source),—,"Segment orders, ROCE, OPM",partly,none,low
Packet_2026-12-04_07,2AHJNP3GPQs,Top 2 Stocks for Data Centre Value Chain in India | Next Big Bull Run?,Weekly HH/HL uptrend + daily pullback to gap-fill or breakout retest → swing/positional long,positional,NSE stocks,weekly + daily,Buy at daily gap-fill or breakout-retest level while weekly HH/HL intact,Below the gap-fill support/prior daily swing low,Weekly swing low broken,HH/HL needs a swing definition (e.g. 5-bar pivots),Daily & weekly OHLC,yes,none,medium
Packet_2026-12-04_07,2AHJNP3GPQs,Top 2 Stocks for Data Centre Value Chain in India | Next Big Bull Run?,"Accumulate quality compounders (ROCE >35%, debt-free) when 3-4-yr forward P/E falls to ≤30-31x during temporary margin dips",investing,Indian quality stocks (Cummins example),long term,"Price where forward P/E ≈31x (Cummins ~₹4,400)",number not given,Exit on PAT guidance cut (Gemini's 'ROCE <20%' threshold not in source),—,"Earnings estimates, price",partly,none,medium
Packet_2026-12-04_07,2MjnPmUePl0,Stock screener in Google Colab (Python screener),Trading universe = NSE F&O stocks (~210) only,swing,NSE F&O stocks,daily,Run screener only on F&O list,N/A,N/A,Liquidity criteria as stated by speaker,NSE F&O list,yes,none,high
Packet_2026-12-04_07,2MjnPmUePl0,Stock screener in Google Colab (Python screener),CAR reversal: expanding mean of close since 52-week-high date rises 10 consecutive days → bullish accumulation,swing,NSE F&O stocks,daily,CAR(t) > CAR(t-1) for 10 straight days,number not given (CAR breakdown → average/exit),6.28% target,"Start CAR from 52W-high date, never from 52W low",Daily closes (yfinance),yes,none,high
Packet_2026-12-04_07,2MjnPmUePl0,Stock screener in Google Colab (Python screener),"Triple DMA + extension filter: CMP > 30, 50 and 200 DMA and (CMP−200DMA)/200DMA ≤ 10%",swing,NSE F&O stocks,daily,All conditions true; rank by lowest 200-DMA distance,number not given,Entry × 1.0628,—,Daily closes,yes,none,high
Packet_2026-12-04_07,2MjnPmUePl0,Stock screener in Google Colab (Python screener),Rotation: buy max 1 stock/day (top ranked); sell max 1 stock/day among those ≥6.28% (highest gain first); hold up to 4 months,swing,NSE F&O stocks,daily,1 buy per day,"number not given (no stop; up to 4-month hold, MTF/delivery)","6.28% target, 1 sale/day",MTF interest cost not counted,Daily closes,yes,none,high
Packet_2026-12-04_07,2atLWrhvP6Y,Rajesh Jain Says Trade at 9:15 | We Tested It!,9:15 30-second opening candle: spot candle colour picks CE/PE; buy on break of option's first 30-sec high; 10% target; stop at that candle's low; exit by 9:30,intraday,Liquid NSE stock options,30-second,Green first spot candle → ATM CE; red → ATM PE; buy on break of option candle-1 high,Option candle-1 low,+10% on premium or 9:30 AM time exit,Max 1-2 lots; skip when first candle range too large (number not given),30-second tick/candle data for stocks and options,yes,Tested in video (results not given),high
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,Buy gold/silver during mid-cycle bull-market consolidations that hold well above the pre-rally base,positional,Gold/Silver,weekly/monthly,Multi-month pullback holding above starting base,Close below pre-rally base (number not given),Multi-year hold to cycle peak,'Base' and 'mid-cycle' need definitions,Monthly gold price,partly,none,low
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,Rate-driver filter: long gold when rates rise with falling stocks/bonds; exit when rates rise with growth and rising stocks,macro,Gold/Silver,monthly,Rising yields + falling equities,number not given,Rising yields + rising equities,—,"US10Y, S&P 500/Nifty, gold",yes,Bullish case ~25% of history,medium
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,Trade gold on forward inflation expectations (10Y breakeven) not trailing CPI,macro,Gold,monthly,Breakeven rate spikes up (spike size not given),number not given,Breakevens peak and roll over,—,"10Y breakeven (FRED T10YIE), gold",yes,CPI correlation ~7%,medium
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,"Gold miner margin screen: favour miners when spot is ≥50-100% above AISC $2,100-2,200 but miner stocks lag",investing,Gold miners,quarterly,Spot ≥1.5-2× AISC + miners lagging,number not given,Spot near AISC or miners overvalued,—,"AISC, spot, miner prices",partly,none,medium
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,Silver fundamental floor $25-30/oz: accumulate near it; scale out far above,investing,Silver,long term,Price approaches $25-30,number not given (Gemini's $22 is invented),Scale out above ~$45-50+ (Gemini's figure),—,Silver price,yes,none,medium
Packet_2026-12-04_07,2cm9nMvQsa4,Gold Is Repeating 2008 Says Analyst Who Called Correction | Jeff Christian,"Avoid fresh longs when price causes thrifting (gold >$3,500, silver >$100)",macro,Gold/Silver,monthly,No new longs above thresholds,N/A,Book profits as fabrication demand drops,—,Fabrication demand data,partly,none,low
Packet_2026-12-04_07,2lOftPcOLx8,Live Crypto & Gold Analysis || 3 Dec || The Trade Room - Mayank Raj,Downtrend EMA fake-breakout short: price pokes above 9/15 EMA then closes back below → short,intraday,"Crypto, gold (XAU)",5/15-min,Close back below 9/15 EMA after temporary break above,High of fake-breakout candle,Next support or 1:2 R:R,'Strong downtrend' not defined (e.g. 9<15 EMA and both falling),Intraday OHLC,yes,none,medium
Packet_2026-12-04_07,2lOftPcOLx8,Live Crypto & Gold Analysis || 3 Dec || The Trade Room - Mayank Raj,Scale large intraday positions in 5-lot tranches,intraday,"Crypto, gold",intraday,"First 5 lots on confirmation, add on follow-through",Confirmation candle low/zone low,Target or trailing stop,—,Trade log,partly,none,medium
Packet_2026-12-04_07,2lOftPcOLx8,Live Crypto & Gold Analysis || 3 Dec || The Trade Room - Mayank Raj,December seasonality: avoid breakout trades or cut size ~50%,other,"Forex, crypto (also test gold/Nifty)",December,Reduce breakout trades in December,number not given,number not given,50% size cut is Gemini's figure,Volume & breakout outcomes by month,yes,More false breakouts in December,medium
Packet_2026-12-04_07,2lOftPcOLx8,Live Crypto & Gold Analysis || 3 Dec || The Trade Room - Mayank Raj,4H channel breakout confirmed only by a 15-min candle body close above the level,intraday,"Crypto, gold",4H + 15-min,15-min body close above breakout level,15-min breakout candle low,Next 4H resistance or 1:2 R:R,—,4H & 15-min OHLC,yes,none,medium
Packet_2026-12-04_07,2vn3eX7the8,Best Trading Strategy For Beginners - 2027 Hindi,1-min 100 MA tap + 2-point trendline break,intraday,Nifty (also any liquid instrument),1-minute,"Price > 100 MA, taps MA and bounces, then breaks pullback trendline (≥2 swings) → long; mirror for short",Beyond recent swing or 100 MA (~20-25 Nifty pts),Partial at 1:2/1:3; rest when price re-touches 100 MA,SMA vs EMA not specified; 'tap' tolerance not given,1-min OHLC,yes,none,high
Packet_2026-12-04_07,337ijXr9Lgc,Super Simple Intraday and Position Trading Strategy Using Simple Moving Average,5-min 20 SMA stop-and-reverse,intraday,Indian stocks/indices,5-minute,Close above 20 SMA → long; below → short,Opposite close across 20 SMA,Opposite close across 20 SMA,—,5-min OHLC,yes,none,high
Packet_2026-12-04_07,337ijXr9Lgc,Super Simple Intraday and Position Trading Strategy Using Simple Moving Average,"Daily 20 SMA trend-follow: buy on close above, exit on close below",positional,Indian stocks/indices,daily,Daily close > 20 SMA,Daily close < 20 SMA,Daily close < 20 SMA,50/200 SMA variants mentioned,Daily OHLC,yes,none,high
Packet_2026-12-04_07,3SJfo_b1p7s,Silver Price Forecast: Falling Yields Fuel Rebound — But Sellers Still Loom,Short silver on rejection in $47.50-48.00 zone; stop above $50,swing,"Silver (XAG/USD, MCX)",daily/intraday,Rejection price action in $47.50-48.00,Close above $50,number not given (support levels),—,Silver prices,yes,none,medium
Packet_2026-12-04_07,3SJfo_b1p7s,Silver Price Forecast: Falling Yields Fuel Rebound — But Sellers Still Loom,Bearish silver bias while US real yields rise; drop bias when they fall decisively,macro,Silver,daily/weekly,Avoid longs / sell rallies in rising real-yield phase,Real-yield reversal,Real yields fall decisively (number not given),—,"US 10Y TIPS real yield, silver",partly,none,medium
Packet_2026-12-04_07,5Jw78NCTIPE,Option chain analysis Basics to Pro - Masterclass | Secret trick on Option chain analysis,Option chain centre = 9:08 pre-open Nifty level; window ATM±N with N = days to weekly expiry (5 on Wed … 1 on Tue expiry),intraday,Nifty weekly options,intraday,Fix centre strike at pre-open price rounded to 50; select N strikes each side,N/A,N/A,Thu/Fri N partly lost in transcript,"Pre-open price, NSE option chain snapshots",yes,none,high
Packet_2026-12-04_07,5Jw78NCTIPE,Option chain analysis Basics to Pro - Masterclass | Secret trick on Option chain analysis,ChgOI direction: if call ChgOI > put ChgOI at ATM and across window → bearish (trade puts); reverse for bullish,intraday,Nifty weekly options,intraday (check time number not given),Call ChgOI > put ChgOI at centre strike and in window sum → buy puts/short bias,number not given,number not given,Sizes of imbalance not given (example 113k vs −16k),Intraday option-chain OI history,yes,>70% accuracy,medium
Packet_2026-12-04_07,5Jw78NCTIPE,Option chain analysis Basics to Pro - Masterclass | Secret trick on Option chain analysis,Price-change confirmation: heavy call OI + falling call prices + rising put prices → puts only; both call & put prices negative → no trade,intraday,Nifty weekly options,intraday,Combine ChgOI signal with option LTP change vs previous close,number not given,number not given,Especially on expiry day both negative = writers capturing both sides,Option LTP & OI snapshots,yes,none,medium
Packet_2026-12-04_07,5lNe1V50SL8,How to Sell Options Without Taking Unlimited Risk | Credit Spreads Explained,Bull put credit spread entry checklist: bullish breakout + IV rank >50% + short delta 0.25-0.30 + hedge 1.5-2× credit away + 15-20 DTE monthly / 7-8 DTE weekly,options,Nifty options,7-20 DTE,Swing-high/ATH/MA breakout; IVR >50% (IVP >50-60); sell 0.25-0.30 delta put (or below support); buy put 1.5-2× credit further OTM,"MTM loss = 50% of max loss, or underlying below swing low/MA","60-65% of max profit; time exit (weekly 1 day before, monthly 5-6 days before)",Skip if IVP 20-30,"Nifty option chain with IV/delta history, IV rank",yes,0.25-0.30 delta ≈ 65-70% POP,high
Packet_2026-12-04_07,5lNe1V50SL8,How to Sell Options Without Taking Unlimited Risk | Credit Spreads Explained,Bear call credit spread: mirror of bull put on bearish view,options,Nifty options,7-20 DTE,"Sell 0.25-0.30 delta call above resistance, buy hedge 1.5-2× credit higher",50% of max loss,60-65% of max profit / time exit,"Transcript example garbled ('buying 24,250 put' — should be call; transcript may be wrong)",Nifty option chain,yes,none,medium
Packet_2026-12-04_07,5lNe1V50SL8,How to Sell Options Without Taking Unlimited Risk | Credit Spreads Explained,Credit spread sizing: risk ≤2% of capital per trade; lots = risk ÷ ((width − credit) × lot size); total open max loss ≤5-7%,options,Nifty options,per trade,Compute lots before entry (₹5 L → ₹10k risk → 2 lots at ₹5k/lot),N/A,N/A,—,"Account equity, spread width",yes,7-8 open spreads can lose 10-12% in a gap,high
Packet_2026-12-04_07,5lNe1V50SL8,How to Sell Options Without Taking Unlimited Risk | Credit Spreads Explained,"Adjust when spread value doubles, short strike is breached, or VIX rises 15%: roll hedge closer or roll spread down/up",options,Nifty options,positional,"Trigger: credit 60 → 120, or spot crosses short strike, or VIX +15%",N/A,"Roll hedge 23,750 → 23,850 (loss ₹12,000 → ₹7,300) or roll 24,000/23,800 → 23,800/23,600",—,"Option chain intraday, India VIX",yes,none,medium
Packet_2026-12-04_07,6K3osNIM1RA,Nifty Report For Tomorrow and Banknifty News For 3 December Thursday Market Analysis,"Pre-close Gift Nifty gap rule: at ~3:25 PM check Gift Nifty vs its broken key level (25,775); below → next-day gap-down expected",intraday,Nifty (via Gift Nifty),next-day open,At 3:25 PM IST Gift Nifty < key level → prepare for gap-down,N/A,N/A,"Key level is discretionary (here 25,775)","Gift Nifty intraday, Nifty open",partly,none,medium
Packet_2026-12-04_07,6K3osNIM1RA,Nifty Report For Tomorrow and Banknifty News For 3 December Thursday Market Analysis,"Level bias: no long setups while Nifty below broken support-turned-resistance (25,700)",intraday,Nifty,intraday,"Longs only above 25,700",N/A,N/A,—,Nifty intraday,partly,none,medium
Packet_2026-12-04_07,7ANj015ziQI,Ace Investor Rakesh Jhunjhunwala's Last Exclusive Interview With Shereen Bhan | CNBC TV18 Classics,Macro view: India ~10% growth → favour PSU banks,investing,Indian equities (PSU banks),long term,number not given,number not given,number not given,—,"GDP, PSU bank index",no,India grows at 10%,low
Packet_2026-12-04_07,9xW8VO1GQUo,"Monday Entry, Tuesday Exit: A Zero-Adjustment Nifty Option Selling Setup | Ft. Kundan Prajapati","Monday 3:16 PM vega-hedged strangle: sell 2× 0.23-delta CE & PE (8-DTE weekly, 100-strikes), buy 1× 500 pts further OTM same expiry, buy 1× same strikes monthly; exit Tuesday",options,Nifty options,overnight (Mon→Tue),Monday 3:16 PM; next-week weekly (skip 1-DTE); 0.22-0.23 delta on 100-multiple strikes,"−1% (of margin, inferred)","+1%, else exit Tuesday (exit time if neither hit not given)",India VIX 15-25 best,Nifty option chain (weekly+monthly) with delta at 3:15 PM Mon and Tue intraday,yes,Target within ~30 min ~90% of time; 3-month backtest,high
Packet_2026-12-04_07,9xW8VO1GQUo,"Monday Entry, Tuesday Exit: A Zero-Adjustment Nifty Option Selling Setup | Ft. Kundan Prajapati",Positive-vega patch: buy monthly options at the same strikes as sold weekly to neutralise IV spikes,options,Nifty options,positional,1 monthly lot per 2 weekly lots sold,N/A,N/A,—,Greeks/IV history,partly,IV rise no longer hurts,medium
Packet_2026-12-04_07,9xW8VO1GQUo,"Monday Entry, Tuesday Exit: A Zero-Adjustment Nifty Option Selling Setup | Ft. Kundan Prajapati",Sell only 100-multiple Nifty strikes (skip 50s),options,Nifty options,N/A,Choose nearest 100-strike at target delta,N/A,N/A,Reason not stated in transcript (liquidity assumed),Option chain liquidity,yes,none,medium
Packet_2026-12-04_07,AEab9kDRoSA,Master The Iron Condor | How to Adjust Into An Iron Fly? | Pro Edge | InCred Money Broking,"Range iron condor: sell call at range top (or +1 strike) and put at range bottom (or −1 strike), wings ~400 pts; enter when IV high",options,Nifty/stock options,weekly to 2 expiries,"Price in identified range (index ~5-6% wide, stock ~8-10%) + high IV (level not given)",number not given,Expiry inside range (target number not given),—,"Option chain, IV history, range detection",yes,Indices range 5-6% for weeks,medium
Packet_2026-12-04_07,AEab9kDRoSA,Master The Iron Condor | How to Adjust Into An Iron Fly? | Pro Edge | InCred Money Broking,"Iron condor → iron fly adjustment: when one short strike is tested, roll the untested spread to the tested strike (ATM) keeping wing width",options,Nifty options,positional,Trigger: spot reaches a short strike,number not given,number not given,—,Intraday option chain,yes,none,medium
```

ALL VIDEOS DONE: 27