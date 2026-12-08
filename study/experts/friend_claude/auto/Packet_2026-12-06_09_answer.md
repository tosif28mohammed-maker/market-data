# Packet_2026-12-06_09: Answer

All 14 videos are FILTERED TRANSCRIPTS (Hindi auto-captions). Numbers that look garbled are marked "(transcript may be wrong)". Where a number is missing I write "number not given".

---

### Video 1: I Tested 10,000 Liquidity Sweep & Found a Trading Strategy | Trading for Beginners | Neeraj joshi | WLR6S3mgOkk
Useful: YES

**A. Key points**
1. Backtest: about 4 lakh candles, 5 years of MT5 data. Instrument is not stated clearly. The Delta Exchange promo mentions BTC, ETH and gold, and the "3000 point" high suggests gold or crypto.
2. Liquidity levels are swing highs and lows (fractals) marked on the **4H** chart. Entries happen on the **5m** chart, and 5m highs and lows are ignored.
3. Sweep definition: on 5m, price trades beyond the 4H high or low, then **closes back inside** (for a high: above the high, then a close below it).
4. Four entry models were tested after the sweep. Only two are named: **engulfing** and **FVG tap**. The other two are not named.
5. Engulfing uses bodies only. Bullish: a green candle opens below the prior red candle's close and closes above the prior red candle's open. Bearish is the mirror.
6. Entry is the open of the candle after the engulfing. The stop goes a little beyond the sweep extreme (buffer: number not given). The target is 1:2 RR.
7. Risk 1% per trade on $10,000 capital, with a 2% variant also tested.
8. Claimed results, model by model:
   - One model: 34.9% win rate at 1:2 and 1% risk, no profit. At 2% risk, still no profit.
   - One model: 36.7% win rate, +84.7% over 5 years.
   - One model: 25% win rate at 2% risk.
   - **Engulfing: 48.6% win rate**, about +32% after 100 trades and about +70% after 200 trades.
   - FVG tap: a loss after 100 trades.
   - The two other models: +10 to 11% after 100 trades.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V1-R1 Sweep + bullish engulfing long | intraday | Not stated (MT5; likely gold/crypto) | 4H levels, 5m execution | On 5m, price breaks below a 4H fractal low, then closes back above it. Wait for a bullish body-engulfing candle. Enter at the open of the next 5m candle | Slightly below the sweep low (buffer: number not given) | Fixed 1:2 RR | 4H fractal (lookback number not given). Engulfing counts bodies only | 5m + 4H OHLC, 5 years | yes | 48.6% WR; +32% after 100 trades, about +70% after 200 trades, at 1% risk | high |
| V1-R2 Sweep + bearish engulfing short | intraday | Same as R1 | 4H / 5m | On 5m, price breaks above a 4H fractal high, then closes back below it. Wait for a bearish body-engulfing candle. Short at the open of the next candle | Slightly above the sweep high | 1:2 RR | Same as R1 | Same as R1 | yes | Combined with R1 | high |
| V1-R3 Sweep + FVG tap entry | intraday | Same as R1 | 4H / 5m | After the sweep, enter when price taps a fair value gap (exact definition not given) | number not given | 1:2 RR | none given | Same as R1 | partly | Loss after 100 trades (a negative control) | low |

**C. Forecasts to track:** none.

**D. Comment:** This is a rare video with an explicit, replicable backtest and negative results for the other models. One weakness: 48.6% WR at 1:2 is about +0.46R per trade, which should give roughly +46R (around +55% compounded) after 100 trades, not +32%. So either costs or a different R:R was used. Fractal lookback, the instrument and the stop buffer are missing.

---

### Video 2: How to read FII DATA? || Anish Singh Thakur || Booming Bulls | Booming Bulls | WhoqRm_kwkk
Useful: PARTLY

**A. Key points**
1. Read NSE participant-wise data for **FII index options** from the FII's (buyer's) point of view. This is the opposite of the option-seller colour logic used for OI charts.
2. Net call = FII call long minus call short. Example: 5.45 lakh minus 4.38 lakh gives about 1 lakh net long, which is bullish.
3. Net put = put long minus put short. Example: about 3 lakh net long puts, which is bearish.
4. Net put long is structurally larger than net call long because FIIs buy puts to hedge futures and cash longs. A call:put ratio of about 1:3 was called normal. So **compare changes, not levels**.
5. A change counts as meaningful only if it is at least **1 lakh contracts** in options, or at least **₹1,000 Cr** in index futures (spoken as "1000 करोड़ क्वांटिटी"; transcript may be wrong).
6. Example: FII net index futures at **-₹920 Cr** means a short bias.
7. Example: FII net call long doubled from about 68,000 to about 1.8 lakh while puts rose only about 13,000 (2.87 lakh base; transcript may be wrong). The next day Nifty ran 17,721 to 17,871.
8. Data comes out at night, usually **7:30 to 8:00 PM**, and sometimes as late as **9:00 PM on Thursdays**.
9. Use it only as confluence with price action, indicators and OI.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V2-R1 FII net index call/put change bias | positional (next day) | Nifty index | Daily (EOD data) | Bullish bias next day if the day's change in FII net call long is at least +1 lakh contracts and bigger than the change in net put long. Bearish if the reverse | number not given | number not given | Compare day-over-day changes, not absolute levels | NSE participant-wise OI (FII index options long/short) | yes | Example: +1.1 lakh net calls, then Nifty +150 pts next day | medium |
| V2-R2 FII index futures net bias | positional | Nifty / BankNifty | Daily | Long bias if FII net index futures flow is at least +₹1,000 Cr. Short bias if at most -₹1,000 Cr | number not given | number not given | Threshold as heard (transcript may be wrong) | NSE FII derivatives statistics | yes | -₹920 Cr read as short | low |

**C. Forecasts to track:** none.

**D. Comment:** The useful bit is the specific thresholds: 1 lakh contracts, ₹1,000 Cr, and "compare changes because puts are inflated by hedging". The logic is reasonable, but it rests on one cherry-picked example. FII option longs can also be hedges, so a net long does not always mean a directional view. Free NSE data makes this easy to test.

---

### Video 3: Can Silver REALLY Hit $90 Next Year With THIS Happening?! | Silver Seeker | Ysr4auOz0w4
Useful: PARTLY

