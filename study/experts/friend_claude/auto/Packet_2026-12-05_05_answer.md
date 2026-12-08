# Packet_2026-12-05_05 answer

### Video 1: How to Use Trailing Stoploss and Partial Booking Like a Pro Trader? | Stock Burner | PgRZw4omcC8
Useful: PARTLY

**A. Key points**
1. Problem addressed: price reverses a few points before target and hits the full stop-loss.
2. Worked example (long): entry 100, SL 90, target 125 (risk 10, reward 25 = 1:2.5).
3. Trail step 1: when price reaches 110 (+1R), move SL to entry 100 (cost-to-cost).
4. Trail step 2: when price reaches 120 (5 points / 80% of the way to target), book 50% quantity and move SL on the remaining 50% to 110.
5. Remaining 50% held for the full 125 target.
6. Speaker calls 110 '50% momentum'; with entry 100 and target 125 it is actually 40% of the distance (inconsistent wording).
7. Partial booking trigger is qualitative too: book when momentum slows / market looks like reversing near target.
8. Example trade: Ethereum, 30-minute chart, breakout entry (crypto futures). Other demo trades on BTC and ETH.
9. Psychological claim: after a near-target reversal to full SL, the next trade is emotional '80-90% of the time'.
10. Crypto broker / tax pitch (30% tax, 1% TDS avoided) is promotion; excluded from rules and should be independently checked.

**B. Rules**
1. **Rule:** Move SL to breakeven at +1R, then at ~80% of target book 50% and trail SL on rest to +1R; hold rest for full target
   - Type: swing
   - Market: crypto futures (any)
   - Timeframe: 30-minute (example)
   - Entry: price breakout (setup details not given)
   - Stop: initial SL = 1R below entry (example 10% of price: 100 to 90)
   - Exit: +1R (110): SL to entry; at 0.8 of target distance (120): sell 50%, SL on rest to 110; rest exits at target 125 or trailed SL
   - Conditions: initial target 2.5R (example)
   - Data needed: OHLC 30-min data; entry signals from any base strategy
   - Testable: yes
   - Claim: reduces full-SL losses after near-target reversals
   - Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment:** Standard trade-management overlay, but the exact ladder (BE at +1R, 50% off at 80% of target, SL to +1R) is backtestable on top of any entry system. Weakness: no entry rule, and the '80-90% emotional' figure is anecdotal. Test against plain fixed SL/TP to see if expectancy actually improves.

---

### Video 2: The Easiest Swing Trading Strategy Revealed! Triple EMA Strategy! Priyank Sharma | HOLD with Priyank | RZwJhb4wnLc
Useful: YES

**A. Key points**
1. Indicators: three EMAs, 30, 50 and 100.
2. Swing timeframes: daily, 3-hour ('3 आर' heard, transcript may be wrong) or 1-hour. Intraday: 1, 3 or 5 minute (max 15 minute; speaker says 15 min may give few intraday trades).
3. Speaker uses it only for swing trading himself.
4. Precondition: all three EMAs bunched close together (market sideways or in correction).
5. Stronger signal: the 30 EMA crosses fully through both the 50 and 100 in both directions (down then back up) while bunched.
6. Trigger: EMAs fan out in one direction and align 30 > 50 > 100 (uptrend; mirror for downtrend).
7. Need a breakout with market-structure shift (a prior swing high broken).
8. Entry: buy on pullback to 30 EMA; add on pullback to 50 EMA.
9. Stop: below 100 EMA on closing (breakout) basis; an immediate fake-out below 100 EMA that recovers is not an exit.
10. Target: shown on live chart, number not given (transcript cut).
11. Limitation stated: sideways markets reduce win rate and increase stop-losses.
12. Chart example recorded in last week of February 2025.

**B. Rules**
1. **Rule:** Triple EMA squeeze-expansion: after 30/50/100 EMAs bunch and 30 EMA crosses both ways, enter long when EMAs align 30>50>100 with a swing-high break; buy at 30 EMA pullback, add at 50 EMA
   - Type: swing
   - Market: Indian stocks / any
   - Timeframe: daily, 3H(?), 1H
   - Entry: buy at pullback to 30 EMA after alignment + structure break; add at 50 EMA
   - Stop: daily close below 100 EMA (ignore immediate fake-out that recloses above)
   - Exit: number not given
   - Conditions: EMAs bunched beforehand (sideways/correction); 30 EMA crossed both ways; HH/structure shift; avoid sideways
   - Data needed: OHLC, EMA 30/50/100, swing-high detection
   - Testable: partly
   - Claim: works best in trends; lower win rate in sideways
   - Clarity: medium
2. **Rule:** Short mirror of triple EMA: align 30<50<100 after squeeze, sell pullback to 30 EMA, add at 50 EMA, stop above 100 EMA on close
   - Type: swing
   - Market: Indian stocks / any
   - Timeframe: daily, 3H(?), 1H
   - Entry: sell at pullback to 30 EMA; add at 50 EMA
   - Stop: close above 100 EMA
   - Exit: number not given
   - Conditions: mirror of long conditions (implied by 'up or down trend')
   - Data needed: OHLC, EMA 30/50/100
   - Testable: partly
   - Claim: number not given
   - Clarity: low
3. **Rule:** Intraday version of triple EMA 30/50/100
   - Type: intraday
   - Market: any
   - Timeframe: 1-5 minute (max 15)
   - Entry: same as swing rule
   - Stop: same as swing rule
   - Exit: number not given
   - Conditions: same as swing rule
   - Data needed: intraday OHLC, EMAs
   - Testable: partly
   - Claim: number not given
   - Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment:** Squeeze-then-fan EMA logic is a reasonable trend-start filter and fully codeable except 'bunched' (needs a numeric definition, e.g. EMA spread < x% of price). No target rule, and the add-at-50-EMA leg means averaging into a weakening pullback.

---

### Video 3: 'Central banks will continue to buy for the fourth consecutive year': Ing on gold | BNN Bloomberg | SqSSXY3Wz78
Useful: PARTLY

**A. Key points**
1. Central bank gold purchases averaged about 27 tonnes per month in 2025.
2. Buying tapered off at the start of the (current) year.
3. Title claim (ING): central banks will keep buying for a fourth consecutive year.
4. Reasoning fragment: buyer countries have little debt and other cash-producing assets they cannot easily replace (transcript fragment; context unclear).

**B. Rules**
1. **Rule:** Macro: track monthly central-bank gold purchases vs 2025 average of ~27 t/month as a gold demand gauge
   - Type: macro
   - Market: gold
   - Timeframe: monthly
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: rising CB buying assumed supportive of gold
   - Data needed: WGC / IMF central bank gold data, gold price
   - Testable: partly
   - Claim: CB buying continues for 4th straight year (ING)
   - Clarity: low

**C. Forecasts to track**
- ING (via BNN): central banks continue net gold buying for a 4th consecutive year (2026). Video date not given; check full-year 2026 WGC data by Feb 2027.

**D. Comment:** Only one hard number survived filtering. Useful as a data point to compare against Goldman's figure in Video 9 (50 t/month 12-mo MA in March 2026), which suggests buying did not stay tapered.

---

### Video 4: India's Semiconductor BOOM: 3 Semiconductor Stocks to Watch in 2025 | Rahul Jain | Tfh_ik34x5w
Useful: YES

