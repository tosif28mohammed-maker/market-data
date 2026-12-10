# Packet_2026-12-05_10 — Answer (26 videos)

### Video 1: This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma | Upsurge Club | -KUnWt8PqAY
Useful: YES

**A. Key points**
1. Uses SMMA (Smoothed MA) instead of SMA/EMA: SMA = laggy and choppy, EMA = fast but still lags, SMMA = smoother, fewer chops. KAMA (Kaufman Adaptive MA) suggested for scalping.
2. Lower-timeframe (LTF) signal = 11 SMMA crossing 21 SMMA.
3. Higher-timeframe (HTF) filter = 21 SMMA of a higher timeframe, plotted on the LTF chart with TradingView 'Moving Average HTF' indicator.
4. Intraday: LTF 3-min (indices) or 5-min (stocks); HTF = 15-min 21 SMMA.
5. Swing: LTF 15-min; HTF = 30-min or 1-hour 21 SMMA.
6. Conservative: 15-min 40/80 SMMA cross + 1-hour 150 or 200 SMMA filter.
7. Fake-cross filter: bullish cross with price below HTF SMMA = ignore; bearish cross with price above HTF SMMA = ignore.
8. Time: no trades 9:15-9:30 (volatility); no new intraday trades after 14:30.
9. Entry only within 2-5 candles after the cross; if move is already 15-16 candles old, skip.
10. Indicators on spot/futures chart only, never on the option chart (decay, non-linear delta). Buy ATM CE/PE from spot signal.
11. Stop ~30-35 Nifty spot points (~10-15 points on ATM premium); no fixed target: trail or exit on opposite cross.
12. Trade minimum 2 lots: book 1 lot at expected profit (amount not given), trail the other till trend ends.

**B. Rules**
- **B1. Intraday long: 11 SMMA crosses above 21 SMMA on LTF, price above HTF 15-min 21 SMMA**  
  *Type:* intraday | *Market:* Nifty/BankNifty spot or futures; stocks | *Timeframe:* 3-min (index) / 5-min (stocks); HTF 15-min | *Entry:* Within 2-5 candles after bullish 11/21 SMMA cross, only if price > 15-min 21 SMMA; skip if cross >15 candles old | *Stop:* Previous swing low OR ~30-35 Nifty spot pts | *Exit:* Opposite 11/21 cross or trailing stop | *Conditions:* Entry window 9:30-14:30 only | *Data needed:* LTF + 15-min OHLC of spot/futures | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Intraday short: 11 SMMA crosses below 21 SMMA on LTF, price below HTF 15-min 21 SMMA**  
  *Type:* intraday | *Market:* Nifty/BankNifty spot or futures; stocks | *Timeframe:* 3-min / 5-min; HTF 15-min | *Entry:* Within 2-5 candles after bearish cross, only if price < 15-min 21 SMMA | *Stop:* Previous swing high OR ~30-35 Nifty spot pts | *Exit:* Opposite 11/21 cross or trailing stop | *Conditions:* Entry window 9:30-14:30 only | *Data needed:* LTF + 15-min OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B3. Swing: 15-min 11/21 SMMA cross filtered by 30-min or 1-hour 21 SMMA**  
  *Type:* swing | *Market:* Index / stocks | *Timeframe:* 15-min; HTF 30-min or 1-hour | *Entry:* Bull cross with price > HTF 21 SMMA (bear cross with price < HTF 21 SMMA) | *Stop:* Swing low / swing high | *Exit:* Opposite 15-min 11/21 cross | *Conditions:* Test both 30-min and 1-hour HTF | *Data needed:* 15-min + 1-hour OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B4. Conservative swing: 15-min 40/80 SMMA cross filtered by 1-hour 150 or 200 SMMA**  
  *Type:* swing | *Market:* Index / stocks | *Timeframe:* 15-min; HTF 1-hour | *Entry:* 40 SMMA crosses 80 SMMA in direction of price vs 1-hour 150/200 SMMA | *Stop:* Recent swing low/high | *Exit:* Opposite 40/80 cross | *Conditions:* Test 150 vs 200 HTF length | *Data needed:* 15-min + 1-hour OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B5. Time filter: no entries 9:15-9:30 and none after 14:30**  
  *Type:* intraday | *Market:* Indian index/stocks | *Timeframe:* intraday | *Entry:* Ignore signals before 9:30 or after 14:30 | *Stop:* as per setup | *Exit:* Open trades may continue (square-off time not given) | *Conditions:* Apply on top of SMMA setup | *Data needed:* Timestamped signals | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B6. Options execution: signals from spot/futures chart; buy ATM CE (bull) / ATM PE (bear)**  
  *Type:* options | *Market:* Nifty/BankNifty options | *Timeframe:* 3-min signal | *Entry:* ATM option on signal candle; expiry number not given | *Stop:* ~10-15 premium pts (=~30-35 spot pts) | *Exit:* Opposite cross on spot chart | *Conditions:* Never apply indicators to option chart | *Data needed:* Spot + option 1-min/3-min premium data | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B7. Two-lot partial booking: book 1 lot at expected profit, trail second lot to opposite cross**  
  *Type:* options/futures | *Market:* Index F&O | *Timeframe:* intraday | *Entry:* Enter with 2 lots (or even quantity) | *Stop:* Initial stop as setup; trailing on lot 2 | *Exit:* Lot 1 at 'expected profit' (number not given); lot 2 at opposite cross | *Conditions:* none | *Data needed:* Same as setup | *Testable:* partly | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** New: HTF-SMMA plotted on LTF as a trend filter + strict 2-5 candle entry window. Weakness: 'expected profit' for lot 1 undefined; two different stops (swing vs fixed 30-35 pts) must be tested separately; with ATM delta ~0.5, 30-35 spot pts = ~15-18 premium pts, so 10-15 is slightly tight. No win-rate claimed.

---

### Video 2: How FII and DII Move the Market | Complete Guide for Beginners #stockmarket #money #business | Vmax TradingConcepts | -jRfImlzQJo
Useful: PARTLY

**A. Key points**
1. FII and DII are the two biggest drivers of Indian market trend.
2. Matrix: FII buy + DII buy = strong rally; FII sell + DII buy = sideways/rangebound (DII cushions fall); FII buy + DII sell = short-term rally; FII sell + DII sell = heavy fall.
3. FII flow drivers: US interest rates, USD/INR, crude oil, India GDP forecast, election results, global uncertainty.
4. Traders should follow FII net flow; long-term investors should follow DII behaviour.

**B. Rules**
- **B1. FII net > 0 AND DII net > 0 (EOD provisional) -> go long Nifty next day**  
  *Type:* swing | *Market:* Nifty / broad market | *Timeframe:* daily | *Entry:* Next day open after both net buyers | *Stop:* number not given | *Exit:* When either turns net seller (as per notes) | *Conditions:* Use NSE provisional cash data | *Data needed:* Daily FII/DII net cash (NSE), Nifty daily OHLC | *Testable:* yes | *Claim:* Both-buy = strong rally (CLAIM) | *Clarity:* medium
- **B2. FII net < 0 AND DII net < 0 -> exit longs / short next day**  
  *Type:* swing | *Market:* Nifty | *Timeframe:* daily | *Entry:* Next day open after both net sellers | *Stop:* number not given | *Exit:* When combined net selling stops | *Conditions:* same | *Data needed:* same | *Testable:* yes | *Claim:* Both-sell = heavy crash (CLAIM) | *Clarity:* medium
- **B3. FII sell + DII buy -> expect sideways; FII buy + DII sell -> short-term rally**  
  *Type:* swing | *Market:* Nifty | *Timeframe:* daily | *Entry:* Regime label only (no trade defined) | *Stop:* number not given | *Exit:* number not given | *Conditions:* Define 'sideways' e.g. next-5-day abs return small (threshold not given) | *Data needed:* same | *Testable:* partly | *Claim:* Matrix outcomes (CLAIM) | *Clarity:* low
- **B4. Traders follow FII flow direction; investors follow DII accumulation**  
  *Type:* other | *Market:* Indian equity | *Timeframe:* daily / long term | *Entry:* Qualitative | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* FII/DII flows | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Mostly textbook. Big weakness: flows are published after the close and are largely coincident (both selling usually means the market already fell that day); the real test is whether the matrix predicts next-day/next-5-day return. Easy to backtest with NSE data.

---

### Video 3: How Pro Trader Do Breakout Trading - Trading Strategy | Stock Learners | 08mQdMmAMT4
Useful: PARTLY

**A. Key points**
1. Breakouts give fast one-way moves (example: first 50 pts in options take ~1 hour, next 100 pts in 2-3 minutes).
2. CLAIM: in a real breakout the stop rarely gets hit; if entry at the breakout level is easy/comfortable, ~90% chance it is fake.
3. Strong uptrend: buy every small retracement breakout; don't look for trendline breakdowns. Mirror in downtrend.
4. Sideways market: don't trade the direct range break; wait for range break, then trade the break of the first pullback high/low.
5. Stocks: pick strongly trending names from Moneycontrol Top Gainers / Top Losers and trade 5-min minor retracement breakouts. CLAIM: accuracy improves 30-40%.
6. Trap 1 (3 PM breakdown trap): ~3:00 PM price closes below 2-3 day support, retail carries BTST shorts; next day gap-up above that level -> buy above first 5-min candle high.
7. Trap 2: after multi-day consolidation and a sharp fall, next day opens at resistance, first 15/5-min candle red (invites shorts), then price crosses above that red candle/morning high -> major reversal. CLAIM: can give 1000+ Nifty points.

**B. Rules**
- **B1. Uptrend: buy break of 5-min minor retracement high; ignore short setups**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* Break of minor retracement (pullback) high | *Stop:* Below retracement swing low | *Exit:* Trailing (number not given) | *Conditions:* 'Strong uptrend' definition not given (needs proxy e.g. price > 20 EMA, higher highs) | *Data needed:* 5-min OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B2. Downtrend: short break of 5-min minor retracement low; ignore long setups**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* Break of minor retracement low | *Stop:* Above retracement swing high | *Exit:* Trailing (number not given) | *Conditions:* Trend definition not given | *Data needed:* 5-min OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Range: skip first break; trade break of first pullback after range break**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* After range breakout, enter on break of first pullback high (long) / low (short) | *Stop:* Pullback swing low/high | *Exit:* Target number not given | *Conditions:* Range definition not given | *Data needed:* 5-min OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. Top Gainers/Losers 5-min retracement breakout**  
  *Type:* intraday | *Market:* NSE stocks | *Timeframe:* 5-min | *Entry:* Top gainer: break of minor retracement high = long; top loser: break of retracement low = short | *Stop:* 5-min retracement swing low/high | *Exit:* 3:15 PM square-off or target (number not given) | *Conditions:* Stock in day's top gainers/losers list | *Data needed:* Intraday gainers/losers list + 5-min OHLC | *Testable:* yes | *Claim:* +30-40% accuracy (CLAIM) | *Clarity:* medium
- **B5. 3 PM breakdown trap: next-day gap-up above breakdown level -> long above first 5-min high**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* Day 1: close near 3 PM below 2-3 day support; Day 2: open above that support; buy above 9:15-9:20 candle high | *Stop:* Low of first 5-min candle | *Exit:* Target number not given | *Conditions:* Gap-up must open above the broken level | *Data needed:* Daily + 5-min OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B6. Resistance-open red-candle trap: open at multi-day resistance, first red candle(s), then break of their high -> long**  
  *Type:* positional | *Market:* Nifty | *Timeframe:* 15-min / 5-min | *Entry:* Break above high of first red 15-min (or 5-min) candle(s) formed at resistance | *Stop:* Below morning low / resistance zone (number not given) | *Exit:* Major trend; 1000+ Nifty pts (CLAIM) | *Conditions:* Preceded by multi-day consolidation and sharp fall (sequence unclear in notes) | *Data needed:* Daily + 15-min OHLC | *Testable:* partly | *Claim:* 1000+ pts move (CLAIM) | *Clarity:* low

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Trap 1 is the most testable new idea (failed late-day breakdown + gap-up). Weakness: 'strong trend' and 'range' never defined, no exit numbers; the 90%-fake claim is not measurable as stated; Trap 2 description is contradictory (sharp fall then open at resistance).

---

### Video 4: The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast | Rahul Malodia Podcast | 0UlVSmfq_hM
Useful: PARTLY

**A. Key points**
1. Viksit Bharat 2047 = $30 trillion GDP target; speaker says 7% national real growth is not enough and states need ~15% annual compounding (likely nominal; logic unclear).
2. CLAIM: official CPI (4-6%) under-reports real inflation; diagnostics and higher education rise 15-20%/yr; Yuan ~19% costlier YoY vs INR. Plan portfolio against 12-15% real cost inflation.
3. Manufacturing risk premium: PLI delays (example ₹3,000 cr committed vs ₹60 cr paid); Indian firms demand 18-20% IRR vs ~6% IRR in China.
4. State freebies (Maharashtra: ₹45,000 cr Ladki Bahin, ₹41,000 cr farm-loan waiver) -> factory labour shortage (Mahindra plants cited), delayed capex.
5. Indian solar cell/module cost ~65% above global import price; machinery 100% imported from China/Germany (or re-routed via Singapore/South Korea).
6. AI/automation risk: ~80 lakh IT/BFSI jobs, plus dependent ecosystem (real estate, hospitality, transport) ~8 crore people.
7. Pre-IPO red flag (Zepto example): valuation pushed by wealth-management networks while an anchor like SBI MF caps valuation (from $5B+ to ~$2.5B or ₹18/share - transcript may be wrong).
8. Quick commerce: judge by AOV, delivery-distance cost and ad-revenue share, not GMV; low-AOV players fail when marketing is cut.

**B. Rules**
- **B1. Use 12-15% (real cost-of-living) as hurdle rate instead of official CPI 4-6%**  
  *Type:* investing | *Market:* Indian portfolio | *Timeframe:* long term | *Entry:* Portfolio planning | *Stop:* N/A | *Exit:* N/A | *Conditions:* Gemini's '15-18% CAGR target' is not clearly from speaker - verify | *Data needed:* CPI health/education sub-indices | *Testable:* partly | *Claim:* Real inflation 12-15% (CLAIM) | *Clarity:* medium
- **B2. Manufacturing stocks: require project IRR / ROCE above 18-20% to cover Indian policy-risk premium**  
  *Type:* investing | *Market:* Indian manufacturing stocks | *Timeframe:* annual | *Entry:* Screen ROCE >= 18-20% (proxy for IRR) | *Stop:* N/A | *Exit:* N/A | *Conditions:* IRR not observable; ROCE is proxy | *Data needed:* ROCE history | *Testable:* partly | *Claim:* China builds at 6% IRR (CLAIM) | *Clarity:* medium