**A. Key points**
1. Metals Focus forecasts that **gold will average $5,330/oz in 2027**, which is **16% above "this year"**. That implies a 2026 average of about $4,595 (my calculation).
2. Physical investment is about **20%** of silver demand. Industrial demand is about **50%**.
3. Copper has about **95%** of silver's conductivity (as heard), but silver is the best conductor. The speaker says silver can't be substituted where efficiency matters: AI data centres and EVs, both growing fast.
4. Speaker's view: people holding silver will be glad they did in **10 to 20 years**. This is an opinion, not a forecast with a number.
5. The $90 silver target is in the title only. The transcript gives no supporting number.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V3-R1 Long-term physical silver hold on industrial demand | investing | Silver (physical) | 10–20 years | Accumulate physical silver | number not given | Hold 10–20 years | Thesis: industrial share about 50% and no substitute in AI data centres or EVs | Silver Institute demand breakdown | no | Holders will be happy in 10–20 years | low |

**C. Forecasts to track**
- Gold average **$5,330/oz in calendar 2027** (Metals Focus via video). Check in Jan 2028.
- Silver **$90/oz "next year"** (2027). Title only, so the target date is ambiguous. Check by 31 Dec 2027.

**D. Comment:** This is a macro narrative, not a trading system. The 50% industrial share disagrees with Video 10's 55%. The conductivity argument ignores thrifting (using less silver per panel), which is the real risk to solar demand.

---

### Video 4: Easy Trading Strategy for Beginners in 2025 – Perfect for Students & Job Holders (Proven Results) | Umar Punjabi | bAV8_Of7nLU
Useful: YES

**A. Key points**
1. Instrument: gold. Liquidity (resting stops) sits at the highs and lows of the Asia and London sessions.
2. Claim: the New York session makes its move **after sweeping London or Asia liquidity 80–90% of the time**.
3. A fake move comes before the NY session, before **7:00**, taking either the high or the low. The real move comes after it.
4. Entry window is **7:00 to 8:00**, later summarised as **6:00 to 8:00**. The time zone is not stated (likely New York local time). Check the chart after the London close.
5. Trigger: after the sweep, wait for a **5m break of structure**, then a **15m candle close** that rejects. Enter at the 15m close. Waiting for a 30m close is acceptable as an option. A high-volume candle is preferred.
6. Stop at the 15m candle's low (for longs) or high (for shorts). Target **1:2**.
7. **Time stop at 12:00**: do not hold past it.
8. Optional management: at 1:1, move the stop to break-even **or** book half. The speaker notes break-even stops often get hit.
9. Claims: 1 to 2 trades a day, **70–80% accurate**, 2 to 3 hours a day of screen time. Suggests backtesting 1 year and 100 trades first.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V4-R1 NY session sweep reversal | intraday | Gold (XAUUSD) | Session levels; 5m BOS; 15m close | Between 7:00 and 8:00 (or 6:00–8:00; time zone not stated), after price sweeps the Asia or London session high or low: wait for a 5m BOS in the opposite direction, then enter at the close of a 15m rejection candle | Low of the 15m entry candle (long), high (short) | 1:2 RR, or exit at 12:00, whichever comes first | Optional: at 1:1 move the stop to BE or book 50%. High-volume entry candle preferred | 5m/15m XAUUSD with session times | yes | 70–80% accuracy | medium |
| V4-R2 NY sweeps Asia/London first (statistic) | other | Gold | Intraday sessions | n/a | n/a | n/a | Count how often the NY session's main move starts only after an Asia or London high/low is taken | Intraday gold data | yes | Happens 80–90% of the time | medium |

**C. Forecasts to track:** none.

**D. Comment:** The rules are clear and come with a hard time stop. But the entry window is stated two ways (7–8 vs 6–8) with no time zone, and the BOS swing size is undefined. A 70–80% claim at 1:2 is very unlikely; test it before believing it.

---

### Video 5: Nifty Option Buying After 3 PM Strategy! (High Momentum Setup) | Dhan ⚡ | bfXfZp95x6k
Useful: YES

**A. Key points**
1. Claim: Nifty and BankNifty make a big move between **3:00 and about 3:20–3:25 PM** most days.
2. Until 3–4 years ago, the last 15–20 minutes usually **reversed the day's trend**. That no longer holds reliably; now the move just comes in either direction.
3. Chart: Nifty **2-min** (3-min also mentioned). Watch from 2:00 or 2:30 and be ready from **2:45**.
4. Indicators: **MACD** (settings not given) and **ADX** with a horizontal line at **25** (ADX period not given).
5. A MACD histogram turning sell means buy puts only. A MACD buy means buy calls only. **ADX must be above 25** either way, and rising is better.
6. If ADX is above 25 but falling, trade futures instead of options, because theta decay hurts a slow move.
7. Put trigger: price breaks the low of the signal candle. Example: low 23,304, broken on the 3:00 candle, then +32 Nifty points in 20 minutes.
8. Strike: **ITM by 100–200 points**. Examples:
   - Nifty 23,300: buy the 23,400 or 23,500 put.
   - Nifty 22,990: buy the 22,800 call.
   - Nifty 23,126: buy the 23,000 call.
   - Nifty 22,900: buy the "2700" call. This is probably the 22,700 (transcript may be wrong).
9. Target: **15–17 premium points**, then exit. If the move fails, exit at cost.
10. Results shown (last 4 consecutive days, all wins):
    - Put ₹367 to about ₹390.
    - 24 Mar: call about ₹450 to ₹490 at about 3:20 (said as about ₹35).
    - 20 Mar: entry 3:01, +₹22 in 2 minutes and 111 points in 20 minutes (transcript may be wrong). A cost-to-cost exit would have lost about 6 points.
    - 19 Mar: signal 3:14–3:15, option +15% in 14 minutes, about 61 points.
11. Expiry choice: number not given.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V5-R1 3 PM MACD+ADX ITM option buy | options | Nifty (index options) | 2-min | 2:45–3:30 PM: when the MACD histogram flips negative and ADX(period not given) is above 25, buy a put 100–200 pts ITM when price breaks the signal candle's low. Mirror for calls (MACD positive, break of the candle's high) | Not given (exit at cost if the move fails) | +15–17 premium points, or by 3:30 | ADX rising preferred. MACD settings not given. Expiry not given | Nifty 2-min spot + option premiums | yes | 4 of 4 recent days profitable; daily big move 3:00–3:25 | medium |
| V5-R2 ADX falling means futures, not options | futures | Nifty | 2-min | Same signal as R1, but ADX is above 25 and falling: take the trade in Nifty futures | number not given | number not given | Avoids theta on a slow move | Nifty futures 2-min | yes | Options lose more from theta when ADX is falling | medium |
| V5-R3 Last 20 min reversal of day trend (old pattern) | intraday | Nifty, BankNifty | 5-min | At 3:00–3:10, fade the day's direction (open to 3:00) | number not given | 3:30 close | Speaker says it worked until about 3–4 years ago, not now | Nifty 5-min, 10 years | yes | Used to reverse reliably; now only "a big move" | medium |