**A. Key points**
1. India semiconductor market ~$50B (2025) to ~$110B by 2030, about 17% CAGR over 5 years.
2. Govt (ISM) funds up to 50% of project cost for plants making/assembling 28nm or lower chips; 10 plants/companies approved so far.
3. Thesis: 50% capex subsidy means better margins and survival odds for approved companies.
4. CG Power: Q1 FY26 operating cash flow ~441 cr, of which ~383 cr capex into CG Semi Pvt Ltd (subsidiary); 43% sales uplift and 51% PBIT growth (power business, 1 year); bought land for greenfield transformer plant; acquired a radio-frequency company ('X0ero', name transcript may be wrong).
5. CG Power valuation: 3-yr median PE ~67, now >100; EV/EBITDA median 63, now ~79; P/S median 9.3 (current number not given). Semiconductor returns expected FY28-29 onwards.
6. Kaynes Technology ('K's technology', transcript may be wrong): OSAT project ~3,300 cr ('3,37 crores' heard, transcript may be wrong); ~1,653 cr central govt (50%) + ~20% Gujarat govt = ~70% govt funded, 30% company.
7. Kaynes: revenue ~57% growth rate, PAT ~92% CAGR (period not given); order book from '5,38' cr (transcript may be wrong) to ~7,400 cr in Q1 FY26; mgmt target 30% of business from OSAT in 4-5 years; QIP priced at Rs 5,825/share, speaker suggests QIP price may act as a psychological level.
8. L&T: L&T Semiconductor Technologies, 100% subsidiary (chip design); $10B investment conditional on the unit reaching ~$1B revenue by FY26-27; not govt-approved for fab yet.
9. L&T Q1 FY26: order inflow +33%, order book +25%, revenue +16%, reported PAT +30%; valuation near 3-yr median.

**B. Rules**
1. **Rule:** Prefer semiconductor-linked companies with approved ISM 50% (plus state) capex subsidy; avoid paying far above 3-yr median PE
   - Type: investing
   - Market: Indian equities (semis theme)
   - Timeframe: multi-year
   - Entry: buy approved-subsidy beneficiaries when valuation not far above 3-yr median PE/EV-EBITDA
   - Stop: number not given
   - Exit: number not given
   - Conditions: approved under ISM; 28nm or lower; govt share of capex >=50%
   - Data needed: ISM approval list, project cost breakdown, PE / EV/EBITDA history
   - Testable: partly
   - Claim: subsidised companies get better margins
   - Clarity: medium
2. **Rule:** Valuation stretch flag: current PE / EV-EBITDA vs 3-year median (e.g. CG Power PE >100 vs median 67) signals premium for future business
   - Type: investing
   - Market: Indian equities
   - Timeframe: multi-year
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: ratio of current to 3-yr median multiple
   - Data needed: PE, EV/EBITDA, P/S history
   - Testable: yes
   - Claim: high premium = higher valuation risk
   - Clarity: medium
3. **Rule:** QIP issue price as psychological support level (Kaynes QIP Rs 5,825)
   - Type: positional
   - Market: Indian equities
   - Timeframe: daily
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: price approaching recent QIP price
   - Data needed: QIP prices, daily OHLC
   - Testable: yes
   - Claim: QIP price acts as support (speaker unsure)
   - Clarity: low

**C. Forecasts to track**
- India semiconductor market ~$110B by 2030 (~17% CAGR from ~$50B in 2025).
- CG Power semiconductor returns from FY28-29.
- Kaynes: 30% of business from OSAT within 4-5 years (from ~FY26, i.e. by FY30-31).
- L&T Semiconductor: ~$1B revenue by FY26-27 before $10B investment.

**D. Comment:** Good company-level numbers but several transcripted figures look garbled (order book, project cost). The QIP-price-as-support idea is unusual and easy to test across all Indian QIPs. Weakness: subsidy does not equal margin; execution and demand risk ignored.

---

### Video 5: Simple Scalping Trading Strategy : 4 Trades in a Day | Trading For Beginners | Trading Strategies | Neeraj joshi | UeV17V0YldM
Useful: YES

**A. Key points**
1. Pattern needs two consecutive opposite-colour candles where the second candle opens at (or almost exactly at) the first candle's close.
2. Short: red candle then green candle; the junction forms support; short when price breaks below it.
3. Long: green candle then red candle; the junction forms resistance; buy when price breaks above it.
4. Shortcut: direction follows the FIRST candle (red then green = short, green then red = long).
5. Condition 1: trade only 8:00 AM to 12:00 midnight (crypto; avoid 1-3 AM).
6. Condition 2: breakout must happen within 2-3 candles of the pattern; if 5, 7, 10 candles later, ignore.
7. Condition 3: avoid breakouts that come after a very big move (manipulation risk); prefer when price was ranging around the level.
8. Entry: in the candle after the breakout candle (some examples enter in the breakout candle; inconsistent).
9. Stop: just beyond the breakout candle (below for long, above for short).
10. Target: 1:2 RR.
11. Timeframe: 15 minute.
12. Avoid very large breakout candles (implied, transcript cut).
13. Claim: profitable even at 35-37% accuracy with 1:2. 4 days of consecutive trades shown starting 1 September.

**B. Rules**
1. **Rule:** Two-candle open=close continuation: first candle colour sets direction; trade break of the junction level within 2-3 candles
   - Type: intraday
   - Market: crypto (BTC/ETH implied)
   - Timeframe: 15-minute
   - Entry: after candle closes beyond junction level (red->green: below; green->red: above), enter next candle
   - Stop: just beyond the breakout candle extreme
   - Exit: fixed 1:2 RR
   - Conditions: 2nd candle open ~= 1st candle close; breakout within 2-3 candles; time 08:00-24:00 IST; no prior big move; skip huge breakout candle
   - Data needed: 15-min OHLC with exact opens/closes
   - Testable: yes
   - Claim: profitable at 35-37% win rate with 1:2
   - Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment:** Fully mechanical and easy to backtest; the 'open equals close' condition needs a tolerance (e.g. within 0.05%). In 24x7 crypto, open almost always equals previous close, so the filter may be near-meaningless there; 1:2 breakeven is 33.3% before fees, so a 35% claim leaves almost no edge after costs.

---

### Video 6: Option Selling की Zero Stress Powerful Strategy | Disciplined Traders Gurdeep & Mohit Sharma | _n0N-o_AACs
Useful: YES

**A. Key points**
1. Name: 'Double Ratio Spread' on Nifty monthly options.
2. Capital: minimum Rs 1.6 lakh per lot set plus buffer (example era lot size 50; current lot is larger, so re-check margin).
3. Use monthly expiry only (weekly too volatile). Deploy around the 1st of the month or first Monday.
4. Buy 1 lot call and 1 lot put with delta just above 0.25 (example 0.26). Prefer round strikes (multiples of 100), avoid 50-strikes for liquidity.
5. Sell 2 lots call at the first strike whose premium is just above half the bought call premium (e.g. bought 130, sell at >65 such as 72). Same for put (bought 120, sell at >60).
6. Example: bought 132 and 114; sold call/put around 66 and 57 thresholds (strikes 21,000 put? / 22,600, transcript partly garbled).
7. Exit rule ('4% rule'): exit when loss = 4% of capital, or profit = 4% of capital; otherwise hold to expiry; no adjustments.
8. Max profit shown ~11% (peak at short strikes) on 1.6 L margin.
9. Variant: buy ~0.22 delta (premiums ~170 and 135), sell near half (~85 area, 95 chosen for liquidity); margin ~1.5 L; max profit ~18%; range ~8-10% each side; take ~6% profit if seen.
10. Claims: probability of profit 75-82%; 8-9 profitable months, 3-4 losing months per year; ~25% annual return (not guaranteed).
11. Example expiry-day exit gave 0.6% (Rs 945) at EOD vs ~3-3.5% available intraday.

**B. Rules**
1. **Rule:** Nifty monthly double ratio spread: buy 1x call and 1x put at ~0.25+ delta, sell 2x each side at first strike with premium > half the bought premium; exit at +4% or -4% of capital else expiry
   - Type: options
   - Market: Nifty index options
   - Timeframe: monthly expiry, deploy ~1st of month
   - Entry: 1st trading day/first Monday of month: long 1x ~0.26 delta call & put; short 2x calls & puts at premium just > 50% of long premium
   - Stop: total loss = 4% of capital (Rs 1.6L per set)
   - Exit: total profit = 4% of capital, else hold to expiry; no adjustments
   - Conditions: monthly expiry only; round strikes; liquid strikes
   - Data needed: Nifty option chain with greeks (delta), historical option prices, margin
   - Testable: yes
   - Claim: 75-82% POP; ~25% per year; 8-9 winning months of 12
   - Clarity: high
2. **Rule:** Wider variant: ~0.22 delta longs, shorts at ~half premium, take profit ~6%
   - Type: options
   - Market: Nifty index options
   - Timeframe: monthly expiry
   - Entry: long 1x ~0.22 delta call & put; short 2x at ~half premium (liquid)
   - Stop: 4% of capital (implied same rule)
   - Exit: ~6% profit or expiry
   - Conditions: margin ~1.5L
   - Data needed: option chain, greeks
   - Testable: yes
   - Claim: max profit ~18%; POP ~80%; range ~8-10% each side
   - Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment:** The 4%/4% bracket on a 1x2 structure is a clean, testable rule. Weakness: 2x short beyond the long legs is naked; a sharp month-long trend can gap past the 4% stop. POP figures are broker-tool estimates, not realised stats; lot-size change since the example alters capital required.

---

### Video 7: Intraday Nifty option trading plan? | PCR+VWAP+Data से Call Put कैसे Decide करें? |Nitin Murarka | Nitin Murarka Nifty ke Nishanebaaz | _nsWwFiQwxc
Useful: YES

**A. Key points**
1. 5-step process: direction, strike selection, entry, stop-loss, profit booking.
2. Direction inputs: news flow (Moneycontrol; e.g. Trump headlines), PCR, top-10 Nifty stocks, advance/decline, sector performance, plus optional option volume and OI.
3. PCR computed on change in OI over 11 strikes: ATM plus 5 above and 5 below (e.g. 23,750-24,250 with ATM 24,000). PCR = put COI / call COI.
4. PCR zones: bearish below ~0.70 or 0.75 ('70/75' heard); neutral zone and bullish threshold numbers not given (cut).
5. Top 10 stocks (Reliance, Infosys, TCS, etc.) ~55% of Nifty weight.
6. Sector weights quoted: Banks 35%, IT ~8% (looks low, transcript may be wrong), Oil & Gas 9%, Auto 6%; together ~50-55%.
7. Most-active calls/puts on NSE site: if most-active call prices are up, focus calls; if puts up, focus puts.
8. Decision: all positive = calls; all negative = puts; mixed/sideways = no trade.
9. Claim: PCR + top-10 + A/D + sector perf predict direction 80% of time; elsewhere says 60-70%.
10. Strike: ATM or slightly ITM; OTM only in very clear trend; avoid far OTM; check volume.
11. VIX usually 12-15; at recording ~18.5-19. VIX <15 = comfortable; 15-20 = uncertainty; higher bands cut (strike rule by VIX number not given).
12. Entry methods named: breakout, retracement, VWAP; stop types: technical, time-value, time-period; book 50% at a level then rest (numbers not given).
13. Warning: morning data can turn negative in second half.

**B. Rules**
1. **Rule:** Nifty intraday direction filter: trade calls only when COI-PCR (ATM+-5 strikes) bullish, top-10 stocks green, A/D positive, banks/IT/O&G/auto strong; puts on the mirror; no trade if mixed
   - Type: options
   - Market: Nifty weekly options
   - Timeframe: intraday
   - Entry: after all 4 filters agree; entry method (breakout/retrace/VWAP) details not given
   - Stop: number not given
   - Exit: 50% booking then trail; numbers not given
   - Conditions: PCR <0.70-0.75 = bearish; bullish threshold not given; mixed = no trade
   - Data needed: option-chain COI by strike intraday, top-10 constituent prices, NSE A/D, sector indices
   - Testable: partly
   - Claim: 80% directional accuracy (also stated 60-70%)
   - Clarity: medium
2. **Rule:** Most-active options tilt: focus on the side (calls/puts) whose most-active contracts are rising in price
   - Type: options
   - Market: Nifty options
   - Timeframe: intraday
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: most-active list from NSE
   - Data needed: NSE most-active contracts with price change
   - Testable: partly
   - Claim: number not given
   - Clarity: medium
3. **Rule:** Strike selection: ATM or slightly ITM by default; OTM only when trend very clear; never far OTM; VIX regime <15 / 15-20 / >20 guides choice
   - Type: options
   - Market: Nifty options
   - Timeframe: intraday
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: VIX <15 calm, 15-20 uncertain (higher band cut)
   - Data needed: India VIX, option chain volume
   - Testable: partly
   - Claim: number not given
   - Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment:** The 11-strike change-in-OI PCR is a specific, codeable definition, and combining it with breadth is sensible. Weakness: thresholds for bullish/neutral were cut, IT weight 8% looks wrong (actual is roughly double), and the 80% claim conflicts with his own 60-70%.

---

### Video 8: Simple Intraday Trading Setup Using Bollinger Bands, VWAP & ATR | Bharat Jhunjhunwala | Strategy in minutes | a5WvINYRZvQ
Useful: YES

**A. Key points**
1. Timeframe: 15-minute chart (called best intraday TF).
2. Long: candle closes above upper Bollinger Band AND above VWAP; enter at that candle's close.
3. Short: mirror, close below lower BB and below VWAP.
4. BB settings number not given; ATR period number not given.
5. Stop: if signal candle is big, below that candle; if small, below the previous candle (size threshold not given).
6. Trade 2 lots: lot 1 exits at entry + 1x ATR (ATR value at entry; example ATR 45, entry ~23,750, exit 23,795).
7. Lot 2 exits when price closes below VWAP.
8. Example instrument: Nifty (~23,750). Pine script signal arrow after candle close; early entry option discussed.

**B. Rules**
1. **Rule:** 15-min BB+VWAP breakout: enter on close above upper BB and above VWAP (short mirror); 2 lots, lot1 target +1 ATR, lot2 exit on close back below VWAP
   - Type: intraday
   - Market: Nifty (index/futures)
   - Timeframe: 15-minute
   - Entry: at close of candle closing above upper BB and VWAP (below lower BB and VWAP for short)
   - Stop: below signal candle if large, else below previous candle
   - Exit: lot1: entry +/- 1x ATR at entry; lot2: 15-min close back across VWAP
   - Conditions: BB params not given (assume 20,2 to test); ATR period not given (assume 14)
   - Data needed: 15-min OHLCV, VWAP, BB, ATR
   - Testable: yes
   - Claim: number not given
   - Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment:** Clean, fully rule-based, and the split exit (fixed ATR + VWAP trail) is a good structure to test. Weakness: BB/ATR parameters and the 'big vs small candle' cutoff not given; upper-band closes can be exhaustion as often as breakout, so test both directions.

---

### Video 9: Central Bank Gold Buying Expected to Increase According to Goldman Sachs. | maneco64 | avfljXeIZus
Useful: PARTLY

**A. Key points**
1. Recorded Monday, May 18th, 2026.
2. Goldman (Lina Thomas, Daan Struyven; note dated May 15): under a revised estimation framework, 12-month moving average of central bank purchases was 50 tonnes in March, up from prior 29 tonnes.
3. Brazil's central bank late-reported its 2025 purchases about a month earlier; under-reporting by CBs is a theme.
4. Bond yields: a 10-year yield (context suggests Japan) broke out of a 40-year channel in H2 2022, above 1.5%; 10-year JGB approaching 3%.
5. Prices quoted (instrument unclear, likely silver): down ~50 cents at 75.40, low 73.80; gold held 4,500 (low 4,480).

**B. Rules**
1. **Rule:** Macro: rising 12-month MA of central bank gold purchases (Goldman estimate 29 t to 50 t) as bullish gold signal; 4,500 as gold support
   - Type: macro
   - Market: gold
   - Timeframe: monthly / daily
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: Goldman revised CB purchase estimate; gold above 4,500
   - Data needed: Goldman CB purchase estimate, WGC data, gold daily price
   - Testable: partly
   - Claim: CB buying expected to increase
   - Clarity: low
2. **Rule:** Rising 10-year JGB yield (toward 3%) as a global-yield risk watch
   - Type: macro
   - Market: bonds / global
   - Timeframe: monthly
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: JGB 10Y approaching 3%
   - Data needed: JGB 10Y yield
   - Testable: partly
   - Claim: number not given
   - Clarity: low

**C. Forecasts to track**
- Goldman (May 2026): central bank gold buying to increase from 50 t/month 12-mo MA (March 2026). Check WGC Q2-Q4 2026 data.
- Gold 4,500 support (May 18, 2026): check whether held through June 2026.
- 10-year JGB approaching 3% (May 2026): check if it crossed 3%.

**D. Comment:** Mostly commentary. The revised Goldman figure (50 t vs 29 t) contradicts the 'tapered off' framing in Video 3. Speaker mixes instruments without naming them, so price levels are low-confidence.

---

### Video 10: 10 EMA/VWAP Strategy Exposed | Intraday Stock Trading | Mukul Choudhary | Wise Stock Research | eOEYYTrlEG0
Useful: YES

**A. Key points**
1. Timeframe: 5-minute only (not above, not much below).
2. Indicators: 10 EMA and VWAP.
3. Short trigger: 10 EMA crosses below VWAP; or if already below, a candle close below 10 EMA.
4. Stop: above the candle that last broke VWAP/EMA; long mirror: below candle that broke EMA upward.
5. Targets: previous day VWAP, previous day low/high, a big candle's low, or 1:1 / 1:2 / 1:3. Example SL ~15 pts or 20-22 pts; stops ~1-2.5% ('5.667' heard, transcript may be wrong).
6. Trail with 10 EMA (exit on close back across).
7. A+ setup: stock rallied previous day, then gap up / rally fails near previous day high (rejection) and closes below 10 EMA: short. Also failure near previous day low then reversal, or M pattern at top.
8. Gap filter: mark previous rally high/low; if today opens below 50% of that rally, skip; if opens slightly up and gets rejected, take.
9. Avoid doji and very large candles.
10. Stock filter: day volume > 4 lakh shares; fixed watchlist or TradingView scanner.
11. Accuracy claim: 2-3 trades/day gives >70%; more trades drop accuracy 10-15% to ~55%.
12. Session energy: 9:15-11:30 best; 11:30/12:00-2:00 lull; 2:00-3:30 separate phase. Typical moves 3-4%. Examples: SBI, HCL, Coforge(?).

**B. Rules**
1. **Rule:** 5-min 10EMA/VWAP short: after prior-day rally, gap-up rejection near previous day high; short on close below 10 EMA (or 10 EMA cross below VWAP); SL above breaking candle; target prev-day VWAP/low or 1:2-1:3; trail 10 EMA
   - Type: intraday
   - Market: Indian cash stocks
   - Timeframe: 5-minute
   - Entry: close below 10 EMA (or EMA crossing below VWAP) after rejection near previous day high
   - Stop: above the candle that broke VWAP/10 EMA (typ. 1-2.5%)
   - Exit: prev day VWAP/low, big candle low, or 1:1/1:2/1:3; trail on close above 10 EMA
   - Conditions: prior-day rally; open not below 50% of prior rally; day volume >4 lakh; avoid doji/huge candles; max 2-3 trades/day
   - Data needed: 5-min OHLCV, VWAP, prev-day H/L/VWAP
   - Testable: yes
   - Claim: >70% accuracy at 2-3 trades/day; ~55% if more
   - Clarity: high
2. **Rule:** Long mirror: 10 EMA crosses above VWAP / close above 10 EMA after failure near previous day low; SL below breaking candle
   - Type: intraday
   - Market: Indian cash stocks
   - Timeframe: 5-minute
   - Entry: close above 10 EMA after prev-day-low failure
   - Stop: below candle that broke EMA up
   - Exit: prev day high/VWAP or 1:2-1:3; trail 10 EMA
   - Conditions: prior-day fall; volume >4 lakh
   - Data needed: 5-min OHLCV, VWAP
   - Testable: yes
   - Claim: number not given
   - Clarity: medium
3. **Rule:** Gap filter: if stock opens below 50% retracement of previous day's rally, skip the setup
   - Type: intraday
   - Market: Indian cash stocks
   - Timeframe: daily/5-min
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: open vs 50% of prior rally
   - Data needed: daily OHLC, open price
   - Testable: yes
   - Claim: number not given
   - Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment:** Prior-day-high rejection plus 50% gap filter is a specific, codeable mean-reversion idea. Weakness: several target options make exits discretionary; accuracy claim (70% vs 55%) is unbacked and depends on trade count, which suggests selection bias.

---

### Video 11: Intraday Stock Trading Using VWAP & Moving Averages | Ft. Mukul Choudhary | Upsurge Club | gxHZMqLPqEc
Useful: YES

**A. Key points**
1. Trade cash stocks intraday (5x margin), not stock options daily (big lots, scaling issue). Stock options suited for results-based straddle/strangle selling or covered calls.
2. Stock filter: daily volume > 3 lakh shares, price > Rs 200.
3. Indicators: VWAP (bands off) and 10 EMA, 5-minute chart. 10 chosen over 20 to catch momentum faster.
4. Short: stock below VWAP, pulls back to touch 10 EMA, bearish engulfing at the touch: short. No chasing, only pullbacks.
5. Best stop: above VWAP. If VWAP is more than 0.5% away from entry: reduce quantity or skip, or use SL above the signal bar with 50% quantity (example 80-point distance = too far).
6. Long: above VWAP, Dow-theory higher highs / higher lows, pullback touch of 10 EMA with bullish engulfing.
7. Filter: lower-high structure on 5-min, avoid or 50% qty; sector index against trade, 50% qty; A+ (all aligned) = max qty.
8. Must actually touch the 10 EMA; patterns without touch are skipped.
9. Target: 1:2, 1:3 (e.g. SL Rs 5, targets 10, 15, 20).
10. Practice: minimum 21 days at low quantity; 1 month before judging. Prior-day mover / gap tends to continue next day (logic stated).

**B. Rules**
1. **Rule:** 5-min VWAP + 10 EMA pullback with engulfing: short below VWAP on touch of 10 EMA with bearish engulfing (long mirror above VWAP with HH/HL); SL above VWAP if within 0.5%
   - Type: intraday
   - Market: Indian cash stocks
   - Timeframe: 5-minute
   - Entry: engulfing candle at 10 EMA touch, in direction of VWAP side
   - Stop: above VWAP (long: below VWAP) if <=0.5% away; else bar SL with 50% qty or skip
   - Exit: 1:2 then 1:3 (scale)
   - Conditions: volume >3 lakh; price >Rs 200; must touch 10 EMA; no lower-high (longs); sector aligned for full qty
   - Data needed: 5-min OHLCV, VWAP, EMA10, sector index
   - Testable: yes
   - Claim: number not given
   - Clarity: high
2. **Rule:** Position sizing by setup grade: full qty when trend structure + sector agree; 50% when one filter fails
   - Type: intraday
   - Market: Indian cash stocks
   - Timeframe: 5-minute
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: HH/HL structure, sector colour
   - Data needed: sector indices, swing structure
   - Testable: partly
   - Claim: logging graded trades improves results
   - Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment:** Same author as Video 10 but here the rule is cleaner: the 0.5% VWAP-distance cap on stop size is a specific, testable risk filter. Weakness: 'engulfing' and 'touch' need exact definitions; no stated win rate.

---

### Video 12: 1% Risk, 5x Reward? 🤯 Ratio Spread se Expiry Day Income | Live Demo (Nifty/Sensex) | Theta Gainers | Theta Gainers | iorriHcOpdU
Useful: YES

**A. Key points**
1. Expiry-day-only ratio spread (Sensex shown; Nifty also).
2. Entry 9:25-9:30 AM on expiry day: buy 1 lot ATM call and 1 lot ATM put.
3. Sell 3 lots each side at the strike whose premium is about (ATM premium / 3); pick slightly cheaper, not dearer (e.g. bought 180 call, sell ~60; bought 135 put, sell ~45; 242/3 ~80 not available, chose 67).
4. Earlier description used 2 lots sold per side (2-day-to-expiry demo); expiry-day rule is 3 lots.
5. Stop: exit if loss reaches 1% of margin. No other management.
6. Exit: hold to about 3:27 PM if stop not hit.
7. Typical profit ~1% of margin (range 0.2-1.5%; 1.4% when VIX high); break-even range ~1.2-2% total.
8. Backtest shown: 8 consecutive expiries (about 2 months), 1 loss (exactly 1%), rest profits ~0.7-1.5%.
9. Claim: expiry days rarely move more than 1.5%; example open-to-close move 0.4%. Expiry days form M, N shapes or trend.
10. Higher margin on expiry day (SEBI); reduce by buying far OTM Rs 5-6 hedges. Example dates: 18 June (Thu, Sensex), 11, 4, 27 May (holiday shift).
11. Title '1% risk, 5x reward' not supported; shown reward is ~1x risk.

**B. Rules**
1. **Rule:** Expiry-day 1x3 ratio spread: 9:25-9:30 buy 1 ATM CE + 1 ATM PE, sell 3 lots each side at strike with premium ~ATM/3 (slightly cheaper), exit at -1% of margin else hold to 3:27 PM
   - Type: options
   - Market: Sensex / Nifty weekly options
   - Timeframe: expiry day intraday
   - Entry: 9:25-9:30 AM expiry day
   - Stop: total loss = 1% of margin
   - Exit: 3:27 PM if stop not hit (profit typically ~1% of margin)
   - Conditions: expiry day only; optional far-OTM Rs 5-6 hedges for margin
   - Data needed: 1-min option chain data on expiry days, margin calc
   - Testable: yes
   - Claim: 7 of 8 expiries profitable; ~1%/expiry; expiry moves rarely >1.5%
   - Clarity: high
2. **Rule:** Expiry-day range claim: index open-to-close move rarely exceeds 1.5% on expiry day
   - Type: other
   - Market: Sensex / Nifty
   - Timeframe: expiry day
   - Entry: number not given
   - Stop: number not given
   - Exit: number not given
   - Conditions: expiry days only
   - Data needed: daily OHLC on expiry dates
   - Testable: yes
   - Claim: rare >1.5% moves
   - Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment:** Very specific and backtestable; the time-entry plus ATM/3 short strike is a nice mechanical rule. Weakness: 2 naked lots per side, so a 1% stop can slip badly on fast moves; 8 expiries is a tiny sample; title's 5x reward is misleading.

---

### Video 13: Best Intraday Trading Strategy!🚀 || Sniper Headshot Entry | Booming Bulls | jvzd7UPlb5Y
Useful: PARTLY

**A. Key points**
1. Context: uptrend making higher highs / higher lows.
2. Wait for pullback into a support zone; a red candle on the zone = no action.
3. Entry 1 (E1) at the zone; Entry 2 (E2) when a green candle breaks out after retest.
4. Stop: below 50% of the body (of the zone / signal candle), with a little extra space.
5. Claimed RR about 1:4.
6. Works on 1, 5 and 15 minute; 1 minute called very risky (scalpers only).
7. Story about big players needing 10,000-50,000 lots of liquidity is narrative, not rules.
8. Zone definition and target number not given.

**B. Rules**
1. **Rule:** Two-step pullback entry in uptrend: E1 at support zone, E2 on green-candle breakout after retest; SL below 50% of the candle body with buffer
   - Type: intraday
   - Market: any (gold mentioned)
   - Timeframe: 5 or 15 minute (1 min risky)
   - Entry: E1 at zone; E2 on bullish breakout candle after retest
   - Stop: below 50% of body + small buffer
   - Exit: number not given
   - Conditions: HH/HL trend; red candle at zone = wait
   - Data needed: OHLC, zone definition
   - Testable: partly
   - Claim: RR ~1:4
   - Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment:** The 50%-of-body stop is an unusual, specific idea worth testing (tighter than candle-low stops). Otherwise vague: no zone definition, no target rule; 1:4 RR claim is untested.

---

### Video 14: VWAP + Price Action: The Intraday Setup That Works! | Dhan ⚡ | kAF642I922g
Useful: YES

**A. Key points**
1. VWAP used as volume-weighted anchor; volume underrated by most.
2. Range breakout: when market sits in a range of 5-7 candles, buy/sell on breakout/breakdown.
3. Stop: beyond the range high (for shorts) / low (for longs). Target 1:2 or 1:3.
4. Example: entry ~3,697-3,700, SL 3,708, 8-10 point stop.
5. Pullback entry: after a pullback, buy on close above the first green candle (stop below that candle).
6. Previous day 2:00-3:30 PM range: if today breaks it (esp. breakdown), plan a trade; prefer a late-session range.
7. Good trades around 11-12 AM; do not trade after 2:00 PM.
8. Optional: 10 MA crossover in direction of breakdown; 20 MA mentioned for gap-up context.
9. Speaker partly scales: '250' (quantity) taken on breakout later.
10. Timeframe number not given (likely 5 min).

**B. Rules**
1. **Rule:** Intraday 5-7 candle range breakout near VWAP: trade breakout/breakdown, SL beyond opposite side of range, target 1:2-1:3; no new trades after 2 PM
   - Type: intraday
   - Market: Indian stocks / index
   - Timeframe: intraday (TF number not given)
   - Entry: candle breaks range of 5-7 candles
   - Stop: range high (short) / range low (long)
   - Exit: 1:2 or 1:3
   - Conditions: before 2:00 PM; best 11-12 AM
   - Data needed: intraday OHLCV, VWAP
   - Testable: yes
   - Claim: number not given
   - Clarity: medium
2. **Rule:** Previous day 2:00-3:30 PM range break: trade today's break of yesterday's last-90-min range
   - Type: intraday
   - Market: Indian stocks / index
   - Timeframe: intraday
   - Entry: break of prior day 2:00-3:30 PM range
   - Stop: other side of range
   - Exit: 1:1 to 1:2
   - Conditions: range formed late session
   - Data needed: intraday OHLC
   - Testable: yes
   - Claim: number not given
   - Clarity: medium
3. **Rule:** Pullback continuation: after pullback, enter on close above first green candle's high, SL below that candle
   - Type: intraday
   - Market: Indian stocks / index
   - Timeframe: intraday
   - Entry: close above first green candle after pullback
   - Stop: below that candle
   - Exit: number not given
   - Conditions: trend direction
   - Data needed: intraday OHLC
   - Testable: partly
   - Claim: number not given
   - Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment:** Prior-day last-90-minute range break is a less common, specific level to test. Weakness: no timeframe stated and VWAP is explained more than it is used in the rules.

---

### Video 15: Nifty Swing Trading Strategy || 1.3 Yrs Backtested || 19 Trades | TradBuilder | m9gI2FKrGEw
Useful: YES

**A. Key points**
1. Daily Nifty chart. Identify two consecutive opposite-colour candles; mark their combined high and low (range).
2. Short: within the next 3 candles, if any closes below the range low, short at that close.
3. Long: if a candle closes above the range high first, it is a long setup (no short).
4. Stop: daily close above range high (closing basis, not LTP). Target: 1:1 (distance entry to range high), also on closing basis.
5. Only one active trade; new setups ignored while a trade is open.
6. Examples: 27 & 30 Jun 2025 range, entry 2 Jul at 25,453, SL ~216-222 pts, target hit 11 Jul; 14 & 15 Jul range, entry 18 Jul at 24,968, target 28 Jul; 29 & 30 Jul range, entry 1 Aug at 24,565, SL 339 pts, stopped 19 Aug.
7. Rationale for close-basis exits: fake intraday spikes (24 Jul touched range high but did not close above).
8. Backtest: 1.3 years, 19 trades, 7 stop-losses (12 wins = 63%; speaker says 'over 50%').
9. Open ideas: test 1:2 RR, or LTP-based exits instead of close.

**B. Rules**
1. **Rule:** Nifty daily 2-candle range break: after two opposite-colour daily candles, short on daily close below range low within next 3 candles (long on close above high); SL = close beyond opposite range side; target 1:1 on close; one trade at a time
   - Type: swing
   - Market: Nifty (index/futures)
   - Timeframe: daily
   - Entry: close beyond range within 3 candles after the 2-candle pair
   - Stop: daily close beyond opposite side of range
   - Exit: 1:1 (entry to opposite range edge), on daily close
   - Conditions: if opposite side breaks first, that direction only; no new trade while one active
   - Data needed: Nifty daily OHLC
   - Testable: yes
   - Claim: 19 trades / 1.3 yrs, 7 SL (63% win)
   - Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment:** Fully mechanical and the closing-basis SL/target is a useful detail. Weakness: 19 trades is far too small a sample; 1:1 RR with close-based exits means losses can exceed 1R (gap past level). Same two-candle idea as Video 5 on a higher timeframe, which makes a nice cross-test.

---

## 1. Top 10 most promising rules
1. V12 Expiry-day 1x3 ratio spread (9:25-9:30, short at ATM/3, -1% stop): fully mechanical with time, strike and stop, easy to backtest on tick option data.
2. V6 Nifty monthly double ratio spread with 4%/4% bracket: clear entry date, delta and strike rule, fixed exits; good monthly-income candidate.
3. V15 Nifty daily 2-candle range break with close-basis SL and 1:1: simple, low-frequency, end-of-day only; needs longer backtest than 19 trades.
4. V8 15-min BB+VWAP breakout with 1-ATR and VWAP split exit: complete entry/exit logic; only parameters missing.
5. V10 Prior-day-high rejection short with 10 EMA/VWAP and 50% gap filter: specific context filter plus mechanical trigger.
6. V11 VWAP+10 EMA engulfing pullback with 0.5% VWAP-distance cap: distinctive risk filter that is easy to code.
7. V5 Two-candle open=close junction break within 2-3 candles: mechanical; test on Indian index futures (where gaps make the open=close filter meaningful) as well as crypto.
8. V7 COI-PCR over ATM+-5 strikes plus breadth agreement filter: good directional filter to layer on other intraday rules.
9. V1 BE at +1R, 50% at 80% of target, SL to +1R: management overlay to test against any of the above entries.
10. V2 Triple EMA 30/50/100 squeeze-then-fan: trend-start filter for swing, needs a numeric 'bunched' definition.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_05,PgRZw4omcC8,How to Use Trailing Stoploss and Partial Booking Like a Pro Trader?,"Move SL to breakeven at +1R, then at ~80% of target book 50% and trail SL on rest to +1R; hold rest for full target",swing,crypto futures (any),30-minute (example),price breakout (setup details not given),initial SL = 1R below entry (example 10% of price: 100 to 90),"+1R (110): SL to entry; at 0.8 of target distance (120): sell 50%, SL on rest to 110; rest exits at target 125 or trailed SL",initial target 2.5R (example),OHLC 30-min data; entry signals from any base strategy,yes,reduces full-SL losses after near-target reversals,high
Packet_2026-12-05_05,RZwJhb4wnLc,The Easiest Swing Trading Strategy Revealed! Triple EMA Strategy! Priyank Sharma,"Triple EMA squeeze-expansion: after 30/50/100 EMAs bunch and 30 EMA crosses both ways, enter long when EMAs align 30>50>100 with a swing-high break; buy at 30 EMA pullback, add at 50 EMA",swing,Indian stocks / any,"daily, 3H(?), 1H",buy at pullback to 30 EMA after alignment + structure break; add at 50 EMA,daily close below 100 EMA (ignore immediate fake-out that recloses above),number not given,EMAs bunched beforehand (sideways/correction); 30 EMA crossed both ways; HH/structure shift; avoid sideways,"OHLC, EMA 30/50/100, swing-high detection",partly,works best in trends; lower win rate in sideways,medium
Packet_2026-12-05_05,RZwJhb4wnLc,The Easiest Swing Trading Strategy Revealed! Triple EMA Strategy! Priyank Sharma,"Short mirror of triple EMA: align 30<50<100 after squeeze, sell pullback to 30 EMA, add at 50 EMA, stop above 100 EMA on close",swing,Indian stocks / any,"daily, 3H(?), 1H",sell at pullback to 30 EMA; add at 50 EMA,close above 100 EMA,number not given,mirror of long conditions (implied by 'up or down trend'),"OHLC, EMA 30/50/100",partly,number not given,low
Packet_2026-12-05_05,RZwJhb4wnLc,The Easiest Swing Trading Strategy Revealed! Triple EMA Strategy! Priyank Sharma,Intraday version of triple EMA 30/50/100,intraday,any,1-5 minute (max 15),same as swing rule,same as swing rule,number not given,same as swing rule,"intraday OHLC, EMAs",partly,number not given,low
Packet_2026-12-05_05,SqSSXY3Wz78,'Central banks will continue to buy for the fourth consecutive year': Ing on gold,Macro: track monthly central-bank gold purchases vs 2025 average of ~27 t/month as a gold demand gauge,macro,gold,monthly,number not given,number not given,number not given,rising CB buying assumed supportive of gold,"WGC / IMF central bank gold data, gold price",partly,CB buying continues for 4th straight year (ING),low
Packet_2026-12-05_05,Tfh_ik34x5w,India's Semiconductor BOOM: 3 Semiconductor Stocks to Watch in 2025,Prefer semiconductor-linked companies with approved ISM 50% (plus state) capex subsidy; avoid paying far above 3-yr median PE,investing,Indian equities (semis theme),multi-year,buy approved-subsidy beneficiaries when valuation not far above 3-yr median PE/EV-EBITDA,number not given,number not given,approved under ISM; 28nm or lower; govt share of capex >=50%,"ISM approval list, project cost breakdown, PE / EV/EBITDA history",partly,subsidised companies get better margins,medium
Packet_2026-12-05_05,Tfh_ik34x5w,India's Semiconductor BOOM: 3 Semiconductor Stocks to Watch in 2025,Valuation stretch flag: current PE / EV-EBITDA vs 3-year median (e.g. CG Power PE >100 vs median 67) signals premium for future business,investing,Indian equities,multi-year,number not given,number not given,number not given,ratio of current to 3-yr median multiple,"PE, EV/EBITDA, P/S history",yes,high premium = higher valuation risk,medium
Packet_2026-12-05_05,Tfh_ik34x5w,India's Semiconductor BOOM: 3 Semiconductor Stocks to Watch in 2025,"QIP issue price as psychological support level (Kaynes QIP Rs 5,825)",positional,Indian equities,daily,number not given,number not given,number not given,price approaching recent QIP price,"QIP prices, daily OHLC",yes,QIP price acts as support (speaker unsure),low
Packet_2026-12-05_05,UeV17V0YldM,Simple Scalping Trading Strategy : 4 Trades in a Day | Trading For Beginners | Trading Strategies,Two-candle open=close continuation: first candle colour sets direction; trade break of the junction level within 2-3 candles,intraday,crypto (BTC/ETH implied),15-minute,"after candle closes beyond junction level (red->green: below; green->red: above), enter next candle",just beyond the breakout candle extreme,fixed 1:2 RR,2nd candle open ~= 1st candle close; breakout within 2-3 candles; time 08:00-24:00 IST; no prior big move; skip huge breakout candle,15-min OHLC with exact opens/closes,yes,profitable at 35-37% win rate with 1:2,high
Packet_2026-12-05_05,_n0N-o_AACs,Option Selling की Zero Stress Powerful Strategy,"Nifty monthly double ratio spread: buy 1x call and 1x put at ~0.25+ delta, sell 2x each side at first strike with premium > half the bought premium; exit at +4% or -4% of capital else expiry",options,Nifty index options,"monthly expiry, deploy ~1st of month",1st trading day/first Monday of month: long 1x ~0.26 delta call & put; short 2x calls & puts at premium just > 50% of long premium,total loss = 4% of capital (Rs 1.6L per set),"total profit = 4% of capital, else hold to expiry; no adjustments",monthly expiry only; round strikes; liquid strikes,"Nifty option chain with greeks (delta), historical option prices, margin",yes,75-82% POP; ~25% per year; 8-9 winning months of 12,high
Packet_2026-12-05_05,_n0N-o_AACs,Option Selling की Zero Stress Powerful Strategy,"Wider variant: ~0.22 delta longs, shorts at ~half premium, take profit ~6%",options,Nifty index options,monthly expiry,long 1x ~0.22 delta call & put; short 2x at ~half premium (liquid),4% of capital (implied same rule),~6% profit or expiry,margin ~1.5L,"option chain, greeks",yes,max profit ~18%; POP ~80%; range ~8-10% each side,medium
Packet_2026-12-05_05,_nsWwFiQwxc,Intraday Nifty option trading plan? | PCR+VWAP+Data से Call Put कैसे Decide करें? |Nitin Murarka,"Nifty intraday direction filter: trade calls only when COI-PCR (ATM+-5 strikes) bullish, top-10 stocks green, A/D positive, banks/IT/O&G/auto strong; puts on the mirror; no trade if mixed",options,Nifty weekly options,intraday,after all 4 filters agree; entry method (breakout/retrace/VWAP) details not given,number not given,50% booking then trail; numbers not given,PCR <0.70-0.75 = bearish; bullish threshold not given; mixed = no trade,"option-chain COI by strike intraday, top-10 constituent prices, NSE A/D, sector indices",partly,80% directional accuracy (also stated 60-70%),medium
Packet_2026-12-05_05,_nsWwFiQwxc,Intraday Nifty option trading plan? | PCR+VWAP+Data से Call Put कैसे Decide करें? |Nitin Murarka,Most-active options tilt: focus on the side (calls/puts) whose most-active contracts are rising in price,options,Nifty options,intraday,number not given,number not given,number not given,most-active list from NSE,NSE most-active contracts with price change,partly,number not given,medium
Packet_2026-12-05_05,_nsWwFiQwxc,Intraday Nifty option trading plan? | PCR+VWAP+Data से Call Put कैसे Decide करें? |Nitin Murarka,Strike selection: ATM or slightly ITM by default; OTM only when trend very clear; never far OTM; VIX regime <15 / 15-20 / >20 guides choice,options,Nifty options,intraday,number not given,number not given,number not given,"VIX <15 calm, 15-20 uncertain (higher band cut)","India VIX, option chain volume",partly,number not given,low
Packet_2026-12-05_05,a5WvINYRZvQ,"Simple Intraday Trading Setup Using Bollinger Bands, VWAP & ATR | Bharat Jhunjhunwala","15-min BB+VWAP breakout: enter on close above upper BB and above VWAP (short mirror); 2 lots, lot1 target +1 ATR, lot2 exit on close back below VWAP",intraday,Nifty (index/futures),15-minute,at close of candle closing above upper BB and VWAP (below lower BB and VWAP for short),"below signal candle if large, else below previous candle",lot1: entry +/- 1x ATR at entry; lot2: 15-min close back across VWAP,"BB params not given (assume 20,2 to test); ATR period not given (assume 14)","15-min OHLCV, VWAP, BB, ATR",yes,number not given,high
Packet_2026-12-05_05,avfljXeIZus,Central Bank Gold Buying Expected to Increase According to Goldman Sachs.,"Macro: rising 12-month MA of central bank gold purchases (Goldman estimate 29 t to 50 t) as bullish gold signal; 4,500 as gold support",macro,gold,monthly / daily,number not given,number not given,number not given,"Goldman revised CB purchase estimate; gold above 4,500","Goldman CB purchase estimate, WGC data, gold daily price",partly,CB buying expected to increase,low
Packet_2026-12-05_05,avfljXeIZus,Central Bank Gold Buying Expected to Increase According to Goldman Sachs.,Rising 10-year JGB yield (toward 3%) as a global-yield risk watch,macro,bonds / global,monthly,number not given,number not given,number not given,JGB 10Y approaching 3%,JGB 10Y yield,partly,number not given,low
Packet_2026-12-05_05,eOEYYTrlEG0,10 EMA/VWAP Strategy Exposed | Intraday Stock Trading | Mukul Choudhary,"5-min 10EMA/VWAP short: after prior-day rally, gap-up rejection near previous day high; short on close below 10 EMA (or 10 EMA cross below VWAP); SL above breaking candle; target prev-day VWAP/low or 1:2-1:3; trail 10 EMA",intraday,Indian cash stocks,5-minute,close below 10 EMA (or EMA crossing below VWAP) after rejection near previous day high,above the candle that broke VWAP/10 EMA (typ. 1-2.5%),"prev day VWAP/low, big candle low, or 1:1/1:2/1:3; trail on close above 10 EMA",prior-day rally; open not below 50% of prior rally; day volume >4 lakh; avoid doji/huge candles; max 2-3 trades/day,"5-min OHLCV, VWAP, prev-day H/L/VWAP",yes,>70% accuracy at 2-3 trades/day; ~55% if more,high
Packet_2026-12-05_05,eOEYYTrlEG0,10 EMA/VWAP Strategy Exposed | Intraday Stock Trading | Mukul Choudhary,Long mirror: 10 EMA crosses above VWAP / close above 10 EMA after failure near previous day low; SL below breaking candle,intraday,Indian cash stocks,5-minute,close above 10 EMA after prev-day-low failure,below candle that broke EMA up,prev day high/VWAP or 1:2-1:3; trail 10 EMA,prior-day fall; volume >4 lakh,"5-min OHLCV, VWAP",yes,number not given,medium
Packet_2026-12-05_05,eOEYYTrlEG0,10 EMA/VWAP Strategy Exposed | Intraday Stock Trading | Mukul Choudhary,"Gap filter: if stock opens below 50% retracement of previous day's rally, skip the setup",intraday,Indian cash stocks,daily/5-min,number not given,number not given,number not given,open vs 50% of prior rally,"daily OHLC, open price",yes,number not given,medium
Packet_2026-12-05_05,gxHZMqLPqEc,Intraday Stock Trading Using VWAP & Moving Averages | Ft. Mukul Choudhary,5-min VWAP + 10 EMA pullback with engulfing: short below VWAP on touch of 10 EMA with bearish engulfing (long mirror above VWAP with HH/HL); SL above VWAP if within 0.5%,intraday,Indian cash stocks,5-minute,"engulfing candle at 10 EMA touch, in direction of VWAP side",above VWAP (long: below VWAP) if <=0.5% away; else bar SL with 50% qty or skip,1:2 then 1:3 (scale),volume >3 lakh; price >Rs 200; must touch 10 EMA; no lower-high (longs); sector aligned for full qty,"5-min OHLCV, VWAP, EMA10, sector index",yes,number not given,high
Packet_2026-12-05_05,gxHZMqLPqEc,Intraday Stock Trading Using VWAP & Moving Averages | Ft. Mukul Choudhary,Position sizing by setup grade: full qty when trend structure + sector agree; 50% when one filter fails,intraday,Indian cash stocks,5-minute,number not given,number not given,number not given,"HH/HL structure, sector colour","sector indices, swing structure",partly,logging graded trades improves results,medium
Packet_2026-12-05_05,iorriHcOpdU,"1% Risk, 5x Reward? 🤯 Ratio Spread se Expiry Day Income | Live Demo (Nifty/Sensex) | Theta Gainers","Expiry-day 1x3 ratio spread: 9:25-9:30 buy 1 ATM CE + 1 ATM PE, sell 3 lots each side at strike with premium ~ATM/3 (slightly cheaper), exit at -1% of margin else hold to 3:27 PM",options,Sensex / Nifty weekly options,expiry day intraday,9:25-9:30 AM expiry day,total loss = 1% of margin,3:27 PM if stop not hit (profit typically ~1% of margin),expiry day only; optional far-OTM Rs 5-6 hedges for margin,"1-min option chain data on expiry days, margin calc",yes,7 of 8 expiries profitable; ~1%/expiry; expiry moves rarely >1.5%,high
Packet_2026-12-05_05,iorriHcOpdU,"1% Risk, 5x Reward? 🤯 Ratio Spread se Expiry Day Income | Live Demo (Nifty/Sensex) | Theta Gainers",Expiry-day range claim: index open-to-close move rarely exceeds 1.5% on expiry day,other,Sensex / Nifty,expiry day,number not given,number not given,number not given,expiry days only,daily OHLC on expiry dates,yes,rare >1.5% moves,high
Packet_2026-12-05_05,jvzd7UPlb5Y,Best Intraday Trading Strategy!🚀 || Sniper Headshot Entry,"Two-step pullback entry in uptrend: E1 at support zone, E2 on green-candle breakout after retest; SL below 50% of the candle body with buffer",intraday,any (gold mentioned),5 or 15 minute (1 min risky),E1 at zone; E2 on bullish breakout candle after retest,below 50% of body + small buffer,number not given,HH/HL trend; red candle at zone = wait,"OHLC, zone definition",partly,RR ~1:4,low
Packet_2026-12-05_05,kAF642I922g,VWAP + Price Action: The Intraday Setup That Works!,"Intraday 5-7 candle range breakout near VWAP: trade breakout/breakdown, SL beyond opposite side of range, target 1:2-1:3; no new trades after 2 PM",intraday,Indian stocks / index,intraday (TF number not given),candle breaks range of 5-7 candles,range high (short) / range low (long),1:2 or 1:3,before 2:00 PM; best 11-12 AM,"intraday OHLCV, VWAP",yes,number not given,medium
Packet_2026-12-05_05,kAF642I922g,VWAP + Price Action: The Intraday Setup That Works!,Previous day 2:00-3:30 PM range break: trade today's break of yesterday's last-90-min range,intraday,Indian stocks / index,intraday,break of prior day 2:00-3:30 PM range,other side of range,1:1 to 1:2,range formed late session,intraday OHLC,yes,number not given,medium
Packet_2026-12-05_05,kAF642I922g,VWAP + Price Action: The Intraday Setup That Works!,"Pullback continuation: after pullback, enter on close above first green candle's high, SL below that candle",intraday,Indian stocks / index,intraday,close above first green candle after pullback,below that candle,number not given,trend direction,intraday OHLC,partly,number not given,low
Packet_2026-12-05_05,m9gI2FKrGEw,Nifty Swing Trading Strategy || 1.3 Yrs Backtested || 19 Trades,"Nifty daily 2-candle range break: after two opposite-colour daily candles, short on daily close below range low within next 3 candles (long on close above high); SL = close beyond opposite range side; target 1:1 on close; one trade at a time",swing,Nifty (index/futures),daily,close beyond range within 3 candles after the 2-candle pair,daily close beyond opposite side of range,"1:1 (entry to opposite range edge), on daily close","if opposite side breaks first, that direction only; no new trade while one active",Nifty daily OHLC,yes,"19 trades / 1.3 yrs, 7 SL (63% win)",high
```

ALL VIDEOS DONE: 15