- **B3. Avoid IPO/pre-IPO where marquee anchor MF demands big cut vs last private valuation**  
  *Type:* investing | *Market:* IPOs | *Timeframe:* event | *Entry:* Do not apply if tier-1 MF caps valuation (example ~50% cut; Gemini's '>50%' threshold derived) | *Stop:* N/A | *Exit:* N/A | *Conditions:* Needs anchor-book / news data | *Data needed:* IPO anchor data, last private round valuation | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. Avoid solar/clean-tech makers whose cost is 50%+ above import price and machinery mostly single-country imported**  
  *Type:* investing | *Market:* Indian solar manufacturers | *Timeframe:* annual | *Entry:* Fundamental exclusion filter | *Stop:* N/A | *Exit:* N/A | *Conditions:* Speaker figure: cost +65%; 50%/80% thresholds are Gemini-added | *Data needed:* Cost vs import price data | *Testable:* partly | *Claim:* Cost +65% (CLAIM) | *Clarity:* low
- **B5. Quick commerce valuation: use AOV not GMV; no premium if AOV below leader (Blinkit)**  
  *Type:* investing | *Market:* Quick-commerce stocks | *Timeframe:* quarterly | *Entry:* Compare AOV across players | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* Company AOV disclosures | *Testable:* partly | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- India needs ~15% state-level compounding to reach $30T GDP by 2047 — date/timeframe: 2047

**D. Comment:** Useful as macro risk checklist (policy risk, freebies, AI jobs) but almost nothing tradeable. Weakness: '15% state growth' vs '7% national' mixes real/nominal; 12-15% 'real inflation' is an anecdotal claim; several thresholds in Gemini rules were invented by Gemini.

---

### Video 5: ETF Investing for Beginners | Wealth Creation Formula in Share Market | Pushkar Raj Thakur: Stock Market Educator | 0qibH9W5_Yg
Useful: PARTLY

**A. Key points**
1. NSE indices: Broad (Nifty 50, Next 50, 100, 200), Sectoral (Auto, Bank, IT, Pharma, FMCG, Metal, Media, Healthcare), Thematic (EV & New Age Auto, Housing, Cement), Strategy (Nifty 200 Momentum 30, Low Volatility 30).
2. CLAIM: 246 ETFs listed on Indian exchanges.
3. 'Triple compounding': buy liquid ETF (Nifty BeES) -> pledge for ~90% collateral margin (10% haircut) -> trade with that margin (claimed zero interest for intraday).
4. International: MAFANG (US FANG+), HNGSNGBEES / HKTECH (Hang Seng Tech, ~₹21 price zone).
5. Single-stock risk example: Yes Bank ₹400 -> ₹17; prefer Bank BeES / sector ETFs.
6. Top 10 list: Nifty BeES, Junior BeES, Bank BeES, Smallcap 250 ETF, MON100/MAFANG, CPSE ETF, Pharma BeES, IT BeES, Auto BeES, Gold/Silver ETFs.

**B. Rules**
- **B1. Pledge ETF (10% haircut) for 90% margin and trade with it**  
  *Type:* other | *Market:* Indian ETFs + intraday | *Timeframe:* daily | *Entry:* Buy Nifty BeES, pledge via broker | *Stop:* Strict SL so collateral is not liquidated (number not given) | *Exit:* Unpledge when cash needed | *Conditions:* SEBI 50:50 cash-collateral rule for F&O margin and broker interest may apply - 'zero interest' is broker-specific | *Data needed:* Broker haircut list, ETF prices | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B2. Diversify across broad, global tech, sectoral and gold/silver ETFs**  
  *Type:* investing | *Market:* ETFs | *Timeframe:* long term | *Entry:* Strategic allocation (weights not given) | *Stop:* N/A | *Exit:* Periodic rebalance (number not given) | *Conditions:* none | *Data needed:* ETF NAVs | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B3. Factor ETFs: Nifty 200 Momentum 30 for momentum, Low Volatility 30 for lower risk**  
  *Type:* investing | *Market:* Indian factor indices | *Timeframe:* monthly/semi-annual rebalance | *Entry:* Allocate to factor ETF | *Stop:* N/A | *Exit:* Hold; index rebalances itself | *Conditions:* Compare vs Nifty 50 over full cycles | *Data needed:* NSE factor index history | *Testable:* yes | *Claim:* none | *Clarity:* high

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Pledge-to-trade idea is the only non-generic point, but it adds leverage risk and the 'zero interest' claim ignores SEBI 50% cash rule for F&O. Factor-ETF comparison (Momentum 30 vs Low Vol 30 vs Nifty 50) is easy to test with NSE data.

---

### Video 6: Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices | CNBC Awaaz. | 0yMCgMOQAqA
Useful: PARTLY

**A. Key points**
1. Bullish drivers: falling crude, mild US Fed. Nifty 3-4% upside to retest all-time high.
2. Seasonal path: rally till end-November, consolidation in December.
3. Downside risk: US bond yields or US tech/AI trade disruption ('Anthropic stability' - transcript may be wrong) -> 600-700 pt Nifty correction.
4. Nifty Infra index breaking above ~9550; buy NTPC, L&T, Adani Power, Bharti Airtel on December dips.
5. NTPC: inverse head & shoulders on daily/weekly after 2-3 years underperformance.
6. Banks (1-year): prefer private (Federal Bank, AU SFB on dips); SBI the only PSU pick.
7. Avoid heavy PSU-bank exposure before UP elections and monsoon uncertainty.
8. Auto ancillaries > OEMs (better 6-month order visibility); accumulate midcap ancillaries on dips for 2-3 years.
9. Exchanges (NSE/BSE/MCX): accumulate Nov-March ahead of possible MSCI rebalancing by March 31.
10. Defence (BEL, HAL): recovery patterns after valuation contraction; strong export orders.

**B. Rules**
- **B1. Nifty Infra index close above 9550 -> buy constituents on December dips**  
  *Type:* positional | *Market:* Nifty Infra index / NTPC, L&T, Adani Power, Bharti Airtel | *Timeframe:* daily | *Entry:* Close > 9550 then buy dips in December | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* Nifty Infra index daily | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B2. NTPC inverse H&S neckline breakout after 2-3 year base**  
  *Type:* positional | *Market:* NTPC | *Timeframe:* daily/weekly | *Entry:* Close above neckline (level not given) | *Stop:* number not given | *Exit:* number not given | *Conditions:* Base of 2-3 years | *Data needed:* NTPC daily/weekly | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Accumulate exchange stocks Nov-Mar ahead of MSCI rebalance (by Mar 31)**  
  *Type:* positional | *Market:* BSE, MCX (NSE unlisted) | *Timeframe:* monthly | *Entry:* Staggered buying Nov-Mar | *Stop:* number not given | *Exit:* 2-3 years (per notes) | *Conditions:* Event-driven | *Data needed:* Prices + MSCI announcement dates | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. Prefer midcap auto ancillaries over OEMs; buy on market pullbacks, hold 2-3 years**  
  *Type:* investing | *Market:* Indian auto ancillaries | *Timeframe:* 2-3 years | *Entry:* On broad-market dips (size not given) | *Stop:* number not given | *Exit:* 2-3 years | *Conditions:* Order-book visibility | *Data needed:* Order book data, prices | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B5. Defence leaders (BEL, HAL): buy after deep correction when chart shows recovery**  
  *Type:* positional | *Market:* BEL, HAL | *Timeframe:* daily/weekly | *Entry:* Recovery pattern (not defined) | *Stop:* number not given | *Exit:* number not given | *Conditions:* Growing export order book | *Data needed:* Prices, order book | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B6. Cut PSU bank exposure (except SBI) before major state elections**  
  *Type:* other | *Market:* PSU banks | *Timeframe:* event | *Entry:* Avoid new PSU exposure pre-election | *Stop:* N/A | *Exit:* N/A | *Conditions:* Election calendar | *Data needed:* Nifty PSU Bank vs election dates | *Testable:* partly | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- Nifty +3-4% to retest all-time high; rally till end-Nov 2026, consolidation in Dec 2026 — date/timeframe: Nov-Dec 2026 (video date not given; packet 2026-12-05)
- Risk case: 600-700 pt Nifty correction if US yields/AI trade disrupt — date/timeframe: near term, number not given
- Nifty Infra index breakout above ~9550 — date/timeframe: Dec 2026
- Exchange stocks benefit from MSCI rebalance by 31 Mar 2027 — date/timeframe: 31 Mar 2027

**D. Comment:** Mostly views, not a system. Testable bits: Infra 9550 breakout, the Nov-rally/Dec-consolidation seasonality, and MSCI pre-event drift. Note: NSE is not listed - only BSE/MCX can be bought.

---

### Video 7: Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners | Share Market With RDC | 2HGMhS5EL4c
Useful: PARTLY

**A. Key points**
1. Business must be needed in daily life and stay relevant for next 10 years.
2. Sales and net profit should rise every year over last 3-5 years.
3. Debt-to-Equity < 1.
4. Promoter holding >= 50%; promoter selling = warning.
5. Compare stock PE with sector PE; example sector PE 20 vs stock PE 80 = expensive, avoid.

**B. Rules**
- **B1. Sales and net profit up every year for last 3-5 years**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* annual | *Entry:* Screen pass | *Stop:* N/A | *Exit:* N/A | *Conditions:* Strictly every year (no down year) | *Data needed:* Annual P&L 5 yr | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Debt/Equity < 1**  
  *Type:* investing | *Market:* Indian stocks (non-financials) | *Timeframe:* annual | *Entry:* Screen pass | *Stop:* N/A | *Exit:* N/A | *Conditions:* Not meaningful for banks/NBFCs | *Data needed:* Balance sheet | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B3. Promoter holding >= 50% and not falling**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* quarterly | *Entry:* Screen pass | *Stop:* N/A | *Exit:* Avoid/exit if promoter sells (size not given) | *Conditions:* Excludes promoter-less firms (HDFC Bank, ITC, L&T) | *Data needed:* Shareholding pattern | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B4. Stock PE not far above sector PE (example 80 vs 20 = avoid)**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* quarterly | *Entry:* Buy only if PE 'reasonable' vs sector (ratio threshold not given) | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* PE, sector PE | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B5. Business needed daily, relevant 10+ years**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* long term | *Entry:* Qualitative | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Standard beginner screen; nothing unusual. Weakness: promoter >= 50% filter wrongly excludes many top professionally-run companies; PE-vs-sector threshold not defined. Easy to backtest as a combined screen.

---

### Video 8: NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling | Stock Sense | 2qV4fHk2XuE
Useful: YES

**A. Key points**
1. Backtest of Nifty spot Opening Range Breakout with option SELLING, 8 years (2019-2026), 1 point slippage + all taxes/brokerage included.
2. RAW: 30-min range (9:15-9:45); 1-min close above high = sell ATM PE; below low = sell ATM CE; SL = opposite side of range; exit 15:29. CLAIM: ~21.6% CAGR, max DD 37%, Sharpe 0.84.
3. FINE-TUNED (best of ~2 lakh parameter combinations): 45-min range (9:15-10:00); 0.1% buffer (High+0.1% / Low-0.1%); sell 1-strike ITM option; SL = range mid-point (50%); max 2 re-entries/day; exit 15:29.
4. Capital: 1 lot (65 qty) needs ~₹2 lakh margin (~₹2.3 lakh on expiry day).
5. CLAIM (fine-tuned): net ₹5.5 lakh per lot over 8 yrs, ~36% annual return, max DD 22%, Sharpe 1.44, Calmar 1.66, 56% winning days, all 8 years profitable.
6. VIX: <12 = loss/flat; 12-20 = steady profit; >20 = best profit.
7. DTE: works 0-5 DTE; 0 DTE (expiry) best: win rate ~64%, ~39% of total profit.
8. Range width: <0.4% of price = best (~53% win rate); 0.8-1.0% = low profit or loss.
9. Robustness: an edge is real only if neighbouring parameters are also profitable; optimise only a strategy whose raw version is profitable; use 3-yr in-sample / 1-yr out-of-sample walk-forward.

**B. Rules**
- **B1. Nifty 45-min ORB option-selling, 0.1% buffer, 1-ITM short, SL range mid, max 2 re-entries, exit 15:29**  
  *Type:* options | *Market:* Nifty weekly options (spot for signal) | *Timeframe:* 1-min signal; 45-min range | *Entry:* Mark 9:15-10:00 spot H/L. 1-min close > H*1.001 -> sell 1-ITM PE; 1-min close < L*0.999 -> sell 1-ITM CE | *Stop:* Spot crosses range mid-point (H+L)/2 | *Exit:* 15:29 square-off | *Conditions:* Max 2 re-entries/day (re-entry trigger = fresh buffer break; exact rule not given); 1 lot=65 qty, ~₹2L margin | *Data needed:* Nifty spot 1-min + option 1-min premiums, India VIX, expiry calendar | *Testable:* yes | *Claim:* ~36%/yr, DD 22%, Sharpe 1.44, Calmar 1.66, 56% win days, 8/8 yrs profitable (CLAIM) | *Clarity:* high
- **B2. Raw 30-min ORB ATM option-selling baseline**  
  *Type:* options | *Market:* Nifty options | *Timeframe:* 1-min; 30-min range | *Entry:* 1-min close beyond 9:15-9:45 H/L -> sell ATM option against direction of break (PE on up-break, CE on down-break) | *Stop:* Opposite side of range | *Exit:* 15:29 | *Conditions:* Use as unoptimised benchmark | *Data needed:* same | *Testable:* yes | *Claim:* 21.6% CAGR, DD 37%, Sharpe 0.84 (CLAIM) | *Clarity:* high
- **B3. India VIX filter for ORB: skip if VIX < 12**  
  *Type:* options | *Market:* Nifty options | *Timeframe:* daily | *Entry:* Check VIX at/before 10:00; trade only if VIX >= 12 (biggest edge VIX > 20) | *Stop:* Range mid-point | *Exit:* 15:29 | *Conditions:* VIX 12-20 normal size; sizing rule for >20 not given | *Data needed:* India VIX daily/intraday | *Testable:* yes | *Claim:* VIX<12 loss/flat; >20 max profit (CLAIM) | *Clarity:* high
- **B4. Expiry-day (0 DTE) priority for ORB**  
  *Type:* options | *Market:* Nifty weekly options | *Timeframe:* daily | *Entry:* Always take the ORB signal on expiry day | *Stop:* Range mid-point | *Exit:* 15:29 | *Conditions:* Nifty weekly expiry is TUESDAY now (Gemini wrote Thursday - outdated) | *Data needed:* Expiry calendar | *Testable:* yes | *Claim:* 0 DTE win rate ~64%, 39% of profit (CLAIM) | *Clarity:* high
- **B5. Opening-range width filter**  
  *Type:* options | *Market:* Nifty options | *Timeframe:* daily | *Entry:* Width% = (H-L)/L*100 of 45-min range; trade if < 0.4%; avoid/reduce if 0.8-1.0% | *Stop:* Range mid-point | *Exit:* 15:29 | *Conditions:* Rule for 0.4-0.8% and >1.0% not given | *Data needed:* Spot 45-min H/L | *Testable:* yes | *Claim:* <0.4% -> ~53% win rate (CLAIM; Gemini mislabelled it 'profitability') | *Clarity:* high
- **B6. Optimise only if raw strategy is profitable; accept only if parameter neighbours are also profitable**  
  *Type:* other | *Market:* Any backtest | *Timeframe:* N/A | *Entry:* Research process rule | *Stop:* N/A | *Exit:* N/A | *Conditions:* Neighbour-block (plateau) check | *Data needed:* Grid-search results | *Testable:* partly | *Claim:* none | *Clarity:* high
- **B7. Walk-forward: 3-yr in-sample train, next 1-yr out-of-sample test, roll**  
  *Type:* other | *Market:* Any backtest | *Timeframe:* yearly roll | *Entry:* Research process rule | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* Multi-year data | *Testable:* yes | *Claim:* none | *Clarity:* high

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Best video in packet: fully specified, costs included, and robustness method stated. Weakness: best-of-2-lakh combos = selection bias; out-of-sample numbers not reported separately; ₹5.5L/₹2L over 8 yrs (~34%/yr simple) shows '36% annual' is simple, not compounded. Re-test with Tuesday expiries and 65-lot sizing post-2025.

---

### Video 9: Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal | CNBC Awaaz. | 31N5_ZiYESM
Useful: PARTLY

**A. Key points**
1. Rising rates + GDP growth + inflation = expanding economy, not a bear-market threat.
2. CLAIM: 50-year Sensex bottom-to-bottom return = nominal GDP growth (real growth + inflation).
3. India 10Y bond yield broke out on weekly chart; multi-year target up to 10.8% (time frame not clearly given; Gemini says 3 years).
4. Precedent: 2003-2008 Nifty bull market happened while yields rose from ~5%.
5. 'Flight to Adventure' index = (Nifty Smallcap 250 / Nifty 50) x 100. When it rises from 60 toward 90-110, smallcaps outperform for 3-4 years.
6. FMCG (Dabur): near 15-year relative valuation lows; reversal could start a 3-4 year bull trend.
7. IT: higher bottoms after deep correction = multi-year outperformance.
8. Vedanta: buy-and-hold setup triggered, target +40%.

**B. Rules**
- **B1. Flight to Adventure ratio = SC250/N50 x100; overweight smallcaps when it breaks above 60, reduce near 90-110**  
  *Type:* investing | *Market:* Nifty Smallcap 250 vs Nifty 50 | *Timeframe:* weekly/monthly | *Entry:* Ratio crosses above 60 | *Stop:* number not given | *Exit:* Ratio reaches 90-110 | *Conditions:* 3-4 year horizon | *Data needed:* Both index histories | *Testable:* yes | *Claim:* Smallcaps outperform 3-4 years (CLAIM) | *Clarity:* high
- **B2. Long-run equity return ~= nominal GDP growth; rising rates in expansion are not a sell signal**  
  *Type:* macro | *Market:* Sensex/Nifty | *Timeframe:* multi-year | *Entry:* Stay invested when GDP growth and inflation rise together | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* Nominal GDP, Sensex history | *Testable:* partly | *Claim:* 50-yr Sensex return = nominal GDP (CLAIM) | *Clarity:* medium
- **B3. 10Y G-sec weekly breakout = confirmation of expansion, stay long equities**  
  *Type:* macro | *Market:* India 10Y yield / equities | *Timeframe:* weekly | *Entry:* Weekly close above resistance (level not given) | *Stop:* number not given | *Exit:* number not given | *Conditions:* Target yield 10.8% | *Data needed:* 10Y yield weekly | *Testable:* partly | *Claim:* Yield to 10.8% (CLAIM) | *Clarity:* low
- **B4. Sector higher-bottom after deep correction -> long, hold 3-4 years (IT example)**  
  *Type:* positional | *Market:* Nifty IT / IT stocks | *Timeframe:* weekly | *Entry:* Confirmed higher swing low after deep fall (depth not given) | *Stop:* number not given | *Exit:* 3-4 years | *Conditions:* none | *Data needed:* Weekly prices | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B5. Vedanta buy-and-hold, target +40%**  
  *Type:* positional | *Market:* Vedanta | *Timeframe:* daily/weekly | *Entry:* After bottoming/reversal (level not given) | *Stop:* number not given | *Exit:* +40% from entry | *Conditions:* none | *Data needed:* VEDL prices | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B6. FMCG at 15-year relative valuation low -> reversal buy for 3-4 years (Dabur)**  
  *Type:* positional | *Market:* Dabur / FMCG | *Timeframe:* monthly | *Entry:* Relative valuation near 15-yr low + reversal | *Stop:* number not given | *Exit:* 3-4 years | *Conditions:* none | *Data needed:* PE history, relative strength vs Nifty | *Testable:* partly | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- India 10Y yield trending up toward 10.8% — date/timeframe: multi-year (Gemini: ~3 yrs) from late 2026
- Smallcaps outperform largecaps as SC250/N50 ratio goes 60 -> 90-110 — date/timeframe: 3-4 years from late 2026
- Dabur/FMCG 3-4 year bull trend; IT multi-year outperformance — date/timeframe: 2026-2030
- Vedanta +40% — date/timeframe: number not given

**D. Comment:** Flight-to-Adventure ratio is a neat, fully testable regime indicator (current level ~60s). Weakness: going from 60 to 90-110 means smallcaps beating Nifty by 50-80% - huge claim; 10.8% yield target is extreme vs ~6.5% level and conflicts with 'healthy expansion' framing.

---

### Video 10: Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices | CNBC Awaaz. | 39xwO1yf28E
Useful: PARTLY

**A. Key points**
1. BSE Realty index: confirmed breakout above 7,300 -> target 9,000 (that is ~23%, notes say 20%); breakout expected in 7-10 days.
2. IT/Tech (top mid & large caps): 12-15% short/medium-term upside; biggest alpha over next 12-18 months.
3. Hospitals & diagnostics (Apollo, Fortis, Max) preferred over old pharma/CDMO for 2-5 year mega-trend.
4. Bank Nifty medium-term target 66,000 then 70,000; large banks and NBFCs to stay strong.
5. Auto in multi-month consolidation; avoid buying new breakouts in auto.
6. Reliance: 2 years underperformance, only 5-7% tactical upside, heavy overhead supply; prefer IT/financials.
7. Gold/silver fall = normal correction (transcript numbers may be wrong); buy for 12-18 months as investment.
8. NYMEX crude stable in $80-95 = positive for equities.
9. First 2-3 months focus on largecaps, then rotate to mid/small/micro caps.
10. PSU index & PSU banks at long-term support; 15-20% upside possible.

**B. Rules**
- **B1. BSE Realty close above 7,300 -> long, target 9,000**  
  *Type:* positional | *Market:* BSE Realty index / realty stocks | *Timeframe:* daily | *Entry:* Daily close > 7,300 | *Stop:* number not given | *Exit:* 9,000 | *Conditions:* Breakout expected within 7-10 days | *Data needed:* BSE Realty daily | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Overweight top IT mid/large caps for 12-18 months**  
  *Type:* positional | *Market:* Nifty IT | *Timeframe:* weekly | *Entry:* Buy now | *Stop:* number not given | *Exit:* +12-15% or 12-18 months | *Conditions:* none | *Data needed:* IT index | *Testable:* partly | *Claim:* IT gives most alpha (CLAIM) | *Clarity:* medium
- **B3. Bank Nifty long bias, targets 66,000 / 70,000**  
  *Type:* positional | *Market:* Bank Nifty | *Timeframe:* daily | *Entry:* Long (level not given) | *Stop:* number not given | *Exit:* 66,000 then 70,000 | *Conditions:* none | *Data needed:* Bank Nifty daily | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. Crude $80-95 range = bullish equity regime**  
  *Type:* macro | *Market:* Nifty vs NYMEX crude | *Timeframe:* weekly | *Entry:* Long bias while crude inside $80-95 | *Stop:* number not given | *Exit:* Decisive break outside range (Gemini) | *Conditions:* none | *Data needed:* Crude + Nifty weekly | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B5. Largecaps first 2-3 months, then rotate to mid/small/micro**  
  *Type:* investing | *Market:* Indian caps | *Timeframe:* monthly | *Entry:* Shift after 2-3 months | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* Cap index data | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B6. PSU index/banks at long-term support -> buy for 15-20%**  
  *Type:* positional | *Market:* Nifty PSE / PSU Bank | *Timeframe:* weekly | *Entry:* Price at long-term support (level not given) | *Stop:* number not given | *Exit:* +15-20% | *Conditions:* none | *Data needed:* Index weekly | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B7. Hospitals/diagnostics over CDMO for 2-5 years**  
  *Type:* investing | *Market:* Apollo, Fortis, Max | *Timeframe:* multi-year | *Entry:* Accumulate on dips | *Stop:* number not given | *Exit:* 2-5 years | *Conditions:* none | *Data needed:* Prices | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B8. Gold/silver: buy dips for 12-18 months, don't trade**  
  *Type:* investing | *Market:* Gold/silver ETFs | *Timeframe:* monthly | *Entry:* After major correction (size not given) | *Stop:* number not given | *Exit:* 12-18 months | *Conditions:* none | *Data needed:* Gold/silver prices | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B9. Avoid new longs in auto near prior highs (consolidation)**  
  *Type:* positional | *Market:* Nifty Auto | *Timeframe:* weekly | *Entry:* Avoid | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* Auto index | *Testable:* partly | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- BSE Realty breaks 7,300 within 7-10 days, then 9,000 — date/timeframe: Dec 2026 (breakout), target number not given
- Bank Nifty 66,000 then 70,000 — date/timeframe: medium term (number not given)
- IT +12-15%, top alpha sector — date/timeframe: 12-18 months to ~mid-2028
- Reliance only 5-7% upside — date/timeframe: number not given
- PSU index +15-20% — date/timeframe: number not given

**D. Comment:** Clear levels on BSE Realty and Bank Nifty make it trackable; the rest are views. Weakness: 7,300 -> 9,000 is ~23% not 20%; no stops given anywhere; crude $80-95 'positive' is a regime claim with no backtest.

---

### Video 11: Nifty Prediction & Sensex Analysis for Monday & market news | 7th December 2026 | Saste Options | Marketguide Trading Academy | 3ZxE6PmnVUA
Useful: PARTLY

**A. Key points**
1. After RBI policy, Nifty range: 25,500 support, 25,800 resistance.
2. Strikes tracked: 25,500 PE and 25,800 CE.
3. Setup 1 (pullback continuation): premium opens above base -> don't chase; wait for dip, buy break of the dip's red-candle high while above support.
4. Setup 2 ('value price' reclaim): premium breaks support/swing low then reclaims it -> buy. CLAIM: 3x-5x potential.
5. 25,500 PE: price ~50, base 58, support 42. Gap-down open above 58 -> buy red-candle high on dip above 42. Gap-up that takes it below 42 -> buy on reclaim of 42.
6. 25,800 CE: price 114, resistance 147, swing low 50. Bullish only above 147; if ~50-54 low breaks and reclaims -> value-price entry.
7. Recalls earlier Bitcoin call: 1,20,000 -> 47,000 low projection (generic contrarian point).

**B. Rules**
- **B1. Option-premium pullback: after open above base, buy break of first dip red-candle high**  
  *Type:* options | *Market:* Nifty options (premium chart) | *Timeframe:* 5-min (number not given) | *Entry:* Premium opens above base; dip forms red candle above support; buy when its high breaks | *Stop:* Below support level (e.g. 42) or dip candle low | *Exit:* Target number not given | *Conditions:* Base/support derivation method not given | *Data needed:* Option premium intraday OHLC | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B2. Option-premium failed breakdown (reclaim) buy**  
  *Type:* options | *Market:* Nifty options | *Timeframe:* 5-min (number not given) | *Entry:* Premium breaks swing low then closes back above it -> buy | *Stop:* Below new swing low made during breakdown | *Exit:* Target number not given | *Conditions:* none | *Data needed:* Option premium OHLC | *Testable:* partly | *Claim:* 3x-5x (CLAIM) | *Clarity:* medium

**C. Forecasts to track**
- Nifty in 25,500-25,800 range; 25,800 CE bullish only above 147 — date/timeframe: Mon 7 Dec 2026
- 25,500 PE: base 58, support 42 — date/timeframe: Mon 7 Dec 2026

**D. Comment:** Reclaim (failed breakdown) on option premium is testable if swing lows are defined algorithmically. Weakness: levels on premium charts are discretionary, timeframe and targets not given; contradicts Video 1 advice to never chart options directly.

---

### Video 12: Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal | CNBC Awaaz. | 3dyvVXA41W8
Useful: YES

**A. Key points**
1. SEBI chairman: strict oversight on related-party transactions (Tata Steel - APL Apollo deal cited).
2. BSE ready to scale stock futures; waiting for NSE futures launch.
3. RBI cut daily minimum CRR maintenance from 99% to 90% effective Dec 1 (more liquidity).
4. Ridham Desai: holding companies = wealth creation in extended bull markets.
5. Themes: Damani - aviation, critical mining, construction, logistics, protein consumption; Kedia - renewables, infra, cyber security.
6. Derivatives (Veeru): FII cash buying only ₹1,634 cr while adding 92,872 index short contracts and selling ₹2,159 cr stock futures -> be careful on gap-ups.
7. Nifty: R1 25,835, then 25,988-26,044; base 25,550-25,485; below 25,485 -> 25,200.
8. Bank Nifty: long above 63,550-63,600 -> 64,110; support 63,000-62,840; below 62,840 -> 62,500.
9. Stocks: BEL buy 410-411, SL 405, target 421. Bharat Forge buy ~1,770, SL 1,749, target 1,805.
10. Commodities: international gold above $3,710 -> short covering; MCX Feb gold buy ~27,000 zone, SL 26,400, target 28,800 (MCX gold trades ~₹1.2-1.3 lakh/10g - 27,000 may be a different contract or transcript may be wrong). Nickel Dec fut buy 1,468, SL 1,460, target 1,482.

**B. Rules**
- **B1. FII heavy index shorts (>90k contracts added) + thin cash buying -> don't buy Nifty gap-up; buy dips only while 25,485 holds; short below 25,485**  
  *Type:* intraday | *Market:* Nifty | *Timeframe:* 15-min/daily | *Entry:* Long on dip near 25,550 holding 25,485; short on break below 25,485 | *Stop:* Long: below 25,485; Short: above 25,550 | *Exit:* Long: 25,835 / 25,988; Short: 25,200 | *Conditions:* FII participant-wise index-futures short addition >90k contracts | *Data needed:* NSE participant-wise OI, FII cash, Nifty intraday | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Bank Nifty: long above 63,600 -> 64,110; short below 62,840 -> 62,500**  
  *Type:* intraday | *Market:* Bank Nifty | *Timeframe:* 15-min | *Entry:* Long > 63,600; short < 62,840 | *Stop:* Long: 63,000; Short: ~63,000 (Gemini's 63,550 stop is illogical - 700 pts risk for 340 pts target) | *Exit:* 64,110 / 62,500 | *Conditions:* none | *Data needed:* Bank Nifty intraday | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B3. BEL buy 410-411, SL 405, target 421**  
  *Type:* swing | *Market:* BEL | *Timeframe:* daily | *Entry:* 410-411 | *Stop:* 405 | *Exit:* 421 | *Conditions:* Defence breakout | *Data needed:* BEL daily | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B4. Bharat Forge buy ~1,770, SL 1,749, target 1,805**  
  *Type:* swing | *Market:* Bharat Forge | *Timeframe:* daily | *Entry:* 1,770 | *Stop:* 1,749 | *Exit:* 1,805 | *Conditions:* Base breakout | *Data needed:* Daily | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B5. Gold above $3,710 -> buy MCX Feb gold ~27,000, SL 26,400, target 28,800**  
  *Type:* futures | *Market:* MCX gold (contract unclear) / spot gold | *Timeframe:* daily | *Entry:* After spot gold > $3,710 | *Stop:* 26,400 | *Exit:* 28,800 | *Conditions:* Price unit may be wrong (transcript may be wrong) | *Data needed:* Spot gold + MCX contract | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B6. Nickel Dec futures buy 1,468, SL 1,460, target 1,482**  
  *Type:* futures | *Market:* MCX Nickel | *Timeframe:* intraday/daily | *Entry:* 1,468 | *Stop:* 1,460 | *Exit:* 1,482 | *Conditions:* none | *Data needed:* MCX nickel | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B7. RBI CRR relaxation -> long banks**  
  *Type:* macro | *Market:* Bank Nifty | *Timeframe:* event | *Entry:* On RBI CRR cut announcement | *Stop:* number not given | *Exit:* number not given | *Conditions:* Example: daily min CRR 99% -> 90% | *Data needed:* RBI event dates + Bank Nifty | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B8. Bull market: buy holding companies at steep NAV discount**  
  *Type:* investing | *Market:* Indian holding cos | *Timeframe:* long term | *Entry:* Discount size not given | *Stop:* number not given | *Exit:* When discount narrows / bull ends | *Conditions:* none | *Data needed:* Holdco price vs look-through NAV | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B9. Structural themes: aviation, critical mining, construction, logistics, protein, renewables, infra, cyber security**  
  *Type:* investing | *Market:* Indian themes | *Timeframe:* multi-year | *Entry:* Accumulate leaders | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- Nifty R 25,835 / 25,988-26,044; S 25,550-25,485; below 25,485 -> 25,200 — date/timeframe: session after video (~early Dec 2026)
- Bank Nifty above 63,600 -> 64,110; below 62,840 -> 62,500 — date/timeframe: same session
- BEL 421, Bharat Forge 1,805, Nickel 1,482, Gold 28,800 — date/timeframe: short term from ~early Dec 2026

**D. Comment:** New: concrete FII-short-addition (>90k contracts) filter against chasing gap-ups - testable with NSE participant OI. Weakness: one-off levels; gold contract price looks wrong; Gemini put an illogical stop on the Bank Nifty short.

---

### Video 13: Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal | CNBC Awaaz. | 4hewrzLoyMk
Useful: PARTLY

**A. Key points**
1. Apollo Hospitals (sector outperformer, high intraday momentum): buy 9300 CE at ₹268, SL ₹210, target ₹400.
2. Sona Comstar (near ATH, relative strength during market pullback, long build-up): buy 960 CE at ₹34, SL ₹24, target ₹50 (check strike vs spot - transcript may be wrong).
3. SBI Card (below 20, 40 and 200 DMA, persistent downtrend): buy 570 PE (monthly) at ₹24.50, SL ₹17, target ₹35 (check strike vs spot).

**B. Rules**
- **B1. Relative-strength call buy: stock holds near ATH during 2-3 day market pullback + long build-up -> buy CE**  
  *Type:* options | *Market:* Indian stock options | *Timeframe:* daily | *Entry:* Stock within X% of ATH (number not given) while Nifty down 2-3 days, price up + OI up; buy CE (example Sona 960 CE @34) | *Stop:* ~30% of premium (34 -> 24) | *Exit:* ~+47% premium (34 -> 50) | *Conditions:* Long build-up = price up & OI up | *Data needed:* Stock daily + F&O OI + option premium | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B2. Below 20, 40 and 200 DMA -> buy monthly PE**  
  *Type:* options | *Market:* Indian stock options | *Timeframe:* daily | *Entry:* Close < 20, 40, 200 DMA; buy monthly PE (example SBI Card 570 PE @24.50) | *Stop:* ~30% of premium (24.5 -> 17) | *Exit:* ~+43% (24.5 -> 35) | *Conditions:* none | *Data needed:* Daily OHLC + option premiums | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B3. Sector-outperformer intraday momentum -> buy CE**  
  *Type:* options | *Market:* Indian stock options | *Timeframe:* intraday | *Entry:* Example Apollo 9300 CE @268 | *Stop:* ~22% (268 -> 210) | *Exit:* ~+49% (268 -> 400) | *Conditions:* 'Outperformance' threshold not given | *Data needed:* Intraday prices, sector index | *Testable:* partly | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- Apollo 9300 CE -> ₹400; Sona 960 CE -> ₹50; SBI Card 570 PE -> ₹35 — date/timeframe: Dec 2026 series

**D. Comment:** Useful pattern: all three use ~22-30% premium stop and ~45-50% premium target, which can be tested generically. Weakness: entry filters are loose ('near ATH', 'outperformance'); strikes look inconsistent with typical spot prices - verify.

---

### Video 14: 2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195 | Podcast Wala | 4jAPj8HRhHk
Useful: PARTLY

**A. Key points**
1. Sharad Kohli warns: US debt (~$41 trillion) + Russia-NATO tension could cause a further 10-15% Nifty fall between October and March.
2. Save first: move 20% of income on arrival into a locked account; live on 80%.
3. '12th player': when crash risk rises, exit equity profits, sit in cash until clarity.
4. Crisis allocation: 30-40% gold+silver, 60-70% safe fixed income (RBI bonds, post office, bank FDs).
5. FD max ₹5 lakh per bank for DICGC cover (note: ₹5 lakh is per depositor per bank including interest).
6. Real estate: avoid ready flats for appreciation; buy land in growing Tier-2/3 suburbs.
7. Copper: no copper ETF in India; physical copper loses on scrap resale; use futures only.
8. Avoid crypto until India has clear law/investor protection.
9. Review whole portfolio every 3 months.

**B. Rules**
- **B1. Crisis allocation: 30-40% gold/silver, 60-70% safe debt, 0% equity**  
  *Type:* investing | *Market:* Indian multi-asset | *Timeframe:* quarterly | *Entry:* When macro/geopolitical crash risk is 'high' (signal not defined) | *Stop:* N/A | *Exit:* Rebalance when normalcy returns | *Conditions:* Signal undefined | *Data needed:* Gold, silver, G-sec, Nifty | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B2. Exit profitable equity and hold cash during crisis alerts ('12th player')**  
  *Type:* macro | *Market:* Indian equity | *Timeframe:* Oct-Mar window | *Entry:* On crisis alert (undefined) | *Stop:* N/A | *Exit:* Re-enter on 'clarity' (undefined) | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* Nifty -10-15% Oct-Mar (CLAIM) | *Clarity:* low
- **B3. FD <= ₹5 lakh per bank (principal + interest) for DICGC cover**  
  *Type:* other | *Market:* Bank FDs | *Timeframe:* N/A | *Entry:* At FD creation | *Stop:* N/A | *Exit:* N/A | *Conditions:* Per depositor per bank | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* high
- **B4. Save 20% of income on day of credit**  
  *Type:* other | *Market:* Personal finance | *Timeframe:* monthly | *Entry:* Salary day | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* high
- **B5. Copper exposure only via futures, not physical**  
  *Type:* other | *Market:* MCX copper | *Timeframe:* N/A | *Entry:* Futures only | *Stop:* number not given | *Exit:* Roll/settle monthly | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* medium
- **B6. Quarterly portfolio review**  
  *Type:* investing | *Market:* Portfolio | *Timeframe:* quarterly | *Entry:* Every 3 months | *Stop:* N/A | *Exit:* Rebalance | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- Further 10-15% Nifty fall — date/timeframe: Oct 2026 - Mar 2027 (assumed current cycle)

**D. Comment:** Mostly personal-finance and fear narrative; crash forecast is the trackable item. Weakness: 0% equity / 30-40% precious metals is extreme with no trigger defined; '2008 se bada crash' title vs only 10-15% forecast is inconsistent.

---

### Video 15: Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks | ADK WEALTH ( CPR TRADING ) | 57se5HYb-BM
Useful: YES

**A. Key points**
1. Bias: VWAP above Day's Open = bullish; VWAP below Day's Open = bearish.
2. Stock selection: narrow CPR = trending day (trade); wide CPR = range/zig-zag (avoid). Width threshold not given.
3. 'VIX levels' (levels derived from India VIX - likely expected-move bands; method not given): break of level 1 on strong candle -> target level 2; at level 3 market overbought/oversold -> no fresh breakout.
4. Entry confirmation: price crosses VWAP AND RSI(14) > 60 = high-conviction long.
5. Exit: 5-min close below Day's Open or key VIX level, or RSI drops below 60.
6. Re-entry: on a confirmed re-entry signal, quantity can be doubled to recover previous loss.

**B. Rules**
- **B1. Long: 5-min close above VWAP with RSI(14) > 60, while VWAP > Day's Open**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* 5-min close > VWAP AND RSI14 > 60 AND VWAP > Day open | *Stop:* 5-min close below VWAP / Day's Open | *Exit:* 5-min close < VWAP or RSI < 60; or square-off 3:15 PM | *Conditions:* Short mirror (RSI < 40?) - number not given | *Data needed:* 5-min OHLCV | *Testable:* yes | *Claim:* 'Sure-shot' (CLAIM) | *Clarity:* high
- **B2. VWAP vs Day's Open bias filter**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* Only longs when VWAP > open; only shorts when VWAP < open | *Stop:* 5-min close beyond Day's Open | *Exit:* Opposite condition | *Conditions:* none | *Data needed:* 5-min OHLCV | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B3. Narrow CPR stock selection**  
  *Type:* intraday | *Market:* NSE stocks | *Timeframe:* daily | *Entry:* Trade only stocks with narrow CPR; skip wide | *Stop:* CPR boundary | *Exit:* 3:15 PM / target | *Conditions:* CPR width% threshold not given (test e.g. < 0.25% of price) | *Data needed:* Prior-day H/L/C | *Testable:* yes | *Claim:* Narrow CPR = trending (CLAIM) | *Clarity:* medium
- **B4. VIX-level ladder: trade L1 break to L2; no fresh entry at L3**  
  *Type:* intraday | *Market:* Nifty | *Timeframe:* 5-min | *Entry:* Strong 5-min candle close beyond VIX level 1 | *Stop:* 5-min close back inside level 1 | *Exit:* Level 2 | *Conditions:* Level formula not given | *Data needed:* India VIX + Nifty open | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B5. Double quantity on confirmed re-entry after a stop-out**  
  *Type:* intraday | *Market:* Nifty / stocks | *Timeframe:* 5-min | *Entry:* Re-entry signal (VWAP cross + RSI > 60) | *Stop:* Same as setup | *Exit:* Same as setup | *Conditions:* Martingale-like - high risk | *Data needed:* Trade log | *Testable:* yes | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Simple, fully mechanical core (VWAP vs open + RSI 60) - good to backtest. Weakness: 'VIX levels' undefined; short-side RSI level missing; doubling size after a loss is martingale behaviour and can blow up drawdown.

---

### Video 16: Fact Check: 'Silver Eyes $50 as Industrial Demand Grows' | Silver Slayer | 5FFHu0c17xY
Useful: PARTLY

**A. Key points**
1. Silver is more volatile than gold because its market cap and liquidity are much smaller.
2. Gold/Silver ratio stayed in 75-90 range since July 2020; near 85-90 silver catch-up rally more likely.
3. 'No landing' (resilient GDP + rate cuts) favours silver over gold: monetary + industrial (solar, EV, LED, medical) demand.
4. UBS guideline: at least 5% gold in a diversified portfolio.
5. CLAIM: ~770 million oz cumulative physical deficit over last 4 years; mine supply inelastic (by-product).

**B. Rules**
- **B1. G/S ratio at 85-90 -> overweight silver vs gold; exit near 75**  
  *Type:* positional | *Market:* Gold vs silver (MCX or ETFs) | *Timeframe:* weekly | *Entry:* Ratio >= 85 | *Stop:* number not given | *Exit:* Ratio ~75 | *Conditions:* Valid while 75-90 regime holds (may have broken in 2025-26) | *Data needed:* Gold & silver daily prices | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Hold >= 5% gold in diversified portfolio**  
  *Type:* investing | *Market:* Gold ETF | *Timeframe:* annual rebalance | *Entry:* Rebalance to 5% | *Stop:* N/A | *Exit:* Trim when far above 5% | *Conditions:* none | *Data needed:* none | *Testable:* partly | *Claim:* none | *Clarity:* high
- **B3. 'No landing' regime -> prefer silver over gold**  
  *Type:* macro | *Market:* Silver vs gold | *Timeframe:* monthly | *Entry:* GDP resilient + rate cuts (thresholds not given) | *Stop:* number not given | *Exit:* Cycle peak | *Conditions:* none | *Data needed:* GDP, policy rates, PMI | *Testable:* partly | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- Silver toward $50 (title claim being fact-checked) — date/timeframe: number not given

**D. Comment:** Ratio mean-reversion is testable and simple. Weakness: a 6-year range is not proof of a stable band; if silver's 2025-26 rally pushed the ratio far below 75, the regime rule needs updating.

---

### Video 17: India's Economic Roadmap: Experts Discuss Growth, Jobs And Investment | India Today Conclave-Mumbai | India Today | 5TPBSb_rfnw
Useful: PARTLY

**A. Key points**
1. Panel: Sajid Chinoy, Soumya Kanti Ghosh, Ajit Ranade, Madan Sabnavis.
2. 8-10 crore people join workforce next decade; growth is getting capital-intensive (AI, automation) -> need labour-intensive growth.
3. Per-capita USD growth last decade 5.9%; high-income by 2047 needs 7.9% for 22 years. CLAIM: only 13 countries ever sustained 8% per-capita growth for 20 years, all export-led.
4. Private GFCF stuck at 23-25% of GDP; tax cuts did not trigger capex because demand clarity/capacity use is the constraint.
5. Capacity utilisation ~75-76% for 10 years, hurt by cheap (Chinese) imports.
6. Corporates deleveraged: debt ~₹17 lakh cr vs cash ~₹18 lakh cr; deleveraging comes before capex.
7. Agriculture employs 45-50%; value-added agri exports potential (Netherlands $140B vs India $35-40B).
8. Net FDI fell from ~$40B to near zero.

**B. Rules**
- **B1. Private capex upcycle only after capacity utilisation rises clearly above the 75-76% plateau with sustained demand**  
  *Type:* macro | *Market:* Indian capex/capital goods stocks | *Timeframe:* quarterly | *Entry:* Watch RBI OBICUS capacity utilisation; trigger level not given (Gemini wrongly said 'above 75-76%' - that is the stagnant level) | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* RBI OBICUS, capex data | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B2. Corporate cash >= debt phase precedes capex**  
  *Type:* macro | *Market:* India Inc | *Timeframe:* annual | *Entry:* Description, not trade signal | *Stop:* N/A | *Exit:* N/A | *Conditions:* Cash ₹18L cr vs debt ₹17L cr | *Data needed:* Aggregate balance sheets | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B3. 8% per-capita growth for 20 years requires export growth**  
  *Type:* macro | *Market:* India | *Timeframe:* multi-year | *Entry:* Description | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* World Bank data | *Testable:* no | *Claim:* 13 countries, all export-led (CLAIM) | *Clarity:* medium
- **B4. Value-added agri (dairy, poultry, processing) > crop farming for growth/exports**  
  *Type:* investing | *Market:* Agri-processing theme | *Timeframe:* multi-year | *Entry:* Qualitative | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- India needs 7.9% per-capita USD growth to be high-income — date/timeframe: 2047

**D. Comment:** Good macro context, no trades. Useful watch-item: capacity utilisation as the capex-cycle trigger for capital-goods stocks. Gemini mis-stated the threshold.

---

### Video 18: Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!! | Hot Commodities | 5lu-f5WylPY
Useful: PARTLY

**A. Key points**
1. Silver went parabolic (notes say doubled in 6 weeks, '$25-35 to $100' - inconsistent, transcript may be wrong), then sharp correction from retail chasing.
2. 6 years of continuous physical silver deficit (industrial, electronics, renewables).
3. Institutions that can't hold bullion buy GDX, SIL, Newmont, Wheaton in sell-offs -> miners fall less and bounce first.
4. Oil cost relative to gold/silver is ~1/4 of 2008-2011 level -> strong miner margins.
5. Fed hikes don't hurt gold: 1975-1980 rates up to 19% yet gold $50 -> $850, silver to $50 (gold was ~$140-180 in 1975, not $50 - transcript may be wrong).
6. US M2 money supply growth is a better gold predictor than Fed funds rate.
7. Money-centre banks breaking support before index = leading crash signal.
8. Index breaking >3% below its annual momentum baseline after a sell signal = primary bear market.
9. MA crossovers whipsaw; use 3-point trendline breaks on a price-to-MA momentum oscillator instead.

**B. Rules**
- **B1. Miner divergence: metal makes new low, GDX/SIL hold prior low -> buy miners**  
  *Type:* swing | *Market:* GDX, SIL, large miners | *Timeframe:* daily | *Entry:* Metal lower low + miner higher/equal low | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* Gold, silver, GDX, SIL daily | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Buy miners when oil/gold ratio is in multi-decade low zone**  
  *Type:* investing | *Market:* Gold/silver miners | *Timeframe:* monthly | *Entry:* Oil/gold ratio in bottom zone (quantile not given) | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* WTI, gold monthly | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Rate hikes are not a gold short signal while M2 grows**  
  *Type:* macro | *Market:* Gold | *Timeframe:* monthly | *Entry:* Stay long gold during hikes if M2 rising | *Stop:* number not given | *Exit:* number not given | *Conditions:* Gemini's '>5-6% YoY M2' threshold not from speaker | *Data needed:* FRED M2, gold | *Testable:* partly | *Claim:* Gold rose through 1975-80 hikes (single anecdote, CLAIM) | *Clarity:* medium
- **B4. Bank index breaks support before broad index -> hedge/short broad index**  
  *Type:* macro | *Market:* S&P 500 / Nifty vs bank index | *Timeframe:* daily/weekly | *Entry:* Bank index support break while broad index above its support | *Stop:* number not given | *Exit:* number not given | *Conditions:* Support definition not given | *Data needed:* Index data | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B5. Index closes >3% below 1-year momentum baseline after sell signal -> primary bear market**  
  *Type:* macro | *Market:* Broad index | *Timeframe:* weekly | *Entry:* Close > 3% below 'annual momentum line' (assume 250-day MA) | *Stop:* number not given | *Exit:* number not given | *Conditions:* 'Sell signal' undefined | *Data needed:* Index daily | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B6. Use 3-point trendline break on price/MA oscillator instead of MA crossover**  
  *Type:* swing | *Market:* Any index/stock | *Timeframe:* daily/weekly | *Entry:* Oscillator breaks 3-touch trendline | *Stop:* number not given | *Exit:* Opposite oscillator trendline break | *Conditions:* Oscillator formula not given (e.g. price/200DMA) | *Data needed:* Price data | *Testable:* partly | *Claim:* Fewer whipsaws (CLAIM) | *Clarity:* low
- **B7. Don't chase parabolic moves (2x in 6 weeks); buy in base consolidation**  
  *Type:* other | *Market:* Silver | *Timeframe:* weekly | *Entry:* Accumulate in base | *Stop:* number not given | *Exit:* number not given | *Conditions:* none | *Data needed:* none | *Testable:* partly | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Miner-vs-metal divergence and the 3%-below-annual-baseline bear filter are new and testable. Weakness: historical numbers look wrong (gold 1975, Fed 19% was 1980-81); 'backtest' is one anecdote; oscillator and sell signal undefined.

---

### Video 19: Perfect Entry, Stoploss & Profit Booking Strategy | Trading System Hindi | Chart Seekhe | Chart Seekhe | 6eaS2XGNsvQ
Useful: PARTLY

**A. Key points**
1. Trade only with trend (buy uptrend, avoid/short downtrend).
2. After breakout, enter on retest near support: breakout at 100 -> buy only in 98-100 zone, don't chase.
3. Stop just below key support (example entry 100, support 95, SL 94).
4. Tiered booking: T1 book 30% and move SL to entry; T2 book 30% and move SL to T1; T3 book last 40% (SL at T2).
5. Averaging: second entry with smaller quantity; never average down longs in a falling market.

**B. Rules**
- **B1. Breakout-retest entry within 2% below breakout level**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily | *Entry:* Breakout at B, then buy in [0.98B, B] on retest | *Stop:* 1 point (or ~1%) below support | *Exit:* T1/T2/T3 (levels number not given) | *Conditions:* Uptrend only (definition not given) | *Data needed:* Daily OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B2. 30/30/40 tiered exit with stepping stop**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily | *Entry:* Same as above | *Stop:* Initial below support -> entry after T1 -> T1 after T2 | *Exit:* 30% at T1, 30% at T2, 40% at T3 | *Conditions:* Targets undefined - test as 1R/2R/3R | *Data needed:* Daily OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Add only smaller second lots and never average down in a downtrend**  
  *Type:* other | *Market:* Stocks | *Timeframe:* any | *Entry:* Second entry < first quantity | *Stop:* Support | *Exit:* System exits | *Conditions:* none | *Data needed:* none | *Testable:* partly | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Exit ladder (30/30/40 + stop steps) is a concrete money-management rule worth testing against a single exit. Weakness: T1-T3 never defined; 'retest zone 98-100' only makes sense in % terms (2%).

---

### Video 20: Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend | SOIC | 7C0_cN9G5Aw
Useful: PARTLY

**A. Key points**
1. 3 pillars: external opportunity (big tailwind e.g. IT/generic pharma/CRAMS shift to India), competitive advantage (brand trust e.g. Titan/Tanishq, pricing power, high ROCE), scalability (8-10 year runway).
2. Avoid sectors with big opportunity but no moat (road construction/infra) - low ROCE.
3. Concentration is an outcome: winners grow to 30-40%+ in 10-15 years (Titan ~34% of RJ portfolio); top 4-5 stocks = 65-70%.
4. Size positions so one mistake doesn't end you.
5. Every 3-5 years compare active portfolio vs index/MF; if not beating, move to MF/SIP.
6. CLAIM: Indian household equity allocation only ~2% of savings -> long-term uptrend from financialisation.

**B. Rules**
- **B1. 3-pillar multibagger screen: tailwind + moat (high ROCE) + 5-10 yr runway**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* annual | *Entry:* Gemini adds PE ~9-10x and ROCE >20-30% - verify, may be Gemini-added | *Stop:* N/A | *Exit:* When runway/industry structure ends | *Conditions:* none | *Data needed:* ROCE, PE, sector data | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B2. Avoid high-opportunity, low-moat sectors (road/infra construction)**  
  *Type:* investing | *Market:* Indian stocks | *Timeframe:* N/A | *Entry:* Exclusion | *Stop:* N/A | *Exit:* N/A | *Conditions:* Low ROCE | *Data needed:* ROCE by sector | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Let winners grow to 30-40% of portfolio; don't trim only for weight**  
  *Type:* investing | *Market:* Portfolio | *Timeframe:* multi-year | *Entry:* N/A | *Stop:* N/A | *Exit:* Only if fundamentals break | *Conditions:* none | *Data needed:* Portfolio data | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. Every 3-5 years compare active portfolio CAGR vs index; switch to passive if lagging**  
  *Type:* investing | *Market:* Portfolio | *Timeframe:* 3-5 years | *Entry:* Rolling review | *Stop:* N/A | *Exit:* Move to index/MF if active < benchmark | *Conditions:* none | *Data needed:* Portfolio CAGR, Nifty TRI | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B5. Size so a single failure doesn't threaten survival**  
  *Type:* other | *Market:* Portfolio | *Timeframe:* N/A | *Entry:* Size limit not given | *Stop:* number not given | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** The 3-5 year active-vs-passive review is the most practical rule. Weakness: letting one stock reach 30-40% works with hindsight (survivorship of Titan); thresholds in Gemini rules may not come from the video.

---

### Video 21: Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | 7Drzg13j41k
Useful: YES

**A. Key points**
1. Crude slipping to $90-92 (10-week low) = positive for equities, paints (Asian Paints) and aviation (IndiGo).
2. CLAIM: FIIs net bought ₹50,000 cr+ in first 11 sessions of November (one day ₹7,200 cr+).
3. JP Morgan Gen Z (18-34) report: Physics Wallah, Meesho, Groww, Nykaa, Swiggy top platforms; Nykaa, Swiggy, PW long-term drivers.
4. Motilal Oswal banks: NIMs improve from Q4 after Q2 hit; PSU banks NII +17% (SBI top), private banks ~22% earnings growth (Kotak top).
5. Cochin Shipyard: Q2 EBITDA -31% to ₹51 cr (vs ₹74 cr); FY28 PE ~27x = expensive.
6. GAIL: inverse H&S breakout at ₹172, now ₹188 (15-month high).
7. Indian Bank: 5 straight sessions of higher highs & higher lows.
8. Trent: testing multi-month falling trendline; close above ₹3,120 (+2%) = reversal signal.
9. Promoter open-market buying: Ramkrishna Forgings 25,000 shares, Globus Spirits 6,600 shares.
10. HDFC Life: 30% below peak; FII holding 24.8% -> 18.75%; reversal candidate.
11. Matrimony.com Q2: revenue +18% YoY, PAT ₹8 cr -> ₹21 cr, EBITDA margin 10.5% -> 22.5%.

**B. Rules**
- **B1. Crude at 10-week low -> long paints & aviation**  
  *Type:* swing | *Market:* Asian Paints, InterGlobe Aviation | *Timeframe:* daily | *Entry:* Crude (Brent/NYMEX) closes at 10-week low; buy next day | *Stop:* Gemini: 5-day swing low (not from speaker) | *Exit:* Gemini: crude > $97 (not from speaker) | *Conditions:* none | *Data needed:* Crude daily, stock daily | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. FII net buying > ₹50,000 cr in first 11 sessions of month -> long index/banks**  
  *Type:* swing | *Market:* Nifty / Bank Nifty | *Timeframe:* daily | *Entry:* Month-to-date FII net > ₹50,000 cr (threshold from this one instance) | *Stop:* Gemini: index swing low | *Exit:* Gemini: month-end or FII flow turns negative | *Conditions:* Small sample | *Data needed:* NSE FII daily flows | *Testable:* yes | *Claim:* Confirms liquidity reversal (CLAIM) | *Clarity:* medium
- **B3. Inverse H&S neckline breakout to 15-month high -> trend continuation (GAIL)**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily | *Entry:* Daily close above neckline (GAIL ₹172) | *Stop:* Gemini: below right shoulder low | *Exit:* Gemini: measured move (head-to-neckline) | *Conditions:* none | *Data needed:* Daily OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B4. 5 consecutive higher-high/higher-low days -> buy break of 5th day high**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily | *Entry:* Break of day-5 high after 5 HH/HL days (Indian Bank) | *Stop:* Previous day low | *Exit:* Exit on first close/trade below prior day low | *Conditions:* Gemini-defined exits | *Data needed:* Daily OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B5. Falling trendline break with >= +2% day -> early reversal buy (Trent > ₹3,120)**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily | *Entry:* Close above multi-month falling trendline with >= 2% gain | *Stop:* Breakout candle low | *Exit:* Next horizontal resistance | *Conditions:* none | *Data needed:* Daily OHLC | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B6. Quarterly turnaround: EBITDA margin up > 10 pp YoY and PAT up >= 100% -> buy**  
  *Type:* swing | *Market:* Small/mid caps | *Timeframe:* quarterly | *Entry:* Close of results day (Matrimony.com example) | *Stop:* Gemini: 5% below results-day low (not from speaker) | *Exit:* Gemini: +15-20% or next-quarter margin drop | *Conditions:* none | *Data needed:* Quarterly results + daily prices | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B7. Promoter open-market purchase disclosure -> buy**  
  *Type:* swing | *Market:* NSE stocks | *Timeframe:* event | *Entry:* Close on disclosure date | *Stop:* Disclosure-day low (Gemini) | *Exit:* Gemini: +10-15% or 1-3 months | *Conditions:* Exclude ESOP/warrant/inter-se transfers | *Data needed:* SAST/PIT disclosures | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B8. Gen Z consumer internet (Nykaa, Swiggy, PW) as long-term growth basket**  
  *Type:* investing | *Market:* Indian new-age stocks | *Timeframe:* multi-year | *Entry:* Qualitative | *Stop:* number not given | *Exit:* Growth slowdown | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* low

**C. Forecasts to track**
- GAIL above ₹172 neckline continues higher — date/timeframe: number not given
- Trent reversal if close > ₹3,120 — date/timeframe: Nov-Dec 2026
- PSU bank NII +17%, private bank earnings ~22%; NIMs improve from Q4 — date/timeframe: FY26-28 (as stated)
- HDFC Life reversal — date/timeframe: number not given

**D. Comment:** Several event rules (promoter buying, turnaround margins, crude 10-week low) are mechanical and backtestable with Indian data. Big caution: all exits/stops here were invented by Gemini, not stated by speakers - mark them as test assumptions.

---

### Video 22: NIFTY Big Rally Ahead? || RBI & Fed Decisions || Monday Market Prediction || AS Chakravarthy | SocialPost Stock Market | 7MmH6r-HLgE
Useful: YES

**A. Key points**
1. CLAIM: RBI hiked repo 50 bps, 5.50% -> 6.00%; Q3 FY27 inflation projected >6.3%, household inflation >10%, growth ~7.5% (verify - conflicts with other videos' easing narrative).
2. Rate hikes raise bank NIMs immediately; with Bank Nifty PE ~14x, hike removes uncertainty -> bank rally.
3. Expected Fed hike 25 bps (3.75-4.00% -> 4.00-4.25%); US 2Y 4.84%, 10Y 5.01%; DXY >105, USD/INR >93; pressure on gold.
4. Global AI profit-booking -> money rotates into cheaper EM/Indian IT.
5. FII net buy ₹6,645.45 cr and DII ₹104 cr described as 'low' (₹6,645 cr is actually large - transcript/notes may be wrong).
6. Nifty close 25,698.90. Resistance: 25,800 / 25,875 / 26,075 / 26,150-26,375 (27,000 if Bank Nifty +2,000).
7. Support: 25,500 / 25,350 / 25,050 / 24,840-24,500 (gap-fill zone).

**B. Rules**
- **B1. Don't short banks in a hike cycle when Bank Nifty PE ~14x; buy dips**  
  *Type:* positional | *Market:* Bank Nifty | *Timeframe:* daily | *Entry:* Long on dips/support | *Stop:* Recent swing low | *Exit:* Major resistance / PE expansion | *Conditions:* PE threshold 14x | *Data needed:* Bank Nifty PE history, RBI rate history | *Testable:* partly | *Claim:* Hikes -> NIM up -> bank rally (CLAIM) | *Clarity:* medium
- **B2. Fed hike + US10Y > 5.0% + DXY > 105 -> short gold, long USD/INR**  
  *Type:* macro | *Market:* Gold, USD/INR | *Timeframe:* daily/weekly | *Entry:* After Fed hike with US10Y > 5% and DXY > 105 | *Stop:* DXY back below breakdown level (number not given) | *Exit:* When yields peak / Fed pivots | *Conditions:* none | *Data needed:* FRED yields, DXY, gold, USDINR | *Testable:* yes | *Claim:* USD/INR > 93 (CLAIM) | *Clarity:* medium
- **B3. Global AI stock profit-booking -> long Nifty IT**  
  *Type:* swing | *Market:* Nifty IT | *Timeframe:* weekly | *Entry:* After weekly drawdown in global AI stocks (size not given) | *Stop:* Nifty IT swing low | *Exit:* Resistance / RS fades | *Conditions:* Define drawdown e.g. NDX/SOX weekly -5% (not given) | *Data needed:* Nasdaq/SOX + Nifty IT | *Testable:* partly | *Claim:* Rotation EM IT (CLAIM) | *Clarity:* low
- **B4. Nifty weekly levels: long > 25,800 to 25,875/26,075/26,150; short < 25,500 to 25,350/25,050/24,840**  
  *Type:* swing | *Market:* Nifty | *Timeframe:* daily/weekly | *Entry:* Long above 25,800; short below 25,500 | *Stop:* Gemini: 50-70 pts beyond level (not clearly from speaker) | *Exit:* Listed target ladders | *Conditions:* Valid for week after video | *Data needed:* Nifty daily | *Testable:* yes | *Claim:* none | *Clarity:* high

**C. Forecasts to track**
- Nifty: R 25,800/25,875/26,075/26,150-26,375; S 25,500/25,350/25,050/24,840-24,500 — date/timeframe: week of ~7 Dec 2026
- Nifty 27,000 if Bank Nifty gains 2,000 pts — date/timeframe: number not given
- USD/INR > 93, DXY > 105, gold under pressure after Fed hike — date/timeframe: Dec 2026
- Bank rally on NIM expansion — date/timeframe: number not given

**D. Comment:** Clean level ladder and a testable intermarket rule (Fed hike + yields + DXY -> gold down). Weakness: macro facts (RBI hike to 6%, Fed hike) must be verified - they conflict with easing talk elsewhere; 'FII ₹6,645 cr = low' is illogical.

---

### Video 23: Best ETF Trading strategy | Make Regular income from Stock Market | PANKIL MAHESHWARI | 7orrjZtrQzw
Useful: YES

**A. Key points**
1. ETF swing + averaging strategy backtested 4 Jan 2018 - 30 Oct 2023 (69 months) on 12 Indian ETFs.
2. Split capital into 5-10 equal parts (backtest: 10).
3. Setup A (5% step): buy part 1; add next part at -5%, -10%, -15% ... (from average / first price - ambiguous); exit 100% when whole position is +5% on average cost.
4. Setup B (2% step): add every -2%; same +5% full exit; faster rotation.
5. Run on 10-12 liquid, low-correlation ETFs (index, sector, gold, silver); park 50-80% idle capital in Liquid BeES and draw from it only when an add is triggered.
6. CLAIM (Nifty BeES, 5% step): 114 target hits in ~5 yrs, avg holding 18 days, max 3 installments needed, XIRR 67% vs buy-and-hold 12.32%.
7. Averaging down is acceptable only in diversified ETFs (50-60 stocks), never single stocks.

**B. Rules**
- **B1. ETF grid 5%: 10 parts, add a part every -5% step, sell all at +5% on average cost**  
  *Type:* swing | *Market:* Indian ETFs (Nifty BeES etc.) | *Timeframe:* daily | *Entry:* Part 1 at market; add at -5%/-10%/-15%... (reference price must be fixed: first price vs average) | *Stop:* none (no stop by design) | *Exit:* Full exit at +5% on average cost | *Conditions:* Max 10 parts | *Data needed:* Daily ETF closes 2018-present | *Testable:* yes | *Claim:* 114 wins, 18-day avg hold, max 3 adds, XIRR 67% vs 12.32% (CLAIM) | *Clarity:* high
- **B2. ETF grid 2%: add every -2%, sell all at +5%**  
  *Type:* swing | *Market:* Indian ETFs | *Timeframe:* daily | *Entry:* Part 1 then add each -2% step | *Stop:* none | *Exit:* Full exit at +5% | *Conditions:* Max 10 parts | *Data needed:* Daily ETF closes | *Testable:* yes | *Claim:* Faster rotation (CLAIM) | *Clarity:* high
- **B3. Run grid on 10-12 uncorrelated ETFs, park 50-80% in Liquid BeES**  
  *Type:* swing | *Market:* Indian ETFs + Liquid BeES | *Timeframe:* daily | *Entry:* Deploy part 1 in each ETF, rest in liquid ETF | *Stop:* none | *Exit:* Proceeds back to liquid ETF | *Conditions:* none | *Data needed:* ETF + Liquid BeES NAV | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B4. No-stop averaging only on diversified ETFs, never single stocks**  
  *Type:* other | *Market:* ETFs vs stocks | *Timeframe:* N/A | *Entry:* Rule of scope | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* no | *Claim:* none | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Fully mechanical and cheap to test - high priority. Weakness: 67% XIRR is on deployed cash only; with 50-80% parked in liquid funds, return on total capital is far lower (114 x 5% on one-tenth tranches is ~57% over ~6 yrs, ~8%/yr). 'Max 3 installments' through the Mar-2020 crash (-38%) looks implausible - verify.

---

### Video 24: Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off | CNBC International | 7quVYyWJcio
Useful: PARTLY

**A. Key points**
1. Silver history: parabolic spikes then violent mean reversion (Jan 1980 Hunt brothers, April 2011 QE/debt-ceiling, recent squeezes).
2. Gold/Silver ratio > 100 historically preceded strong silver outperformance.
3. LBMA vault silver inventory fell ~33%; overnight lease/borrow rate spiked up to 200% annualised = physical squeeze.
4. India: monsoon harvest ends late Sep-early Oct -> rural cash before Diwali/weddings; when gold is too costly demand shifts to silver. CLAIM: India uses ~4,000 t/yr, ~80% imported.
5. Only ~28% of mine supply is primary silver; 72% is by-product of copper, zinc, lead, gold -> supply can't respond quickly.
6. 50-60% of demand is industrial (solar, EVs 25-50 g per car, up to 1 kg in solid-state batteries, AI hardware) -> structural deficit.

**B. Rules**
- **B1. G/S ratio > 100 -> long silver vs gold**  
  *Type:* positional | *Market:* Silver vs gold | *Timeframe:* weekly | *Entry:* Ratio > 100 | *Stop:* Ratio keeps extending (level number not given) | *Exit:* Ratio back to 60-70 (Gemini; speaker exit not given) | *Conditions:* none | *Data needed:* Gold & silver prices since 1970s | *Testable:* yes | *Claim:* Silver strongly outperforms (CLAIM) | *Clarity:* high
- **B2. Silver lease rate spike + falling LBMA stocks = squeeze; don't short, follow upside**  
  *Type:* futures | *Market:* Silver | *Timeframe:* daily | *Entry:* Lease rate abnormally high (speaker: up to 200%; Gemini: >50-100%) + LBMA stock falling | *Stop:* number not given | *Exit:* Lease rate normalises (Gemini: <10%) | *Conditions:* none | *Data needed:* LBMA vault data, silver lease rates | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B3. Indian seasonal silver long late Sep -> Diwali**  
  *Type:* futures | *Market:* MCX silver | *Timeframe:* daily | *Entry:* Late September (after harvest) | *Stop:* number not given | *Exit:* End of Diwali week | *Conditions:* Stronger if gold very expensive | *Data needed:* MCX silver daily + Diwali dates | *Testable:* yes | *Claim:* Seasonal demand surge (CLAIM) | *Clarity:* high
- **B4. Parabolic silver: tight trailing stop, exit on first major breakdown candle**  
  *Type:* futures | *Market:* Silver | *Timeframe:* daily/weekly | *Entry:* Trend continuation in parabolic phase | *Stop:* Prior swing low / previous week low | *Exit:* First distribution/breakdown close | *Conditions:* 'Parabolic' not defined | *Data needed:* Silver prices | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B5. Silver supply is inelastic (72% by-product)**  
  *Type:* macro | *Market:* Silver | *Timeframe:* multi-year | *Entry:* Context only | *Stop:* N/A | *Exit:* N/A | *Conditions:* none | *Data needed:* Silver Institute data | *Testable:* no | *Claim:* 28%/72% split (CLAIM) | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Diwali seasonal window and G/S > 100 are clear, testable rules. Weakness: G/S > 100 has occurred only a few times (small sample); many exit numbers were added by Gemini.

---

### Video 25: Learn F&O Trading from Scratch to Pro Full Masterclass | Anant Ladha | 7rNAcKFEtnI
Useful: YES

**A. Key points**
1. CLAIM: index F&O is sideways ~16 of every 20 sessions -> pattern breakouts trap; F&O edge = reversals at liquidity extremes; cash-equity swing = breakouts.
2. 'Injection' candle (wick/body profile, colour secondary): bullish = small upper wick, long lower wick, body 55-85% of total range; body >90% or <30% = invalid. Bearish = mirror.
3. Support/trendline is high-probability for reversal only after 3 separate bullish injection candles appear during the down move, at progressively lower prices (not clustered). Mirror for resistance.
4. Four-Flag Whale reversal (30-min/intraday): 4 consecutive tight candles in same range at support, alternating R-G-R-G, two larger boundary candles; breakout above cluster = reversal.
5. Targets by participant: Whale >= 300 pts intraday, ~950 pts positional (Nifty); Shark (sweeps, M/W divergence) ~191-200 pts; Stag 80-120 pts. BTC whale 1,700-4,000 pts.
6. Gold (XAU/USD): after 2 consecutive stop-outs from liquidity sweeps in a valid bias, the 3rd entry same direction has very high win rate; target 80 points (unit unclear: $8 or $80).

**B. Rules**
- **B1. Injection candle definition: body 55-85% of range, long lower wick, small upper wick (bull); mirror (bear)**  
  *Type:* other | *Market:* Nifty / any | *Timeframe:* 15-min/30-min | *Entry:* Building block | *Stop:* N/A | *Exit:* N/A | *Conditions:* Body >90% or <30% invalid; 'small/long wick' ratios not given | *Data needed:* OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. 3 bullish injection candles at descending levels into support -> long reversal**  
  *Type:* intraday | *Market:* Nifty F&O | *Timeframe:* 15-min/30-min | *Entry:* On reaction at support after 3rd distinct bullish injection candle | *Stop:* Below 3rd injection candle low / support | *Exit:* Prior swing high; 191-300 Nifty pts | *Conditions:* Candles must not cluster at same price | *Data needed:* Nifty intraday OHLC | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B3. 3 bearish injection candles into resistance -> short reversal**  
  *Type:* intraday | *Market:* Nifty F&O | *Timeframe:* 15-min/30-min | *Entry:* On test of resistance after 3 bearish injections | *Stop:* Above highest injection wick | *Exit:* Prior support; 200-300 pts | *Conditions:* same | *Data needed:* same | *Testable:* yes | *Claim:* none | *Clarity:* medium
- **B4. Four-Flag Whale: 4 alternating tight candles at support, buy close above cluster high**  
  *Type:* intraday/positional | *Market:* Nifty, BTC | *Timeframe:* 30-min | *Entry:* Close above high of the 4-candle box | *Stop:* Below box low | *Exit:* Nifty 300 (intraday) to 950 pts; BTC 1,700-4,000 | *Conditions:* 'Tight' not quantified | *Data needed:* 30-min OHLC | *Testable:* yes | *Claim:* Whale move >= 300 pts (CLAIM) | *Clarity:* medium
- **B5. Fixed targets by pattern class: Stag 80-120, Shark 191-200, Whale 300/950 Nifty pts**  
  *Type:* intraday | *Market:* Nifty | *Timeframe:* intraday | *Entry:* Per pattern | *Stop:* Pattern invalidation | *Exit:* Fixed point targets | *Conditions:* Shark/Stag patterns not fully defined | *Data needed:* Nifty intraday | *Testable:* partly | *Claim:* none | *Clarity:* low
- **B6. Gold: after exactly 2 consecutive sweep stop-outs, take 3rd entry same direction, target 80 pts**  
  *Type:* intraday | *Market:* XAU/USD | *Timeframe:* intraday | *Entry:* 3rd entry after price re-enters structure | *Stop:* Beyond 2nd sweep wick | *Exit:* 80 points (unit unclear) | *Conditions:* Valid directional bias required | *Data needed:* XAU/USD intraday | *Testable:* partly | *Claim:* Very high win rate (CLAIM) | *Clarity:* low
- **B7. No breakout trading in index F&O; use reversals (market sideways 16/20 days)**  
  *Type:* other | *Market:* Nifty F&O | *Timeframe:* daily | *Entry:* Regime rule | *Stop:* Outside liquidity zone | *Exit:* Opposite range boundary | *Conditions:* Define 'sideways' (e.g. daily range < X%) | *Data needed:* Nifty daily | *Testable:* yes | *Claim:* Sideways 80% of days (CLAIM) | *Clarity:* medium

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Injection-candle and 4-candle cluster are rare, numerically defined candle rules - good to code. Weakness: 'shark/stag' patterns and wick ratios not defined; the 16/20 sideways claim depends entirely on definition; gold 80-point unit ambiguous.

---

### Video 26: How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil) | Financial Wisdom | 8JLNl5OcrYY
Useful: YES

**A. Key points**
1. Minervini VCP: Stage 2 (price > 50 DMA and 200 DMA, 200 DMA rising); >= 3 contractions (e.g. 15-20%, 8-12%, 3-8%) with falling volume; buy intraday break of pivot high (no wait for close) on volume 40-50% above average; stop 3-7% (below last pullback low).
2. Qullamaggie: stock up 30-100% in last 12 weeks; high volume up-days, low volume pullbacks; respects 10/20/50 MA; entry on consolidation trendline break or opening-range high (1/5/60-min) on breakout day; stop = breakout-day low (2-3% risk). CLAIM: win rate 20-25%, R:R 5x-20x.
3. Qullamaggie sizing: 10-20% of portfolio per position; risk 0.3-0.5% of account per trade.
4. Darvas: new 52-week high, then box (weeks/months); buy-stop just above box top on high volume; stop 5-8% below entry inside box.
5. Darvas pyramiding: add on breakout of next higher box; trail stop into new box.
6. Speaker's own: weekly lateral consolidation; buy when weekly candle CLOSES above resistance; stop at box mid-point keeping risk < 8%.
7. O'Neil cup & handle: prior advance >= 30%; cup 7-65 weeks, depth 12-33%; handle 1-5 weeks in upper part, volume drying; buy pivot break on volume >= 50% above average; stop 4-8% below entry.

**B. Rules**
- **B1. Minervini VCP breakout**  
  *Type:* swing/positional | *Market:* Stocks | *Timeframe:* daily | *Entry:* Price > 50DMA > 200DMA, 200DMA rising; >= 3 contractions shrinking (15-20%, 8-12%, 3-8%) with falling volume; buy intraday pivot break with volume >= 40-50% above 50-day avg | *Stop:* 3-7% below entry (last contraction low) | *Exit:* Trailing stop (Gemini's '5-20x R:R' is a result, not a rule) | *Conditions:* none | *Data needed:* Daily OHLCV | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B2. Qullamaggie momentum breakout**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily + intraday | *Entry:* Stock +30-100% in last 12 weeks; orderly consolidation respecting 10/20/50 MA; buy break of opening-range high (1/5/60-min) or trendline on breakout day | *Stop:* Low of breakout day (~2-3% risk) | *Exit:* Trail (MA-based, not specified in notes) | *Conditions:* none | *Data needed:* Daily + intraday OHLCV | *Testable:* yes | *Claim:* Win 20-25%, R:R 5-20x (CLAIM) | *Clarity:* high
- **B3. Qullamaggie sizing: 10-20% per position, risk 0.3-0.5% of account per trade**  
  *Type:* other | *Market:* Any | *Timeframe:* N/A | *Entry:* Position size = min(10-20% of equity, risk 0.3-0.5% / stop distance) | *Stop:* as setup | *Exit:* N/A | *Conditions:* none | *Data needed:* none | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B4. Darvas box after new 52-week high, buy-stop above box top**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily/weekly | *Entry:* Buy-stop slightly above box high, volume expansion | *Stop:* 5-8% below entry (inside box) | *Exit:* Trailing to lower box edge | *Conditions:* Box definition needs coding (e.g. 3-day non-exceed rule) | *Data needed:* Daily OHLCV | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B5. Darvas pyramid: add on each higher-box breakout, raise stop into new box**  
  *Type:* swing | *Market:* Stocks | *Timeframe:* daily/weekly | *Entry:* Add on new box breakout | *Stop:* Inside/below new box | *Exit:* Trailing stop hit | *Conditions:* Add size not given | *Data needed:* Daily OHLCV | *Testable:* partly | *Claim:* none | *Clarity:* medium
- **B6. Weekly close above lateral consolidation, stop at box mid-point (risk < 8%)**  
  *Type:* positional | *Market:* Stocks | *Timeframe:* weekly | *Entry:* Weekly close > consolidation high; buy Friday close/Monday open | *Stop:* Mid-point of consolidation; skip if risk > 8% | *Exit:* Trailing / target number not given | *Conditions:* none | *Data needed:* Weekly OHLC | *Testable:* yes | *Claim:* none | *Clarity:* high
- **B7. O'Neil cup & handle**  
  *Type:* positional | *Market:* Stocks | *Timeframe:* weekly/daily | *Entry:* Prior advance >= 30%; cup 7-65 weeks, depth 12-33%; handle 1-5 weeks in upper half, volume dry-up; buy pivot break with volume >= 50% above 50-day avg | *Stop:* 4-8% below entry | *Exit:* Trailing (Gemini's '20-50x R:R' is unrealistic, ignore) | *Conditions:* none | *Data needed:* Daily/weekly OHLCV | *Testable:* yes | *Claim:* none | *Clarity:* high

**C. Forecasts to track**
- None (no dated forecast).

**D. Comment:** Classic, well-documented systems with exact numbers - ideal for an Indian-stocks backtest (NSE 500). New bit: speaker's weekly-close + mid-box stop with <8% risk cap. Weakness: Gemini added unrealistic R:R 'targets'; pattern recognition (contractions, cups) needs careful coding.

---

## 1. Top 10 most promising rules

1. **(Video 8) Nifty 45-min ORB option-selling (0.1% buffer, 1-ITM, SL range mid, exit 15:29)** — Fully specified, costs included, 8/8 yrs profitable claim, robustness method stated.
2. **(Video 8) ORB filters: VIX >= 12 and range width < 0.4%** — Simple regime filters that can be verified independently on the same data.
3. **(Video 23) ETF grid: 10 parts, add each -5% (or -2%), full exit at +5%** — Mechanical, low-risk instrument, quick to backtest; must measure return on total capital.
4. **(Video 1) 11/21 SMMA cross with HTF 21 SMMA filter, 9:30-14:30, 2-5 candle entry window** — Complete intraday spec with time and freshness filters; spot-based option execution.
5. **(Video 26) Minervini VCP / O'Neil cup-handle with volume >= 40-50% above average** — Decades of documented use; exact numbers for contractions, stops and volume.
6. **(Video 26) Weekly close above lateral range, stop at range mid, risk < 8%** — Simple weekly rule with built-in risk cap; easy to scan on NSE 500.
7. **(Video 15) 5-min close > VWAP + RSI14 > 60 with VWAP > Day's Open bias** — Mechanical intraday rule with clear exits; cheap to test on Nifty/stocks.
8. **(Video 9) Flight to Adventure ratio (SC250/N50 x100) > 60 -> overweight smallcaps** — Novel, fully computable regime indicator from free NSE data.
9. **(Video 21) Promoter open-market buying / turnaround margin (+10 pp, PAT +100%) event buys** — Event-driven, objective triggers from Indian disclosures.
10. **(Video 12) Avoid gap-up longs when FIIs add >90k index short contracts** — Uses NSE participant-wise OI - objective flow filter for intraday bias.

## 2. CSV (140 rules)

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,"Intraday long: 11 SMMA crosses above 21 SMMA on LTF, price above HTF 15-min 21 SMMA",intraday,Nifty/BankNifty spot or futures; stocks,3-min (index) / 5-min (stocks); HTF 15-min,"Within 2-5 candles after bullish 11/21 SMMA cross, only if price > 15-min 21 SMMA; skip if cross >15 candles old",Previous swing low OR ~30-35 Nifty spot pts,Opposite 11/21 cross or trailing stop,Entry window 9:30-14:30 only,LTF + 15-min OHLC of spot/futures,yes,none,high
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,"Intraday short: 11 SMMA crosses below 21 SMMA on LTF, price below HTF 15-min 21 SMMA",intraday,Nifty/BankNifty spot or futures; stocks,3-min / 5-min; HTF 15-min,"Within 2-5 candles after bearish cross, only if price < 15-min 21 SMMA",Previous swing high OR ~30-35 Nifty spot pts,Opposite 11/21 cross or trailing stop,Entry window 9:30-14:30 only,LTF + 15-min OHLC,yes,none,high
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,Swing: 15-min 11/21 SMMA cross filtered by 30-min or 1-hour 21 SMMA,swing,Index / stocks,15-min; HTF 30-min or 1-hour,Bull cross with price > HTF 21 SMMA (bear cross with price < HTF 21 SMMA),Swing low / swing high,Opposite 15-min 11/21 cross,Test both 30-min and 1-hour HTF,15-min + 1-hour OHLC,yes,none,high
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,Conservative swing: 15-min 40/80 SMMA cross filtered by 1-hour 150 or 200 SMMA,swing,Index / stocks,15-min; HTF 1-hour,40 SMMA crosses 80 SMMA in direction of price vs 1-hour 150/200 SMMA,Recent swing low/high,Opposite 40/80 cross,Test 150 vs 200 HTF length,15-min + 1-hour OHLC,yes,none,high
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,Time filter: no entries 9:15-9:30 and none after 14:30,intraday,Indian index/stocks,intraday,Ignore signals before 9:30 or after 14:30,as per setup,Open trades may continue (square-off time not given),Apply on top of SMMA setup,Timestamped signals,yes,none,high
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,Options execution: signals from spot/futures chart; buy ATM CE (bull) / ATM PE (bear),options,Nifty/BankNifty options,3-min signal,ATM option on signal candle; expiry number not given,~10-15 premium pts (=~30-35 spot pts),Opposite cross on spot chart,Never apply indicators to option chart,Spot + option 1-min/3-min premium data,yes,none,medium
Packet_2026-12-05_10,-KUnWt8PqAY,This INTRADAY Trading Strategy Helped Me Quit My Job | Ft. Pawan Sharma,"Two-lot partial booking: book 1 lot at expected profit, trail second lot to opposite cross",options/futures,Index F&O,intraday,Enter with 2 lots (or even quantity),Initial stop as setup; trailing on lot 2,Lot 1 at 'expected profit' (number not given); lot 2 at opposite cross,none,Same as setup,partly,none,medium
Packet_2026-12-05_10,-jRfImlzQJo,How FII and DII Move the Market | Complete Guide for Beginners #stockmarket #money #business,FII net > 0 AND DII net > 0 (EOD provisional) -> go long Nifty next day,swing,Nifty / broad market,daily,Next day open after both net buyers,number not given,When either turns net seller (as per notes),Use NSE provisional cash data,"Daily FII/DII net cash (NSE), Nifty daily OHLC",yes,Both-buy = strong rally (CLAIM),medium
Packet_2026-12-05_10,-jRfImlzQJo,How FII and DII Move the Market | Complete Guide for Beginners #stockmarket #money #business,FII net < 0 AND DII net < 0 -> exit longs / short next day,swing,Nifty,daily,Next day open after both net sellers,number not given,When combined net selling stops,same,same,yes,Both-sell = heavy crash (CLAIM),medium
Packet_2026-12-05_10,-jRfImlzQJo,How FII and DII Move the Market | Complete Guide for Beginners #stockmarket #money #business,FII sell + DII buy -> expect sideways; FII buy + DII sell -> short-term rally,swing,Nifty,daily,Regime label only (no trade defined),number not given,number not given,Define 'sideways' e.g. next-5-day abs return small (threshold not given),same,partly,Matrix outcomes (CLAIM),low
Packet_2026-12-05_10,-jRfImlzQJo,How FII and DII Move the Market | Complete Guide for Beginners #stockmarket #money #business,Traders follow FII flow direction; investors follow DII accumulation,other,Indian equity,daily / long term,Qualitative,number not given,number not given,none,FII/DII flows,no,none,low
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,Uptrend: buy break of 5-min minor retracement high; ignore short setups,intraday,Nifty / stocks,5-min,Break of minor retracement (pullback) high,Below retracement swing low,Trailing (number not given),"'Strong uptrend' definition not given (needs proxy e.g. price > 20 EMA, higher highs)",5-min OHLC,partly,none,medium
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,Downtrend: short break of 5-min minor retracement low; ignore long setups,intraday,Nifty / stocks,5-min,Break of minor retracement low,Above retracement swing high,Trailing (number not given),Trend definition not given,5-min OHLC,partly,none,medium
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,Range: skip first break; trade break of first pullback after range break,intraday,Nifty / stocks,5-min,"After range breakout, enter on break of first pullback high (long) / low (short)",Pullback swing low/high,Target number not given,Range definition not given,5-min OHLC,partly,none,medium
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,Top Gainers/Losers 5-min retracement breakout,intraday,NSE stocks,5-min,Top gainer: break of minor retracement high = long; top loser: break of retracement low = short,5-min retracement swing low/high,3:15 PM square-off or target (number not given),Stock in day's top gainers/losers list,Intraday gainers/losers list + 5-min OHLC,yes,+30-40% accuracy (CLAIM),medium
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,3 PM breakdown trap: next-day gap-up above breakdown level -> long above first 5-min high,intraday,Nifty / stocks,5-min,Day 1: close near 3 PM below 2-3 day support; Day 2: open above that support; buy above 9:15-9:20 candle high,Low of first 5-min candle,Target number not given,Gap-up must open above the broken level,Daily + 5-min OHLC,yes,none,high
Packet_2026-12-05_10,08mQdMmAMT4,How Pro Trader Do Breakout Trading - Trading Strategy,"Resistance-open red-candle trap: open at multi-day resistance, first red candle(s), then break of their high -> long",positional,Nifty,15-min / 5-min,Break above high of first red 15-min (or 5-min) candle(s) formed at resistance,Below morning low / resistance zone (number not given),Major trend; 1000+ Nifty pts (CLAIM),Preceded by multi-day consolidation and sharp fall (sequence unclear in notes),Daily + 15-min OHLC,partly,1000+ pts move (CLAIM),low
Packet_2026-12-05_10,0UlVSmfq_hM,The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast,Use 12-15% (real cost-of-living) as hurdle rate instead of official CPI 4-6%,investing,Indian portfolio,long term,Portfolio planning,N/A,N/A,Gemini's '15-18% CAGR target' is not clearly from speaker - verify,CPI health/education sub-indices,partly,Real inflation 12-15% (CLAIM),medium
Packet_2026-12-05_10,0UlVSmfq_hM,The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast,Manufacturing stocks: require project IRR / ROCE above 18-20% to cover Indian policy-risk premium,investing,Indian manufacturing stocks,annual,Screen ROCE >= 18-20% (proxy for IRR),N/A,N/A,IRR not observable; ROCE is proxy,ROCE history,partly,China builds at 6% IRR (CLAIM),medium
Packet_2026-12-05_10,0UlVSmfq_hM,The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast,Avoid IPO/pre-IPO where marquee anchor MF demands big cut vs last private valuation,investing,IPOs,event,Do not apply if tier-1 MF caps valuation (example ~50% cut; Gemini's '>50%' threshold derived),N/A,N/A,Needs anchor-book / news data,"IPO anchor data, last private round valuation",partly,none,medium
Packet_2026-12-05_10,0UlVSmfq_hM,The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast,Avoid solar/clean-tech makers whose cost is 50%+ above import price and machinery mostly single-country imported,investing,Indian solar manufacturers,annual,Fundamental exclusion filter,N/A,N/A,Speaker figure: cost +65%; 50%/80% thresholds are Gemini-added,Cost vs import price data,partly,Cost +65% (CLAIM),low
Packet_2026-12-05_10,0UlVSmfq_hM,The Biggest Threat To India's Economy! Ft. Jayant Mundhra | RM Podcast,Quick commerce valuation: use AOV not GMV; no premium if AOV below leader (Blinkit),investing,Quick-commerce stocks,quarterly,Compare AOV across players,N/A,N/A,none,Company AOV disclosures,partly,none,medium
Packet_2026-12-05_10,0qibH9W5_Yg,ETF Investing for Beginners | Wealth Creation Formula in Share Market,Pledge ETF (10% haircut) for 90% margin and trade with it,other,Indian ETFs + intraday,daily,"Buy Nifty BeES, pledge via broker",Strict SL so collateral is not liquidated (number not given),Unpledge when cash needed,SEBI 50:50 cash-collateral rule for F&O margin and broker interest may apply - 'zero interest' is broker-specific,"Broker haircut list, ETF prices",partly,none,medium
Packet_2026-12-05_10,0qibH9W5_Yg,ETF Investing for Beginners | Wealth Creation Formula in Share Market,"Diversify across broad, global tech, sectoral and gold/silver ETFs",investing,ETFs,long term,Strategic allocation (weights not given),N/A,Periodic rebalance (number not given),none,ETF NAVs,partly,none,low
Packet_2026-12-05_10,0qibH9W5_Yg,ETF Investing for Beginners | Wealth Creation Formula in Share Market,"Factor ETFs: Nifty 200 Momentum 30 for momentum, Low Volatility 30 for lower risk",investing,Indian factor indices,monthly/semi-annual rebalance,Allocate to factor ETF,N/A,Hold; index rebalances itself,Compare vs Nifty 50 over full cycles,NSE factor index history,yes,none,high
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,Nifty Infra index close above 9550 -> buy constituents on December dips,positional,"Nifty Infra index / NTPC, L&T, Adani Power, Bharti Airtel",daily,Close > 9550 then buy dips in December,number not given,number not given,none,Nifty Infra index daily,yes,none,medium
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,NTPC inverse H&S neckline breakout after 2-3 year base,positional,NTPC,daily/weekly,Close above neckline (level not given),number not given,number not given,Base of 2-3 years,NTPC daily/weekly,partly,none,medium
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,Accumulate exchange stocks Nov-Mar ahead of MSCI rebalance (by Mar 31),positional,"BSE, MCX (NSE unlisted)",monthly,Staggered buying Nov-Mar,number not given,2-3 years (per notes),Event-driven,Prices + MSCI announcement dates,partly,none,medium
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,"Prefer midcap auto ancillaries over OEMs; buy on market pullbacks, hold 2-3 years",investing,Indian auto ancillaries,2-3 years,On broad-market dips (size not given),number not given,2-3 years,Order-book visibility,"Order book data, prices",partly,none,low
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,"Defence leaders (BEL, HAL): buy after deep correction when chart shows recovery",positional,"BEL, HAL",daily/weekly,Recovery pattern (not defined),number not given,number not given,Growing export order book,"Prices, order book",partly,none,low
Packet_2026-12-05_10,0yMCgMOQAqA,Anu Jain Stock Picks | 'Nifty mein 4% tak ki tezi aur sambhav' | Big Market Voices,Cut PSU bank exposure (except SBI) before major state elections,other,PSU banks,event,Avoid new PSU exposure pre-election,N/A,N/A,Election calendar,Nifty PSU Bank vs election dates,partly,none,low
Packet_2026-12-05_10,2HGMhS5EL4c,Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners,Sales and net profit up every year for last 3-5 years,investing,Indian stocks,annual,Screen pass,N/A,N/A,Strictly every year (no down year),Annual P&L 5 yr,yes,none,high
Packet_2026-12-05_10,2HGMhS5EL4c,Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners,Debt/Equity < 1,investing,Indian stocks (non-financials),annual,Screen pass,N/A,N/A,Not meaningful for banks/NBFCs,Balance sheet,yes,none,high
Packet_2026-12-05_10,2HGMhS5EL4c,Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners,Promoter holding >= 50% and not falling,investing,Indian stocks,quarterly,Screen pass,N/A,Avoid/exit if promoter sells (size not given),"Excludes promoter-less firms (HDFC Bank, ITC, L&T)",Shareholding pattern,yes,none,high
Packet_2026-12-05_10,2HGMhS5EL4c,Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners,Stock PE not far above sector PE (example 80 vs 20 = avoid),investing,Indian stocks,quarterly,Buy only if PE 'reasonable' vs sector (ratio threshold not given),N/A,N/A,none,"PE, sector PE",partly,none,medium
Packet_2026-12-05_10,2HGMhS5EL4c,Share Market Me Achhe Stocks Kaise Chune? How to Select Best Stocks for Beginners,"Business needed daily, relevant 10+ years",investing,Indian stocks,long term,Qualitative,N/A,N/A,none,none,no,none,low
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,"Nifty 45-min ORB option-selling, 0.1% buffer, 1-ITM short, SL range mid, max 2 re-entries, exit 15:29",options,Nifty weekly options (spot for signal),1-min signal; 45-min range,Mark 9:15-10:00 spot H/L. 1-min close > H*1.001 -> sell 1-ITM PE; 1-min close < L*0.999 -> sell 1-ITM CE,Spot crosses range mid-point (H+L)/2,15:29 square-off,"Max 2 re-entries/day (re-entry trigger = fresh buffer break; exact rule not given); 1 lot=65 qty, ~₹2L margin","Nifty spot 1-min + option 1-min premiums, India VIX, expiry calendar",yes,"~36%/yr, DD 22%, Sharpe 1.44, Calmar 1.66, 56% win days, 8/8 yrs profitable (CLAIM)",high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,Raw 30-min ORB ATM option-selling baseline,options,Nifty options,1-min; 30-min range,"1-min close beyond 9:15-9:45 H/L -> sell ATM option against direction of break (PE on up-break, CE on down-break)",Opposite side of range,15:29,Use as unoptimised benchmark,same,yes,"21.6% CAGR, DD 37%, Sharpe 0.84 (CLAIM)",high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,India VIX filter for ORB: skip if VIX < 12,options,Nifty options,daily,Check VIX at/before 10:00; trade only if VIX >= 12 (biggest edge VIX > 20),Range mid-point,15:29,VIX 12-20 normal size; sizing rule for >20 not given,India VIX daily/intraday,yes,VIX<12 loss/flat; >20 max profit (CLAIM),high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,Expiry-day (0 DTE) priority for ORB,options,Nifty weekly options,daily,Always take the ORB signal on expiry day,Range mid-point,15:29,Nifty weekly expiry is TUESDAY now (Gemini wrote Thursday - outdated),Expiry calendar,yes,"0 DTE win rate ~64%, 39% of profit (CLAIM)",high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,Opening-range width filter,options,Nifty options,daily,Width% = (H-L)/L*100 of 45-min range; trade if < 0.4%; avoid/reduce if 0.8-1.0%,Range mid-point,15:29,Rule for 0.4-0.8% and >1.0% not given,Spot 45-min H/L,yes,<0.4% -> ~53% win rate (CLAIM; Gemini mislabelled it 'profitability'),high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,Optimise only if raw strategy is profitable; accept only if parameter neighbours are also profitable,other,Any backtest,N/A,Research process rule,N/A,N/A,Neighbour-block (plateau) check,Grid-search results,partly,none,high
Packet_2026-12-05_10,2qV4fHk2XuE,NIFTY ORB Strategy Backtest: 8 Years of Data | Option Selling,"Walk-forward: 3-yr in-sample train, next 1-yr out-of-sample test, roll",other,Any backtest,yearly roll,Research process rule,N/A,N/A,none,Multi-year data,yes,none,high
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,"Flight to Adventure ratio = SC250/N50 x100; overweight smallcaps when it breaks above 60, reduce near 90-110",investing,Nifty Smallcap 250 vs Nifty 50,weekly/monthly,Ratio crosses above 60,number not given,Ratio reaches 90-110,3-4 year horizon,Both index histories,yes,Smallcaps outperform 3-4 years (CLAIM),high
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,Long-run equity return ~= nominal GDP growth; rising rates in expansion are not a sell signal,macro,Sensex/Nifty,multi-year,Stay invested when GDP growth and inflation rise together,N/A,N/A,none,"Nominal GDP, Sensex history",partly,50-yr Sensex return = nominal GDP (CLAIM),medium
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,"10Y G-sec weekly breakout = confirmation of expansion, stay long equities",macro,India 10Y yield / equities,weekly,Weekly close above resistance (level not given),number not given,number not given,Target yield 10.8%,10Y yield weekly,partly,Yield to 10.8% (CLAIM),low
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,"Sector higher-bottom after deep correction -> long, hold 3-4 years (IT example)",positional,Nifty IT / IT stocks,weekly,Confirmed higher swing low after deep fall (depth not given),number not given,3-4 years,none,Weekly prices,partly,none,medium
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,"Vedanta buy-and-hold, target +40%",positional,Vedanta,daily/weekly,After bottoming/reversal (level not given),number not given,+40% from entry,none,VEDL prices,partly,none,low
Packet_2026-12-05_10,31N5_ZiYESM,Sushil Kedia Stocks Picks | Bazaar mein girawat kahan karein nivesh? | Big Market Voice | Anuj Singhal,FMCG at 15-year relative valuation low -> reversal buy for 3-4 years (Dabur),positional,Dabur / FMCG,monthly,Relative valuation near 15-yr low + reversal,number not given,3-4 years,none,"PE history, relative strength vs Nifty",partly,none,low
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,"BSE Realty close above 7,300 -> long, target 9,000",positional,BSE Realty index / realty stocks,daily,"Daily close > 7,300",number not given,"9,000",Breakout expected within 7-10 days,BSE Realty daily,yes,none,high
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,Overweight top IT mid/large caps for 12-18 months,positional,Nifty IT,weekly,Buy now,number not given,+12-15% or 12-18 months,none,IT index,partly,IT gives most alpha (CLAIM),medium
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,"Bank Nifty long bias, targets 66,000 / 70,000",positional,Bank Nifty,daily,Long (level not given),number not given,"66,000 then 70,000",none,Bank Nifty daily,partly,none,medium
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,Crude $80-95 range = bullish equity regime,macro,Nifty vs NYMEX crude,weekly,Long bias while crude inside $80-95,number not given,Decisive break outside range (Gemini),none,Crude + Nifty weekly,yes,none,medium
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,"Largecaps first 2-3 months, then rotate to mid/small/micro",investing,Indian caps,monthly,Shift after 2-3 months,number not given,number not given,none,Cap index data,partly,none,low
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,PSU index/banks at long-term support -> buy for 15-20%,positional,Nifty PSE / PSU Bank,weekly,Price at long-term support (level not given),number not given,+15-20%,none,Index weekly,partly,none,low
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,Hospitals/diagnostics over CDMO for 2-5 years,investing,"Apollo, Fortis, Max",multi-year,Accumulate on dips,number not given,2-5 years,none,Prices,partly,none,low
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,"Gold/silver: buy dips for 12-18 months, don't trade",investing,Gold/silver ETFs,monthly,After major correction (size not given),number not given,12-18 months,none,Gold/silver prices,partly,none,low
Packet_2026-12-05_10,39xwO1yf28E,Gautam Shah's Stock Picks | 'Abhi largecap par focus karna chahiye' | Big Market Voices,Avoid new longs in auto near prior highs (consolidation),positional,Nifty Auto,weekly,Avoid,N/A,N/A,none,Auto index,partly,none,low
Packet_2026-12-05_10,3ZxE6PmnVUA,Nifty Prediction & Sensex Analysis for Monday & market news | 7th December 2026 | Saste Options,"Option-premium pullback: after open above base, buy break of first dip red-candle high",options,Nifty options (premium chart),5-min (number not given),Premium opens above base; dip forms red candle above support; buy when its high breaks,Below support level (e.g. 42) or dip candle low,Target number not given,Base/support derivation method not given,Option premium intraday OHLC,partly,none,low
Packet_2026-12-05_10,3ZxE6PmnVUA,Nifty Prediction & Sensex Analysis for Monday & market news | 7th December 2026 | Saste Options,Option-premium failed breakdown (reclaim) buy,options,Nifty options,5-min (number not given),Premium breaks swing low then closes back above it -> buy,Below new swing low made during breakdown,Target number not given,none,Option premium OHLC,partly,3x-5x (CLAIM),medium
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"FII heavy index shorts (>90k contracts added) + thin cash buying -> don't buy Nifty gap-up; buy dips only while 25,485 holds; short below 25,485",intraday,Nifty,15-min/daily,"Long on dip near 25,550 holding 25,485; short on break below 25,485","Long: below 25,485; Short: above 25,550","Long: 25,835 / 25,988; Short: 25,200",FII participant-wise index-futures short addition >90k contracts,"NSE participant-wise OI, FII cash, Nifty intraday",yes,none,high
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"Bank Nifty: long above 63,600 -> 64,110; short below 62,840 -> 62,500",intraday,Bank Nifty,15-min,"Long > 63,600; short < 62,840","Long: 63,000; Short: ~63,000 (Gemini's 63,550 stop is illogical - 700 pts risk for 340 pts target)","64,110 / 62,500",none,Bank Nifty intraday,yes,none,high
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"BEL buy 410-411, SL 405, target 421",swing,BEL,daily,410-411,405,421,Defence breakout,BEL daily,yes,none,high
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"Bharat Forge buy ~1,770, SL 1,749, target 1,805",swing,Bharat Forge,daily,"1,770","1,749","1,805",Base breakout,Daily,yes,none,high
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"Gold above $3,710 -> buy MCX Feb gold ~27,000, SL 26,400, target 28,800",futures,MCX gold (contract unclear) / spot gold,daily,"After spot gold > $3,710","26,400","28,800",Price unit may be wrong (transcript may be wrong),Spot gold + MCX contract,partly,none,low
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"Nickel Dec futures buy 1,468, SL 1,460, target 1,482",futures,MCX Nickel,intraday/daily,"1,468","1,460","1,482",none,MCX nickel,yes,none,high
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,RBI CRR relaxation -> long banks,macro,Bank Nifty,event,On RBI CRR cut announcement,number not given,number not given,Example: daily min CRR 99% -> 90%,RBI event dates + Bank Nifty,partly,none,medium
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Bull market: buy holding companies at steep NAV discount,investing,Indian holding cos,long term,Discount size not given,number not given,When discount narrows / bull ends,none,Holdco price vs look-through NAV,partly,none,low
Packet_2026-12-05_10,3dyvVXA41W8,Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,"Structural themes: aviation, critical mining, construction, logistics, protein, renewables, infra, cyber security",investing,Indian themes,multi-year,Accumulate leaders,number not given,number not given,none,none,no,none,low
Packet_2026-12-05_10,4hewrzLoyMk,Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal,Relative-strength call buy: stock holds near ATH during 2-3 day market pullback + long build-up -> buy CE,options,Indian stock options,daily,"Stock within X% of ATH (number not given) while Nifty down 2-3 days, price up + OI up; buy CE (example Sona 960 CE @34)",~30% of premium (34 -> 24),~+47% premium (34 -> 50),Long build-up = price up & OI up,Stock daily + F&O OI + option premium,yes,none,medium
Packet_2026-12-05_10,4hewrzLoyMk,Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal,"Below 20, 40 and 200 DMA -> buy monthly PE",options,Indian stock options,daily,"Close < 20, 40, 200 DMA; buy monthly PE (example SBI Card 570 PE @24.50)",~30% of premium (24.5 -> 17),~+43% (24.5 -> 35),none,Daily OHLC + option premiums,yes,none,high
Packet_2026-12-05_10,4hewrzLoyMk,Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal,Sector-outperformer intraday momentum -> buy CE,options,Indian stock options,intraday,Example Apollo 9300 CE @268,~22% (268 -> 210),~+49% (268 -> 400),'Outperformance' threshold not given,"Intraday prices, sector index",partly,none,medium
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,"Crisis allocation: 30-40% gold/silver, 60-70% safe debt, 0% equity",investing,Indian multi-asset,quarterly,When macro/geopolitical crash risk is 'high' (signal not defined),N/A,Rebalance when normalcy returns,Signal undefined,"Gold, silver, G-sec, Nifty",partly,none,low
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,Exit profitable equity and hold cash during crisis alerts ('12th player'),macro,Indian equity,Oct-Mar window,On crisis alert (undefined),N/A,Re-enter on 'clarity' (undefined),none,none,no,Nifty -10-15% Oct-Mar (CLAIM),low
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,FD <= ₹5 lakh per bank (principal + interest) for DICGC cover,other,Bank FDs,N/A,At FD creation,N/A,N/A,Per depositor per bank,none,no,none,high
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,Save 20% of income on day of credit,other,Personal finance,monthly,Salary day,N/A,N/A,none,none,no,none,high
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,"Copper exposure only via futures, not physical",other,MCX copper,N/A,Futures only,number not given,Roll/settle monthly,none,none,no,none,medium
Packet_2026-12-05_10,4jAPj8HRhHk,2008 se bada Stock Market Crash | Paisa turant nikalo | India's Real Crisis Coming | Podcast Wala 195,Quarterly portfolio review,investing,Portfolio,quarterly,Every 3 months,N/A,Rebalance,none,none,no,none,medium
Packet_2026-12-05_10,57se5HYb-BM,Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks,"Long: 5-min close above VWAP with RSI(14) > 60, while VWAP > Day's Open",intraday,Nifty / stocks,5-min,5-min close > VWAP AND RSI14 > 60 AND VWAP > Day open,5-min close below VWAP / Day's Open,5-min close < VWAP or RSI < 60; or square-off 3:15 PM,Short mirror (RSI < 40?) - number not given,5-min OHLCV,yes,'Sure-shot' (CLAIM),high
Packet_2026-12-05_10,57se5HYb-BM,Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks,VWAP vs Day's Open bias filter,intraday,Nifty / stocks,5-min,Only longs when VWAP > open; only shorts when VWAP < open,5-min close beyond Day's Open,Opposite condition,none,5-min OHLCV,yes,none,high
Packet_2026-12-05_10,57se5HYb-BM,Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks,Narrow CPR stock selection,intraday,NSE stocks,daily,Trade only stocks with narrow CPR; skip wide,CPR boundary,3:15 PM / target,CPR width% threshold not given (test e.g. < 0.25% of price),Prior-day H/L/C,yes,Narrow CPR = trending (CLAIM),medium
Packet_2026-12-05_10,57se5HYb-BM,Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks,VIX-level ladder: trade L1 break to L2; no fresh entry at L3,intraday,Nifty,5-min,Strong 5-min candle close beyond VIX level 1,5-min close back inside level 1,Level 2,Level formula not given,India VIX + Nifty open,partly,none,low
Packet_2026-12-05_10,57se5HYb-BM,Day's Open + VWAP Trading Strategy 2025 | Most Accurate Intraday Setup for Nifty And Stocks,Double quantity on confirmed re-entry after a stop-out,intraday,Nifty / stocks,5-min,Re-entry signal (VWAP cross + RSI > 60),Same as setup,Same as setup,Martingale-like - high risk,Trade log,yes,none,medium
Packet_2026-12-05_10,5FFHu0c17xY,Fact Check: 'Silver Eyes $50 as Industrial Demand Grows',G/S ratio at 85-90 -> overweight silver vs gold; exit near 75,positional,Gold vs silver (MCX or ETFs),weekly,Ratio >= 85,number not given,Ratio ~75,Valid while 75-90 regime holds (may have broken in 2025-26),Gold & silver daily prices,yes,none,high
Packet_2026-12-05_10,5FFHu0c17xY,Fact Check: 'Silver Eyes $50 as Industrial Demand Grows',Hold >= 5% gold in diversified portfolio,investing,Gold ETF,annual rebalance,Rebalance to 5%,N/A,Trim when far above 5%,none,none,partly,none,high
Packet_2026-12-05_10,5FFHu0c17xY,Fact Check: 'Silver Eyes $50 as Industrial Demand Grows','No landing' regime -> prefer silver over gold,macro,Silver vs gold,monthly,GDP resilient + rate cuts (thresholds not given),number not given,Cycle peak,none,"GDP, policy rates, PMI",partly,none,low
Packet_2026-12-05_10,5TPBSb_rfnw,"India's Economic Roadmap: Experts Discuss Growth, Jobs And Investment | India Today Conclave-Mumbai",Private capex upcycle only after capacity utilisation rises clearly above the 75-76% plateau with sustained demand,macro,Indian capex/capital goods stocks,quarterly,Watch RBI OBICUS capacity utilisation; trigger level not given (Gemini wrongly said 'above 75-76%' - that is the stagnant level),N/A,N/A,none,"RBI OBICUS, capex data",partly,none,medium
Packet_2026-12-05_10,5TPBSb_rfnw,"India's Economic Roadmap: Experts Discuss Growth, Jobs And Investment | India Today Conclave-Mumbai",Corporate cash >= debt phase precedes capex,macro,India Inc,annual,"Description, not trade signal",N/A,N/A,Cash ₹18L cr vs debt ₹17L cr,Aggregate balance sheets,partly,none,low
Packet_2026-12-05_10,5TPBSb_rfnw,"India's Economic Roadmap: Experts Discuss Growth, Jobs And Investment | India Today Conclave-Mumbai",8% per-capita growth for 20 years requires export growth,macro,India,multi-year,Description,N/A,N/A,none,World Bank data,no,"13 countries, all export-led (CLAIM)",medium
Packet_2026-12-05_10,5TPBSb_rfnw,"India's Economic Roadmap: Experts Discuss Growth, Jobs And Investment | India Today Conclave-Mumbai","Value-added agri (dairy, poultry, processing) > crop farming for growth/exports",investing,Agri-processing theme,multi-year,Qualitative,N/A,N/A,none,none,no,none,low
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!","Miner divergence: metal makes new low, GDX/SIL hold prior low -> buy miners",swing,"GDX, SIL, large miners",daily,Metal lower low + miner higher/equal low,number not given,number not given,none,"Gold, silver, GDX, SIL daily",yes,none,high
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Buy miners when oil/gold ratio is in multi-decade low zone,investing,Gold/silver miners,monthly,Oil/gold ratio in bottom zone (quantile not given),number not given,number not given,none,"WTI, gold monthly",partly,none,medium
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Rate hikes are not a gold short signal while M2 grows,macro,Gold,monthly,Stay long gold during hikes if M2 rising,number not given,number not given,Gemini's '>5-6% YoY M2' threshold not from speaker,"FRED M2, gold",partly,"Gold rose through 1975-80 hikes (single anecdote, CLAIM)",medium
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Bank index breaks support before broad index -> hedge/short broad index,macro,S&P 500 / Nifty vs bank index,daily/weekly,Bank index support break while broad index above its support,number not given,number not given,Support definition not given,Index data,partly,none,low
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Index closes >3% below 1-year momentum baseline after sell signal -> primary bear market,macro,Broad index,weekly,Close > 3% below 'annual momentum line' (assume 250-day MA),number not given,number not given,'Sell signal' undefined,Index daily,partly,none,medium
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Use 3-point trendline break on price/MA oscillator instead of MA crossover,swing,Any index/stock,daily/weekly,Oscillator breaks 3-touch trendline,number not given,Opposite oscillator trendline break,Oscillator formula not given (e.g. price/200DMA),Price data,partly,Fewer whipsaws (CLAIM),low
Packet_2026-12-05_10,5lu-f5WylPY,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Don't chase parabolic moves (2x in 6 weeks); buy in base consolidation,other,Silver,weekly,Accumulate in base,number not given,number not given,none,none,partly,none,low
Packet_2026-12-05_10,6eaS2XGNsvQ,"Perfect Entry, Stoploss & Profit Booking Strategy | Trading System Hindi | Chart Seekhe",Breakout-retest entry within 2% below breakout level,swing,Stocks,daily,"Breakout at B, then buy in [0.98B, B] on retest",1 point (or ~1%) below support,T1/T2/T3 (levels number not given),Uptrend only (definition not given),Daily OHLC,partly,none,medium
Packet_2026-12-05_10,6eaS2XGNsvQ,"Perfect Entry, Stoploss & Profit Booking Strategy | Trading System Hindi | Chart Seekhe",30/30/40 tiered exit with stepping stop,swing,Stocks,daily,Same as above,Initial below support -> entry after T1 -> T1 after T2,"30% at T1, 30% at T2, 40% at T3",Targets undefined - test as 1R/2R/3R,Daily OHLC,partly,none,medium
Packet_2026-12-05_10,6eaS2XGNsvQ,"Perfect Entry, Stoploss & Profit Booking Strategy | Trading System Hindi | Chart Seekhe",Add only smaller second lots and never average down in a downtrend,other,Stocks,any,Second entry < first quantity,Support,System exits,none,none,partly,none,medium
Packet_2026-12-05_10,7C0_cN9G5Aw,Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend,3-pillar multibagger screen: tailwind + moat (high ROCE) + 5-10 yr runway,investing,Indian stocks,annual,"Gemini adds PE ~9-10x and ROCE >20-30% - verify, may be Gemini-added",N/A,When runway/industry structure ends,none,"ROCE, PE, sector data",partly,none,medium
Packet_2026-12-05_10,7C0_cN9G5Aw,Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend,"Avoid high-opportunity, low-moat sectors (road/infra construction)",investing,Indian stocks,N/A,Exclusion,N/A,N/A,Low ROCE,ROCE by sector,partly,none,medium
Packet_2026-12-05_10,7C0_cN9G5Aw,Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend,Let winners grow to 30-40% of portfolio; don't trim only for weight,investing,Portfolio,multi-year,N/A,N/A,Only if fundamentals break,none,Portfolio data,partly,none,medium
Packet_2026-12-05_10,7C0_cN9G5Aw,Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend,Every 3-5 years compare active portfolio CAGR vs index; switch to passive if lagging,investing,Portfolio,3-5 years,Rolling review,N/A,Move to index/MF if active < benchmark,none,"Portfolio CAGR, Nifty TRI",yes,none,high
Packet_2026-12-05_10,7C0_cN9G5Aw,Rakesh Jhunjhunwala-5 key Multibagger Lessons From the Legend,Size so a single failure doesn't threaten survival,other,Portfolio,N/A,Size limit not given,number not given,N/A,none,none,no,none,low
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Crude at 10-week low -> long paints & aviation,swing,"Asian Paints, InterGlobe Aviation",daily,Crude (Brent/NYMEX) closes at 10-week low; buy next day,Gemini: 5-day swing low (not from speaker),Gemini: crude > $97 (not from speaker),none,"Crude daily, stock daily",yes,none,high
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,"FII net buying > ₹50,000 cr in first 11 sessions of month -> long index/banks",swing,Nifty / Bank Nifty,daily,"Month-to-date FII net > ₹50,000 cr (threshold from this one instance)",Gemini: index swing low,Gemini: month-end or FII flow turns negative,Small sample,NSE FII daily flows,yes,Confirms liquidity reversal (CLAIM),medium
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Inverse H&S neckline breakout to 15-month high -> trend continuation (GAIL),swing,Stocks,daily,Daily close above neckline (GAIL ₹172),Gemini: below right shoulder low,Gemini: measured move (head-to-neckline),none,Daily OHLC,partly,none,medium
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,5 consecutive higher-high/higher-low days -> buy break of 5th day high,swing,Stocks,daily,Break of day-5 high after 5 HH/HL days (Indian Bank),Previous day low,Exit on first close/trade below prior day low,Gemini-defined exits,Daily OHLC,yes,none,high
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,"Falling trendline break with >= +2% day -> early reversal buy (Trent > ₹3,120)",swing,Stocks,daily,Close above multi-month falling trendline with >= 2% gain,Breakout candle low,Next horizontal resistance,none,Daily OHLC,partly,none,medium
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Quarterly turnaround: EBITDA margin up > 10 pp YoY and PAT up >= 100% -> buy,swing,Small/mid caps,quarterly,Close of results day (Matrimony.com example),Gemini: 5% below results-day low (not from speaker),Gemini: +15-20% or next-quarter margin drop,none,Quarterly results + daily prices,yes,none,high
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Promoter open-market purchase disclosure -> buy,swing,NSE stocks,event,Close on disclosure date,Disclosure-day low (Gemini),Gemini: +10-15% or 1-3 months,Exclude ESOP/warrant/inter-se transfers,SAST/PIT disclosures,yes,none,high
Packet_2026-12-05_10,7Drzg13j41k,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,"Gen Z consumer internet (Nykaa, Swiggy, PW) as long-term growth basket",investing,Indian new-age stocks,multi-year,Qualitative,number not given,Growth slowdown,none,none,no,none,low
Packet_2026-12-05_10,7MmH6r-HLgE,NIFTY Big Rally Ahead? || RBI & Fed Decisions || Monday Market Prediction || AS Chakravarthy,Don't short banks in a hike cycle when Bank Nifty PE ~14x; buy dips,positional,Bank Nifty,daily,Long on dips/support,Recent swing low,Major resistance / PE expansion,PE threshold 14x,"Bank Nifty PE history, RBI rate history",partly,Hikes -> NIM up -> bank rally (CLAIM),medium
Packet_2026-12-05_10,7MmH6r-HLgE,NIFTY Big Rally Ahead? || RBI & Fed Decisions || Monday Market Prediction || AS Chakravarthy,"Fed hike + US10Y > 5.0% + DXY > 105 -> short gold, long USD/INR",macro,"Gold, USD/INR",daily/weekly,After Fed hike with US10Y > 5% and DXY > 105,DXY back below breakdown level (number not given),When yields peak / Fed pivots,none,"FRED yields, DXY, gold, USDINR",yes,USD/INR > 93 (CLAIM),medium
Packet_2026-12-05_10,7MmH6r-HLgE,NIFTY Big Rally Ahead? || RBI & Fed Decisions || Monday Market Prediction || AS Chakravarthy,Global AI stock profit-booking -> long Nifty IT,swing,Nifty IT,weekly,After weekly drawdown in global AI stocks (size not given),Nifty IT swing low,Resistance / RS fades,Define drawdown e.g. NDX/SOX weekly -5% (not given),Nasdaq/SOX + Nifty IT,partly,Rotation EM IT (CLAIM),low
Packet_2026-12-05_10,7MmH6r-HLgE,NIFTY Big Rally Ahead? || RBI & Fed Decisions || Monday Market Prediction || AS Chakravarthy,"Nifty weekly levels: long > 25,800 to 25,875/26,075/26,150; short < 25,500 to 25,350/25,050/24,840",swing,Nifty,daily/weekly,"Long above 25,800; short below 25,500",Gemini: 50-70 pts beyond level (not clearly from speaker),Listed target ladders,Valid for week after video,Nifty daily,yes,none,high
Packet_2026-12-05_10,7orrjZtrQzw,Best ETF Trading strategy | Make Regular income from Stock Market,"ETF grid 5%: 10 parts, add a part every -5% step, sell all at +5% on average cost",swing,Indian ETFs (Nifty BeES etc.),daily,Part 1 at market; add at -5%/-10%/-15%... (reference price must be fixed: first price vs average),none (no stop by design),Full exit at +5% on average cost,Max 10 parts,Daily ETF closes 2018-present,yes,"114 wins, 18-day avg hold, max 3 adds, XIRR 67% vs 12.32% (CLAIM)",high
Packet_2026-12-05_10,7orrjZtrQzw,Best ETF Trading strategy | Make Regular income from Stock Market,"ETF grid 2%: add every -2%, sell all at +5%",swing,Indian ETFs,daily,Part 1 then add each -2% step,none,Full exit at +5%,Max 10 parts,Daily ETF closes,yes,Faster rotation (CLAIM),high
Packet_2026-12-05_10,7orrjZtrQzw,Best ETF Trading strategy | Make Regular income from Stock Market,"Run grid on 10-12 uncorrelated ETFs, park 50-80% in Liquid BeES",swing,Indian ETFs + Liquid BeES,daily,"Deploy part 1 in each ETF, rest in liquid ETF",none,Proceeds back to liquid ETF,none,ETF + Liquid BeES NAV,yes,none,high
Packet_2026-12-05_10,7orrjZtrQzw,Best ETF Trading strategy | Make Regular income from Stock Market,"No-stop averaging only on diversified ETFs, never single stocks",other,ETFs vs stocks,N/A,Rule of scope,N/A,N/A,none,none,no,none,medium
Packet_2026-12-05_10,7quVYyWJcio,Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off,G/S ratio > 100 -> long silver vs gold,positional,Silver vs gold,weekly,Ratio > 100,Ratio keeps extending (level number not given),Ratio back to 60-70 (Gemini; speaker exit not given),none,Gold & silver prices since 1970s,yes,Silver strongly outperforms (CLAIM),high
Packet_2026-12-05_10,7quVYyWJcio,Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off,"Silver lease rate spike + falling LBMA stocks = squeeze; don't short, follow upside",futures,Silver,daily,Lease rate abnormally high (speaker: up to 200%; Gemini: >50-100%) + LBMA stock falling,number not given,Lease rate normalises (Gemini: <10%),none,"LBMA vault data, silver lease rates",partly,none,medium
Packet_2026-12-05_10,7quVYyWJcio,Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off,Indian seasonal silver long late Sep -> Diwali,futures,MCX silver,daily,Late September (after harvest),number not given,End of Diwali week,Stronger if gold very expensive,MCX silver daily + Diwali dates,yes,Seasonal demand surge (CLAIM),high
Packet_2026-12-05_10,7quVYyWJcio,Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off,"Parabolic silver: tight trailing stop, exit on first major breakdown candle",futures,Silver,daily/weekly,Trend continuation in parabolic phase,Prior swing low / previous week low,First distribution/breakdown close,'Parabolic' not defined,Silver prices,partly,none,medium
Packet_2026-12-05_10,7quVYyWJcio,Inside the Silver Squeeze: Why the Metal the World Forgot Suddenly Took Off,Silver supply is inelastic (72% by-product),macro,Silver,multi-year,Context only,N/A,N/A,none,Silver Institute data,no,28%/72% split (CLAIM),medium
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,"Injection candle definition: body 55-85% of range, long lower wick, small upper wick (bull); mirror (bear)",other,Nifty / any,15-min/30-min,Building block,N/A,N/A,Body >90% or <30% invalid; 'small/long wick' ratios not given,OHLC,yes,none,high
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,3 bullish injection candles at descending levels into support -> long reversal,intraday,Nifty F&O,15-min/30-min,On reaction at support after 3rd distinct bullish injection candle,Below 3rd injection candle low / support,Prior swing high; 191-300 Nifty pts,Candles must not cluster at same price,Nifty intraday OHLC,yes,none,medium
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,3 bearish injection candles into resistance -> short reversal,intraday,Nifty F&O,15-min/30-min,On test of resistance after 3 bearish injections,Above highest injection wick,Prior support; 200-300 pts,same,same,yes,none,medium
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,"Four-Flag Whale: 4 alternating tight candles at support, buy close above cluster high",intraday/positional,"Nifty, BTC",30-min,Close above high of the 4-candle box,Below box low,"Nifty 300 (intraday) to 950 pts; BTC 1,700-4,000",'Tight' not quantified,30-min OHLC,yes,Whale move >= 300 pts (CLAIM),medium
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,"Fixed targets by pattern class: Stag 80-120, Shark 191-200, Whale 300/950 Nifty pts",intraday,Nifty,intraday,Per pattern,Pattern invalidation,Fixed point targets,Shark/Stag patterns not fully defined,Nifty intraday,partly,none,low
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,"Gold: after exactly 2 consecutive sweep stop-outs, take 3rd entry same direction, target 80 pts",intraday,XAU/USD,intraday,3rd entry after price re-enters structure,Beyond 2nd sweep wick,80 points (unit unclear),Valid directional bias required,XAU/USD intraday,partly,Very high win rate (CLAIM),low
Packet_2026-12-05_10,7rNAcKFEtnI,Learn F&O Trading from Scratch to Pro Full Masterclass,No breakout trading in index F&O; use reversals (market sideways 16/20 days),other,Nifty F&O,daily,Regime rule,Outside liquidity zone,Opposite range boundary,Define 'sideways' (e.g. daily range < X%),Nifty daily,yes,Sideways 80% of days (CLAIM),medium
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)",Minervini VCP breakout,swing/positional,Stocks,daily,"Price > 50DMA > 200DMA, 200DMA rising; >= 3 contractions shrinking (15-20%, 8-12%, 3-8%) with falling volume; buy intraday pivot break with volume >= 40-50% above 50-day avg",3-7% below entry (last contraction low),"Trailing stop (Gemini's '5-20x R:R' is a result, not a rule)",none,Daily OHLCV,yes,none,high
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)",Qullamaggie momentum breakout,swing,Stocks,daily + intraday,Stock +30-100% in last 12 weeks; orderly consolidation respecting 10/20/50 MA; buy break of opening-range high (1/5/60-min) or trendline on breakout day,Low of breakout day (~2-3% risk),"Trail (MA-based, not specified in notes)",none,Daily + intraday OHLCV,yes,"Win 20-25%, R:R 5-20x (CLAIM)",high
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)","Qullamaggie sizing: 10-20% per position, risk 0.3-0.5% of account per trade",other,Any,N/A,"Position size = min(10-20% of equity, risk 0.3-0.5% / stop distance)",as setup,N/A,none,none,yes,none,high
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)","Darvas box after new 52-week high, buy-stop above box top",swing,Stocks,daily/weekly,"Buy-stop slightly above box high, volume expansion",5-8% below entry (inside box),Trailing to lower box edge,Box definition needs coding (e.g. 3-day non-exceed rule),Daily OHLCV,yes,none,high
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)","Darvas pyramid: add on each higher-box breakout, raise stop into new box",swing,Stocks,daily/weekly,Add on new box breakout,Inside/below new box,Trailing stop hit,Add size not given,Daily OHLCV,partly,none,medium
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)","Weekly close above lateral consolidation, stop at box mid-point (risk < 8%)",positional,Stocks,weekly,Weekly close > consolidation high; buy Friday close/Monday open,Mid-point of consolidation; skip if risk > 8%,Trailing / target number not given,none,Weekly OHLC,yes,none,high
Packet_2026-12-05_10,8JLNl5OcrYY,"How Legendary Traders Enter Breakouts (Minervini, Kullamagi, Darvas, O'Neil)",O'Neil cup & handle,positional,Stocks,weekly/daily,"Prior advance >= 30%; cup 7-65 weeks, depth 12-33%; handle 1-5 weeks in upper half, volume dry-up; buy pivot break with volume >= 50% above 50-day avg",4-8% below entry,"Trailing (Gemini's '20-50x R:R' is unrealistic, ignore)",none,Daily/weekly OHLCV,yes,none,high
```

ALL VIDEOS DONE: 26