**C. Forecasts to track:** none.

**D. Comment:** Specific and cheap to test with Nifty 2-min data. But only 4 hand-picked recent days are shown, there's no stop loss, and the MACD/ADX settings and expiry are missing. Buying ITM after 3 PM on expiry day versus a non-expiry day will behave very differently.

---

### Video 6: Multibagger stocks kaise dhunde?Multibagger stocks kaise chune? Koi news channel apko ye nahi batega | RichSon by Dr. RS BHARDWAJ | hMVPCsoeXCc
Useful: PARTLY

**A. Key points**
1. Sales should grow fast: ideally double each year, and **at least 50% a year**.
2. Net profit margin should be **double digit (10% or more)**. 20% is "very good". Margins of 2–3% can't survive inflation or shocks.
3. Profit must grow along with sales. If sales double but profit stays flat (20% margin falling to 10%), that's a red flag: price cutting and competition.
4. Low debt, with a **cash reserve big enough to repay all debt today** without hurting operations.
5. The company must invest in R&D and have a future plan (Nokia given as the counter-example).

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V6-R1 Multibagger fundamental screen | investing | Indian equities | Annual | Buy when: sales growth at least 50% YoY (ideal 100%), net margin at least 10%, profit growth at least sales growth (margin not falling), and cash at least total debt | number not given | number not given | R&D spend or a stated future plan (qualitative) | Annual P&L and balance sheet (Screener) | yes | These traits find multibaggers | medium |

**C. Forecasts to track:** none.

**D. Comment:** A 50%+ yearly sales growth requirement is unusually strict and will pick small, cyclical or one-off growers. Mean reversion of high growth is the known weakness. The rest is standard quality screening.

---

### Video 7: FII DII Data Full Course | FII DII Explained in Hindi | Stock Market Trading | Arif Hala | nzmgJwOgXN4
Useful: PARTLY

**A. Key points**
1. FII/DII provisional data is published **around 6:00 PM** after the close (Moneycontrol page "FII and DII trading activity in cash, futures and options").
2. FII and DII both buy heavily ("thousands of crores") → next day may gap up or go up. Both sell heavily → gap down. **Both must be in the same direction.**
3. FII sells heavily but DII buys → market stays stable and doesn't crash.
4. FII cash and futures in the same direction → directional. Cash and futures in opposite directions (for example cash selling and futures buying) → range-bound more likely.
5. Size tiers mentioned for cash: **₹500–1,000 Cr, ₹2,000–2,500 Cr, ₹3,000–5,000 Cr**. Their exact meaning was cut from the transcript.
6. Futures tiers: ₹2,000 and ₹3,000 Cr mentioned. **₹5,000 Cr+ in a sustained flow means aggressive buying or selling.**
7. Read a multi-day **flow**, not one day. Example: FIIs keep buying index or stock futures while Nifty is in a range, then a range breakout means momentum (accumulation).
8. FIIs are mostly short-term and derivatives-heavy, using options for hedging. Data doesn't show which stocks.
9. Trade only when FII, DII, the broader trend and chart structure (HH-HL or LL-LH, pattern breakout) all agree.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V7-R1 FII+DII same-direction gap | swing (next day) | Nifty | Daily | If FII and DII are both net buyers in cash (size: "thousands of Cr"; exact number not given), go long for a gap-up next day. Both net sellers → short / gap-down | number not given | number not given | Both must agree | NSE/Moneycontrol FII-DII cash data, Nifty open | yes | Next day gaps in that direction | medium |
| V7-R2 FII sell, DII buy → no crash | swing | Nifty | Daily | Big FII cash selling and DII buying: don't short; expect stable or range | n/a | n/a | Size threshold not given | FII-DII cash | yes | Market holds | medium |
| V7-R3 FII cash vs futures alignment | positional | Nifty | Daily, multi-day | Same direction → trend trade in that direction. Opposite → range trade or no trade | number not given | number not given | Use flow over several days | FII cash + FII index futures | yes | Divergence means range-bound | medium |
| V7-R4 FII futures accumulation + range breakout | positional | Nifty, stocks | Daily | FII net futures buying over several days (aggressive if at least ₹5,000 Cr in the flow) while price is in a range → buy the range breakout | Not given (below range implied) | number not given | Chart breakout must confirm | FII F&O stats, daily OHLC | yes | Momentum follows accumulation | medium |

**C. Forecasts to track:** none.

**D. Comment:** The alignment rules (FII+DII, cash+futures) are simple and testable on free data, and the ₹5,000 Cr futures-flow threshold is specific. Weaknesses: the provisional cash figures get revised, and the size tiers aren't tied to clear actions.

---

### Video 8: How to Find Multiyear Breakout Stocks (Free Scanner) | Stockeens | o1cbD39fomQ
Useful: PARTLY

**A. Key points**
1. Multi-year breakout: price clears a level last seen at least **2 years** ago. A 1-year breakout is also acceptable. It usually comes after a long decline or base (turnaround).
2. The breakout clears old overhead supply (ATH, 52-week high or an old supply zone).
3. Examples: CarTrade (3-year, above the 2022 level), Laurus Labs, and stocks breaking 2017 and 2007 levels. A "208 … 167 years" phrase is garbled (transcript may be wrong).
4. Scanner filter: within **20%** of the 52-week high, later stated as within **5%** of the 52-week high. The numbers conflict.
5. Entry, stop and target: number not given.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V8-R1 Multi-year breakout | positional | Indian equities | Weekly/monthly | Buy when price closes above the highest high of at least 2 prior years (1 year acceptable) | number not given | number not given | Pre-scan: within 5% (or 20%) of the 52-week high | Daily/weekly OHLC, 10+ years | yes | Old supply cleared, so the stock can run | medium |

**C. Forecasts to track:** none.

