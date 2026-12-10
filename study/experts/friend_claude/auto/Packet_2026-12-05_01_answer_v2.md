# Packet_2026-12-05_01 - Answer (28 videos)

### Video 1: RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth | Trade4wealth-Stock Market Training | -9XnwDiX-ow
Useful: YES

**A. Key points**
1. Chart: Renko, box method = Traditional (not ATR). Box size: BankNifty 50 pts, Nifty 25 pts. Wicks off.
2. Renko built on 3-min or 5-min source data for intraday.
3. Indicators: Supertrend (10, 3) and Awesome Oscillator (default 5/34).
4. Long: green brick + Supertrend buy (green) + AO green bar -> buy ATM CE when the signal brick's high is broken.
5. Long stop: signal-brick low (or previous brick low). Exit: 1:2 or 1:3 RR, or Supertrend flips to sell, or 2 consecutive red AO bars.
6. Short: red brick + Supertrend sell + AO red bar -> buy ATM PE when signal brick's low is broken; stop = signal-brick high; ride while Supertrend stays red or take 1:2/1:3.
7. Sideways filter: Supertrend whipsawing (frequent flips) + AO bars shrinking near zero -> no trade (no numeric threshold given).
8. Universe: only high-momentum instruments - BankNifty, Nifty, FinNifty, Sensex, high-beta stocks (Titan, Apollo Hospitals named).

**B. Rules**
- **R1.1 BankNifty Renko-50 long via ATM CE**
  - Type: options (intraday) | Market: BankNifty (signal on spot/futures; trade ATM CE) | Timeframe: Renko Traditional 50-pt box on 3-min or 5-min data
  - Entry: Brick green AND Supertrend(10,3) = buy AND AO bar green (AO rising vs previous bar) -> buy ATM CE when price exceeds signal-brick high (in Renko = next green brick, +50 pts)
  - Stop: Signal-brick low (= 1 brick = 50 spot pts) or previous brick low
  - Exit: First of: 1:2 (100 spot pts) / 1:3 (150 pts); Supertrend flips to sell; 2 consecutive red AO bars. Intraday square-off time: number not given
  - Conditions: Skip when sideways filter active (R1.4)
  - Data needed: BankNifty 1-min spot/futures OHLC, ATM CE prices, Renko builder
  - Testable: yes | Claim: none numeric | Clarity: high
