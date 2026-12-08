# Packet_2026-12-06_12 — Answer

Note: all 8 inputs are FILTERED TRANSCRIPTS (no Gemini notes). Stock names were often cut out by the filter; where a rule refers to an unnamed stock, it says "stock name not given". Numbers that look wrong are written as heard + "(transcript may be wrong)".

---

### Video 1: तेल और गैस की सप्लाई संकट से लुढ़का Market! | कहाँ जाकर रुकेंगे Nifty और Bank Nifty? | Market Movers With RMoney | kIsudWMKFSI
Useful: PARTLY (daily market commentary; a few levels and MA/volume setups, most stock names filtered out)

**A. Key points**
1. Global cues: US futures and Europe slightly negative early; Asian markets weak; Indian market fell the most.
2. FII flow turned slightly positive for the day, but FIIs have been selling at every level and that trend continues.
3. Bank Nifty structure: "lower highs, higher lows" as heard (transcript may be wrong; context suggests lower highs, lower lows = downtrend). RSI about 30, so a bounce is possible (speaker says stay alert).
4. Bank Nifty next-day supports: 56,530 (100 DMA, "immediate support") and 56,000 (July lows). Resistance about 57,100 ("5 7100" as heard). Price below "5700" acts as resistance next day (likely 57,000; transcript may be wrong).
5. A level of 9,350 (previous swing high from July) was breached today (instrument not clear, possibly crude oil MCX; transcript may be wrong). Crude going for a new high; Brent about $99.
6. An unnamed stock up about 2.5%, at an all-time high; a breakout above highs set in Dec 2024 → likely to stay strong "in the next few days".
7. Another unnamed stock: bounced from 100 and 200 DMA in July; similar formation now with high volume today; consolidation of about 1 year; hurdle 5,200; above 5,200 target is ATH about 5,700. Entry: wait for a pullback.
8. Another unnamed stock fell 10.6% today; it had been holding above 200 DMA, now below 200 DMA and other MAs → avoid.
9. HDFC Bank: trend weak; a long-futures holder should hedge by buying a put or writing a call; avoid the counter for now.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V1-R1 | Bank Nifty bounce zone at 100 DMA (56,530) then July low (56,000); resistance 57,100 | intraday/swing | Bank Nifty | Daily | Long near 56,530 / 56,000 on bounce | number not given | Near 57,100 resistance | Downtrend, RSI ~30 | Bank Nifty daily OHLC, 100 DMA | partly | Supports likely to give a bounce next day | medium |
| V1-R2 | Downtrend + daily RSI ~30 = caution on fresh shorts, bounce risk | other | Bank Nifty | Daily | n/a (filter) | n/a | n/a | RSI(period not given) ≈30 | Daily OHLC, RSI | yes | Bounce likely near RSI 30 | medium |
| V1-R3 | Price breaks above a multi-month high (here Dec 2024 high) → bullish for next few days | swing | Stocks (name not given) | Daily | Close above old high | number not given | number not given | Up ~2.5% on day at ATH | Daily OHLC | yes | Stays bullish next few days | low |
| V1-R4 | Stock in ~1-year range, bounce from 100/200 DMA with volume spike; buy pullback, breakout above range top (5,200) targets ATH (~5,700) | swing/positional | Stocks (name not given) | Daily | On pullback after MA bounce; confirm above 5,200 | number not given | ATH ~5,700 | Volume above normal (multiple not given); repeat of earlier MA bounce | Daily OHLC, volume, 100/200 DMA | partly | Momentum building | medium |
| V1-R5 | Stock that loses 200 DMA and other MAs after a ~10% one-day fall → avoid | other | Stocks | Daily | n/a (avoid filter) | n/a | n/a | One-day drop 10.6%, close below 200 DMA | Daily OHLC, 200 DMA | yes | Trend broken | medium |
| V1-R6 | Long stock futures in weak trend → hedge with bought put or sold call | futures/options | Stock F&O (HDFC Bank) | Positional | When trend turns weak | n/a | number not given | "Trend weak" (definition not given) | F&O prices | no | none | low |

**C. Forecasts to track**
- Bank Nifty support 56,500 / 56,000, resistance ~57,100, for the next session (video date not given; packet date 2026-12-06).
- Unnamed stock: above 5,200 → ~5,700 (time frame not given).
- Brent crude about $99, heading to new highs (time frame not given).

**D. Comment**
Mostly level-reading. The 100 DMA + July-low support stack and "MA bounce + volume + year-long base" idea are testable. Weakness: stock names filtered out, and "trend weak" / "next few days" are not defined.