**D. Comment:** A standard idea. The only specifics are the 2-year lookback and the 5%-from-52-week-high pre-scan. Without entry, stop or volume rules it is a watchlist builder, not a system.

---

### Video 9: How to Find 5X Multibagger SME Stocks? Fund Manager Reveals! | The N Show | Neeraj Bajpai | q3WpCO90Geo
Useful: PARTLY

**A. Key points**
1. Claim: about **65–70%** of recent mutual fund flows go to mid, small and micro caps.
2. SME examples: 50–100 SME stocks with **300–500%** jumps. Small stocks can move 12% "three times a week".
3. **V3 framework:**
   - **Velocity:** the sector has a tailwind (defence, data centres).
   - **Vision:** the promoter has a concrete, rational 3-year plan (capacity, plants, territories, numbers).
   - **Value:** the entry price is right (example: entering at a **₹100–125 Cr** valuation).
   - Scalability and profitability are also checked.
4. Best promoter age is **40–55**. Exceptions exist.
5. Red flag: an extraordinary jump in the promoter's spending or lifestyle after raising money. They rejected a deal over a ₹5–6 Cr car.
6. An SME balance sheet can be checked for manipulation in about 10 minutes: look at inventory and receivables.
7. Unlisted deals: they require **listing within 12 months**.
8. SME-to-mainboard migration: about **400 of about 1,600 (±50)** SME listings, which is about **25%**.
9. Baseline: FD or large-cap gives about 7–8%.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V9-R1 V3 SME selection | investing | Indian SME stocks | Multi-year | Buy when the sector has a tailwind, the promoter shows a quantified 3-year plan, and valuation is reasonable (example ₹100–125 Cr mcap) | number not given | number not given | Check inventory and receivables quality | SME financials, promoter interviews | partly | Can produce 5x | medium |
| V9-R2 Promoter age filter | investing | Indian SME stocks | Multi-year | Prefer promoters aged 40–55 | n/a | n/a | Experience plus ambition | Promoter age (DRHP) | yes | 40–55 creates the most value | medium |
| V9-R3 Promoter lifestyle red flag | investing | Indian SME stocks | n/a | Avoid or exit if promoter spending jumps sharply after fund-raise | n/a | Exit | Qualitative | News, filings (related-party spend) | no | Signals poor governance | low |
| V9-R4 Mainboard migration base rate | investing | Indian SME stocks | Multi-year | Use the 25% migration rate as a prior when valuing SMEs | n/a | n/a | n/a | NSE Emerge / BSE SME migration list | yes | About 25% migrate (400 of about 1,600) | high |

**C. Forecasts to track:** none dated.

**D. Comment:** The useful bits are the 25% migration base rate and the 40–55 age band. Both are testable. The rest is interview-style, and the speaker's fund is talking its own book (survivorship bias in the 300–500% examples).

---

### Video 10: Silver Price Prediction 2026 🎙️ | Industrial Demand, Supply Deficit & Investment Ideas | Code & Capital | ryPDHniZDbk
Useful: PARTLY

**A. Key points**
1. Industrial demand is about **55%** of total silver demand.
2. About **70–80%** of silver is not mined from silver-only mines; it is a by-product. So supply can't react quickly to price.
3. Solar manufacturers used **more than 25%** of world silver supply in 2024.
4. EV-sector silver demand rose **20%** in 2025.
5. Investors hold only about **2.8%** of assets in gold, and analysts think this could rise to **4–5%**.
6. Operating leverage example: silver rises 10% to ₹1,100 and miner profit goes from ₹100 to ₹200 (+100%). This implies a cost of about ₹900 against a ₹1,000 price.
7. High beta: silver +10% means a miner stock +15–20%, and falls faster too.
8. ETFs: Global X Silver Miners (**SIL**) and Amplify Junior Silver Miners (the transcript says "SIL"; the real ticker is **SILJ**).

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V10-R1 Silver miners as leveraged silver | investing | US ETFs SIL / SILJ | Multi-month | Use miners or junior-miner ETFs to express a silver bull view | number not given | number not given | Works only when silver is rising; losses magnified when it falls | Daily SIL, SILJ, XAGUSD | yes | Beta 1.5–2.0 to silver | high |
| V10-R2 By-product supply inelasticity thesis | macro | Silver | Years | Long silver on deficit | n/a | n/a | 70–80% by-product supply; solar >25% of supply in 2024; EV +20% in 2025 | Silver Institute World Silver Survey | partly | Supply can't respond to price | medium |

**C. Forecasts to track**
- Investor gold allocation rising from about 2.8% to 4–5% (no date given).
- Title says a "2026" silver prediction, but no price is given in the transcript.

**D. Comment:** The beta 1.5–2x claim is easy to check by regressing SIL on silver. The operating-leverage maths only holds if costs are fixed, and miners' costs rise with energy prices. The 55% industrial share conflicts with Video 3's 50%.

---

### Video 11: Nifty LEAPS Option Selling Strategy | Option Selling Strategy with Hedging | The Deep Ocean Treasure | IBBM Academy | sHAszzsk1Yg
Useful: YES

**A. Key points**
1. A positional index option-selling system on **LEAPS**, defined here as options at least **3 months** from expiry (quarterly expiries).
2. Chart: **2-hour** candles. Check the screen only at the 2H closes: **11:15** and **3:15**. (Session candles are 9:15–11:15, 11:15–13:15 and 13:15–15:15; the transcript is garbled.)
3. Signal: the **price line (close) crossing the 21-period VWMA** (volume-weighted MA) on 2H. A line chart is used because it is fastest. The trade is reversed or rebuilt on each crossover. The direction mapping is not stated; presumably price above means sell puts and price below means sell calls.
4. Strikes: only round **500 / 1,000 multiples** (Nifty, BankNifty, Sensex), because they have the best liquidity and smallest spreads. If no 500 strike exists, use the 1,000 strike.
5. Strike choice: as far from spot as possible, picking the strike whose premium is **nearest 350** (example: 340 vs 70; transcript partly garbled).
6. Expiry choice: use the current quarterly expiry until the **20th of the month before expiry**. After that, use the next quarter. Example: up to Feb 20 use March; after Feb 20 use June. Up to May 20 use June; after that use September.
7. Hedge: buy a hedge no more than **700 points** from the sold strike. Example: sell 22,000 CE, hedge no farther than 22,700 CE; sell 22,000 PE, hedge no farther than 21,300 PE. Try to keep hedge cost at or below **₹60**.
8. Spread filter: the exchange considers below 5% of LTP acceptable. They allow up to **25%**, not more.
9. Claims:
   - About **20 trades a quarter**. Data starts **Jan 2022**.
   - **4,788 points** net after hedging and taxes.
   - 10 lots (650 qty) needs about **₹12 lakh** margin.
   - Quarterly returns about **5%, 24%, 19%, 7%, 14%** (as heard).
   - Worst MTM drawdown about **-435 points**.
   - "118" and "483" also mentioned, meaning unclear.