- **R1.2 BankNifty Renko-50 short via ATM PE**
  - Type: options (intraday) | Market: BankNifty (trade ATM PE) | Timeframe: Renko Traditional 50-pt box on 3-min or 5-min data
  - Entry: Brick red AND Supertrend(10,3) = sell AND AO bar red -> buy ATM PE when price breaks signal-brick low
  - Stop: Signal-brick high (or previous brick high)
  - Exit: 1:2 / 1:3, or hold while Supertrend red; exit on Supertrend buy flip (AO green flip exit = summarizer's addition)
  - Conditions: Skip when sideways filter active
  - Data needed: Same as R1.1 plus ATM PE prices
  - Testable: yes | Claim: none numeric | Clarity: high
- **R1.3 Nifty Renko-25 long/short via ATM CE/PE**
  - Type: options (intraday) | Market: Nifty (trade ATM CE/PE) | Timeframe: Renko Traditional 25-pt box on 3-min or 5-min data
  - Entry: Same 3-condition alignment as R1.1/R1.2; CE on break of signal-brick high, PE on break of low
  - Stop: Opposite extreme of signal brick (25 spot pts)
  - Exit: 1:2 / 1:3 or opposite Supertrend flip
  - Conditions: Skip when sideways filter active
  - Data needed: Nifty 1-min OHLC, ATM option prices
  - Testable: yes | Claim: none numeric | Clarity: high
- **R1.4 Sideways no-trade filter**
  - Type: intraday (filter) | Market: Nifty / BankNifty | Timeframe: Renko as above
  - Entry: No trade when Supertrend flips frequently and AO bars are small near zero
  - Stop: N/A
  - Exit: N/A
  - Conditions: Thresholds (how many flips, how small AO) number not given - must be defined for testing (e.g. >=2 flips in last 10 bricks)
  - Data needed: Same as R1.1
  - Testable: partly | Claim: filters out losing chop | Clarity: low
- **R1.5 Momentum-only universe**
  - Type: intraday (filter) | Market: BankNifty, Nifty, FinNifty, Sensex, high-beta stocks (Titan, Apollo Hospitals) | Timeframe: N/A
  - Entry: Apply Renko system only to high-momentum/high-beta liquid instruments
  - Stop: N/A
  - Exit: N/A
  - Conditions: Beta/momentum threshold number not given
  - Data needed: Stock betas, intraday ranges
  - Testable: partly | Claim: Renko fails on rangebound stocks | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
New: concrete brick sizes (50 BankNifty / 25 Nifty) make an otherwise common Supertrend+AO combo codeable. Weakness: Renko backtests often fake fills (bricks hide gaps/time) - test on real 1-min data and real option prices; 'AO green bar' means AO rising, not AO>0 - define it. Gemini's '~50 points SL in options' most likely means 50 spot points (1 brick), not option premium.

### Video 2: 23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup | Market Movers With RMoney | -nj9f2sRiO4
Useful: PARTLY (mostly one-off levels; 3-4 generalisable rules)

**A. Key points**
1. Nifty: Bearish Engulfing after a 4-day rise without volume confirmation; resistance 23,475-23,490; short-term trend negative until a sustained close above 23,600; supports 23,200 then 23,070.
2. BankNifty: double top / rejection at 56,670-56,750; 56,000 = multi-tested weekly support; below it 55,750; resistances 56,730 and 57,300.
3. Macro: WTI crude below $90/bbl = tailwind for Indian equities.
4. Nifty Realty: bounced from 200 DMA; swing support 840; resistance/target 880 (21 DMA + breakdown level).
5. Nifty Defence: 4-day pullback after heavy sell-off on 15 Sep, on weak volume/momentum; key support 9,390; break -> deeper fall.
6. Nifty IT: below all major MAs and breaking swing lows -> no dip-buying until a clear bullish reversal candle.
7. Netweb Technologies: respected 200 DMA for 1 year; after 15-20% pullback stabilising at 4,220 between 50 DMA and 100 DMA; upside 5,200 then all-time high.
8. Title mentions Capital Market sector - no level given in notes (number not given).

**B. Rules**
- **R2.1 Low-volume 4-day rally + Bearish Engulfing at resistance -> short**
  - Type: swing | Market: Nifty (generalise to indices/stocks) | Timeframe: Daily
  - Entry: After 4 consecutive up days with up-day volume not rising, a Bearish Engulfing at/near resistance (23,475-23,490) -> sell on rise / short next day
  - Stop: Daily close above 23,600 (general form: close above engulfing high + buffer)
  - Exit: T1 23,200, T2 23,070 (~1.2% / ~1.7% below resistance)
  - Conditions: Volume threshold number not given; resistance definition number not given
  - Data needed: Daily OHLCV (use Nifty futures volume)
  - Testable: yes | Claim: Low-volume rallies fail at resistance | Clarity: medium
- **R2.2 BankNifty 56,000 support bounce**
  - Type: swing | Market: BankNifty | Timeframe: Daily/weekly
  - Entry: Long on bounce confirmation at 56,000 (confirmation candle number not given)
  - Stop: Daily close below 56,000 (then next support 55,750)
  - Exit: 56,730 then 57,300
  - Conditions: One-off level
  - Data needed: Daily OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R2.3 WTI < $90 equity-bullish regime**
  - Type: macro | Market: Nifty / Indian equities | Timeframe: Daily-monthly
  - Entry: Keep equity long bias while WTI < $90
  - Stop: WTI sustained above $90 -> hedge
  - Exit: Switch to hedge when WTI > $90
  - Conditions: Video 5 gives relief zone $90-95
  - Data needed: WTI daily, Nifty daily
  - Testable: yes | Claim: Crude < $90 is positive for Indian equities (test Nifty fwd 1M/3M returns by regime) | Clarity: medium
- **R2.4 Sector index 200-DMA bounce, buy pullback**
  - Type: swing | Market: Nifty Realty (generalise to sector indices) | Timeframe: Daily
  - Entry: After bounce off 200 DMA with 4-5 higher closes, buy pullback holding above swing support 840
  - Stop: Close below 840
  - Exit: 880 (21 DMA / breakdown level)
  - Conditions: Number of higher closes 4-5 (summarizer); pullback depth number not given
  - Data needed: Sector index daily OHLC, DMAs
  - Testable: yes | Claim: none | Clarity: medium
- **R2.5 200-DMA leader pullback into 50-100 DMA band**
  - Type: positional | Market: Stocks (example Netweb Technologies) | Timeframe: Daily
  - Entry: Stock above 200 DMA for ~1 year falls 15-20% from high into zone between 50 DMA and 100 DMA (4,220) and stabilises -> buy
  - Stop: Close below the support zone (4,220)
  - Exit: Prior resistance 5,200, then all-time high
  - Conditions: 'Stabilise' not defined (number not given)
  - Data needed: Daily OHLC, 50/100/200 DMA, 52-wk high
  - Testable: yes | Claim: none | Clarity: medium
- **R2.6 No dip-buying below all major MAs**
  - Type: swing (filter) | Market: Sector indices/stocks (example Nifty IT) | Timeframe: Daily/weekly
  - Entry: No longs while price < all major MAs AND making lower swing lows; allow only after bullish reversal candle
  - Stop: N/A
  - Exit: N/A
  - Conditions: Which MAs number not given (suggest 20/50/100/200)
  - Data needed: Daily OHLC
  - Testable: partly | Claim: avoids falling knives | Clarity: medium

**C. Forecasts to track**
- Nifty: negative bias until close > 23,600; downside 23,200 / 23,070 (video date not given - use publish date).
- BankNifty: support 56,000 -> 55,750 if broken; resistances 56,730 / 57,300.
- Nifty Realty: support 840, target 880.
- Nifty Defence: break of 9,390 -> deeper fall (target number not given).
- Netweb Technologies: support 4,220, targets 5,200 then ATH.

**D. Comment**
Reusable parts: R2.1 (low-volume 4-day rally + engulfing at resistance) and R2.5 (pullback into 50-100 DMA band in a 200-DMA-respecting stock). Weakness: 'volume confirmation', 'sustained close', 'all major MAs' are undefined; Netweb 4,220->5,200 is ~23%, a positional not swing target.

### Video 3: Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets | NDTV Profit | 0qMfGoyON9k
Useful: PARTLY

**A. Key points**
1. India has no real-time private-capex data; proxy = capital goods imports YoY. 20-25% YoY growth together with accelerating bank credit growth confirms a private capex cycle.
2. Buy cyclical/beaten-down sectors (banks, IT services named) when valuations are distressed, before earnings turn - prices re-rate before fundamentals inflect. Valuation threshold number not given.
3. Most index value sits in terminal growth, not 1-2 yr EPS; markets de-rate high-multiple indices when long-term growth is questioned (AI vs IT services exports; fertility falling before India leaves middle income).
4. INR depreciation hurts FPIs twice: lower USD return + Indian capital-gains tax charged on nominal rupee gains -> weaker FPI flows.
5. Title promises 2027 outlook, LTCG and top bets - no index target, LTCG number or stock names in the notes (number not given).

**B. Rules**
- **R3.1 Capex-cycle signal from capital-goods imports**
  - Type: macro | Market: India capital goods / industrials (e.g. BSE Capital Goods index) | Timeframe: Monthly
  - Entry: Capital goods imports YoY >= 20-25% (sustained; months number not given) AND bank credit growth accelerating -> overweight capital goods/industrials
  - Stop: number not given (summarizer's 'commodity-price-driven import surge' invalidation is a sensible add-on, not from speaker)
  - Exit: Signal off: import growth falls back / credit growth decelerates (number not given)
  - Conditions: Strip electronics (phones) from HS 84/85 if possible
  - Data needed: MoCI monthly trade data, RBI sectoral credit, sector index
  - Testable: yes | Claim: 20-25% YoY cap-goods import growth + rising credit = real capex cycle | Clarity: medium
- **R3.2 Accumulate sectors at valuation troughs before earnings turn**
  - Type: investing | Market: Indian sector indices (banks, IT services named) | Timeframe: Monthly
  - Entry: Buy when sector P/E or P/B is at multi-year low (threshold number not given; proposal: bottom decile of own 10-yr history) even if earnings still weak
  - Stop: number not given (summarizer: exit on permanent ROE impairment)
  - Exit: number not given (summarizer: when multiples return to top quartile)
  - Conditions: None given
  - Data needed: Sector P/E, P/B history (NSE), forward returns
  - Testable: partly | Claim: Prices re-rate before fundamental inflection | Clarity: low
- **R3.3 INR depreciation -> FPI outflows**
  - Type: macro | Market: Indian equities / FPI flows | Timeframe: Monthly
  - Entry: When USDINR rising, expect FPI net selling (use as risk-off bias)
  - Stop: N/A
  - Exit: N/A
  - Conditions: Magnitude number not given
  - Data needed: USDINR monthly, NSDL FPI flows
  - Testable: yes | Claim: Tax on nominal INR gains compounds FX loss for FPIs | Clarity: medium
- **R3.4 Terminal-growth valuation principle**
  - Type: investing (principle) | Market: Nifty | Timeframe: Multi-year
  - Entry: De-rate target multiple when long-term growth drivers are structurally challenged
  - Stop: N/A
  - Exit: N/A
  - Conditions: Qualitative
  - Data needed: N/A
  - Testable: no | Claim: Index multiple set mainly by terminal growth | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
New: capital-goods-imports YoY as a real-time capex gauge is a data-driven, uncommon indicator. Weakness: imports also rise with price/FX effects and electronics; Gemini's exit/stop for R3.1/R3.2 were invented - treat as unknown.

### Video 4: Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading | Option Seekho Academy | 25YH-SrzzVI
Useful: YES (structure needs verification against video)

**A. Key points**
1. Passive Nifty option structure for working professionals; little screen time.
2. Entry: first trading day of the month at ~10:00 AM.
3. Short leg: far monthly expiry (notes say 'December' - likely a hard-coded example; appears ~3 months beyond the long expiry): sell 2 lots CE 1000 pts OTM + 3 lots PE 1000 pts OTM; strikes at round-1000 levels for liquidity.
4. Long leg: next-to-next monthly expiry (July -> September, August -> October): buy 1 lot ATM CE + 1 lot ATM PE.
5. Month 1: no adjustment; optional mental stop 4-5% of strategy capital.
6. Month 2, first working day: in the same long expiry buy 1 lot CE + 1 lot PE each with premium ~₹50.
7. Month 2, last day: buy back 1 of the 3 short PE lots -> 2 CE + 2 PE short remain.
8. Exit: close everything at the long-leg expiry (end of month 3); start a fresh cycle.

**B. Rules**
- **R4.1 Passive diagonal: short far OTM strangle 2CE:3PE + long near ATM straddle**
  - Type: options (positional) | Market: Nifty options | Timeframe: ~3-month cycle
  - Entry: Day 1 of month, ~10:00: sell 2x CE (spot+1000) and 3x PE (spot-1000) in far monthly expiry; buy 1x ATM CE + 1x ATM PE in next-to-next monthly expiry
  - Stop: Optional: strategy MTM loss of 4-5% of capital
  - Exit: Close all positions on the long-leg (M+2) expiry day
  - Conditions: No VIX/event filter given; capital per lot number not given
  - Data needed: Nifty option chain history (monthly + far-month), margins
  - Testable: yes | Claim: 'Stress-free' - no return/win-rate number given | Clarity: medium
- **R4.2 Month-2 tail hedge**
  - Type: options (adjustment) | Market: Nifty options | Timeframe: Month 2, day 1
  - Entry: First working day of month 2: buy 1x CE and 1x PE in the M+2 expiry at strikes priced ~₹50
  - Stop: None given
  - Exit: With the cycle exit
  - Conditions: None
  - Data needed: Option chain
  - Testable: yes | Claim: none | Clarity: medium
- **R4.3 Month-2 put reduction**
  - Type: options (adjustment) | Market: Nifty options | Timeframe: Month 2, last day
  - Entry: Last trading day of month 2: buy back 1 of 3 short PE lots (far expiry)
  - Stop: None given
  - Exit: Remaining 2 CE + 2 PE closed at cycle end
  - Conditions: None
  - Data needed: Option chain
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Unusual: short far-month OTM strangle (put-heavy 3:2 = mild bullish) against a nearer long ATM straddle - a reverse calendar/diagonal. Weakness: 'December' looks like an example month - confirm which far expiry; far shorts still have months left at exit, so P&L depends on vega; 1000 pts is only ~4% OTM at Nifty ~25k for a ~5-month option; no gap/event stop.

### Video 5: Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340 | Awaara Musaafir | 3JXwgqNulGQ
Useful: PARTLY (allocation/planning, but several numeric claims worth testing)

**A. Key points**
1. Claim: in 41 of the last 45 years (~91%) Indian market fell >=10% from that year's high; 10-15% annual drawdowns are normal.
2. Claim: 30-50% crash every 6-8 years - 1992 -43%, 2000 -57%, 2008 -64%, 2020 -38%; recovery to old peak 19-46 months.
3. Claim: 10-30 yr CAGR - midcap 16.5%, smallcap 16.0%, largecap ~13% (lower business mortality in mid-caps).
4. 33/33/33 equity split (flexi/large : mid/multi : small) -> large-cap-like drawdown with mid-cap-like return (claim).
5. Horizon allocation: <2 yrs <=10% equity (90% debt/FD/cash); 7 yrs 50-60% equity deployed over 12-18 months + 10% gold; 20+ yrs 50-60% equity, 10-15% gold, 20% liquid, 10-20% satellite.
6. Keep 20-25% cash; don't deploy on 5-10% dips; deploy aggressively at 15-20%+ Nifty correction into fair value.
7. Claim: 25-yr SIP test, buying at each month's low vs high = 13.5% vs 13.1% CAGR (0.4% gap) - SIP date doesn't matter.
8. Retirement corpus = annual expense x 4 (inflation over ~20 yrs) x 33; keep 30% liquid, 70% growth.
9. Income split: <=30% living expenses, <=30% EMIs, >=40% investing.
10. Claim: USD/INR depreciates ~3.5%/yr on average regardless of government; crude >= $100 -> INR weakness + FII outflows; relief when crude < $90-95.
11. Prefer 'picks and shovels' ancillaries (brakes, tyres) over raw commodity or end-product hype (e.g. silver for solar/EV).

**B. Rules**
- **R5.1 Dry-powder deployment at >=15% Nifty drawdown**
  - Type: investing | Market: Nifty 50 index fund/ETF | Timeframe: Daily close
  - Entry: Hold 20-25% in liquid debt; deploy only when Nifty >= 15-20% below its all-time high; ignore 5-10% dips
  - Stop: None
  - Exit: Hold multi-year (no exit rule)
  - Conditions: 'Fair valuation' level number not given; deployment steps number not given
  - Data needed: Nifty 50 TRI daily since 1999, liquid fund returns
  - Testable: yes | Claim: Beats staying fully invested (implied) | Clarity: high
- **R5.2 Annual >=10% drawdown base rate**
  - Type: other (statistic) | Market: Sensex/Nifty | Timeframe: Calendar year
  - Entry: Expect a >=10% fall from the year's high in ~91% of years; don't panic-sell such dips
  - Stop: N/A
  - Exit: N/A
  - Conditions: None
  - Data needed: Sensex daily since 1980
  - Testable: yes | Claim: 41 of 45 years had >=10% intra-year drawdown | Clarity: high
- **R5.3 Crash cycle base rate**
  - Type: other (statistic) | Market: Sensex/Nifty | Timeframe: Multi-year
  - Entry: Expect 30-50% drawdown every 6-8 years; keep dry powder
  - Stop: N/A
  - Exit: Recovery to old peak 19-46 months
  - Conditions: None
  - Data needed: Sensex daily since 1979
  - Testable: yes | Claim: 1992 -43%, 2000 -57%, 2008 -64%, 2020 -38% (verify; other sources show deeper 1992 fall) | Clarity: high
- **R5.4 33/33/33 large-mid-small split**
  - Type: investing | Market: Indian MF categories / Nifty 100, Midcap 150, Smallcap 250 TRI | Timeframe: Monthly; rebalance number not given
  - Entry: Equal 1/3 each to flexi/large, mid/multi, small
  - Stop: None
  - Exit: Hold 10-20 yrs
  - Conditions: Rebalance frequency number not given
  - Data needed: Index TRI history
  - Testable: yes | Claim: ~16% CAGR with large-cap-like drawdown; mid 16.5% > small 16.0% > large ~13% | Clarity: high
- **R5.5 Allocation by horizon**
  - Type: investing | Market: Equity/debt/gold | Timeframe: Goal-based
  - Entry: <2 yrs: <=10% equity, >=90% debt/FD; 7 yrs: 50-60% equity over 12-18 months, 10% gold, 30-40% debt; 20+ yrs: 50-60% equity, 10-15% gold, 20% liquid, 10-20% satellite
  - Stop: None
  - Exit: Rebalance / at goal
  - Conditions: None
  - Data needed: Asset class returns
  - Testable: partly | Claim: none | Clarity: high
- **R5.6 10-15% gold sleeve as drawdown stabiliser**
  - Type: investing | Market: Gold ETF/FoF + equity | Timeframe: Monthly
  - Entry: Keep 10-15% in gold
  - Stop: None
  - Exit: Rebalance when above target
  - Conditions: Works only if equity <= ~60-70% of portfolio
  - Data needed: Gold INR price, Nifty TRI (test 2008, 2020)
  - Testable: yes | Claim: Keeps portfolio drawdown <= 30-35% in a 50% equity crash | Clarity: medium
- **R5.7 SIP date irrelevance**
  - Type: investing | Market: Nifty/Sensex TRI | Timeframe: Monthly SIP
  - Entry: SIP on any fixed date (e.g. salary day)
  - Stop: N/A
  - Exit: N/A
  - Conditions: None
  - Data needed: Daily index TRI 25 yrs
  - Testable: yes | Claim: Month-low vs month-high SIP: 13.5% vs 13.1% CAGR | Clarity: high
- **R5.8 Retirement corpus formula**
  - Type: other (planning) | Market: N/A | Timeframe: N/A
  - Entry: Corpus = annual expense x 4 x 33 (= 132x); 30% liquid, 70% growth
  - Stop: N/A
  - Exit: Withdraw from liquid bucket
  - Conditions: 'x4' assumes ~20 yrs to retirement at ~7.2% inflation; '33' = ~3% withdrawal rate - adjust for other horizons
  - Data needed: Inflation, return assumptions
  - Testable: partly | Claim: none | Clarity: medium
- **R5.9 30/30/40 income split**
  - Type: other (planning) | Market: N/A | Timeframe: Monthly
  - Entry: <=30% expenses, <=30% EMI, >=40% investing
  - Stop: Stop new debt if EMI > 30% of income
  - Exit: N/A
  - Conditions: None
  - Data needed: N/A
  - Testable: no | Claim: none | Clarity: high
- **R5.10 Crude/INR macro filter**
  - Type: macro | Market: USDINR, Indian equities | Timeframe: Monthly
  - Entry: Crude >= $100 -> expect INR weakness and FII outflows (defensive); crude < $90-95 -> relief
  - Stop: N/A
  - Exit: N/A
  - Conditions: None
  - Data needed: Brent/WTI, USDINR, FII flows
  - Testable: yes | Claim: INR depreciates ~3.5%/yr on average | Clarity: medium
- **R5.11 Picks-and-shovels filter**
  - Type: investing | Market: Indian stocks (auto ancillaries etc.) | Timeframe: N/A
  - Entry: Prefer ancillary suppliers with universal use over end-product/commodity hype plays
  - Stop: N/A
  - Exit: Summarizer adds 'exit when sector PE > 60' - not confirmed in notes
  - Conditions: Qualitative
  - Data needed: N/A
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Testable base rates (91% of years with >=10% dip, SIP-date 0.4% gap, 33/33/33 split) are worth verifying with index TRI data. Weakness: crash % differ by index/measure; FIRE 'x4' is horizon-specific; mid>small CAGR depends on start date. Gemini's example 'peak 22,500 -> deploy below 20,000' is only -11%; 15% below 22,500 = 19,125.

### Video 6: Silver Prices Explained: What's Happening in 2026? | Kirttan Shah | 3Vrj13T3exg
Useful: YES

**A. Key points**
1. Claim: silver <$29 (Jan 2025) -> peak $121 (Jan 2026, ~+320%) -> down ~67% over 10 months to ~$40.
2. Gold/silver ratio (GSR) 40-50 yr average ~69-70; at gold $3,500 & silver $40 GSR ~88 -> silver historically cheap.
3. Supply: only 28% from primary silver mines; 72% by-product of lead, zinc, copper, gold -> supply can't respond to price.
4. Scrap supply rises with price: 156 Moz (2016) -> 210 Moz (2026, 14-yr high).
5. Demand destruction above $100: solar silver demand -6% (2025), est. -20% (2026); copper substitution.
6. Deficit shrinking: 254 Moz (2022) -> 195 (2023) -> 124 (2024) -> 54 (2025) -> est. 35 (2026); cumulative ~750 Moz over 5-6 yrs. Shrinking deficit = bearish despite big cumulative number.
7. After 40-70% crashes (1980, 2008, 2011, 2020): 1-yr forward return 20%-103%, 2-yr 19%-177%, 3-yr 18%-278%; regaining ATH took 2.5 to 45 years.
8. Silver = tactical trade with pre-planned exit; gold = only core holding.

**B. Rules**
- **R6.1 GSR >= 88 staggered silver accumulation**
  - Type: investing/positional | Market: Silver (spot, MCX, silver ETF) | Timeframe: Monthly
  - Entry: When GSR >= 88, buy silver in equal parts over 3-6 months
  - Stop: number not given
  - Exit: Exit when GSR mean-reverts to ~69-70 or after 3-5 yrs
  - Conditions: None
  - Data needed: Daily gold & silver spot since 1970s
  - Testable: yes | Claim: GSR long-run mean ~69-70 | Clarity: high
- **R6.2 Post-crash silver entry**
  - Type: positional | Market: Silver | Timeframe: Monthly
  - Entry: Buy when silver is >= 60% (60-67%) below its cycle high
  - Stop: number not given
  - Exit: Hold 1-3 yrs, exit into rally; don't wait for ATH
  - Conditions: Only ~5 historical episodes
  - Data needed: Silver monthly since 1970
  - Testable: yes | Claim: 1-yr fwd +20% to +103%, 2-yr +19% to +177%, 3-yr +18% to +278% | Clarity: high
- **R6.3 Shrinking-deficit filter**
  - Type: macro | Market: Silver | Timeframe: Annual
  - Entry: No new longs / reduce when annual market deficit shrinks 2+ consecutive years
  - Stop: number not given
  - Exit: Exit longs
  - Conditions: None
  - Data needed: Silver Institute supply-demand balance
  - Testable: partly | Claim: Contracting deficit precedes price peaks | Clarity: medium
- **R6.4 $100 demand-destruction ceiling**
  - Type: macro | Market: Silver | Timeframe: N/A
  - Entry: Don't buy the industrial-supercycle story when silver >= $100/oz; trim longs
  - Stop: number not given
  - Exit: Liquidate industrial-momentum longs
  - Conditions: One episode only
  - Data needed: Silver price, solar demand data
  - Testable: partly | Claim: Solar demand -20% in 2026 after $100+ | Clarity: medium
- **R6.5 Gold core, silver tactical only**
  - Type: investing | Market: Gold, silver | Timeframe: N/A
  - Entry: Hold gold as core; silver only as tactical bet after deep crash
  - Stop: number not given
  - Exit: Full exit of silver at target
  - Conditions: Qualitative
  - Data needed: N/A
  - Testable: no | Claim: Silver ATH recovery can take decades | Clarity: medium

**C. Forecasts to track**
- 2026 silver deficit est. 35 Moz; solar silver demand 2026 est. -20%; scrap supply 210 Moz in 2026 (check Silver Institute World Silver Survey 2027).
- Implied: silver to rally from ~$40 over 1-3 years after the 67% crash (no target given).

**D. Comment**
New: combining GSR >= 88 with >= 60% drawdown gives a mechanical silver-accumulation rule. Weakness: GSR computed with gold $3,500 while videos 9/24 put gold at $3,770-$5,600 in 2026 - recompute with live prices; ATH-recovery span given as 2.5-45 yrs but Gemini's rule says 14-45 yrs (inconsistent); post-crash stats rest on 4-5 episodes.

### Video 7: Central Banks Stop Buying Gold: What It Means For the Gold Price | Miles Harris | 3abC63KJ38A
Useful: PARTLY

**A. Key points**
1. CPM Group: 2008-2019 correlation between central-bank (CB) net gold buying and gold price = -0.56 (claim).
2. CBs are price-sensitive, counter-cyclical buyers: add in bear markets, pause after big rallies (the '>20% spike' threshold is from the summarizer, source unclear).
3. Western investment demand is momentum-driven (pro-cyclical) and can fully offset CB slowdown.
4. A CB buying pause is not the end of a bull run; it often marks the investment-led leg.
5. CBs with currency stress (Turkey, RBI named) keep buying at high prices; commodity exporters (Russia) stop when export revenue falls.

**B. Rules**
- **R7.1 CB slowdown is not a sell signal while ETF inflows positive**
  - Type: macro/positional | Market: Gold | Timeframe: Monthly/quarterly
  - Entry: Hold/add gold long when CB buying drops after a rally but gold-ETF holdings are rising
  - Stop: number not given
  - Exit: Exit when ETF holdings peak and start falling (peak definition number not given)
  - Conditions: Rally size threshold number not given
  - Data needed: WGC quarterly CB demand, monthly ETF holdings, gold price
  - Testable: yes | Claim: CB buying vs price correlation -0.56 (2008-2019) | Clarity: medium
- **R7.2 Country-type filter for CB buying**
  - Type: macro | Market: Gold | Timeframe: Quarterly
  - Entry: Expect continued buying from CBs with weak currencies; expect pauses from oil/commodity exporters when export prices fall
  - Stop: N/A
  - Exit: N/A
  - Conditions: Qualitative
  - Data needed: IMF IFS reserves by country, FX, oil price
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Useful framing: CB (counter-cyclical) vs ETF (pro-cyclical) demand. Weakness: Gemini turned correlation -0.56 into '1% price rise -> 0.56% less CB demand' - wrong, correlation is not elasticity; 2008-2019 sample predates heavy CB buying into rising prices (2022-2025).

### Video 8: Stock Market Crash, Gold, US Stocks & Bulletproof Portfolio | Saurabh Mukherjea | FO573 Raj Shamani | Raj Shamani | 61_ouz8Rr4s
Useful: NO - only macro opinions with no time frame (INR could crack to 100/USD, oil could reach $120, cost of money rising since 2020 after falling 1980-2020) and generic planning advice; no testable setup.

### Video 9: Gold Price Crash: Why Central Banks Are Buying While Investors Sell | Sofía Thomas Investing | 6boOT2CnrU0
Useful: PARTLY

**A. Key points**
1. Claim: gold peaked ~$5,600/oz in early 2026, then fell ~30% on retail selling.
2. Claim: CBs bought net 321 t in Q3 2026 (+42% YoY) - same figures as video 24.
3. By country: China +63 t, Poland +40 t, Kazakhstan ~14 t, Uzbekistan ~14 t; Russia sold ~19 t; Turkey did gold swaps.
4. Retail selling = profit-taking (buyers from ~$1,800) + margin calls on leveraged traders.
5. Drivers: high US rates, sticky inflation, fiscal deficits, geopolitics (Iran).
6. Risk to thesis: if deficits shrink and fiat confidence returns, gold demand weakens.

**B. Rules**
- **R9.1 CB buying surge -> bullish gold**
  - Type: macro | Market: Gold | Timeframe: Quarterly
  - Entry: Quarterly CB net buying up > 40% YoY -> bullish bias next quarter
  - Stop: number not given
  - Exit: number not given
  - Conditions: 40% is just this quarter's figure reused by the summarizer
  - Data needed: WGC Gold Demand Trends
  - Testable: yes | Claim: none | Clarity: medium
- **R9.2 CB buying vs retail selling balance**
  - Type: macro | Market: Gold | Timeframe: Quarterly
  - Entry: CB tonnes > retail+ETF net selling tonnes in the quarter -> expect support/reversal
  - Stop: number not given
  - Exit: number not given
  - Conditions: Retail selling estimate needed
  - Data needed: WGC demand data (bar/coin, ETF, CB)
  - Testable: partly | Claim: none | Clarity: low
- **R9.3 High/unchanged Fed rates -> short-term gold weakness**
  - Type: macro | Market: Gold | Timeframe: Monthly
  - Entry: Bearish bias while Fed holds high or hikes
  - Stop: number not given
  - Exit: number not given
  - Conditions: 'High' number not given
  - Data needed: Fed funds, gold
  - Testable: yes | Claim: none | Clarity: low
- **R9.4 Gold dip-buy after >20% weekly fall (UNVERIFIED numbers)**
  - Type: swing | Market: Gold | Timeframe: Daily
  - Entry: After >20% drop within a week, buy after 2 consecutive sessions each moving < 1%
  - Stop: 3% below entry
  - Exit: +10-15% or retest of prior high
  - Conditions: These numbers are absent from the point-by-point - likely added by the summarizer; >20% weekly gold falls are extremely rare
  - Data needed: Daily gold
  - Testable: yes | Claim: none | Clarity: low
- **R9.5 Inflation > 4% / deficit > 5% of GDP -> gold up (UNVERIFIED thresholds)**
  - Type: macro | Market: Gold | Timeframe: Annual
  - Entry: Long-term gold overweight when CPI > 4% YoY persistently or fiscal deficit > 5% GDP with rising debt/GDP
  - Stop: number not given
  - Exit: number not given
  - Conditions: Thresholds likely summarizer's
  - Data needed: US CPI, deficit/GDP
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
CB tonnage data cross-check with video 24 (321 t, +42% YoY). Weakness: almost every numeric threshold in Gemini's rules (40%, 4%, 5%, 20%/week, 3% stop) is not supported by its own summary - verify in the video before use.

### Video 10: Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest | Trading with Groww | 6f53ODFClJk
Useful: YES

**A. Key points**
1. Nifty futures, 5-min candles, session VWAP (resets daily).
2. Strategy 1: at close of the 3rd 5-min candle (9:25-9:30 candle; Gemini wrote 'ending 9:25' - the 3rd candle closes at 9:30) go long if close > VWAP, short if close < VWAP.
3. Hold while 5-min closes stay on the same side; exit on first 5-min close on the other side of VWAP, or forced exit 15:15.
4. Strategy 2: if the opening signal fails, enter the opposite way on the first 5-min close across VWAP; same exits.
5. Strategy 3: re-enter when VWAP is reclaimed after a weak opening move (details number not given).
6. Backtest claim: 6 years, ~10,600 trades (~7/day -> implies repeated VWAP-cross entries); ~70% of opening signals reverse quickly; ~30% that sustain make ~4-5x the total profit (wording ambiguous).
7. Average losing trade lasts ~23 min; winners lasting > 2 h contribute most points.
8. All positions flat by 15:15. Costs/slippage inclusion number not given.

**B. Rules**
- **R10.1 Opening VWAP-side trade**
  - Type: futures (intraday) | Market: Nifty futures | Timeframe: 5-min
  - Entry: At 9:30 close of 3rd 5-min candle: long if close > VWAP, short if close < VWAP
  - Stop: First 5-min close on opposite side of VWAP
  - Exit: Opposite-side close or 15:15 forced exit
  - Conditions: None
  - Data needed: Nifty futures 5-min OHLCV 6 yrs (continuous), costs
  - Testable: yes | Claim: ~70% of opening signals fail quickly; ~30% sustain and dominate P&L | Clarity: high
- **R10.2 Failed-open reversal**
  - Type: futures (intraday) | Market: Nifty futures | Timeframe: 5-min
  - Entry: If opening signal stopped out, enter opposite at close of first 5-min candle that closes across VWAP
  - Stop: Opposite-side VWAP close
  - Exit: Opposite-side close or 15:15
  - Conditions: None
  - Data needed: Same
  - Testable: yes | Claim: none | Clarity: high
- **R10.3 All-day VWAP stop-and-reverse (implied by trade count)**
  - Type: futures (intraday) | Market: Nifty futures | Timeframe: 5-min
  - Entry: Always on the side of the last 5-min close vs VWAP; flip on each opposite close
  - Stop: The flip itself
  - Exit: 15:15 flat
  - Conditions: Confirm in video whether flips are unlimited
  - Data needed: Same
  - Testable: yes | Claim: ~10,600 trades in 6 yrs | Clarity: medium
- **R10.4 Duration statistics check**
  - Type: futures (intraday) - analysis | Market: Nifty futures | Timeframe: 5-min
  - Entry: Measure trade duration: losers ~23 min avg; winners > 2 h carry P&L
  - Stop: N/A
  - Exit: N/A
  - Conditions: Use to design time-based filters
  - Data needed: Trade log
  - Testable: yes | Claim: Avg loser 23 min | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Rare: an actual 6-year backtest with trade-duration statistics; classic low-win-rate trend-following profile. Weakness: ~7 trades/day means costs/slippage decide profitability (not stated if included); '4-5x the total profit' wording unclear; 9:25 vs 9:30 timing must be fixed.

### Video 11: 30 Years of Stock Market Knowledge in 1hr 26 mins | Ft. Krishan Sharma | Investing With Upsurge | 6xmfg5bICd4
Useful: NO - generic philosophy (avoid FDs yielding below inflation, don't pay above intrinsic value, earnings drive prices); only number, 'Japan took 33 years (1989-2022) to recover', is off: Nikkei regained its 1989 high in Feb 2024.

### Video 12: How India's Wealthiest Investors Think About Money | Raamdeo Agrawal | Angel One Podcasts | 73WonWUCjcU
Useful: PARTLY

**A. Key points**
1. Buy dips - when price is below a recent higher level (previous buy price/swing high); % fall number not given.
2. Cycles: roughly '10 steps up, 4-10 steps down'; after a strong rally expect a 2-3k point Nifty pullback.
3. Claim: buying with Nifty ~22-23k -> ~14-15% annual return; buying near ~25k -> ~9-10%.
4. View: Indian index can double in 5-6 years (= 12.2%-14.9% CAGR; Gemini's '12-13%' understates the 5-yr case).
5. '₹1 lakh at 15% for 10 years -> ~₹2.5 lakh' is arithmetically wrong: 15% for 10 yrs = ~₹4.05 lakh (₹2.5 lakh = ~9.6% CAGR) (transcript may be wrong).

**B. Rules**
- **R12.1 Entry level drives forward return**
  - Type: investing | Market: Nifty 50 | Timeframe: Multi-year
  - Entry: Add more when Nifty is >= ~8-12% below its high (22-23k vs ~25-26k peak); add less near highs
  - Stop: None
  - Exit: Hold 3-5+ yrs
  - Conditions: Better operationalised with trailing P/E bands
  - Data needed: Nifty TRI + P/E history
  - Testable: yes | Claim: 14-15% CAGR from 22-23k vs 9-10% from 25k | Clarity: medium
- **R12.2 Post-rally pullback expectation**
  - Type: positional | Market: Nifty | Timeframe: Daily
  - Entry: After a strong rally expect 2-3k point pullback; don't chase
  - Stop: N/A
  - Exit: N/A
  - Conditions: 'Strong rally' and 'step' undefined
  - Data needed: Nifty daily
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Indian equity index to double in 5-6 years from video date (date not given; e.g. ~25k -> ~50k by ~2031-32).

**D. Comment**
Core idea (entry valuation drives forward return) is sound and testable with Nifty P/E data. Weakness: point levels are time-bound, not a rule; compounding example is off; 'steps' undefined.

### Video 13: INTRADAY TRADING STRATEGY | VWAP + RSI SETUP FOR STOCK MARKET | Intraday Hunter | 7ESEwigIxkg
Useful: YES

**A. Key points**
1. Indicators: VWAP + RSI with period 6.
2. Ignore the first 3 candles after open (candle timeframe number not given; if 5-min -> ignore 9:15-9:30).
3. Entry window only 11:00-11:30 AM; no trade if breakout comes after 12:00 PM (11:30-12:00 unclear).
4. Only 1 trade per day.
5. Long: price crosses above VWAP AND RSI(6) > 50 (or first RSI break above 50).
6. Stop ₹5 below entry, target ₹10 above (1:2) - fixed rupees; stock price range number not given.
7. No trade if price stays below VWAP. Short side: not described.
8. Position size: number not given.

**B. Rules**
- **R13.1 Late-morning VWAP + RSI(6) long**
  - Type: intraday | Market: NSE stocks (universe number not given) | Timeframe: Candle TF number not given (likely 5-min)
  - Entry: Between 11:00 and 11:30: price crosses above VWAP AND RSI(6) > 50 -> buy
  - Stop: Entry - ₹5
  - Exit: Entry + ₹10
  - Conditions: Max 1 trade/day; ignore first 3 candles; no trade if breakout after 12:00
  - Data needed: Intraday OHLCV for stock universe
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Unusual: late-morning-only window with a very fast RSI(6). Weakness: fixed ₹5/₹10 ignores price and volatility (5% on a ₹100 stock, 0.2% on ₹2,500) - convert to % or ATR before testing; universe undefined.

### Video 14: Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni | Kitco NEWS | 7Gd693CeVCM
Useful: PARTLY (no numbers; only standard drivers)

**A. Key points**
1. Gold can fall with risk assets (e.g. Nvidia sell-off) because investors sell gold to raise liquidity.
2. CB buying supports price; slower buying can weigh.
3. Stronger USD -> weaker gold.
4. ETF flows slowed in Q3 but remained significant.
5. Futures short positioning can keep price lower while it persists.

**B. Rules**
- **R14.1 Liquidity-shock co-movement**
  - Type: macro | Market: Gold | Timeframe: Daily
  - Entry: On large equity sell-off days (threshold number not given, e.g. Nasdaq-100 < -3%) expect gold to fall too; watch for rebound
  - Stop: number not given
  - Exit: number not given
  - Conditions: Threshold to be chosen
  - Data needed: Gold daily, Nasdaq-100 daily
  - Testable: yes | Claim: none | Clarity: low
- **R14.2 Futures short positioning**
  - Type: macro | Market: Gold (COMEX) | Timeframe: Weekly
  - Entry: Rising managed-money net shorts -> gold stays weak
  - Stop: number not given
  - Exit: number not given
  - Conditions: None
  - Data needed: CFTC COT data
  - Testable: yes | Claim: none | Clarity: low
- **R14.3 USD strength**
  - Type: macro | Market: Gold | Timeframe: Daily/weekly
  - Entry: DXY rising -> bearish gold bias
  - Stop: number not given
  - Exit: number not given
  - Conditions: None
  - Data needed: DXY, gold
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Nothing new; all well-known drivers, no thresholds. Weakness: purely descriptive - add thresholds before testing.

### Video 15: 200 Day Moving Average Investing Strategy | Kirubakaran Rajendran | 7eYYkoUdiik
Useful: NO - transcript incoherent; no MA values, levels or rules came through (re-fetch transcript; title suggests a 200-DMA rule worth extracting).

### Video 16: FII Selling क्यों कर रहे हैं? | Indian Stock Market पर क्या होगा असर? | Wealth Insights | 7eeNkVQ0V_A
Useful: NO - content is order-flow basics (footprint, delta, cumulative delta, imbalance, volume profile) with no entry/exit or numbers, plus charting-platform promotion; title (FII selling) doesn't match content.

### Video 17: Rakesh Jhunjhunwala talks about his trading setup/Exclusive Interview #stockmarket #sharemarket | share with care | 8jShwQkaiJ4
Useful: NO - caption text is garbled; only an uninterpretable '40%' and generic 'use what is profitable for you' remarks.

### Video 18: Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup | Dhan | 9hWKM8bAWl4
Useful: YES (stop/target missing)

**A. Key points**
1. Trade a fixed watchlist of 6-7 liquid stocks daily (examples: Titan, Bajaj Finance) instead of scanning randomly.
2. Prefers stocks over index options: after 3:30 PM US markets drive overnight gaps.
3. Indicators: VWAP + ORB with default range 9:15-9:30 (15 min).
4. Short: range breakdown + price below VWAP + bounce towards moving averages (which MAs number not given) + bearish engulfing -> short. Long = mirror (implied, not shown).
5. No range breakout -> no trade (Bajaj Finance example).
6. Stop and target: number not given (cut from transcript).
7. With 6 stocks expect 3, max 4 entries per day; per-trade risk = max daily stop-loss / 4-5.
8. Example day: 3 trades, 1 stop hit, 2 moved in favour.

**B. Rules**
- **R18.1 ORB breakdown + below VWAP + pullback engulfing short**
  - Type: intraday | Market: Liquid NSE stocks (6-7 fixed watchlist) | Timeframe: Candle TF number not given (likely 5-min)
  - Entry: After 9:30, price breaks below 9:15-9:30 range low, stays below VWAP, bounces toward MAs, prints bearish engulfing -> short on engulfing (trigger detail number not given)
  - Stop: number not given (natural: above engulfing high)
  - Exit: number not given
  - Conditions: MA periods number not given
  - Data needed: 5-min OHLCV of watchlist stocks
  - Testable: partly | Claim: none | Clarity: medium
- **R18.2 Mirror long (implied)**
  - Type: intraday | Market: Same | Timeframe: Same
  - Entry: Break above ORB high + above VWAP + pullback to MAs + bullish engulfing -> long
  - Stop: number not given
  - Exit: number not given
  - Conditions: Not explicitly shown
  - Data needed: Same
  - Testable: partly | Claim: none | Clarity: low
- **R18.3 Watchlist risk split**
  - Type: other (risk) | Market: Stocks | Timeframe: Daily
  - Entry: Max 3-4 open positions; per-trade risk = daily max loss / 4-5
  - Stop: N/A
  - Exit: N/A
  - Conditions: Watchlist 6-7 stocks
  - Data needed: N/A
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Value is the process: fixed list + ORB conviction + VWAP side + pullback pattern + risk split. Weakness: stop/target and MA periods missing; 'bounce towards MAs' undefined.

### Video 19: VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading | Himanshu Arora | AO0RVAuXfEE
Useful: PARTLY

**A. Key points**
1. 5-min chart; applied to BankNifty, crude oil, natural gas and a stock heard as 'डिवइस लैब' (probably Divi's Lab, transcript may be wrong).
2. Short: VWAP acting as resistance + lower highs + MACD sell crossover -> short (BankNifty examples ~11:00 and ~12:00).
3. Long: VWAP acting as support + MACD buy crossover (example 9:25 AM).
4. Example claims: 35 pts in 20 min after MACD sell (time heard as 'सवा5'/'2 सवा5', transcript may be wrong); BankNifty -160 pts in next 40 min; crude -3.5% in ~1 h; '11% in 3 h' and '2% in 30 min' (instrument unclear, transcript may be wrong); 20 pts in 20 min; +0.4% in 1 h; +1.5% in 1.5 h; natural gas -1% twice; +5.5% rally.
5. MACD settings, stop, target: number not given.

**B. Rules**
- **R19.1 VWAP rejection + MACD cross**
  - Type: intraday | Market: BankNifty, MCX crude/natural gas, liquid stocks | Timeframe: 5-min
  - Entry: Short: price below VWAP, VWAP rejected (lower highs), MACD crosses below signal -> short; Long: mirror above VWAP
  - Stop: number not given (natural: other side of VWAP)
  - Exit: number not given
  - Conditions: MACD params number not given (test default 12,26,9)
  - Data needed: 5-min OHLCV
  - Testable: partly | Claim: Example moves only, no win rate | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Common VWAP-side + MACD-cross combo; examples are cherry-picked and no exit rule is given. Weakness: time and % figures garbled in captions.

### Video 20: VWAP Indicator Strategy for Profitable Intraday Trading | Learn Technical Analysis Malayalam Ep 60 | Sharique Samsudheen | BNd9SSOnskc
Useful: NO - Malayalam audio mis-transcribed into meaningless Hindi; no usable content (re-fetch with Malayalam captions).

### Video 21: Powerful Intraday Strategy with Proper Entry & Exit  ( Nifty & BankNifty ) - VWAP RSI EMA CrossOver | Trader Chitra | BPF2RjINDeI
Useful: YES

**A. Key points**
1. 5-min chart, Nifty and BankNifty spot (same setup on option charts).
2. Indicators: VWAP, EMA 5, EMA 13, RSI (length number not given, default 14) with only the 50 line.
3. VWAP = sum(typical price x volume) / sum(volume); typical price = (H+L+C)/3.
4. Long: candle closes above VWAP + EMA5 crosses above EMA13 + RSI > 50 -> enter above the high of that green signal candle; stop = its low.
5. Short: close below VWAP + EMA5 below EMA13 (bearish cross) + RSI < 50 -> enter below low of red signal candle; stop = its high.
6. Exit/trail: book when a candle closes on the other side of EMA5 (red close below EMA5 for longs, green close above for shorts), or by fixed RR; one example held till 3:00 PM.
7. The 9:15 candle alone doesn't qualify if other conditions fail; gap days may give no trade.
8. Options: buy ITM strike; can run the setup on the option premium chart (example BankNifty 42,800 PE).
9. Claimed examples: BankNifty +400 pts with 100 SL (1:4); +290 with 33 SL (speaker says 1:8, actually ~1:8.8); Nifty +75 with 20 SL (~1:3.75). Mentions of '5 and 30 EMA'/'5 and 15 EMA' are caption errors for 5/13.

**B. Rules**
- **R21.1 VWAP + EMA5/13 cross + RSI>50 long**
  - Type: intraday | Market: Nifty, BankNifty (spot/futures; ITM CE) | Timeframe: 5-min
  - Entry: Signal candle: close > VWAP, EMA5 crossed above EMA13, RSI > 50 -> buy on break of signal-candle high
  - Stop: Signal-candle low
  - Exit: First candle closing below EMA5 (trail), or fixed RR; else time exit (number not given, example 3:00 PM)
  - Conditions: All 3 conditions on same/closing candle
  - Data needed: 5-min OHLCV index + ITM option prices
  - Testable: yes | Claim: Examples 1:4 to 1:8 RR | Clarity: high
- **R21.2 VWAP + EMA5/13 cross + RSI<50 short**
  - Type: intraday | Market: Nifty, BankNifty (ITM PE) | Timeframe: 5-min
  - Entry: Signal candle: close < VWAP, EMA5 below EMA13, RSI < 50 -> sell on break of signal-candle low
  - Stop: Signal-candle high
  - Exit: First candle closing above EMA5, or fixed RR
  - Conditions: Same
  - Data needed: Same
  - Testable: yes | Claim: Examples 1:4 to 1:8 RR | Clarity: high
- **R21.3 Same setup on option premium chart**
  - Type: options (intraday) | Market: BankNifty/Nifty ITM options | Timeframe: 5-min
  - Entry: Apply R21.1 long-only on the option's own chart (VWAP/EMA/RSI on premium)
  - Stop: Signal-candle low on premium chart
  - Exit: Candle close below EMA5 on premium chart
  - Conditions: Option volume needed for VWAP
  - Data needed: 5-min option OHLCV
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Fully mechanical and easy to code. Weakness: VWAP side, EMA cross and RSI 50 are highly correlated (little extra filtering); signal-candle stop on 5-min is tight -> many stop-outs; RR claims are best-case examples.

### Video 22: 10 and 20 EMA Bumper strategy | Anant Ladha | G4DPwn0dE1o
Useful: YES

**A. Key points**
1. Bullish Marubozu: open = low and close = high (one-sided candle); bearish Marubozu: open = high, close = low.
2. EMA10 vs EMA20: 10 above 20 = last 10 candles' 'health' better than last 20 -> trigger.
3. Long: EMA10 crosses above EMA20 + bullish Marubozu at the cross -> wait one more candle -> enter; SL = Marubozu low or previous candle low; target at least 1:2 or 1:3.
4. Short: EMA10 crosses below EMA20 with a red (Marubozu) candle -> short; re-entry on a red candle near the 10 EMA.
5. After a cross, price repeatedly retraces to the 20 EMA (re-entry zone).
6. Timeframe: stocks daily (swing momentum); index 15-min or daily.
7. Claim: success rate ~35% (35-40%); 6 of 10 trades may hit SL; still profitable at this RR; 'even 25% win-rate strategy is profitable'.

**B. Rules**
- **R22.1 10/20 EMA cross + bullish Marubozu long**
  - Type: swing | Market: NSE stocks (daily); indices (15-min/daily) | Timeframe: Daily (stocks); 15-min or daily (index)
  - Entry: EMA10 crosses above EMA20 and a bullish Marubozu forms at the cross -> wait 1 more candle, enter (on its close/break - number not given)
  - Stop: Low of Marubozu or of the previous candle
  - Exit: 1:2 or 1:3 RR
  - Conditions: Marubozu tolerance number not given (proposal: each wick <= 5% of range)
  - Data needed: Daily/15-min OHLC
  - Testable: yes | Claim: Win rate ~35-40% | Clarity: high
- **R22.2 10/20 EMA cross + bearish candle short**
  - Type: swing | Market: Same | Timeframe: Same
  - Entry: EMA10 crosses below EMA20 with red (Marubozu) candle -> short
  - Stop: High of signal candle (mirror)
  - Exit: 1:2 or 1:3 RR
  - Conditions: Same tolerance
  - Data needed: Same
  - Testable: yes | Claim: Win rate ~35-40% | Clarity: medium
- **R22.3 EMA retest re-entry**
  - Type: swing | Market: Same | Timeframe: Same
  - Entry: In established cross direction, re-enter on a candle in trend direction near 10/20 EMA
  - Stop: Beyond signal candle
  - Exit: 1:2 or 1:3
  - Conditions: 'Near' number not given
  - Data needed: Same
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Concrete and codeable, with a falsifiable win-rate claim. Weakness: at 35% win rate, 1:2 gives only +0.05R/trade before costs; a 25% win rate breaks even only at 1:3 - the 'even 25% is profitable' claim needs RR >= 1:3.

### Video 23: Intraday Trading कैसे करते है | Intraday Trading For Beginners | SAGAR SINHA | Sagar Sinha | GTOyBPNPk5c
Useful: PARTLY (beginner content)

**A. Key points**
1. Market 9:15-3:30; intraday positions must be closed by 3:15 PM or the broker squares off.
2. Avoid penny stocks (price threshold lost in captions: number not given) and low-volume stocks; check volume indicator.
3. Claim: Nifty-50 stocks usually move ~0.1-2% a day (Wipro +3.88% cited as large; Bajaj Finance ~2%), so for intraday prefer higher-moving liquid stocks; check top-gainers list in the morning.
4. Margin/leverage and short selling explained (sell 100, buy back 90 = ₹10 profit).

**B. Rules**
- **R23.1 Intraday universe: liquid non-Nifty-50 movers**
  - Type: intraday (filter) | Market: NSE stocks | Timeframe: Daily
  - Entry: Pick stocks with high volume, price above penny threshold, larger daily % range than Nifty-50 names; scan top gainers early
  - Stop: N/A
  - Exit: Square off by 3:15 PM
  - Conditions: Volume and price thresholds number not given
  - Data needed: Daily OHLCV all NSE stocks
  - Testable: partly | Claim: Nifty-50 stocks move only ~1-2%/day | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Contrarian bit: skip Nifty-50 for intraday because ranges are small - testable via average true range by group. Weakness: thresholds missing; chasing top gainers carries mean-reversion risk.

### Video 24: Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller | Macro Tradecraft | LIODnh9ZSyE
Useful: PARTLY

**A. Key points**
1. Claim: CB net buying 321 t in Q3 2026, +42% YoY, vs 5-yr quarterly average 227 t; only 120 t of the 321 officially disclosed.
2. 12 Nov (2026): gold fell ~3% in one session while oil rose.
3. 10-yr US Treasury near 5% ($1M -> $50k/yr) = high opportunity cost for zero-yield gold.
4. Headwinds: ~5% yields, strong USD, inflation forcing hikes, forced sellers raising cash during tech sell-off.
5. Poland: target 700 t = ~30% of reserves; target set by portfolio weight, not price view (lower price -> more tonnes fit).
6. Global bar & coin demand -19% despite China's record buying; ETF gold is fast money ('one phone call from the exit').
7. Fragment: '675 tons ... price around $3,770 near a one-year low, about a third below January's record' (675 t context unclear, transcript may be wrong).

**B. Rules**
- **R24.1 5% 10-yr yield opportunity-cost filter**
  - Type: macro | Market: Gold | Timeframe: Weekly/monthly
  - Entry: US 10-yr yield >= ~5% (and/or rising) -> bearish/neutral gold bias
  - Stop: number not given
  - Exit: Bias off when yield falls back (number not given)
  - Conditions: Real yield better than nominal
  - Data needed: UST 10y, TIPS yield, gold
  - Testable: yes | Claim: none | Clarity: medium
- **R24.2 Weight-target CB demand as support**
  - Type: macro | Market: Gold | Timeframe: Quarterly
  - Entry: CBs with reserve-share targets (Poland 30%/700 t) buy more tonnes when price falls -> treat 1-yr lows as supported
  - Stop: number not given
  - Exit: number not given
  - Conditions: Qualitative
  - Data needed: NBP reserve data, WGC
  - Testable: partly | Claim: none | Clarity: low
- **R24.3 Demand-mix divergence**
  - Type: macro | Market: Gold | Timeframe: Quarterly
  - Entry: CB buying up but bar/coin and ETF demand down -> price can still fall short-term
  - Stop: N/A
  - Exit: N/A
  - Conditions: None
  - Data needed: WGC demand data
  - Testable: partly | Claim: Bar & coin -19% | Clarity: low

**C. Forecasts to track**
- Poland's NBP to reach 700 t of gold / ~30% of reserves (date number not given).

**D. Comment**
Data cross-checks with video 9 (321 t, +42%) and $3,770 is ~33% below a $5,600 record - consistent. Weakness: title uses Druckenmiller's name but no quote from him appears; possible clickbait.

### Video 25: VWAP + PIVOT most powerful intraday trading strategy | used by professional traders #trading #live | Saloni Gandhi | SZ4XUqEDcn4
Useful: YES

**A. Key points**
1. Rule 1: max 3 entries per day.
2. No new trade after 2:30 PM; exit any open trade before 2:30 PM.
3. Pivot points (type number not given) for support/resistance, stops and targets. Timeframe 5-min. Target always 1:2.
4. Stop buffer at least 0.25% (base number not given, probably instrument price).
5. Entry: price cuts VWAP (breakout/breakdown candle) -> enter on break of that candle in the next ('second') candle.
6. Retest entries only if a Marubozu forms near VWAP and its breakout comes; Marubozu far from VWAP -> no trade.
7. Stop: just beyond breakout/breakdown candle + buffer; if that candle > 100 points -> stop at 50% of the candle + buffer; alternatively beyond nearest pivot.
8. After a stop is hit on a candle, don't take the opposite side on that same candle.
9. Instrument: index option buying (CE/PE) from the index chart (points 20-100 suggest Nifty/BankNifty - not stated); time exits lose to premium decay.
10. Examples: SL 20 -> T 40; SL 30 -> T 60; SL ~55 -> T ~100; big candle 100 -> SL 50 but target stated ~80 (not 1:2, transcript may be wrong); SL 40 -> T 80.
11. Speaker's rules 2, 3 and 7-10 (of 11) not in captions: number not given.

**B. Rules**
- **R25.1 VWAP breakout long (CE)**
  - Type: options (intraday) | Market: Nifty/BankNifty index options (assumed) | Timeframe: 5-min
  - Entry: Candle closes above VWAP -> buy CE on break of that candle's high in next candle
  - Stop: Below breakout candle low - 0.25% buffer; if candle > 100 pts -> 50% of candle + buffer; or below pivot
  - Exit: 1:2 target or forced exit before 2:30 PM
  - Conditions: Max 3 entries/day; no entry after 2:30 PM
  - Data needed: 5-min index OHLCV, pivots, option prices
  - Testable: yes | Claim: 'Higher accuracy than other strategies' (no number) | Clarity: high
- **R25.2 VWAP breakdown short (PE)**
  - Type: options (intraday) | Market: Same | Timeframe: 5-min
  - Entry: Candle closes below VWAP -> buy PE on break of that candle's low in next candle
  - Stop: Above breakdown candle high + buffer (same >100-pt rule) or above pivot
  - Exit: 1:2 or before 2:30 PM
  - Conditions: Same
  - Data needed: Same
  - Testable: yes | Claim: same | Clarity: high
- **R25.3 Marubozu retest near VWAP**
  - Type: options (intraday) | Market: Same | Timeframe: 5-min
  - Entry: On retest of VWAP, enter only if a Marubozu forms near VWAP and its high (long)/low (short) breaks
  - Stop: Beyond Marubozu + buffer
  - Exit: 1:2
  - Conditions: 'Near VWAP' and Marubozu tolerance number not given
  - Data needed: Same
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
New: explicit daily trade cap, 2:30 PM hard cutoff and the '>100-pt candle -> 50% stop' rule are codeable. Weakness: 5 of 11 rules missing; targets in index points while trading options (delta < 1); 0.25% buffer base unclear.

### Video 26: How to Use VWAP for Intraday Trading? || Beginner's Guide | Booming Bulls | T04vDiuAG4w
Useful: PARTLY

**A. Key points**
1. VWAP with bands switched off (single line).
2. Use 1 - dynamic S/R: after price breaks VWAP don't enter on the breakout candle; enter on retest of VWAP (or after a liquidity sweep near VWAP).
3. Use 2 - mean reversion: when price is far from VWAP and a liquidity sweep (stop-hunt beyond support/resistance, e.g. double bottom) occurs, trade the reversal with VWAP as target, at >= 1:2.
4. Move stop to breakeven once 50% of the target is reached.
5. Timeframe: 5-min for new traders, 3-min if experienced, 15-min for slower/swing style.
6. Example dates given: 6 Oct and 4 June 2026 11:45 (verify on chart).

**B. Rules**
- **R26.1 VWAP breakout-retest**
  - Type: intraday | Market: Index/stocks (not specified) | Timeframe: 5-min (3-min / 15-min variants)
  - Entry: Price breaks VWAP, then retests it and holds -> enter in breakout direction
  - Stop: number not given (natural: beyond retest candle)
  - Exit: >= 1:2; stop to breakeven at 50% of target
  - Conditions: Retest definition number not given
  - Data needed: Intraday OHLCV
  - Testable: partly | Claim: none | Clarity: medium
- **R26.2 Liquidity sweep -> revert to VWAP**
  - Type: intraday | Market: Same | Timeframe: Same
  - Entry: Price far from VWAP sweeps a swing high/low (e.g. double bottom) and closes back -> trade toward VWAP
  - Stop: number not given (natural: beyond sweep extreme)
  - Exit: VWAP (>= 1:2)
  - Conditions: Sweep and 'far' number not given (proposal: breaks prior swing by <= 0.1% and closes back inside)
  - Data needed: Intraday OHLCV
  - Testable: partly | Claim: none | Clarity: low
- **R26.3 Breakeven at 50% of target**
  - Type: intraday (trade mgmt) | Market: Any | Timeframe: Any
  - Entry: N/A
  - Stop: Move stop to entry once price covers 50% of target
  - Exit: Target
  - Conditions: None
  - Data needed: Trade log
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Two-mode use of VWAP (retest vs mean-reversion target) is a useful framing. Weakness: 'liquidity sweep' and 'far from VWAP' undefined; examples selected.

### Video 27: क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH? | Ghanshyam Tech | VSG42zBFtBo
Useful: PARTLY

**A. Key points**
1. Nifty closed 25,670, -223 pts; day low ~25,536, high ~25,813; hammer-like candle (~130 above low, ~140 below high).
2. First time since 29 Oct (~22-25 sessions) two consecutive red daily candles; day 2 opened below day-1 red candle's low -> faster profit booking.
3. Logic: in a persistent uptrend, day-1 red -> people wait; day-2 opens below day-1 low and stays there 5-7 minutes -> profit booking accelerates.
4. Consolidation 25,500-26,150 for 7-8 sessions; one sharp +223 cash close trapped late buyers.
5. Supports: 25,500 (round number/range low); best zone 25,550-25,200 (heard '2555 से 25200', transcript may be wrong); next 24,800. Close below the big red candle -> aggressive booking toward 25,200 (~1,000 pts off top).
6. Resistance: 26,000-26,375 (lifetime high) with multiple layers; no new buyers until broken.
7. Next day: open in the middle of the range -> two-way traps; first 15-20 min show range vs breakout.
8. Momentum: if prior day's high / first 15-min high not broken, rise stays slow; fast only if gap-up >= 70% of prior fall (~150-160 of 223 pts) and holds.

**B. Rules**
- **R27.1 First double-red after long streak -> short bias**
  - Type: intraday/swing | Market: Nifty (generalise to indices) | Timeframe: Daily + intraday
  - Entry: After >= ~20 sessions without two consecutive red days: day-1 red, day-2 opens below day-1 low and stays below for first 5-7 min -> sell/short
  - Stop: number not given (natural: above day-1 low or day-2 high)
  - Exit: number not given (next support)
  - Conditions: Streak length ~22-25 sessions in example
  - Data needed: Daily + 1-min Nifty data
  - Testable: yes | Claim: Profit booking accelerates | Clarity: medium
- **R27.2 Mid-range open -> wait 15-20 min**
  - Type: intraday (filter) | Market: Nifty | Timeframe: 15-min
  - Entry: If open lies inside prior range between support and resistance, no trade in first 15-20 min; then trade break of that range
  - Stop: Other side of first 15-20 min range
  - Exit: number not given
  - Conditions: None
  - Data needed: Intraday Nifty
  - Testable: yes | Claim: Mid-range opens trap both sides | Clarity: medium
- **R27.3 Gap-recovery momentum (70% rule)**
  - Type: intraday | Market: Nifty | Timeframe: Daily + 15-min
  - Entry: Gap-up >= 70% of prior day's net fall and holds above first 15-min low -> expect fast upside; else sell on rise below prior high
  - Stop: number not given
  - Exit: number not given
  - Conditions: None
  - Data needed: Daily + intraday Nifty
  - Testable: yes | Claim: none | Clarity: medium
- **R27.4 Close below big red candle -> next support**
  - Type: swing | Market: Nifty | Timeframe: Daily
  - Entry: Daily close below the low of the large red candle -> expect move to 25,550-25,200 zone
  - Stop: number not given
  - Exit: 25,200-25,550; then 24,800
  - Conditions: One-off levels
  - Data needed: Daily Nifty
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Nifty supports 25,500 / 25,550-25,200 / 24,800; resistance 26,000-26,375 (video date not given - use publish date).
- Bias: slow momentum unless Nifty reclaims the day's high or gaps up ~150-160 pts and holds.

**D. Comment**
New: 'first double-red after a 20+ session streak with open below prior low' and the '70% gap recovery' rule are codeable. Weakness: rest is narrative; stops/targets missing; one support zone figure garbled in captions.

### Video 28: Why Central Banks Are Shifting To Gold | WION News | WION | WADrihZtckk
Useful: PARTLY (data headlines only)

**A. Key points**
1. Claim: USD share of global FX reserves ~40%, lowest in 20+ yrs (IMF COFER put USD at ~56-58% of allocated FX reserves in 2025; ~40% fits only if gold is included in total reserves - check).
2. CBs raised gold's share of reserves by 12 percentage points to 28% - highest since early 1990s.
3. 2025: gold +65% (best year since 1979); USD index -9.4% (worst year in 8 years).

**B. Rules**
- **R28.1 Reserve-mix regime -> long-term gold overweight**
  - Type: macro | Market: Gold | Timeframe: Annual
  - Entry: Gold share of global reserves rising and USD share falling -> keep strategic gold overweight
  - Stop: number not given
  - Exit: Trend reverses (number not given)
  - Conditions: Few data points
  - Data needed: IMF COFER, WGC reserve data
  - Testable: partly | Claim: Gold share 28% of reserves | Clarity: low

**C. Forecasts to track**
- None with a number/time frame.

**D. Comment**
Pure data headlines; no new rule. Weakness: the '40% USD share' figure conflicts with IMF COFER unless measured against total reserves incl. gold.

---
## 1. Top 10 most promising rules
1. R10.1/R10.2 (Video 10) Opening VWAP side on Nifty futures 5-min with VWAP-cross exit and 15:15 flat - fully mechanical and already has 6-yr stats (~10,600 trades) to replicate.
2. R21.1/R21.2 (Video 21) VWAP + EMA5/13 cross + RSI 50, signal-candle stop, EMA5 trail - every parameter given; easy to backtest on Nifty/BankNifty.
3. R25.1/R25.2 (Video 25) VWAP cross with next-candle trigger, 1:2 target, max 3 trades, 2:30 PM cutoff, '>100-pt candle -> 50% stop' - precise risk and time rules.
4. R1.1 (Video 1) BankNifty Renko-50 + Supertrend(10,3) + AO - exact brick sizes and exits; test on real 1-min data to avoid Renko fill bias.
5. R22.1 (Video 22) 10/20 EMA cross + Marubozu, daily stocks - falsifiable 35-40% win-rate claim; tells if 1:2 vs 1:3 is needed.
6. R27.1 (Video 27) First double-red day after a 20+ session streak with open below prior low - simple exhaustion signal, easy on daily + 1-min data.
7. R6.1 + R6.2 (Video 6) Silver accumulation when GSR >= 88 and/or >= 60% below cycle high, exit at GSR ~70 - long history available.
8. R5.1 (Video 5) Deploy 20-25% cash only at >= 15% Nifty drawdown - directly testable vs full investment with Nifty TRI.
9. R18.1 + R18.3 (Video 18) ORB 9:15-9:30 + VWAP side + pullback engulfing on a fixed watchlist, risk = daily max / 4-5 - good process; needs stop/target filled in.
10. R3.1 (Video 3) Capital-goods imports YoY >= 20-25% + accelerating credit -> overweight capital goods - uncommon macro indicator with public monthly data.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,R1.1 BankNifty Renko-50 long via ATM CE,options (intraday),BankNifty (signal on spot/futures; trade ATM CE),Renko Traditional 50-pt box on 3-min or 5-min data,"Brick green AND Supertrend(10,3) = buy AND AO bar green (AO rising vs previous bar) -> buy ATM CE when price exceeds signal-brick high (in Renko = next green brick, +50 pts)",Signal-brick low (= 1 brick = 50 spot pts) or previous brick low,First of: 1:2 (100 spot pts) / 1:3 (150 pts); Supertrend flips to sell; 2 consecutive red AO bars. Intraday square-off time: number not given,Skip when sideways filter active (R1.4),"BankNifty 1-min spot/futures OHLC, ATM CE prices, Renko builder",yes,none numeric,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,R1.2 BankNifty Renko-50 short via ATM PE,options (intraday),BankNifty (trade ATM PE),Renko Traditional 50-pt box on 3-min or 5-min data,"Brick red AND Supertrend(10,3) = sell AND AO bar red -> buy ATM PE when price breaks signal-brick low",Signal-brick high (or previous brick high),"1:2 / 1:3, or hold while Supertrend red; exit on Supertrend buy flip (AO green flip exit = summarizer's addition)",Skip when sideways filter active,Same as R1.1 plus ATM PE prices,yes,none numeric,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,R1.3 Nifty Renko-25 long/short via ATM CE/PE,options (intraday),Nifty (trade ATM CE/PE),Renko Traditional 25-pt box on 3-min or 5-min data,"Same 3-condition alignment as R1.1/R1.2; CE on break of signal-brick high, PE on break of low",Opposite extreme of signal brick (25 spot pts),1:2 / 1:3 or opposite Supertrend flip,Skip when sideways filter active,"Nifty 1-min OHLC, ATM option prices",yes,none numeric,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,R1.4 Sideways no-trade filter,intraday (filter),Nifty / BankNifty,Renko as above,No trade when Supertrend flips frequently and AO bars are small near zero,N/A,N/A,"Thresholds (how many flips, how small AO) number not given - must be defined for testing (e.g. >=2 flips in last 10 bricks)",Same as R1.1,partly,filters out losing chop,low
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,R1.5 Momentum-only universe,intraday (filter),"BankNifty, Nifty, FinNifty, Sensex, high-beta stocks (Titan, Apollo Hospitals)",N/A,Apply Renko system only to high-momentum/high-beta liquid instruments,N/A,N/A,Beta/momentum threshold number not given,"Stock betas, intraday ranges",partly,Renko fails on rangebound stocks,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",R2.1 Low-volume 4-day rally + Bearish Engulfing at resistance -> short,swing,Nifty (generalise to indices/stocks),Daily,"After 4 consecutive up days with up-day volume not rising, a Bearish Engulfing at/near resistance (23,475-23,490) -> sell on rise / short next day","Daily close above 23,600 (general form: close above engulfing high + buffer)","T1 23,200, T2 23,070 (~1.2% / ~1.7% below resistance)",Volume threshold number not given; resistance definition number not given,Daily OHLCV (use Nifty futures volume),yes,Low-volume rallies fail at resistance,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup","R2.2 BankNifty 56,000 support bounce",swing,BankNifty,Daily/weekly,"Long on bounce confirmation at 56,000 (confirmation candle number not given)","Daily close below 56,000 (then next support 55,750)","56,730 then 57,300",One-off level,Daily OHLC,partly,none,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",R2.3 WTI < $90 equity-bullish regime,macro,Nifty / Indian equities,Daily-monthly,Keep equity long bias while WTI < $90,WTI sustained above $90 -> hedge,Switch to hedge when WTI > $90,Video 5 gives relief zone $90-95,"WTI daily, Nifty daily",yes,Crude < $90 is positive for Indian equities (test Nifty fwd 1M/3M returns by regime),medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup","R2.4 Sector index 200-DMA bounce, buy pullback",swing,Nifty Realty (generalise to sector indices),Daily,"After bounce off 200 DMA with 4-5 higher closes, buy pullback holding above swing support 840",Close below 840,880 (21 DMA / breakdown level),Number of higher closes 4-5 (summarizer); pullback depth number not given,"Sector index daily OHLC, DMAs",yes,none,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",R2.5 200-DMA leader pullback into 50-100 DMA band,positional,Stocks (example Netweb Technologies),Daily,"Stock above 200 DMA for ~1 year falls 15-20% from high into zone between 50 DMA and 100 DMA (4,220) and stabilises -> buy","Close below the support zone (4,220)","Prior resistance 5,200, then all-time high",'Stabilise' not defined (number not given),"Daily OHLC, 50/100/200 DMA, 52-wk high",yes,none,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",R2.6 No dip-buying below all major MAs,swing (filter),Sector indices/stocks (example Nifty IT),Daily/weekly,No longs while price < all major MAs AND making lower swing lows; allow only after bullish reversal candle,N/A,N/A,Which MAs number not given (suggest 20/50/100/200),Daily OHLC,partly,avoids falling knives,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",R3.1 Capex-cycle signal from capital-goods imports,macro,India capital goods / industrials (e.g. BSE Capital Goods index),Monthly,Capital goods imports YoY >= 20-25% (sustained; months number not given) AND bank credit growth accelerating -> overweight capital goods/industrials,"number not given (summarizer's 'commodity-price-driven import surge' invalidation is a sensible add-on, not from speaker)",Signal off: import growth falls back / credit growth decelerates (number not given),Strip electronics (phones) from HS 84/85 if possible,"MoCI monthly trade data, RBI sectoral credit, sector index",yes,20-25% YoY cap-goods import growth + rising credit = real capex cycle,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",R3.2 Accumulate sectors at valuation troughs before earnings turn,investing,"Indian sector indices (banks, IT services named)",Monthly,Buy when sector P/E or P/B is at multi-year low (threshold number not given; proposal: bottom decile of own 10-yr history) even if earnings still weak,number not given (summarizer: exit on permanent ROE impairment),number not given (summarizer: when multiples return to top quartile),None given,"Sector P/E, P/B history (NSE), forward returns",partly,Prices re-rate before fundamental inflection,low
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",R3.3 INR depreciation -> FPI outflows,macro,Indian equities / FPI flows,Monthly,"When USDINR rising, expect FPI net selling (use as risk-off bias)",N/A,N/A,Magnitude number not given,"USDINR monthly, NSDL FPI flows",yes,Tax on nominal INR gains compounds FX loss for FPIs,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",R3.4 Terminal-growth valuation principle,investing (principle),Nifty,Multi-year,De-rate target multiple when long-term growth drivers are structurally challenged,N/A,N/A,Qualitative,N/A,no,Index multiple set mainly by terminal growth,low
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,R4.1 Passive diagonal: short far OTM strangle 2CE:3PE + long near ATM straddle,options (positional),Nifty options,~3-month cycle,"Day 1 of month, ~10:00: sell 2x CE (spot+1000) and 3x PE (spot-1000) in far monthly expiry; buy 1x ATM CE + 1x ATM PE in next-to-next monthly expiry",Optional: strategy MTM loss of 4-5% of capital,Close all positions on the long-leg (M+2) expiry day,No VIX/event filter given; capital per lot number not given,"Nifty option chain history (monthly + far-month), margins",yes,'Stress-free' - no return/win-rate number given,medium
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,R4.2 Month-2 tail hedge,options (adjustment),Nifty options,"Month 2, day 1",First working day of month 2: buy 1x CE and 1x PE in the M+2 expiry at strikes priced ~₹50,None given,With the cycle exit,None,Option chain,yes,none,medium
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,R4.3 Month-2 put reduction,options (adjustment),Nifty options,"Month 2, last day",Last trading day of month 2: buy back 1 of 3 short PE lots (far expiry),None given,Remaining 2 CE + 2 PE closed at cycle end,None,Option chain,yes,none,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.1 Dry-powder deployment at >=15% Nifty drawdown,investing,Nifty 50 index fund/ETF,Daily close,Hold 20-25% in liquid debt; deploy only when Nifty >= 15-20% below its all-time high; ignore 5-10% dips,None,Hold multi-year (no exit rule),'Fair valuation' level number not given; deployment steps number not given,"Nifty 50 TRI daily since 1999, liquid fund returns",yes,Beats staying fully invested (implied),high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.2 Annual >=10% drawdown base rate,other (statistic),Sensex/Nifty,Calendar year,Expect a >=10% fall from the year's high in ~91% of years; don't panic-sell such dips,N/A,N/A,None,Sensex daily since 1980,yes,41 of 45 years had >=10% intra-year drawdown,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.3 Crash cycle base rate,other (statistic),Sensex/Nifty,Multi-year,Expect 30-50% drawdown every 6-8 years; keep dry powder,N/A,Recovery to old peak 19-46 months,None,Sensex daily since 1979,yes,"1992 -43%, 2000 -57%, 2008 -64%, 2020 -38% (verify; other sources show deeper 1992 fall)",high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.4 33/33/33 large-mid-small split,investing,"Indian MF categories / Nifty 100, Midcap 150, Smallcap 250 TRI",Monthly; rebalance number not given,"Equal 1/3 each to flexi/large, mid/multi, small",None,Hold 10-20 yrs,Rebalance frequency number not given,Index TRI history,yes,~16% CAGR with large-cap-like drawdown; mid 16.5% > small 16.0% > large ~13%,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.5 Allocation by horizon,investing,Equity/debt/gold,Goal-based,"<2 yrs: <=10% equity, >=90% debt/FD; 7 yrs: 50-60% equity over 12-18 months, 10% gold, 30-40% debt; 20+ yrs: 50-60% equity, 10-15% gold, 20% liquid, 10-20% satellite",None,Rebalance / at goal,None,Asset class returns,partly,none,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.6 10-15% gold sleeve as drawdown stabiliser,investing,Gold ETF/FoF + equity,Monthly,Keep 10-15% in gold,None,Rebalance when above target,Works only if equity <= ~60-70% of portfolio,"Gold INR price, Nifty TRI (test 2008, 2020)",yes,Keeps portfolio drawdown <= 30-35% in a 50% equity crash,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.7 SIP date irrelevance,investing,Nifty/Sensex TRI,Monthly SIP,SIP on any fixed date (e.g. salary day),N/A,N/A,None,Daily index TRI 25 yrs,yes,Month-low vs month-high SIP: 13.5% vs 13.1% CAGR,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.8 Retirement corpus formula,other (planning),N/A,N/A,"Corpus = annual expense x 4 x 33 (= 132x); 30% liquid, 70% growth",N/A,Withdraw from liquid bucket,'x4' assumes ~20 yrs to retirement at ~7.2% inflation; '33' = ~3% withdrawal rate - adjust for other horizons,"Inflation, return assumptions",partly,none,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.9 30/30/40 income split,other (planning),N/A,Monthly,"<=30% expenses, <=30% EMI, >=40% investing",Stop new debt if EMI > 30% of income,N/A,None,N/A,no,none,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.10 Crude/INR macro filter,macro,"USDINR, Indian equities",Monthly,Crude >= $100 -> expect INR weakness and FII outflows (defensive); crude < $90-95 -> relief,N/A,N/A,None,"Brent/WTI, USDINR, FII flows",yes,INR depreciates ~3.5%/yr on average,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,R5.11 Picks-and-shovels filter,investing,Indian stocks (auto ancillaries etc.),N/A,Prefer ancillary suppliers with universal use over end-product/commodity hype plays,N/A,Summarizer adds 'exit when sector PE > 60' - not confirmed in notes,Qualitative,N/A,no,none,low
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,R6.1 GSR >= 88 staggered silver accumulation,investing/positional,"Silver (spot, MCX, silver ETF)",Monthly,"When GSR >= 88, buy silver in equal parts over 3-6 months",number not given,Exit when GSR mean-reverts to ~69-70 or after 3-5 yrs,None,Daily gold & silver spot since 1970s,yes,GSR long-run mean ~69-70,high
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,R6.2 Post-crash silver entry,positional,Silver,Monthly,Buy when silver is >= 60% (60-67%) below its cycle high,number not given,"Hold 1-3 yrs, exit into rally; don't wait for ATH",Only ~5 historical episodes,Silver monthly since 1970,yes,"1-yr fwd +20% to +103%, 2-yr +19% to +177%, 3-yr +18% to +278%",high
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,R6.3 Shrinking-deficit filter,macro,Silver,Annual,No new longs / reduce when annual market deficit shrinks 2+ consecutive years,number not given,Exit longs,None,Silver Institute supply-demand balance,partly,Contracting deficit precedes price peaks,medium
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,R6.4 $100 demand-destruction ceiling,macro,Silver,N/A,Don't buy the industrial-supercycle story when silver >= $100/oz; trim longs,number not given,Liquidate industrial-momentum longs,One episode only,"Silver price, solar demand data",partly,Solar demand -20% in 2026 after $100+,medium
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,"R6.5 Gold core, silver tactical only",investing,"Gold, silver",N/A,Hold gold as core; silver only as tactical bet after deep crash,number not given,Full exit of silver at target,Qualitative,N/A,no,Silver ATH recovery can take decades,medium
Packet_2026-12-05_01,3abC63KJ38A,Central Banks Stop Buying Gold: What It Means For the Gold Price,R7.1 CB slowdown is not a sell signal while ETF inflows positive,macro/positional,Gold,Monthly/quarterly,Hold/add gold long when CB buying drops after a rally but gold-ETF holdings are rising,number not given,Exit when ETF holdings peak and start falling (peak definition number not given),Rally size threshold number not given,"WGC quarterly CB demand, monthly ETF holdings, gold price",yes,CB buying vs price correlation -0.56 (2008-2019),medium
Packet_2026-12-05_01,3abC63KJ38A,Central Banks Stop Buying Gold: What It Means For the Gold Price,R7.2 Country-type filter for CB buying,macro,Gold,Quarterly,Expect continued buying from CBs with weak currencies; expect pauses from oil/commodity exporters when export prices fall,N/A,N/A,Qualitative,"IMF IFS reserves by country, FX, oil price",partly,none,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,R9.1 CB buying surge -> bullish gold,macro,Gold,Quarterly,Quarterly CB net buying up > 40% YoY -> bullish bias next quarter,number not given,number not given,40% is just this quarter's figure reused by the summarizer,WGC Gold Demand Trends,yes,none,medium
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,R9.2 CB buying vs retail selling balance,macro,Gold,Quarterly,CB tonnes > retail+ETF net selling tonnes in the quarter -> expect support/reversal,number not given,number not given,Retail selling estimate needed,"WGC demand data (bar/coin, ETF, CB)",partly,none,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,R9.3 High/unchanged Fed rates -> short-term gold weakness,macro,Gold,Monthly,Bearish bias while Fed holds high or hikes,number not given,number not given,'High' number not given,"Fed funds, gold",yes,none,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,R9.4 Gold dip-buy after >20% weekly fall (UNVERIFIED numbers),swing,Gold,Daily,"After >20% drop within a week, buy after 2 consecutive sessions each moving < 1%",3% below entry,+10-15% or retest of prior high,These numbers are absent from the point-by-point - likely added by the summarizer; >20% weekly gold falls are extremely rare,Daily gold,yes,none,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,R9.5 Inflation > 4% / deficit > 5% of GDP -> gold up (UNVERIFIED thresholds),macro,Gold,Annual,Long-term gold overweight when CPI > 4% YoY persistently or fiscal deficit > 5% GDP with rising debt/GDP,number not given,number not given,Thresholds likely summarizer's,"US CPI, deficit/GDP",partly,none,low
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,R10.1 Opening VWAP-side trade,futures (intraday),Nifty futures,5-min,"At 9:30 close of 3rd 5-min candle: long if close > VWAP, short if close < VWAP",First 5-min close on opposite side of VWAP,Opposite-side close or 15:15 forced exit,None,"Nifty futures 5-min OHLCV 6 yrs (continuous), costs",yes,~70% of opening signals fail quickly; ~30% sustain and dominate P&L,high
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,R10.2 Failed-open reversal,futures (intraday),Nifty futures,5-min,"If opening signal stopped out, enter opposite at close of first 5-min candle that closes across VWAP",Opposite-side VWAP close,Opposite-side close or 15:15,None,Same,yes,none,high
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,R10.3 All-day VWAP stop-and-reverse (implied by trade count),futures (intraday),Nifty futures,5-min,Always on the side of the last 5-min close vs VWAP; flip on each opposite close,The flip itself,15:15 flat,Confirm in video whether flips are unlimited,Same,yes,"~10,600 trades in 6 yrs",medium
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,R10.4 Duration statistics check,futures (intraday) - analysis,Nifty futures,5-min,Measure trade duration: losers ~23 min avg; winners > 2 h carry P&L,N/A,N/A,Use to design time-based filters,Trade log,yes,Avg loser 23 min,medium
Packet_2026-12-05_01,73WonWUCjcU,How India's Wealthiest Investors Think About Money | Raamdeo Agrawal,R12.1 Entry level drives forward return,investing,Nifty 50,Multi-year,Add more when Nifty is >= ~8-12% below its high (22-23k vs ~25-26k peak); add less near highs,None,Hold 3-5+ yrs,Better operationalised with trailing P/E bands,Nifty TRI + P/E history,yes,14-15% CAGR from 22-23k vs 9-10% from 25k,medium
Packet_2026-12-05_01,73WonWUCjcU,How India's Wealthiest Investors Think About Money | Raamdeo Agrawal,R12.2 Post-rally pullback expectation,positional,Nifty,Daily,After a strong rally expect 2-3k point pullback; don't chase,N/A,N/A,'Strong rally' and 'step' undefined,Nifty daily,partly,none,low
Packet_2026-12-05_01,7ESEwigIxkg,INTRADAY TRADING STRATEGY | VWAP + RSI SETUP FOR STOCK MARKET,R13.1 Late-morning VWAP + RSI(6) long,intraday,NSE stocks (universe number not given),Candle TF number not given (likely 5-min),Between 11:00 and 11:30: price crosses above VWAP AND RSI(6) > 50 -> buy,Entry - ₹5,Entry + ₹10,Max 1 trade/day; ignore first 3 candles; no trade if breakout after 12:00,Intraday OHLCV for stock universe,yes,none,medium
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,R14.1 Liquidity-shock co-movement,macro,Gold,Daily,"On large equity sell-off days (threshold number not given, e.g. Nasdaq-100 < -3%) expect gold to fall too; watch for rebound",number not given,number not given,Threshold to be chosen,"Gold daily, Nasdaq-100 daily",yes,none,low
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,R14.2 Futures short positioning,macro,Gold (COMEX),Weekly,Rising managed-money net shorts -> gold stays weak,number not given,number not given,None,CFTC COT data,yes,none,low
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,R14.3 USD strength,macro,Gold,Daily/weekly,DXY rising -> bearish gold bias,number not given,number not given,None,"DXY, gold",yes,none,medium
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,R18.1 ORB breakdown + below VWAP + pullback engulfing short,intraday,Liquid NSE stocks (6-7 fixed watchlist),Candle TF number not given (likely 5-min),"After 9:30, price breaks below 9:15-9:30 range low, stays below VWAP, bounces toward MAs, prints bearish engulfing -> short on engulfing (trigger detail number not given)",number not given (natural: above engulfing high),number not given,MA periods number not given,5-min OHLCV of watchlist stocks,partly,none,medium
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,R18.2 Mirror long (implied),intraday,Same,Same,Break above ORB high + above VWAP + pullback to MAs + bullish engulfing -> long,number not given,number not given,Not explicitly shown,Same,partly,none,low
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,R18.3 Watchlist risk split,other (risk),Stocks,Daily,Max 3-4 open positions; per-trade risk = daily max loss / 4-5,N/A,N/A,Watchlist 6-7 stocks,N/A,yes,none,high
Packet_2026-12-05_01,AO0RVAuXfEE,VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading,R19.1 VWAP rejection + MACD cross,intraday,"BankNifty, MCX crude/natural gas, liquid stocks",5-min,"Short: price below VWAP, VWAP rejected (lower highs), MACD crosses below signal -> short; Long: mirror above VWAP",number not given (natural: other side of VWAP),number not given,"MACD params number not given (test default 12,26,9)",5-min OHLCV,partly,"Example moves only, no win rate",medium
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit  ( Nifty & BankNifty ) - VWAP RSI EMA CrossOver,R21.1 VWAP + EMA5/13 cross + RSI>50 long,intraday,"Nifty, BankNifty (spot/futures; ITM CE)",5-min,"Signal candle: close > VWAP, EMA5 crossed above EMA13, RSI > 50 -> buy on break of signal-candle high",Signal-candle low,"First candle closing below EMA5 (trail), or fixed RR; else time exit (number not given, example 3:00 PM)",All 3 conditions on same/closing candle,5-min OHLCV index + ITM option prices,yes,Examples 1:4 to 1:8 RR,high
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit  ( Nifty & BankNifty ) - VWAP RSI EMA CrossOver,R21.2 VWAP + EMA5/13 cross + RSI<50 short,intraday,"Nifty, BankNifty (ITM PE)",5-min,"Signal candle: close < VWAP, EMA5 below EMA13, RSI < 50 -> sell on break of signal-candle low",Signal-candle high,"First candle closing above EMA5, or fixed RR",Same,Same,yes,Examples 1:4 to 1:8 RR,high
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit  ( Nifty & BankNifty ) - VWAP RSI EMA CrossOver,R21.3 Same setup on option premium chart,options (intraday),BankNifty/Nifty ITM options,5-min,Apply R21.1 long-only on the option's own chart (VWAP/EMA/RSI on premium),Signal-candle low on premium chart,Candle close below EMA5 on premium chart,Option volume needed for VWAP,5-min option OHLCV,yes,none,medium
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,R22.1 10/20 EMA cross + bullish Marubozu long,swing,NSE stocks (daily); indices (15-min/daily),Daily (stocks); 15-min or daily (index),"EMA10 crosses above EMA20 and a bullish Marubozu forms at the cross -> wait 1 more candle, enter (on its close/break - number not given)",Low of Marubozu or of the previous candle,1:2 or 1:3 RR,Marubozu tolerance number not given (proposal: each wick <= 5% of range),Daily/15-min OHLC,yes,Win rate ~35-40%,high
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,R22.2 10/20 EMA cross + bearish candle short,swing,Same,Same,EMA10 crosses below EMA20 with red (Marubozu) candle -> short,High of signal candle (mirror),1:2 or 1:3 RR,Same tolerance,Same,yes,Win rate ~35-40%,medium
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,R22.3 EMA retest re-entry,swing,Same,Same,"In established cross direction, re-enter on a candle in trend direction near 10/20 EMA",Beyond signal candle,1:2 or 1:3,'Near' number not given,Same,partly,none,medium
Packet_2026-12-05_01,GTOyBPNPk5c,Intraday Trading कैसे करते है | Intraday Trading For Beginners | SAGAR SINHA,R23.1 Intraday universe: liquid non-Nifty-50 movers,intraday (filter),NSE stocks,Daily,"Pick stocks with high volume, price above penny threshold, larger daily % range than Nifty-50 names; scan top gainers early",N/A,Square off by 3:15 PM,Volume and price thresholds number not given,Daily OHLCV all NSE stocks,partly,Nifty-50 stocks move only ~1-2%/day,low
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,R24.1 5% 10-yr yield opportunity-cost filter,macro,Gold,Weekly/monthly,US 10-yr yield >= ~5% (and/or rising) -> bearish/neutral gold bias,number not given,Bias off when yield falls back (number not given),Real yield better than nominal,"UST 10y, TIPS yield, gold",yes,none,medium
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,R24.2 Weight-target CB demand as support,macro,Gold,Quarterly,CBs with reserve-share targets (Poland 30%/700 t) buy more tonnes when price falls -> treat 1-yr lows as supported,number not given,number not given,Qualitative,"NBP reserve data, WGC",partly,none,low
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,R24.3 Demand-mix divergence,macro,Gold,Quarterly,CB buying up but bar/coin and ETF demand down -> price can still fall short-term,N/A,N/A,None,WGC demand data,partly,Bar & coin -19%,low
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders #trading #live,R25.1 VWAP breakout long (CE),options (intraday),Nifty/BankNifty index options (assumed),5-min,Candle closes above VWAP -> buy CE on break of that candle's high in next candle,Below breakout candle low - 0.25% buffer; if candle > 100 pts -> 50% of candle + buffer; or below pivot,1:2 target or forced exit before 2:30 PM,Max 3 entries/day; no entry after 2:30 PM,"5-min index OHLCV, pivots, option prices",yes,'Higher accuracy than other strategies' (no number),high
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders #trading #live,R25.2 VWAP breakdown short (PE),options (intraday),Same,5-min,Candle closes below VWAP -> buy PE on break of that candle's low in next candle,Above breakdown candle high + buffer (same >100-pt rule) or above pivot,1:2 or before 2:30 PM,Same,Same,yes,same,high
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders #trading #live,R25.3 Marubozu retest near VWAP,options (intraday),Same,5-min,"On retest of VWAP, enter only if a Marubozu forms near VWAP and its high (long)/low (short) breaks",Beyond Marubozu + buffer,1:2,'Near VWAP' and Marubozu tolerance number not given,Same,partly,none,medium
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,R26.1 VWAP breakout-retest,intraday,Index/stocks (not specified),5-min (3-min / 15-min variants),"Price breaks VWAP, then retests it and holds -> enter in breakout direction",number not given (natural: beyond retest candle),>= 1:2; stop to breakeven at 50% of target,Retest definition number not given,Intraday OHLCV,partly,none,medium
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,R26.2 Liquidity sweep -> revert to VWAP,intraday,Same,Same,Price far from VWAP sweeps a swing high/low (e.g. double bottom) and closes back -> trade toward VWAP,number not given (natural: beyond sweep extreme),VWAP (>= 1:2),Sweep and 'far' number not given (proposal: breaks prior swing by <= 0.1% and closes back inside),Intraday OHLCV,partly,none,low
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,R26.3 Breakeven at 50% of target,intraday (trade mgmt),Any,Any,N/A,Move stop to entry once price covers 50% of target,Target,None,Trade log,yes,none,high
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,R27.1 First double-red after long streak -> short bias,intraday/swing,Nifty (generalise to indices),Daily + intraday,"After >= ~20 sessions without two consecutive red days: day-1 red, day-2 opens below day-1 low and stays below for first 5-7 min -> sell/short",number not given (natural: above day-1 low or day-2 high),number not given (next support),Streak length ~22-25 sessions in example,Daily + 1-min Nifty data,yes,Profit booking accelerates,medium
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,R27.2 Mid-range open -> wait 15-20 min,intraday (filter),Nifty,15-min,"If open lies inside prior range between support and resistance, no trade in first 15-20 min; then trade break of that range",Other side of first 15-20 min range,number not given,None,Intraday Nifty,yes,Mid-range opens trap both sides,medium
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,R27.3 Gap-recovery momentum (70% rule),intraday,Nifty,Daily + 15-min,Gap-up >= 70% of prior day's net fall and holds above first 15-min low -> expect fast upside; else sell on rise below prior high,number not given,number not given,None,Daily + intraday Nifty,yes,none,medium
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,R27.4 Close below big red candle -> next support,swing,Nifty,Daily,"Daily close below the low of the large red candle -> expect move to 25,550-25,200 zone",number not given,"25,200-25,550; then 24,800",One-off levels,Daily Nifty,partly,none,low
Packet_2026-12-05_01,WADrihZtckk,Why Central Banks Are Shifting To Gold | WION News,R28.1 Reserve-mix regime -> long-term gold overweight,macro,Gold,Annual,Gold share of global reserves rising and USD share falling -> keep strategic gold overweight,number not given,Trend reverses (number not given),Few data points,"IMF COFER, WGC reserve data",partly,Gold share 28% of reserves,low
```

ALL VIDEOS DONE: 28