---

### Video 2: How to Build a Trading Strategy Using Claude AI (Step-by-Step) | Trading with Groww | mYIgtixNPBk
Useful: PARTLY (mostly a tool tutorial, but contains a fully specified EMA-cross options backtest with stats)

**A. Key points**
1. Tool setup (Claude app, Python + Flask, Groww API, TOTP login, static IP) — tutorial, not a trading rule.
2. Strategy: 9 EMA crosses above 21 EMA → bullish; cross below → exit and go bearish. Act on candle close only.
3. Timeframe tested as a variable: 5, 15, 30 min.
4. Entry only after a set time; result says enter at 9:30 or later.
5. Hard square-off at 3:00 PM if no opposite cross (reason given: institutions come in after 3 PM). Example exit shown "at 3:30 close" (transcript may be wrong; likely the candle closing at 3:00).
6. Instrument variants: buy ATM, buy deep ITM, or sell the opposite ATM option. Best: 15-minute timeframe, ATM option selling.
7. Friction: slippage 0.5% of premium, plus charges. Deep ITM has higher costs due to STT on high-value sell.
8. Backtest: 1-min historical data, from 3 Sep 2024, about 2 years 2 months. CLAIM: win rate 50.79%, expectancy ₹139 gross per trade.
9. Weakness noted by speaker: whipsaws in mean-reverting markets → repeated stop-outs.
10. Example: entry Nifty 25,282, hard exit 25,299, sold 25,300 PE (ATM) on bullish signal.
11. Data caveat: brokers often don't give historical expired options, or only a few strikes.
12. Guest's own style: mostly delta-neutral; positional one-side mean reversion after a big up-move (size not given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V2-R1 | 9/21 EMA crossover on Nifty, 15-min, sell ATM option opposite to signal (bull → sell ATM PE; bear → sell ATM CE) | options/intraday | Nifty | 15-min (also 5/30) | Candle close after 9 EMA crosses 21 EMA, at/after 9:30 | Opposite crossover (no fixed SL given) | Opposite cross or hard exit 3:00 PM | Slippage 0.5% of premium + charges | 1-min Nifty + expired option chain data | yes | Win rate 50.79%, expectancy ₹139/trade gross, ~2y2m from 3 Sep 2024 | high |
| V2-R2 | Same signal, buy ATM or deep ITM option instead of selling | options/intraday | Nifty | 5/15/30-min | Same | Opposite cross | Same | Deep ITM costs higher (STT) | Same | yes | Underperformed ATM selling (numbers not given) | medium |
| V2-R3 | No new entries before 9:30 | intraday filter | Nifty | Intraday | ≥9:30 | n/a | n/a | — | Intraday data | yes | Improves results (number not given) | high |
| V2-R4 | Avoid/skip EMA-cross trend system in mean-reverting/choppy regime | other | Nifty | Intraday | n/a | n/a | n/a | Regime filter not defined | — | partly | Whipsaws cause losses | low |

**C. Forecasts to track**
None.

**D. Comment**
Rare case of a fully specified rule with stated slippage and a test period. Weakness: expectancy is gross; no max drawdown, no trade count, no SL on a short option (gap risk), and backtest quality depends on expired-option data the speaker admits is patchy.

---

### Video 3: जब बड़े Player बड़ी Position ले — तभी Buy करो | RSI Recharge Swing System | BullTrack | nytF2fjpl7Q
Useful: YES