10. Stick to a fixed size for 6–12 months and don't quit after a drawdown.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V11-R1 2H close vs 21 VWMA LEAPS selling | options | Nifty (also BankNifty, Sensex) | 2H, checked 11:15 and 15:15 | On a 2H close where price crosses the 21-VWMA: sell a quarterly option on a round 500/1000 strike with premium nearest 350 (direction mapping not stated; presumably above → sell PE, below → sell CE) | Opposite crossover (stop and reverse implied; no fixed stop given) | Opposite crossover | Spread no more than 25% of LTP. Hedged per R2 | Nifty 2H OHLCV, quarterly option chain history | yes | 4,788 pts net since Jan 2022; about 20 trades a quarter; max MTM -435 pts | medium |
| V11-R2 Hedge distance cap | options | Nifty | n/a | Buy a same-expiry hedge no more than 700 points beyond the sold strike | n/a | Exit with the main leg | Hedge cost ideally ₹60 or less | Option chain | yes | Limits tail risk | high |
| V11-R3 Quarterly expiry roll at the 20th | options | Nifty | n/a | Before the 20th of the month before a quarterly expiry, trade that expiry. After the 20th, trade the next quarter | n/a | n/a | Keeps at least about 1 month to expiry | Expiry calendar | yes | n/a | high |

**C. Forecasts to track:** none.

**D. Comment:** The best-specified selling system in the packet: indicator, check times, strike, expiry roll, hedge and spread filter all given. Missing: the direction mapping, any hard stop besides the crossover, and the lot size (650 for 10 lots implies 65). The quarterly returns are on margin, and VWMA crossovers whipsaw a lot in ranges.

---

### Video 12: Best Trading Strategy For Beginners - Scalping Strategy | Stock Learners | wI9b968AvW8
Useful: YES

**A. Key points**
1. Logic: retail stops cluster beyond the prior day's extremes, and big players fill orders there.
2. Mark the **previous day's candle high and low** on 1D, then switch to **1-minute**. Smaller-timeframe liquidity is ignored as noise. Demonstrated on gold.
3. Short: price goes above the previous-day high (PDH); ignore everything until a **red candle forms from a fresh high**. Short when the **next candle breaks that red candle's low**. Stop above that red candle (its high).
4. Long (mirror): below the previous-day low (PDL), wait for a green candle, then go long on a break of its high. Stop below it.
5. Target 1 is the swing point the move started from. Exit most of the size there; you can reduce 20–30% earlier and move the stop to cost. Leave about **20%** for bigger targets.
6. Daily limits: plan to take 2 full stop-losses at most.
   - 2 full stops in a row: stop trading.
   - Both trades profitable: one more trade is allowed.
   - One small profit plus one full stop: a third trade is allowed.
   - Never more than 3 trades.
   - A stop moved to cost doesn't count as a loss.
7. Claims:
   - Average RR "1:67" (probably 1:6.7; transcript may be wrong).
   - His "failure" trade is 1:3.
   - Accuracy is about **50% at up to 1:10 RR**, with occasional 1:20–30.
   - 4–6 winners out of 10 if trades are not FOMO.
   - Same position size every trade.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V12-R1 PDH fakeout short | intraday | Gold (demo); any liquid instrument | 1D levels, 1-min execution | After price trades above PDH: on the first red 1-min candle from a fresh high, short when the next candle breaks its low | Above the red candle's high | Reduce 20–30% early and move the stop to cost. Exit the majority at the origin swing low (TG1). Trail 20% | Ignore candles inside the PDH-PDL range | 1-min + daily OHLC | yes | About 50% WR at up to 1:10 RR | high |
| V12-R2 PDL fakeout long | intraday | Same as R1 | Same as R1 | After price trades below PDL: on the first green 1-min candle from a fresh low, go long when the next candle breaks its high | Below the green candle's low | TG1 = origin swing high, then the same management as R1 | Same as R1 | Same as R1 | yes | Same as R1 | high |
| V12-R3 Daily trade cap | other | Any | Daily | Max 3 trades. Stop after 2 full stops. A third trade only if neither of the first two was a full stop, or if one was a profit | n/a | n/a | Stops moved to cost don't count | Trade log | yes | Keeps losses to 2R per day | high |

**C. Forecasts to track:** none.

**D. Comment:** The entry trigger is precise and the stop very tight, which is how the 1:10 claim arises. But on 1-min gold the spread and slippage can be a big share of 1R. The "1:67" figure is surely garbled, and there's no session filter (Asia vs NY behave very differently).

---

### Video 13: Multibagger Stock के 5 लक्षण | Ep-9 | SSC Online (Live Recording) | Stock Market for Beginners | Sunil Minglani | x6L4JiUE24w
Useful: NO. The filtered transcript is unintelligible (auto-caption noise). No usable numbers or rules came through, and none of the "5 signs" are readable.

---

### Video 14: How to Find Strong Breakout Stocks Every Month | Definedge | zEr60x7gtXQ
Useful: YES

**A. Key points**
1. At the start of each month, scan the **Nifty 750** universe for stocks that closed the previous month with a **strong bullish candle** (a bullish Marubozu: 100% ideal, 80–90% body acceptable) on **high volume**.
2. Two contexts both count:
   - After a long downtrend, it signals a possible reversal from a big player entering.
   - Near the ATH or 52-week high, it signals someone buying the breakout.
3. Put these on a watchlist for the whole month. They may consolidate for 1 to 2 months before moving.
4. Faster method using a Point & Figure **anchor column**: a bullish column with **more than 15 Xs**, on the daily timeframe with a **1% box**. A 1% box roughly equals a monthly candle. Result: **173 of 750** stocks qualified. The candlestick monthly Marubozu scan found 0.
5. Manually filter the 173: keep ones with a base or pattern (for example near resistance after a base). Drop ones in a downtrend with no base.
6. Keep stocks where the "% from DBS" (distance to the stop/support level) is **below 20**. Stops mentioned: **12–15%**.
7. Execution: on the shortlist, trade a **P&F double-top buy on a 0.25% box**. The big trend comes from the monthly; entries come from the smaller-swing breakout.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V14-R1 Monthly strong-close watchlist | swing / positional | Nifty 750 stocks | Monthly | At month start, list stocks whose last monthly candle is a bullish Marubozu (body at least 80% of range) with volume above average (multiple not given) | n/a | n/a | Either at the end of a downtrend or near the ATH/52-week high | Monthly OHLCV | yes | High-probability reversal or breakout candidates | high |
| V14-R2 P&F anchor column scan | swing | Nifty 750 | Daily P&F, 1% box | Shortlist stocks with a current bullish P&F column of more than 15 Xs | n/a | n/a | Keep if % from DBS is below 20 | Daily close, P&F engine | yes | 173 of 750 qualified in the example | high |
| V14-R3 Double-top buy, 0.25% box | swing | Shortlisted stocks | Daily P&F, 0.25% box | Buy on a P&F double-top buy signal (0.25% box) on a stock from R1/R2 | 12–15% (or below the DBS level) | number not given | Monthly trend bullish | Daily close | yes | Better entries than the monthly signal alone | medium |

**C. Forecasts to track:** none.

**D. Comment:** A clean, mechanical funnel: monthly strength, then a P&F anchor-column filter, then a small-box double-top entry. It's easy to backtest on Nifty 750. Weaknesses: no exit rule, "DBS" is undefined in the transcript, and the volume threshold is not given.

---