**A. Key points**
1. Idea: in an uptrend, buy the dip when short-term traders book profit and institutions add.
2. Filter 1: price above 200-day SMA (daily) consistently for the last 3 months.
3. Filter 2: higher-high / higher-low pattern; at least 10–15 candles between two higher highs; draw a parallel channel to confirm.
4. RSI(14) on daily, used as "recharge", not oversold. (Speaker says "below 20 is oversold" by convention — usually 30; transcript may be wrong.)
5. Setup: RSI falls from 55 to below 45, then turns up → entry at the turn. Safer: wait for RSI back above 45. One example uses "RSI back above 50".
6. Ideally RSI stays above 40. If RSI breaks 40 but price holds 200 SMA and RSI recovers above 45 → still valid. If 200 SMA breaks in the fall → avoid. RSI below 40 = uptrend in danger.
7. Stop: 0.03% below the nearest swing low (as heard; very tight, likely 0.3% or 3%; transcript may be wrong).
8. Target: previous swing high. Take trade only if reward:risk > 1:1; skip if target small.
9. Book 50% at target; trail rest with 21 EMA. Full exit at channel top or on 200 SMA break.
10. Position size: risk ≤1% of capital; qty = (1% of capital) / SL points. Example: ₹1 lakh capital, 10-point SL → max 100 qty.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V3-R1 | RSI Recharge: uptrend stock, RSI(14) falls from ≥55 to <45 then turns up → buy | swing | Indian stocks | Daily | Day RSI turns up after dipping <45 (conservative: RSI crosses back >45) | 0.03% below nearest swing low (transcript may be wrong) | 50% at previous swing high; rest trail 21 EMA; full exit at channel top or 200 SMA break | Close >200 SMA for past 3 months; HH-HL with ≥10–15 bars between highs; R:R >1:1 | Daily OHLC, RSI14, SMA200, EMA21, swing points | yes | none (no win rate given) | high |
| V3-R2 | Invalidate if RSI <40 AND price breaks 200 SMA; allow if RSI <40 but 200 SMA holds and RSI recovers >45 | swing filter | Indian stocks | Daily | as above | as above | as above | — | Daily RSI14, SMA200 | yes | RSI <40 usually ends uptrend | high |
| V3-R3 | Risk ≤1% of capital per trade; qty = 1% capital / SL distance | other (sizing) | Any | Any | — | — | — | — | Capital, SL | yes | none | high |

**C. Forecasts to track**
None.

**D. Comment**
Clean, mechanical pullback system; the 55→45→up RSI band is a useful twist on standard RSI. Weakness: "consistently above 200 SMA" and swing points need exact definitions to code, and the 0.03% stop is almost surely a misread.

---

### Video 4: LOW RISK INTRADAY SETUP FOR NIFTY & SENSEX | OPTION SELLING STRATEGY | StockShodh | q7-px8-1lk4
Useful: YES

**A. Key points**
1. "9:40 rule": let OI and VWAP build for 25 minutes after open, read signal at 9:40, enter at 9:40, no adjustments, square off at 15:20.
2. OI signal: sum OI of 3 strikes for calls and for puts (which 3 strikes: number not given, likely ATM ±1). Call OI > put OI → bearish; put OI > call OI → bullish (follow the sellers).
3. VWAP signal: 5-min Nifty candle that closes at 9:40 — close below VWAP = bearish, above = bullish. On TradingView candles are labelled by open time ("take the 945 candle" as heard; the candle closing at 9:40 opens at 9:35, transcript may be wrong).
4. Decision: both bearish → sell ATM call; both bullish → sell ATM put; signals conflict → sell ATM straddle.
5. Hedge (for margin): buy OTM option 700 points away on Nifty, 2,000 points away on Sensex. Margin about ₹1.09 lakh, under ₹1.2 lakh even on expiry day.
6. Stop on single-leg: 1.7x premium (= premium + 70%). Example: premium 48.8, 70% = 34.16, SL trigger ≈ 82.96.
7. Straddle: 1.5x SL on each leg independently (later also said "50%" = same). Example hedge bought at ₹7.
8. Exit 15:20 (or 15:25 if only intraday orders).
9. Trade only 1 DTE and 0 DTE (Nifty and Sensex). No trade on Friday.
10. Claim: theta decay is fastest in these two sessions.
11. Examples: 8 Sep 2026 (Tue): call OI 2.9cr/1.4cr/1.6cr vs put 1.5cr/1.2cr/1.2cr + close below VWAP → sold ATM call, went to zero by 15:25. Earlier total: call 171 lakh vs put 1.32 crore. 21 Sep 2026: put OI larger (1.2cr/1.2cr/~1cr vs call 1cr/59L/64L as heard) → sold ATM put. Sensex straddle day: call 19.3L/15.4L/23.6L vs put 15.8L/22L/9L with VWAP bullish → straddle.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V4-R1 | 9:40 OI+VWAP option sell: both bearish → sell ATM CE; both bullish → sell ATM PE | options/intraday | Nifty, Sensex | 5-min | 9:40 | 1.7x sold premium | 15:20 square-off | Call vs put OI sum of 3 strikes; 9:40 5-min close vs VWAP; only 0/1 DTE; no Friday; buy hedge 700 pts (Nifty) / 2,000 pts (Sensex) OTM | Intraday option chain OI at 9:40, 5-min index candles, VWAP, option premiums | yes | "Very good accuracy" (number not given) | high |
| V4-R2 | If OI bias and VWAP bias conflict → sell ATM straddle with hedges both sides | options/intraday | Nifty, Sensex | 5-min | 9:40 | 1.5x premium each leg, independent | 15:20 | Same DTE/Friday filter | Same | yes | none | high |
| V4-R3 | Option selling only on 0 DTE and 1 DTE; skip Fridays | options filter | Nifty, Sensex | Intraday | — | — | — | — | Expiry calendar | yes | Theta fastest on these days | high |