## 1. Top 10 most promising rules
1. **V1-R1/R2 Liquidity sweep + engulfing (4H/5m, 1:2):** the only rule with a disclosed 5-year backtest and negative controls, and fully specified.
2. **V11-R1 2H close vs 21-VWMA Nifty LEAPS selling (with R2/R3):** strike, expiry roll, hedge and check times are all defined. Claims 4,788 points since 2022.
3. **V5-R1 Nifty 3 PM MACD+ADX ITM option buy:** specific time window and filters, and cheap to test on 2-min Nifty data.
4. **V4-R1 Gold NY session sweep + 15m rejection with a 12:00 time stop:** clear sequence and a hard time exit. Needs the time zone fixed.
5. **V12-R1/R2 PDH/PDL 1-min fakeout:** a precise trigger and tight stop, worth testing net of spread.
6. **V2-R1 FII net index call/put change of at least 1 lakh contracts:** free NSE data and a clear threshold for a next-day bias.
7. **V7-R3 FII cash vs futures alignment (trend vs range):** a simple regime classifier to test against Nifty range and ATR.
8. **V14-R1/R2 Monthly Marubozu + P&F anchor column on Nifty 750:** a mechanical monthly watchlist that's easy to backtest.
9. **V7-R1 FII+DII same-direction day → next-day gap:** a one-line test on daily data.
10. **V9-R4 SME migration base rate (about 25%) and V9-R2 promoter age 40–55:** cheap to check on exchange and DRHP data, and useful priors for SME investing.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_09,WLR6S3mgOkk,"I Tested 10,000 Liquidity Sweep & Found a Trading Strategy | Trading for Beginners","V1-R1 Sweep + bullish engulfing long",intraday,"Not stated (MT5; likely gold/crypto)","4H levels, 5m execution","5m price breaks below a 4H fractal low and closes back above it; wait for a bullish body-engulfing candle; enter at the next candle open","Slightly below the sweep low (buffer number not given)","1:2 RR","4H fractal lookback number not given; engulfing on bodies","5m + 4H OHLC, 5 years",yes,"48.6% WR; +32% after 100 trades, about +70% after 200 trades at 1% risk on $10k",high
Packet_2026-12-06_09,WLR6S3mgOkk,"I Tested 10,000 Liquidity Sweep & Found a Trading Strategy | Trading for Beginners","V1-R2 Sweep + bearish engulfing short",intraday,"Not stated (MT5; likely gold/crypto)","4H levels, 5m execution","5m price breaks above a 4H fractal high and closes back below it; wait for a bearish body-engulfing candle; short at the next candle open","Slightly above the sweep high","1:2 RR","Same as R1","5m + 4H OHLC, 5 years",yes,"Combined with R1",high
Packet_2026-12-06_09,WLR6S3mgOkk,"I Tested 10,000 Liquidity Sweep & Found a Trading Strategy | Trading for Beginners","V1-R3 Sweep + FVG tap entry",intraday,"Not stated (MT5; likely gold/crypto)","4H levels, 5m execution","After the sweep, enter on a tap of a fair value gap (definition not given)","number not given","1:2 RR","none given","5m + 4H OHLC, 5 years",partly,"Loss after 100 trades (negative control)",low
Packet_2026-12-06_09,WhoqRm_kwkk,"How to read FII DATA? || Anish Singh Thakur || Booming Bulls","V2-R1 FII net index call/put change bias","positional (next day)","Nifty index","Daily EOD","Bullish next day if the change in FII net call long is at least +1 lakh contracts and bigger than the change in net put long; bearish if the reverse","number not given","number not given","Compare day-over-day changes, not levels (puts inflated by hedging)","NSE participant-wise OI (FII index options)",yes,"+1.1 lakh net calls, then Nifty 17721 to 17871 next day",medium
Packet_2026-12-06_09,WhoqRm_kwkk,"How to read FII DATA? || Anish Singh Thakur || Booming Bulls","V2-R2 FII index futures net bias",positional,"Nifty, BankNifty",Daily,"Long bias if FII net index futures flow is at least +1000 Cr; short bias if at most -1000 Cr","number not given","number not given","Threshold as heard (transcript may be wrong)","NSE FII derivatives statistics",yes,"-920 Cr read as short",low
Packet_2026-12-06_09,Ysr4auOz0w4,"Can Silver REALLY Hit $90 Next Year With THIS Happening?!","V3-R1 Long-term physical silver on industrial demand",investing,"Silver (physical)","10-20 years","Accumulate physical silver","number not given","Hold 10-20 years","Industrial about 50% of demand; no substitute in AI data centres and EVs","Silver Institute demand data",no,"Holders happy in 10-20 years; gold avg $5330 in 2027 (Metals Focus)",low
Packet_2026-12-06_09,bAV8_Of7nLU,"Easy Trading Strategy for Beginners in 2025 – Perfect for Students & Job Holders (Proven Results)","V4-R1 NY session sweep reversal",intraday,"Gold (XAUUSD)","Session levels; 5m BOS; 15m close","Between 7:00 and 8:00 (also stated 6:00-8:00; time zone not stated), after an Asia or London high/low sweep: 5m BOS opposite, then enter at the close of a 15m rejection candle","15m entry candle low (long) or high (short)","1:2 RR or exit at 12:00","Optional at 1:1 move SL to BE or book 50%; high-volume entry candle preferred","5m/15m XAUUSD with session times",yes,"70-80% accuracy",medium
Packet_2026-12-06_09,bAV8_Of7nLU,"Easy Trading Strategy for Beginners in 2025 – Perfect for Students & Job Holders (Proven Results)","V4-R2 NY sweeps Asia/London first (statistic)",other,Gold,"Intraday sessions",n/a,n/a,n/a,"Count how often the NY main move starts after an Asia or London high/low is taken","Intraday gold data",yes,"80-90% of the time",medium
Packet_2026-12-06_09,bfXfZp95x6k,"Nifty Option Buying After 3 PM Strategy! (High Momentum Setup)","V5-R1 3 PM MACD+ADX ITM option buy",options,"Nifty index options",2-min,"2:45-3:30 PM: MACD histogram negative and ADX above 25, buy a put 100-200 pts ITM on a break of the signal candle low; mirror for calls on a break of the high","Not given (exit at cost if the move fails)","+15-17 premium points or by 3:30","ADX rising preferred; MACD/ADX settings not given; expiry not given","Nifty 2-min spot + option premiums",yes,"4 of 4 recent days profitable; big move daily 3:00-3:25",medium
Packet_2026-12-06_09,bfXfZp95x6k,"Nifty Option Buying After 3 PM Strategy! (High Momentum Setup)","V5-R2 ADX falling means futures not options",futures,Nifty,2-min,"Same signal as R1 but ADX above 25 and falling: trade Nifty futures","number not given","number not given","Avoids theta on a slow move","Nifty futures 2-min",yes,"Options lose more to theta when ADX is falling",medium
Packet_2026-12-06_09,bfXfZp95x6k,"Nifty Option Buying After 3 PM Strategy! (High Momentum Setup)","V5-R3 Last 20 min reversal of day trend (old)",intraday,"Nifty, BankNifty",5-min,"At 3:00-3:10 fade the open-to-3:00 direction","number not given","3:30 close","Said to work until 3-4 years ago, not now","Nifty 5-min, 10 years",yes,"Used to reverse reliably; now only a big move",medium
Packet_2026-12-06_09,hMVPCsoeXCc,"Multibagger stocks kaise dhunde?Multibagger stocks kaise chune? Koi news channel apko ye nahi batega","V6-R1 Multibagger fundamental screen",investing,"Indian equities",Annual,"Buy if sales growth is at least 50% YoY (ideal 100%), net margin at least 10%, profit growth at least sales growth, and cash at least total debt","number not given","number not given","R&D or a future plan (qualitative)","Annual P&L and balance sheet",yes,"These traits find multibaggers",medium
Packet_2026-12-06_09,nzmgJwOgXN4,"FII DII Data Full Course | FII DII Explained in Hindi | Stock Market Trading","V7-R1 FII+DII same-direction gap","swing (next day)",Nifty,Daily,"FII and DII both big net cash buyers, go long for a gap-up; both sellers, short / gap-down (size threshold: thousands of Cr; exact number not given)","number not given","number not given","Both must agree; data around 6 PM","FII-DII cash data, Nifty open",yes,"Next day gaps in that direction",medium
Packet_2026-12-06_09,nzmgJwOgXN4,"FII DII Data Full Course | FII DII Explained in Hindi | Stock Market Trading","V7-R2 FII sell + DII buy means no crash",swing,Nifty,Daily,"Big FII cash selling with DII buying: do not short; expect stable or range",n/a,n/a,"Size threshold not given","FII-DII cash",yes,"Market holds",medium
Packet_2026-12-06_09,nzmgJwOgXN4,"FII DII Data Full Course | FII DII Explained in Hindi | Stock Market Trading","V7-R3 FII cash vs futures alignment",positional,Nifty,"Daily, multi-day","Cash and futures same direction: trend trade; opposite: range trade or no trade","number not given","number not given","Use multi-day flow, not one day","FII cash + FII index futures",yes,"Divergence means range-bound",medium
Packet_2026-12-06_09,nzmgJwOgXN4,"FII DII Data Full Course | FII DII Explained in Hindi | Stock Market Trading","V7-R4 FII futures accumulation + range breakout",positional,"Nifty, stocks",Daily,"FII net futures buying over several days (aggressive if at least 5000 Cr in the flow) while price ranges; buy the range breakout","Not given (below range implied)","number not given","Chart breakout must confirm","FII F&O stats, daily OHLC",yes,"Momentum follows accumulation",medium
Packet_2026-12-06_09,o1cbD39fomQ,"How to Find Multiyear Breakout Stocks (Free Scanner)","V8-R1 Multi-year breakout",positional,"Indian equities","Weekly/monthly","Buy on a close above the highest high of at least 2 prior years (1 year acceptable)","number not given","number not given","Pre-scan within 5% (also 20% stated) of the 52-week high","Daily/weekly OHLC 10+ years",yes,"Old supply cleared, so the stock can run",medium
Packet_2026-12-06_09,q3WpCO90Geo,"How to Find 5X Multibagger SME Stocks? Fund Manager Reveals! | The N Show","V9-R1 V3 SME selection (Velocity, Vision, Value)",investing,"Indian SME stocks",Multi-year,"Buy when the sector has a tailwind, the promoter has a quantified 3-year plan, and valuation is reasonable (example 100-125 Cr mcap)","number not given","number not given","Check inventory and receivables quality","SME financials, promoter info",partly,"Can produce 5x",medium
Packet_2026-12-06_09,q3WpCO90Geo,"How to Find 5X Multibagger SME Stocks? Fund Manager Reveals! | The N Show","V9-R2 Promoter age 40-55",investing,"Indian SME stocks",Multi-year,"Prefer promoters aged 40-55",n/a,n/a,"Experience plus ambition","Promoter age from DRHP",yes,"40-55 creates the most value",medium
Packet_2026-12-06_09,q3WpCO90Geo,"How to Find 5X Multibagger SME Stocks? Fund Manager Reveals! | The N Show","V9-R3 Promoter lifestyle red flag",investing,"Indian SME stocks",n/a,"Avoid or exit if promoter spending jumps sharply after a fund-raise",n/a,Exit,Qualitative,"News, related-party filings",no,"Signals poor governance",low
Packet_2026-12-06_09,q3WpCO90Geo,"How to Find 5X Multibagger SME Stocks? Fund Manager Reveals! | The N Show","V9-R4 SME mainboard migration base rate",investing,"Indian SME stocks",Multi-year,"Use a 25% migration probability as a prior",n/a,n/a,n/a,"NSE Emerge / BSE SME migration list",yes,"About 400 of about 1600 (25%) migrated",high
Packet_2026-12-06_09,ryPDHniZDbk,"Silver Price Prediction 2026 🎙️ | Industrial Demand, Supply Deficit & Investment Ideas","V10-R1 Silver miners as leveraged silver",investing,"US ETFs SIL, SILJ",Multi-month,"Use miner or junior-miner ETFs for a silver bull view","number not given","number not given","Only when silver is rising; losses magnified","Daily SIL, SILJ, XAGUSD",yes,"Silver +10% gives miners +15-20%",high
Packet_2026-12-06_09,ryPDHniZDbk,"Silver Price Prediction 2026 🎙️ | Industrial Demand, Supply Deficit & Investment Ideas","V10-R2 By-product supply inelasticity thesis",macro,Silver,Years,"Long silver on structural deficit",n/a,n/a,"70-80% by-product supply; solar over 25% of supply in 2024; EV demand +20% in 2025; industrial 55%","Silver Institute World Silver Survey",partly,"Supply cannot respond to price",medium
Packet_2026-12-06_09,sHAszzsk1Yg,"Nifty LEAPS Option Selling Strategy | Option Selling Strategy with Hedging | The Deep Ocean Treasure","V11-R1 2H close vs 21-VWMA LEAPS selling",options,"Nifty (also BankNifty, Sensex)","2H, checked 11:15 and 15:15","On a 2H close crossing the 21-VWMA, sell a quarterly option on a round 500/1000 strike with premium nearest 350 (direction mapping not stated; presumably above = sell PE, below = sell CE)","Opposite crossover (no fixed stop given)","Opposite crossover","Spread no more than 25% of LTP; hedged per R2","Nifty 2H OHLCV, quarterly option chain history",yes,"4788 pts net since Jan 2022; about 20 trades per quarter; max MTM -435 pts; quarterly 5/24/19/7/14% on about 12 lakh margin for 10 lots",medium
Packet_2026-12-06_09,sHAszzsk1Yg,"Nifty LEAPS Option Selling Strategy | Option Selling Strategy with Hedging | The Deep Ocean Treasure","V11-R2 Hedge distance cap",options,Nifty,n/a,"Buy a same-expiry hedge no more than 700 points beyond the sold strike",n/a,"Exit with the main leg","Hedge cost ideally 60 or less","Option chain",yes,"Limits tail risk",high
Packet_2026-12-06_09,sHAszzsk1Yg,"Nifty LEAPS Option Selling Strategy | Option Selling Strategy with Hedging | The Deep Ocean Treasure","V11-R3 Quarterly expiry roll at the 20th",options,Nifty,n/a,"Before the 20th of the month before a quarterly expiry trade that expiry; after the 20th trade the next quarter",n/a,n/a,"Keeps at least about 1 month to expiry","Expiry calendar",yes,n/a,high
Packet_2026-12-06_09,wI9b968AvW8,"Best Trading Strategy For Beginners - Scalping Strategy","V12-R1 PDH fakeout short",intraday,"Gold (demo); any liquid instrument","1D levels, 1-min execution","After price trades above PDH: on the first red 1-min candle from a fresh high, short when the next candle breaks its low","Above the red candle high","Reduce 20-30% early and move the stop to cost; exit the majority at the origin swing low (TG1); trail 20%","Ignore candles inside the PDH-PDL range","1-min + daily OHLC",yes,"About 50% WR at up to 1:10 RR; avg RR 1:67 as heard (transcript may be wrong)",high
Packet_2026-12-06_09,wI9b968AvW8,"Best Trading Strategy For Beginners - Scalping Strategy","V12-R2 PDL fakeout long",intraday,"Gold (demo); any liquid instrument","1D levels, 1-min execution","After price trades below PDL: on the first green 1-min candle from a fresh low, go long when the next candle breaks its high","Below the green candle low","TG1 = origin swing high; same management as R1","Same as R1","1-min + daily OHLC",yes,"Same as R1",high
Packet_2026-12-06_09,wI9b968AvW8,"Best Trading Strategy For Beginners - Scalping Strategy","V12-R3 Daily trade cap",other,Any,Daily,"Max 3 trades; stop after 2 full stops; third trade only if neither of the first two was a full stop, or if one was a profit",n/a,n/a,"Stops moved to cost do not count","Trade log",yes,"Keeps losses to 2R per day",high
Packet_2026-12-06_09,zEr60x7gtXQ,"How to Find Strong Breakout Stocks Every Month","V14-R1 Monthly strong-close watchlist","swing / positional","Nifty 750 stocks",Monthly,"At month start, list stocks whose last monthly candle is a bullish Marubozu (body at least 80% of range) with above-average volume (multiple not given)",n/a,n/a,"At the end of a downtrend or near the ATH/52-week high","Monthly OHLCV",yes,"High-probability reversal or breakout candidates",high
Packet_2026-12-06_09,zEr60x7gtXQ,"How to Find Strong Breakout Stocks Every Month","V14-R2 P&F anchor column scan",swing,"Nifty 750","Daily P&F, 1% box","Shortlist stocks with a current bullish P&F column of more than 15 Xs",n/a,n/a,"Keep if % from DBS is below 20","Daily close, P&F engine",yes,"173 of 750 qualified in the example",high
Packet_2026-12-06_09,zEr60x7gtXQ,"How to Find Strong Breakout Stocks Every Month","V14-R3 Double-top buy 0.25% box",swing,"Shortlisted stocks","Daily P&F, 0.25% box","Buy on a P&F double-top buy (0.25% box) on a stock from R1/R2","12-15% (or below the DBS level)","number not given","Monthly trend bullish","Daily close",yes,"Better entries than the monthly signal alone",medium
```

ALL VIDEOS DONE: 14