**C. Forecasts to track**
None.

**D. Comment**
Fully mechanical and cheap to backtest with historical intraday OI. Weakness: "OI sum of 3 strikes" ignores OI change (fresh writing vs old OI), 3 strikes not exactly defined, and the 9:40 candle-labelling confusion must be fixed before coding.

---

### Video 5: सिर्फ 15 Minute में Screener का Tutorial सीख लो | The Investors era | qgrJL2O943Y
Useful: PARTLY (tool tutorial; two numeric filters and one buy-zone idea)

**A. Key points**
1. Screener.in pre-built screens: capacity expansion, debt reduction, companies making new highs.
2. Custom query: ROCE > 20%, Debt-to-equity < 0.5 (plus market cap filter, value not given) → 94 stocks (on date of video).
3. Add 50 DMA and 200 DMA; if a stock has historically come back to its 200 DMA several times, a future pullback to 200 DMA may be a buying chance.
4. Sales growth over 5 years mentioned as a filter (number not given).
5. CLAIM: every future multibagger passes through this kind of screener (not testable as stated).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V5-R1 | Quality screen: ROCE >20% and D/E <0.5 | investing | Indian stocks | Annual fundamentals | Buy from screen (timing not given) | number not given | number not given | Market cap filter (value not given) | Fundamentals (ROCE, D/E) | yes | Multibaggers come from such screens | medium |
| V5-R2 | For screened stocks that have repeatedly respected 200 DMA, buy on pullback to 200 DMA | investing/positional | Indian stocks | Daily | Touch of 200 DMA | number not given | number not given | Past touches ("multiple times", number not given) | Daily OHLC, 200 DMA | partly | none | low |

**C. Forecasts to track**
None.

**D. Comment**
Basic quality screen, nothing new. Weakness: survivorship-style claim ("every multibagger passes this"), no exit or valuation filter.

---

### Video 6: Feroze Azeez Shares His Top Sectoral Bets For Next 5 Years | NDTV Profit | rprjF7X8-zA
Useful: YES (one strong contrarian positioning rule + sector calls)

**A. Key points**
1. FII index futures positioning: 91% short at one point in the past year; above 80% one-sided (short) for 14 straight months, never seen since daily tracking from 2021.
2. CLAIM: whenever FII long or short % in index futures crosses 80%, the position reverses within 3 months.
3. GDP growth forecast raised to 7% from 6.5%; Apr–Jun quarter growth already 7.8%.
4. News shows up in price over 10 days, 2 days, expiry, weekly or monthly horizons.
5. Some banks trade 2 standard deviations below their 10-year median valuation (PE, PEG, P/B). BFSI is 31% of Nifty.
6. View (posed as question, implied yes): Nifty Bank to outperform Nifty by 3–5% a year over next 3 years.
7. His negative FMCG call on 30 July → Nifty FMCG underperformed Nifty by ~8% (8–9%) since. Now changes view: FMCG underperformance phase is over (6–12 month view); volumes and margins held up better than feared.
8. Oil & gas outperformed in the last 10–15 days.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V6-R1 | When FII index-futures long% or short% crosses 80%, position for a reversal within 3 months (contrarian to FII side) | macro/positional | Nifty | Daily data, 3-month horizon | Day FII long or short % >80% | number not given | Within 3 months / when FII % drops back (level not given) | — | NSE participant-wise OI (FII index futures long/short) since 2021 | yes | Reversal within 3 months every time | high |
| V6-R2 | Buy banks trading ≥2 sigma below 10-year median PE/PEG/PB | investing | Indian banks | Multi-year | Valuation ≤ median − 2σ | number not given | number not given | — | 10y valuation history | yes | Nifty Bank beats Nifty by 3–5%/yr for 3 yrs | medium |
| V6-R3 | Sector rotation: after ~8–9% relative underperformance vs Nifty with resilient volumes/margins, turn from negative to positive on sector | investing/macro | Nifty sectors (FMCG) | 6–12 months | After ~8–9% relative underperformance | number not given | number not given | Earnings volume/margin not deteriorating | Sector index vs Nifty, sector earnings | partly | Underperformance phase over | medium |

**C. Forecasts to track**
- FII index futures net short (>80%) to reverse within 3 months (from interview date; date not given).
- Nifty Bank to outperform Nifty by 3–5% per year for next 3 years.
- Nifty FMCG underperformance vs Nifty over, 6–12 month view (from interview date).
- India GDP growth ~7% for the year (previous 6.5%).

**D. Comment**
The 80% FII positioning extreme rule is specific and easy to test with free NSE data. Weakness: "reverses within 3 months" does not say how far or what Nifty does; the 14-month streak itself shows the signal can stay wrong for a long time.

---

### Video 7: How to find Multibagger Stocks Using Screener | stock screener | Value Investing | Investors way | sQobBH5maXQ
Useful: YES (GARP screen with numbers; broker/MTF promo excluded)

**A. Key points**
1. Target: growth at reasonable price — companies growing 20–40% a year but not priced at 60–80 PE, or with growth the market hasn't priced in.
2. Debt filter: debt-to-equity about ".4" as heard (likely <0.4; garbled text about ₹10 lakh; transcript may be wrong).
3. Pledged promoter holding ≤20% (example: Asian Paints promoter pledge 9.21% given as acceptable).
4. Promoter holding ≥35%.
5. PEG ratio as key filter (threshold number not given).
6. PE allowed up to 70 so high growers aren't missed.
7. ROCE ≥20%; growth filters (sales/profit growth thresholds: number not given).
8. Dividend yield ≥0 (i.e. not filtered).
9. Operating profit margin >10%.
10. Logic: PE 50 with 50% growth is cheaper than PE 25 with 10% growth. Example company: 3x since June 2022 while its PE fell below its June 2022 level.
11. Example result: ROCE 51%, ROE 43%, D/E 0.03; last quarter sales ₹104 cr, net profit ₹44 cr; TTM compounded profit growth 111% (company name not given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V7-R1 | GARP screen: PE ≤70, PEG (threshold not given), ROCE ≥20%, OPM >10%, D/E <0.4 (transcript may be wrong), promoter ≥35%, pledge ≤20% | investing | Indian stocks | Annual/TTM fundamentals | Buy from screen | number not given | number not given | Growth filters (number not given) | Fundamentals, shareholding, pledge data | partly | Finds multibaggers | medium |
| V7-R2 | Judge valuation by PE relative to growth (PEG), not PE alone | investing | Indian stocks | Multi-year | — | — | — | — | EPS growth, PE | yes | PE 50 + 50% growth beats PE 25 + 10% growth | high |

**C. Forecasts to track**
None.

**D. Comment**
Reasonable, mostly standard GARP filters; the key PEG cutoff is missing from the transcript. Weakness: example stocks are picked after the fact, and 111% TTM profit growth is often a one-off base effect.

---

### Video 8: Big Players' Secrets EXPOSED: Decode FII-DII Data for Trading Success | AbhishekXTrades | sU-SxJV4pHU
Useful: PARTLY (one testable data-reading idea; lots of self-promotion removed)

**A. Key points**
1. Example: 31 Oct (Thursday, Nifty expiry; year likely 2024) FII index options showed a big "green bar" of ₹6,983 cr. Next day (1 Nov, Muhurat trading) Nifty gapped up and closed ~100 points higher but futures closed negative; later the market fell 300–400 points.
2. Rule: a big FII index-options green bar is not a buy signal. It means a big move (momentum) is expected → option buying time; direction must be decoded (call buy, put buy, call short, put short).
3. Money in put buying or call shorting → bearish momentum expected.
4. ₹46,000 cr "came into" index options (date context not clear); money also came into Nifty Bank.
5. A red bar on expiry day (Wednesday, Bank Nifty expiry then) = profit booking, not loss/exit.
6. FII and DII cash data mostly offset each other; for F&O traders, index futures/options data matters more.
7. Range markets favour option selling; big FII option inflow signals end of range.
8. Client category: 11 lakh contracts net long (bullish); CLAIM: 93% of retail traders in loss.
9. Speaker shorted futures on Muhurat day based on this data.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V8-R1 | Large FII net index-options inflow (≥ ~₹7,000 cr in one day, as in example) → expect big move next sessions; switch from option selling to option buying | options | Nifty, Bank Nifty | 1–3 days | Next session after big FII options bar | number not given | number not given | Size threshold not given (example ₹6,983 cr); direction from call/put breakdown | NSE FII derivatives stats (index options, daily) | partly | Momentum follows big FII options bars | low |
| V8-R2 | Contrarian: when FII positioning (put long / call short) is bearish while clients are heavily net long (e.g. 11 lakh contracts), lean bearish | futures/options | Nifty | 1–5 days | After data shows divergence | number not given | number not given | — | NSE participant-wise OI | partly | Market falls against retail positioning | low |
| V8-R3 | Red FII options bar on expiry day = profit booking, ignore as bearish signal | other | Nifty, Bank Nifty | Expiry day | n/a | n/a | n/a | Expiry day only | FII derivatives stats, expiry calendar | partly | none | medium |

**C. Forecasts to track**
None with future date (examples are past, Oct–Nov 2024 likely).

**D. Comment**
Core idea (FII options turnover shows expected volatility, not direction) is sensible and testable versus next-day Nifty range. Weakness: one hand-picked example, "money came in" is vague (premium vs notional), no thresholds.

---

## 1. Top 10 most promising rules

1. **V6-R1 FII index futures >80% one-sided → reversal within 3 months** — clear threshold, free daily NSE data since 2021, easy to test.
2. **V4-R1 9:40 OI + VWAP directional option sell** — fully mechanical with time, strike, hedge, SL and exit defined.
3. **V3-R1 RSI Recharge pullback (55 → <45 → up, above 200 SMA 3 months)** — complete swing system with entry, stop, partial exit and trail.
4. **V2-R1 9/21 EMA cross, 15-min, ATM option sell, enter ≥9:30, exit 3 PM** — already backtested with slippage; claim (50.79% win, ₹139 expectancy) can be verified.
5. **V4-R2 Conflicting OI/VWAP → hedged ATM straddle, 1.5x SL per leg** — natural complement to V4-R1, tests the "no-direction" branch.
6. **V4-R3 Sell options only on 0/1 DTE, skip Fridays** — simple calendar filter that can be tested across any option-selling system.
7. **V3-R2 RSI <40 + 200 SMA break = invalidate uptrend** — useful exit/filter rule on its own for any swing system.
8. **V8-R1 Big FII index-options inflow → expect expansion, buy options** — tests volatility forecasting from FII data vs next-day range.
9. **V6-R2 Banks ≥2σ below 10-year median valuation** — mean-reversion value rule with a clear statistical threshold.
10. **V1-R4 Year-long base + 100/200 DMA bounce with volume, buy pullback, target ATH** — classic base-breakout setup, testable once volume multiple is fixed.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R1 Bank Nifty bounce at 100 DMA (56530) then July low (56000); resistance 57100",intraday/swing,Bank Nifty,Daily,"Long near 56530 / 56000 on bounce",number not given,Near 57100,"Downtrend, RSI ~30","Bank Nifty daily OHLC, 100 DMA",partly,Supports likely give next-day bounce,medium
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R2 Downtrend + daily RSI ~30 = caution on fresh shorts",other,Bank Nifty,Daily,n/a (filter),n/a,n/a,RSI ~30 (period not given),"Daily OHLC, RSI",yes,Bounce likely near RSI 30,medium
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R3 Break above multi-month high (Dec 2024 high) = bullish next few days",swing,Stocks (name not given),Daily,Close above old high,number not given,number not given,"Up ~2.5% on day, at ATH",Daily OHLC,yes,Stays bullish next few days,low
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R4 1-year base + 100/200 DMA bounce with volume; buy pullback; above 5200 target ATH ~5700",swing/positional,Stocks (name not given),Daily,"Pullback after MA bounce, confirm above 5200",number not given,ATH ~5700,"Volume spike (multiple not given), repeat of July MA bounce","Daily OHLC, volume, 100/200 DMA",partly,Momentum building,medium
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R5 Avoid stock that closes below 200 DMA and other MAs after ~10% one-day fall",other,Stocks,Daily,n/a (avoid),n/a,n/a,"One-day fall 10.6%, close below 200 DMA","Daily OHLC, 200 DMA",yes,Trend broken,medium
Packet_2026-12-06_12,kIsudWMKFSI,"Market Movers With RMoney - Oil/gas supply crisis, Nifty & Bank Nifty levels","V1-R6 Hedge long stock futures in weak trend by buying put or selling call",futures/options,Stock F&O (HDFC Bank),Positional,When trend weak,n/a,number not given,Trend weak (not defined),F&O prices,no,none,low
Packet_2026-12-06_12,mYIgtixNPBk,How to Build a Trading Strategy Using Claude AI (Step-by-Step),"V2-R1 Nifty 9/21 EMA cross on 15-min close; sell ATM option opposite to signal; enter >=9:30; exit opposite cross or 3:00 PM",options/intraday,Nifty,15-min (also 5/30),"Candle close after 9 EMA crosses 21 EMA, at/after 9:30",Opposite crossover (no fixed SL),"Opposite cross or hard exit 3:00 PM","Slippage 0.5% of premium + charges","1-min Nifty data, expired option chain",yes,"Win rate 50.79%, expectancy Rs 139/trade gross, backtest from 3 Sep 2024 (~2y2m)",high
Packet_2026-12-06_12,mYIgtixNPBk,How to Build a Trading Strategy Using Claude AI (Step-by-Step),"V2-R2 Same EMA signal but buy ATM or deep ITM option",options/intraday,Nifty,5/15/30-min,Same as V2-R1,Opposite cross,Opposite cross or 3:00 PM,Deep ITM higher costs (STT),Same as V2-R1,yes,Worse than ATM selling (numbers not given),medium
Packet_2026-12-06_12,mYIgtixNPBk,How to Build a Trading Strategy Using Claude AI (Step-by-Step),V2-R3 No new intraday entries before 9:30,intraday filter,Nifty,Intraday,>=9:30,n/a,n/a,none,Intraday data,yes,Improves results (number not given),high
Packet_2026-12-06_12,mYIgtixNPBk,How to Build a Trading Strategy Using Claude AI (Step-by-Step),V2-R4 Skip EMA-cross trend system in mean-reverting regime,other,Nifty,Intraday,n/a,n/a,n/a,Regime filter not defined,none,partly,Whipsaws cause losses,low
Packet_2026-12-06_12,nytF2fjpl7Q,"BullTrack - RSI Recharge Swing System","V3-R1 RSI Recharge: RSI14 falls from >=55 to <45 then turns up, buy",swing,Indian stocks,Daily,"Day RSI turns up after <45 (safer: RSI back >45)","0.03% below nearest swing low (transcript may be wrong)","50% at previous swing high; rest trail 21 EMA; full exit at channel top or 200 SMA break","Close >200 SMA for past 3 months; HH-HL with >=10-15 bars between highs; R:R >1:1","Daily OHLC, RSI14, SMA200, EMA21, swing points",yes,none,high
Packet_2026-12-06_12,nytF2fjpl7Q,"BullTrack - RSI Recharge Swing System","V3-R2 Invalidate if RSI <40 and 200 SMA breaks; allow if RSI <40 but 200 SMA holds and RSI recovers >45",swing filter,Indian stocks,Daily,as V3-R1,as V3-R1,as V3-R1,none,"Daily RSI14, SMA200",yes,RSI <40 usually ends uptrend,high
Packet_2026-12-06_12,nytF2fjpl7Q,"BullTrack - RSI Recharge Swing System","V3-R3 Risk <=1% of capital per trade; qty = 1% capital / SL points (Rs 1 lakh, 10-pt SL = 100 qty)",other (sizing),Any,Any,n/a,n/a,n/a,none,"Capital, SL",yes,none,high
Packet_2026-12-06_12,q7-px8-1lk4,LOW RISK INTRADAY SETUP FOR NIFTY & SENSEX | OPTION SELLING STRATEGY,"V4-R1 9:40 rule: call OI>put OI (sum 3 strikes) and 9:40 5-min close<VWAP = sell ATM CE; reverse = sell ATM PE",options/intraday,"Nifty, Sensex",5-min,9:40,1.7x sold premium,15:20 square-off,"Only 0/1 DTE; no Friday; hedge 700 pts OTM (Nifty) / 2000 pts (Sensex); no adjustments","Intraday option chain OI at 9:40, 5-min index candles, VWAP, premiums",yes,Very good accuracy (number not given),high
Packet_2026-12-06_12,q7-px8-1lk4,LOW RISK INTRADAY SETUP FOR NIFTY & SENSEX | OPTION SELLING STRATEGY,"V4-R2 OI and VWAP bias conflict = sell hedged ATM straddle",options/intraday,"Nifty, Sensex",5-min,9:40,1.5x premium each leg independent,15:20,Same DTE/Friday filter,Same as V4-R1,yes,none,high
Packet_2026-12-06_12,q7-px8-1lk4,LOW RISK INTRADAY SETUP FOR NIFTY & SENSEX | OPTION SELLING STRATEGY,"V4-R3 Sell options only on 0 DTE and 1 DTE; skip Fridays",options filter,"Nifty, Sensex",Intraday,n/a,n/a,n/a,none,Expiry calendar,yes,Theta decay fastest on these days,high
Packet_2026-12-06_12,qgrJL2O943Y,Screener tutorial in 15 minutes (The Investors era),"V5-R1 Quality screen: ROCE >20% and D/E <0.5",investing,Indian stocks,Annual fundamentals,Buy from screen (timing not given),number not given,number not given,Market cap filter (value not given),"ROCE, D/E",yes,Multibaggers come from such screens,medium
Packet_2026-12-06_12,qgrJL2O943Y,Screener tutorial in 15 minutes (The Investors era),"V5-R2 For screened stocks that repeatedly respected 200 DMA, buy pullback to 200 DMA",investing/positional,Indian stocks,Daily,Touch of 200 DMA,number not given,number not given,Past 200 DMA touches (count not given),"Daily OHLC, 200 DMA",partly,none,low
Packet_2026-12-06_12,rprjF7X8-zA,Feroze Azeez Shares His Top Sectoral Bets For Next 5 Years,"V6-R1 FII index futures long% or short% >80% = expect reversal within 3 months",macro/positional,Nifty,"Daily data, 3-month horizon",Day FII one-side % >80%,number not given,Within 3 months (level not given),"Was >80% short for 14 months, peak 91%",NSE participant-wise OI since 2021,yes,Reversal within 3 months every time,high
Packet_2026-12-06_12,rprjF7X8-zA,Feroze Azeez Shares His Top Sectoral Bets For Next 5 Years,"V6-R2 Buy banks >=2 sigma below 10-year median PE/PEG/PB",investing,Indian banks,Multi-year,Valuation <= median - 2 sigma,number not given,number not given,BFSI = 31% of Nifty,10-year valuation history,yes,Nifty Bank beats Nifty by 3-5%/yr for 3 years,medium
Packet_2026-12-06_12,rprjF7X8-zA,Feroze Azeez Shares His Top Sectoral Bets For Next 5 Years,"V6-R3 After ~8-9% sector underperformance vs Nifty with resilient volumes/margins, turn positive",investing/macro,Nifty sectors (FMCG),6-12 months,After ~8-9% relative underperformance,number not given,number not given,Volumes and margins not deteriorating,"Sector index vs Nifty, sector earnings",partly,FMCG underperformance phase over,medium
Packet_2026-12-06_12,sQobBH5maXQ,How to find Multibagger Stocks Using Screener | stock screener | Value Investing,"V7-R1 GARP screen: PE <=70, PEG (cutoff not given), ROCE >=20%, OPM >10%, D/E <0.4 (transcript may be wrong), promoter >=35%, pledge <=20%",investing,Indian stocks,Annual/TTM fundamentals,Buy from screen,number not given,number not given,Growth filters (number not given),"Fundamentals, shareholding, pledge data",partly,Finds multibaggers,medium
Packet_2026-12-06_12,sQobBH5maXQ,How to find Multibagger Stocks Using Screener | stock screener | Value Investing,"V7-R2 Value by PE relative to growth (PEG), not PE alone",investing,Indian stocks,Multi-year,n/a,n/a,n/a,none,"EPS growth, PE",yes,PE 50 + 50% growth cheaper than PE 25 + 10% growth,high
Packet_2026-12-06_12,sU-SxJV4pHU,Big Players' Secrets EXPOSED: Decode FII-DII Data for Trading Success,"V8-R1 Large FII net index-options inflow (example Rs 6983 cr) = expect big move; switch from option selling to buying",options,"Nifty, Bank Nifty",1-3 days,Next session after big FII options bar,number not given,number not given,"Threshold not given; direction from call/put long/short breakdown",NSE FII derivatives statistics (daily),partly,Momentum follows big FII options bars,low
Packet_2026-12-06_12,sU-SxJV4pHU,Big Players' Secrets EXPOSED: Decode FII-DII Data for Trading Success,"V8-R2 FII bearish options positioning while clients heavily net long (e.g. 11 lakh contracts) = lean bearish",futures/options,Nifty,1-5 days,After divergence in data,number not given,number not given,none,NSE participant-wise OI,partly,Market moves against retail; 93% retail in loss,low
Packet_2026-12-06_12,sU-SxJV4pHU,Big Players' Secrets EXPOSED: Decode FII-DII Data for Trading Success,"V8-R3 Red FII options bar on expiry day = profit booking, not bearish",other,"Nifty, Bank Nifty",Expiry day,n/a,n/a,n/a,Expiry day only,"FII derivatives stats, expiry calendar",partly,none,medium
```

ALL VIDEOS DONE: 8
