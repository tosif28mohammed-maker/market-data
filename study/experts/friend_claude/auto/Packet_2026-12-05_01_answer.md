
Packet_2026-12-05_01 — Answer (Part 1 of 4: Videos 1–7)

Rules are written in testable form. "number not given" means the speaker gave no number. My own checks and corrections are marked as such.

Video 1: RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth | Trade4wealth-Stock Market Training | -9XnwDiX-ow

Useful: YES

A. Key points

Chart type is Renko with the 'Traditional' brick method (not ATR), and wicks switched off.
Brick size: 50 points for Bank Nifty, 25 points for Nifty.
For intraday, the Renko chart is built from 3-min or 5-min data.
Indicators: Supertrend (10, 3) and Awesome Oscillator at default settings (the TradingView default is the 5/34 SMA of median price).
Long (buy ATM CE): green brick, Supertrend in buy mode and a green AO bar. Enter when the signal brick's high is broken.
Long stop is the signal brick low (or the previous brick low). Exit at 1:2 or 1:3 RR, when Supertrend flips to sell, or after 2 consecutive red AO bars.
Short (buy ATM PE): red brick, Supertrend in sell mode and a red AO bar. Enter when the signal brick low is broken. Stop is the signal brick high (or the previous brick high). Exit at 1:2/1:3 RR, or ride while Supertrend stays on sell.
Sideways filter: if Supertrend keeps flipping and the AO bars shrink near zero, the market is sideways, so no trade (thresholds: number not given).
Use only on high-momentum instruments: Bank Nifty, Nifty, Fin Nifty, Sensex and high-beta stocks (examples: Titan, Apollo Hospitals).

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V1-R1	Bank Nifty Renko long: buy ATM CE when the brick is green AND Supertrend(10,3) is bullish AND the AO bar is green	options	Bank Nifty index (ATM CE)	Renko 50-pt Traditional brick built from 3-min or 5-min data; intraday	Buy ATM CE when the index breaks above the signal brick high (in Renko terms, when the next green brick prints)	Signal brick low (1 brick = 50 index pts) or previous brick low	Whichever comes first: 1:2 or 1:3 RR in index points; Supertrend flips to sell; 2 consecutive red AO bars	A 'green' AO bar must be defined as AO[t] > AO[t-1] (the video does not say AO > 0); skip when the sideways filter is on; intraday only, square off the same day	Bank Nifty 1-min OHLC (to build Renko), ATM CE premiums	yes	-	high
V1-R2	Bank Nifty Renko short: buy ATM PE when the brick is red AND Supertrend(10,3) is bearish AND the AO bar is red	options	Bank Nifty index (ATM PE)	Renko 50-pt brick from 3/5-min data; intraday	Buy ATM PE when the index breaks below the signal brick low	Signal brick high or previous brick high	Whichever comes first: 1:2 or 1:3 RR; Supertrend flips to buy; AO turns green (Gemini adds this, but the video says ride while Supertrend stays on sell)	A red AO bar = AO[t] < AO[t-1]; skip when the sideways filter is on	Bank Nifty 1-min OHLC, ATM PE premiums	yes	-	high
V1-R3	Nifty version: the same Renko + Supertrend(10,3) + AO rules with a 25-pt Traditional brick	options	Nifty index (ATM CE/PE)	Renko 25-pt brick from 3/5-min data; intraday	When all three indicators agree, buy CE above the signal brick high or PE below the signal brick low	Opposite extreme of the signal brick (low for CE, high for PE)	1:2 or 1:3 RR, or the opposite Supertrend flip	AO defined as above	Nifty 1-min OHLC, ATM option premiums	yes	-	high
V1-R4	Sideways filter: skip Renko signals when Supertrend is whipsawing and the AO bars are tiny near zero	intraday	Bank Nifty / Nifty	Renko intraday	No trade	N/A	N/A	Testable form: skip if Supertrend flipped >= X times in the last Y bricks OR abs(AO) < Z (X, Y, Z: number not given)	Renko bricks, Supertrend and AO series	partly	-	low
V1-R5	Use the Renko setup only on high-momentum, high-beta, liquid instruments	intraday	Bank Nifty, Nifty, Fin Nifty, Sensex, high-beta stocks (Titan, Apollo Hospitals)	intraday	Universe filter only	N/A	N/A	Beta / ATR% threshold: number not given	Beta or ATR% per stock	partly	-	medium

C. Forecasts to track

None (no dated forecast).

D. Comment: This is a standard Renko + Supertrend + AO combination, and because the entry and stop are clearly defined it can be coded fully. Weakness: a fixed 50-pt brick on Bank Nifty near 56,000 is only about 0.09% and very noisy, so a % or ATR-scaled brick may work better. Bank Nifty and Fin Nifty no longer have weekly options (only monthly), so an 'ATM option' now behaves differently from when the video was made.

Video 2: 23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup | Market Movers With RMoney | -nj9f2sRiO4

Useful: PARTLY

A. Key points

Nifty: a bearish engulfing formed after a 4-day rise that had no volume confirmation. Resistance is 23,475-23,490. The short-term trend stays negative until a sustained close above 23,600. Supports are 23,200, then 23,070.
Bank Nifty: a double top was rejected at 56,670-56,750. Support is 56,000 (tested many times on the weekly chart); if it breaks, the next support is 55,750. Resistance is at 56,730 and 57,300.
Macro: WTI crude below $90/bbl is a tailwind for Indian equities.
Nifty Realty: bounced from the 200 DMA. Swing support is 840; resistance/target is 880 (the 21 DMA plus the breakdown level).
Nifty Defence: after the 15 September panic sell-off it has made a 4-day pullback on weak volume and momentum. Key support is 9,390; a break below it means a deeper fall (target: number not given).
Nifty IT: it is below all major moving averages and breaking swing lows, so avoid buying dips until a clear bullish reversal candle appears.
Netweb Technologies: it has respected the 200 DMA for 1 year. After a 15-20% pullback it is stabilising near 4,220, between the 50 DMA and 100 DMA. Targets are 5,200, then the all-time high.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V2-R1	A bearish engulfing after >=4 up days on weak volume at resistance is a short/profit-booking signal (general form of the Nifty call)	swing	Nifty 50 (index/futures)	daily	Sell at the close of a bearish engulfing day that forms after >=4 consecutive up days near resistance (video level: 23,475-23,490)	Daily close above 23,600 (general form: above the engulfing high)	Targets 23,200, then 23,070 (general form: prior swing lows)	'No volume confirmation' needs a definition, e.g. volume on the rally days below the 20-day average (number not given)	Nifty daily OHLCV	yes	-	medium
V2-R2	Bank Nifty: buy the bounce at the multi-tested 56,000 base; below 56,000, expect 55,750	swing	Bank Nifty (index/futures)	daily	Go long on a bounce confirmation at 56,000 (type of confirmation candle: number not given)	Daily close below 56,000	56,730, then 57,300	The double top at 56,670-56,750 caps the upside	Bank Nifty daily OHLC	partly	-	medium
V2-R3	WTI crude below $90/bbl means a positive bias for Indian equities	macro	Nifty / Indian equities	daily-monthly	Keep a long equity bias while WTI < $90	number not given	Turn cautious if WTI > $90 (Gemini's 'start a macro hedge' is not clearly from the speaker)	-	WTI daily price, Nifty daily	yes	CLAIM: WTI < $90 is a tailwind	medium
V2-R4	Nifty Realty: after the 200 DMA bounce, buy dips above 840 for a move to 880	swing	Nifty Realty index (via realty stocks/ETF)	daily	Buy a pullback that holds above 840 after the 200 DMA bounce	Daily close below 840	880 (21 DMA + breakdown level)	-	Nifty Realty daily, 21/200 DMA	partly	-	medium
V2-R5	Nifty Defence: a daily close below 9,390 means expect a deeper fall	swing	Nifty India Defence index	daily	Avoid longs, or go short, on a close below 9,390	number not given	number not given	Pullback on weak volume after the 15 Sept panic sell-off	Defence index daily OHLCV	partly	-	medium
V2-R6	A sector that is below all major MAs and making lower swing lows: no dip-buying until a bullish reversal candle	swing	Sector indices (Nifty IT example) and stocks	daily/weekly	No long until a bullish reversal candle appears	N/A	N/A	The 'major MAs' are not named; the testable form uses the 20/50/100/200 DMA (this choice is mine, not the speaker's)	Index daily OHLC, DMAs, swing lows	partly	-	medium
V2-R7	A stock that has stayed above its 200 DMA for 1 year and corrects 15-20% into the 50-100 DMA zone is a buy (Netweb example)	positional	Indian stocks (Netweb Technologies)	daily	Buy near support (Netweb: 4,220) when price is between the 50 DMA and 100 DMA after a 15-20% fall from the high	Close below support (Netweb: 4,220)	Prior resistance (Netweb: 5,200), then the all-time high	Stock above its 200 DMA continuously for 1 year	Stock daily OHLC, 50/100/200 DMA	yes	-	medium

C. Forecasts to track

Nifty: weak below 23,600; downside to 23,200, then 23,070 (time frame: short term, exact number not given; the video date is not given, so track from 2026-12-05).
Bank Nifty: support at 56,000, then 55,750; upside to 56,730 / 57,300.
Nifty Realty: target 880 while it holds above 840.
Nifty Defence: a deeper fall if 9,390 breaks.
Netweb Technologies: target 5,200, then the all-time high, while it holds above 4,220.

D. Comment: These are mostly date-specific levels; only the general forms can be backtested (the 4-day weak-volume rally followed by an engulfing candle, and the 200-DMA stock pulling back 15-20% into the 50-100 DMA zone). Gemini calls it a 'downtrend pullback' and also a '4-day rally', so the call is really a sell-on-rise. The Bank Nifty resistance at 56,730 sits inside the speaker's own double-top zone.

Video 3: Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets | NDTV Profit | 0qMfGoyON9k

Useful: PARTLY

A. Key points

India has no real-time data on private capex; the best proxy is year-on-year growth in capital goods imports.
Capital goods imports growing 20-25% YoY together with accelerating bank credit growth confirms a private capex cycle.
Buy beaten-down cyclicals (examples: banks, IT services) when valuations are distressed ('selling for a song'). Do not wait for earnings to turn, because prices re-rate first.
Most of an index's value comes from the assumed terminal growth rate, not from 1-2 years of earnings. Markets de-rate a high-multiple index when its long-term growth is questioned (AI disrupting IT exports; fertility falling before India escapes middle income).
FPI return drag: when the INR depreciates, FPIs pay capital gains tax on their nominal rupee gains while their USD return is lower, and this hurts foreign flows.
2027 Nifty/Sensex target and 'top bets': number not given in the notes.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V3-R1	Capital goods imports YoY >= 20-25% plus accelerating bank credit growth signals a private capex upcycle; overweight capex beneficiaries	macro	India: capital goods / industrials stocks	monthly	Overweight capital goods/industrials when capital goods imports YoY >= 20% (how many months it must persist: number not given) AND bank credit growth is rising	number not given	Reduce when import growth falls back to trend or credit growth slows	Check import growth in volume/constant prices, not only in value (Gemini's commodity-inflation 'stop' was added by the summariser)	Monthly trade data (capital goods imports), RBI bank credit growth, Nifty capital goods/industrials index	yes	CLAIM: capital goods imports are a real-time capex proxy	medium
V3-R2	Accumulate beaten-down sector leaders at multi-year valuation lows, before earnings recover	investing	Indian sectors (examples: banks, IT services)	quarterly-yearly	Buy when sector P/E or P/B is near a multi-year low (testable form: bottom decile of the 10-yr range; threshold: number not given), even if earnings are weak	Exit if industry ROE is permanently impaired (added by the summariser)	Trim when valuations return to the upper range (added by the summariser; the speaker gave no exit)	-	Sector P/E and P/B history, sector index returns	partly	CLAIM: prices re-rate before fundamentals turn	medium
V3-R3	Perceived terminal growth sets the index multiple; de-rate the index when long-term growth faces structural doubt	investing	Nifty / broad market	multi-year	Valuation filter only	N/A	N/A	-	Index P/E, long-term growth estimates	no	-	low
V3-R4	INR depreciation reduces FPI equity flows (tax on rupee gains + FX loss)	macro	Indian equities / FPI flows	monthly	Expect weaker FPI flows when USD/INR is rising (threshold: number not given)	N/A	N/A	-	Monthly USD/INR, NSDL FPI equity flows	yes	CLAIM	medium

C. Forecasts to track

He discusses a 2027 outlook, but the notes give no index target or dated number.

D. Comment: The capital-goods-imports proxy is the useful, testable idea. Weakness: imports can jump because of electronics or cheap Chinese goods rather than domestic capex. The 'buy when cheap' rule also conflicts with his own terminal-growth point: IT may be cheap because AI disruption is structural, which would make it a value trap.

Video 4: Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading | Option Seekho Academy | 25YH-SrzzVI

Useful: YES

A. Key points

A passive Nifty options structure for working professionals that needs little screen time.
Entry: first trading day of the month at about 10:00 AM.
Sell in the far monthly expiry ('December' in the video, i.e. about 4-5 months out when entering in July/August): 2 lots of the CE 1000 points OTM and 3 lots of the PE 1000 points OTM. Strikes are in multiples of 1000 for liquidity.
Buy in the next-to-next monthly expiry (July entry uses the September expiry; August entry uses October): 1 lot ATM CE + 1 lot ATM PE.
Month 1: no adjustment; an optional mental stop of 4-5% of strategy capital.
Month 2, first working day: buy 1 lot CE and 1 lot PE at about Rs 50 premium in the same next-to-next expiry.
Month 2, last day: buy back 1 of the 3 short PE lots, leaving 2 CE + 2 PE short.
Exit the whole position at the end of the long-option expiry (3rd month), then restart.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V4-R1	Monthly cycle entry: short 2x CE and 3x PE 1000 pts OTM in the far expiry; long 1x ATM CE + 1x ATM PE in the next-to-next expiry	options	Nifty options	~3-month cycle	On the first trading day of the month at ~10:00 AM: short 2 lots of CE at spot+1000 rounded to a 1000 multiple, and 3 lots of PE at spot-1000 rounded to a 1000 multiple. The far expiry is 'December' (exact rule for choosing it is unclear). Long 1 lot ATM CE + 1 lot ATM PE in the next-to-next monthly expiry	Optional, 4-5% of strategy capital (MTM)	Close everything on the long legs' expiry day	No adjustment in month 1	Daily option prices for far-month Nifty strikes (bid/ask), margin data	partly	-	medium
V4-R2	Month-2 hedge: on the first working day of month 2, buy 1 CE and 1 PE of about Rs 50 premium in the long-leg expiry	options	Nifty options	~3-month cycle	Buy the strikes whose premium is closest to Rs 50 (CE and PE, 1 lot each)	None mentioned	Closed with the whole position	-	Option chain prices	yes	-	high
V4-R3	Month-2 de-risk: on the last trading day of month 2, buy back 1 of the 3 short PE lots	options	Nifty options	~3-month cycle	Buy back 1 lot of the short far-expiry PE	None mentioned	The remaining 2 CE + 2 PE are closed at the long-leg expiry	-	Option prices	yes	-	high

C. Forecasts to track

None (no dated forecast).

D. Comment: The structure is unusual: a near-term long straddle combined with a far-dated, put-heavy short strangle (net short far-month vega, long near-term gamma). Weakness: 1000 points with Nifty around 26,000 is only about 4% for a roughly 5-month option, so it is not really 'wide'. Far-month strikes at 1000 multiples have wide spreads, and the video doesn't say whether the short leg is always 'December' or always about 5 months out.

Video 5: Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340 | Awaara Musaafir | 3JXwgqNulGQ

Useful: YES

A. Key points

Over the last 45 years, the Indian market fell 10% or more from its yearly high in 41 of 45 years (~91%). Yearly falls of 10-15% are normal.
A crash of 30-50% comes every 6-8 years on average (1992 -43%, 2000 -57%, 2008 -64%, 2020 -38%). Recovery to the old peak took 19-46 months.
10-30 year CAGR: mid caps 16.5%, small caps 16.0%, large caps ~13%.
A 33-33-33 portfolio (flexi/large, mid/multi, small) gives drawdowns close to large caps and returns close to mid caps.
Allocation by horizon: under 2 years, max 10% equity and 90% debt/FD/cash. For 7 years, 50-60% equity deployed over 12-18 months plus 10% gold. For 20+ years, 50-60% equity, 10-15% gold, 20% liquid reserve and 10-20% satellite.
Keep 20-25% in cash. Don't deploy it on 5-10% dips; deploy hard only after a Nifty fall of 15-20% or more into fair value.
The SIP date does not matter: in a 25-year test, buying at month lows gave 13.5% CAGR vs 13.1% at month highs (a 0.4% gap).
Retirement corpus = annual expense x 4 (for 20 years of inflation) x 33. Keep 30% liquid and 70% in growth assets.
Income split 30-30-40: max 30% on living expenses, max 30% on EMIs, at least 40% to long-term investing.
USD/INR depreciates about 3.5% a year on average, whatever the government. Crude above $100 means rupee weakness and FII outflows; relief comes when crude falls below $90-95.
Prefer 'picks and shovels' (ancillary suppliers) over raw commodity or hype bets (e.g. silver for solar/EV).

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V5-R1	Horizon under 2 years: max 10% equity, the rest in debt/FD/cash	investing	Indian MF/FD	< 2 years	Equity <= 10%, debt >= 90%	N/A	Redeem at goal	-	Nifty and debt index returns over 2-yr windows	yes	-	high
V5-R2	Horizon of 7 years: 50-60% equity deployed over 12-18 months, 10% gold, 30-40% debt/liquid	investing	Indian MF, gold ETF/FoF	7 years	Stagger the equity part over 12-18 months; 10% in gold	N/A	Rebalance periodically (frequency: number not given); redeem at goal	-	Nifty TRI, gold in INR, debt index	yes	-	high
V5-R3	33-33-33 equity split: flexi/large cap, mid cap, small cap	investing	Indian equity MFs	10-20 years	Equal 1/3 weights in the three categories	N/A	Hold long term (rebalancing rule: number not given)	-	Nifty 100, Midcap 150, Smallcap 250 TRI history	yes	CLAIM: ~16% CAGR with large-cap-like volatility	high
V5-R4	Keep 20-25% cash and deploy it only when Nifty is >= 15-20% below its all-time high	investing	Nifty 50 / equity MFs	multi-year	Deploy cash when Nifty's drawdown from ATH is >= 15% (scale up at 20%)	N/A	Hold through the recovery	Don't deploy on 5-10% dips. Gemini's example (below 20,000 vs a 22,500 peak) is only an 11% fall, so it is wrong	Nifty daily close, ATH series	yes	-	high
V5-R5	Expect a 30-50% crash every 6-8 years with a 19-46 month recovery; hold quality and keep dry powder	investing	Indian equities	multi-year	Build cash before and into a crash	Do not panic-sell	Hold through the 19-46 month recovery	-	Sensex/Nifty since 1979	yes	CLAIM: 1992 -43%, 2000 -57%, 2008 -64%, 2020 -38%	medium
V5-R6	The SIP day of the month does not matter	investing	Equity SIP	monthly / 25 years	Fixed SIP date (salary date)	N/A	N/A	-	Nifty daily TRI, 25 years	yes	CLAIM: 13.5% (monthly lows) vs 13.1% (monthly highs) CAGR	high
V5-R7	Hold 10-15% gold to limit the portfolio drawdown in a 50% equity crash	investing	Gold ETF/FoF + equity	long term	Put 10-15% of savings into gold	N/A	Rebalance when gold exceeds its target weight	With 85-90% in equity, a 50% crash alone gives a 42-45% fall; getting to 30-35% needs gold to rise or debt/cash in the mix	Nifty TRI, gold in INR, debt index	yes	CLAIM: max drawdown <= 30-35%	medium
V5-R8	Retirement corpus = annual expense x 4 x 33 (= 132x annual expense); 30% liquid, 70% growth	investing	Personal finance	20 years	Target corpus = 132 x current annual expense	N/A	Withdraw from the 30% liquid bucket	x4 implies ~7.2% yearly inflation over 20 years; x33 implies a ~3% withdrawal rate	Inflation series	partly	-	high
V5-R9	Income split 30-30-40: max 30% expenses, max 30% EMIs, at least 40% investing	investing	Personal finance	monthly	Invest >= 40% of net income	Stop taking new debt if EMIs > 30% of income	N/A	-	N/A	no	-	high
V5-R10	Expect a fall of >= 10% from the yearly high every year; don't treat it as a trend reversal	investing	Nifty/Sensex	yearly	Don't sell 10-15% dips	N/A	N/A	-	Index daily data since 1979	yes	CLAIM: 41 of 45 years (~91%)	high
V5-R11	Crude above $100 means INR weakness and FII outflows; crude below $90-95 means relief	macro	USD/INR, Indian equities	monthly	Reduce risk when Brent/WTI > $100; add when < $90-95	number not given	number not given	Base trend: USD/INR depreciates ~3.5% a year	Crude, USD/INR, FII flows	yes	CLAIM: INR falls ~3.5% a year on average	medium
V5-R12	Picks-and-shovels filter: prefer ancillary suppliers over hyped end-products or raw commodities	investing	Indian stocks	long term	Screen for component/ancillary makers (examples: brakes, tyres)	N/A	Exit at extreme retail FOMO (Gemini's 'PE > 60' was probably added by the summariser; verify)	-	Sector P/E, supplier lists	no	-	low

C. Forecasts to track

No dated forecast. Structural claim to track: USD/INR depreciates about 3.5% a year on average.

D. Comment: This video is rich in specific numbers that can be checked against index history (the 91% yearly 10% drawdown, the SIP-date test, mid vs small vs large cap CAGR). Gemini's dry-powder example is wrong (an 11% fall, not 15%), and the gold-stabiliser drawdown claim doesn't add up without debt or cash. The '>60 PE' exit is probably the summariser's, not the speaker's.

Video 6: Silver Prices Explained: What's Happening in 2026? | Kirttan Shah | 3Vrj13T3exg

Useful: YES

A. Key points

Silver went from under $29 (Jan 2025) to a $121 peak (Jan 2026, about +320%), then fell 67% over 10 months to about $40.
The gold/silver ratio has averaged about 69-70 over 40-50 years. With gold at $3,500 and silver at $40 the ratio is about 88, so silver is historically cheap. (The $3,500 gold price conflicts with the ~$3,770-3,900 quoted in videos 9 and 24; it may be a round assumption.)
Only 28% of supply comes from primary silver mines; 72% is a by-product of lead, zinc, copper and gold mining, so supply cannot respond quickly.
Scrap supply rises when prices are high: from 156 Moz (2016) to 210 Moz (2026, a 14-year high).
Demand destruction: above $100, solar makers cut their silver use (-6% in 2025, an estimated -20% in 2026) and switched to copper.
The deficit is shrinking: 254 Moz (2022), 195 (2023), 124 (2024), 54 (2025), an estimated 35 (2026); the 5-6 year cumulative total is 750 Moz. A shrinking deficit is bearish even if the cumulative headline sounds bullish.
After 40-70% crashes (1980, 2008, 2011, 2020): 1-year forward returns were +20% to +103%, 2-year +19% to +177%, 3-year +18% to +278%. Getting back to the old high took 2.5 to 45 years.
Silver is a tactical trade with a pre-planned exit, never a core holding; gold is the core holding.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V6-R1	A gold/silver ratio of 88 or more means silver is cheap; buy silver in stages over 3-6 months	positional	Silver (spot, MCX, silver ETF)	monthly	Start staggered buying when the ratio is >= 88, spread over 3-6 months	number not given	When the ratio reverts to 69-70, or when the 3-5 year holding period ends	-	Daily gold and silver prices (USD), 50 years of ratio history	yes	CLAIM: the 40-50 year average ratio is 69-70	high
V6-R2	After a 60-67% crash from the peak, buy silver tactically for a 1-3 year rebound	positional	Silver	1-3 years	Buy when the drawdown from the cycle peak is >= 60%	number not given	Sell into a rally within 1-3 years; don't wait for the old peak	-	Silver price since 1970	yes	CLAIM: 1-3 yr forward returns of +18% to +278% after past crashes	high
V6-R3	If the annual silver deficit shrinks for 2+ years, don't buy on the 'cumulative deficit' story; hedge or exit longs	macro	Silver	yearly	Avoid or exit longs when the annual deficit falls 2+ years in a row	number not given	Exit longs	-	Silver Institute supply-demand data by year	partly	-	medium
V6-R4	Silver above $100/oz means don't buy on the industrial story (copper substitution, demand destruction)	macro	Silver	monthly	No new longs at >= $100 (Gemini frames this as a short signal; the speaker's framing is unclear)	number not given	Liquidate industrial-momentum longs	-	Silver price, solar silver demand data	partly	CLAIM: solar demand -6% in 2025, an estimated -20% in 2026	medium
V6-R5	Gold is the only core precious-metal holding; hold silver only as a tactical bet and exit fully into rallies	investing	Gold / silver	multi-year	Core = gold; buy silver only after a deep crash	N/A	Full exit from silver at target	The notes say recovery to the old high takes 2.5-45 years, but Gemini's rule says 14-45 years; these are inconsistent, so use 2.5-45	Gold/silver history	no	-	medium

C. Forecasts to track

2026 estimates to check: silver deficit of about 35 Moz; solar silver demand down 20%; scrap supply of about 210 Moz (a 14-year high). Check against the Silver Institute's 2026 data (due around April 2027).

D. Comment: A good mix of a testable ratio rule and a supply-demand trend filter. Weakness: the two buy rules (ratio >= 88 and drawdown >= 60%) fire at the same time, so they don't count as independent evidence. The ratio's average depends on the start year (the 20th-century average was much lower), and the $3,500 gold input looks outdated.

Video 7: Central Banks Stop Buying Gold: What It Means For the Gold Price | Miles Harris | 3abC63KJ38A

Useful: PARTLY

A. Key points

According to CPM Group, the correlation between central banks' net gold buying and the gold price was -0.56 over 2008-2019. Gemini turns this into an 'elasticity' (a 1% price rise means 0.56% less demand). That is wrong, because a correlation is not an elasticity.
Central banks are price-sensitive (counter-cyclical) buyers: they buy in cheap or bear phases and slow down after big price jumps (Gemini says >20%; the source of that 20% is unclear).
Western investor demand is momentum-driven (pro-cyclical) and can fully replace lower central-bank demand.
A pause in central-bank buying does not end a bull market; it often marks the start of the investor/momentum leg.
Emerging-market central banks with weak currencies (Turkey, India/RBI) keep buying at high prices; resource exporters (Russia) stop buying when their export revenue falls.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V7-R1	Slower central-bank buying after a big price rise is not a sell signal while ETF/investor inflows are rising	macro	Gold (spot, ETF, MCX)	quarterly	Hold or add to gold longs when CB demand drops but ETF inflows rise	number not given	Exit when ETF/investor inflows peak and reverse	Price-rise threshold for the CB slowdown: >20% per the notes (verify)	WGC quarterly CB demand, monthly ETF flows, gold price	partly	CLAIM: correlation between CB buying and price of -0.56 (2008-2019, CPM Group)	medium
V7-R2	Don't short gold on weaker CB demand while private investment flows are positive	macro	Gold	quarterly	No short while ETF flows > 0	number not given	number not given	-	WGC demand trends, ETF holdings	partly	-	medium
V7-R3	Emerging-market central banks with weak currencies keep buying at high prices; oil/resource exporters stop when revenue drops	macro	Gold demand by country	quarterly	N/A (an input for forecasting demand)	N/A	N/A	-	Country CB gold reserves (IMF IFS), FX, oil prices	partly	-	low

C. Forecasts to track

None (no dated forecast).

D. Comment: The useful idea is the split between counter-cyclical central-bank demand and pro-cyclical investor demand. Weakness: Gemini misreads the correlation as an elasticity, and the 2008-2019 window comes before the sanctions-driven buying that started in 2022.

(Part 1 ends here. Videos 8–28, the Top 10 and the CSV block are ready. Type "continue" and I'll send Part 2.)

continue

Part 2 of 4: Videos 8–14
Video 8: Stock Market Crash, Gold, US Stocks & Bulletproof Portfolio | Saurabh Mukherjea | FO573 Raj Shamani | Raj Shamani | 61_ouz8Rr4s

Useful: PARTLY

A. Key points

He describes macro risk scenarios: the rupee could weaken to 100 per USD, oil could rise to $120, and food inflation is a risk. None of these has a time frame (number not given).
He calls the privatisation of public services (hospitals, diagnostics, insurance, medicines) a 'colossal opportunity'.
Money got cheaper from 1980 to 2020 as the US 10-year yield fell; since 2020 it has been getting more expensive.
His 'bulletproof portfolio' has low debt, insurance, global equity, gold, bonds and cash. The notes say 'debt < 20% EMI', which is unclear, and no weights are given (number not given).
He reads young people buying high-end iPhones on EMI as a sign of cheap-money excess, but does not quantify it.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V8-R1	Thematic: overweight private healthcare delivery, diagnostics, insurance and pharma as public services are privatised	investing	Indian stocks (healthcare, insurance)	multi-year	Theme allocation (size: number not given)	N/A	N/A	-	Sector index returns	no	-	low
V8-R2	A rising US 10-year yield regime (post-2020) ends the era of cheap money, so hold global diversification, gold, bonds and cash	macro	Portfolio allocation	multi-year	Weights: number not given	N/A	N/A	-	US 10y yield, asset returns	no	-	low

C. Forecasts to track

Risk scenario: USD/INR reaches 100 (date not given).
Risk scenario: oil reaches $120/bbl (date not given).

D. Comment: There are no trade rules here, only macro scenarios and a healthcare/insurance theme. The INR-100 and oil-$120 calls have no time frame, so they cannot be scored.

Video 9: Gold Price Crash: Why Central Banks Are Buying While Investors Sell | Sofía Thomas Investing | 6boOT2CnrU0

Useful: PARTLY

A. Key points

Gold peaked at $5,600/oz in early 2026, then fell about 30% as retail investors sold.
Central banks bought a net 321 t in Q3 2026 (+42% YoY). China added 63 t, Poland 40 t, and Kazakhstan and Uzbekistan about 14 t each. Russia sold about 19 t, and Turkey did gold swaps.
The retail selling was profit-taking on gold bought near $1,800, plus margin calls on leveraged traders.
Drivers named: high US rates, persistent inflation, fiscal deficits and geopolitics (Iran).
The long-term bull case is inflation plus falling trust in fiat money. The bear case is that governments cut deficits and restore that trust.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V9-R1	Quarterly CB net gold buying up more than 40% YoY means bullish pressure on gold	macro	Gold	quarterly	Take a bullish bias after the WGC report shows CB buying +40% YoY	number not given	number not given	-	WGC quarterly CB demand, gold price	yes	CLAIM: Q3 2026 321 t, +42% YoY	medium
V9-R2	If CB net buying in a quarter is larger than the estimated retail/ETF selling, expect price support or a reversal	macro	Gold	quarterly	Go long when CB buying > ETF + bar/coin outflows	number not given	number not given	-	WGC demand trends (CB, ETF, bar/coin)	partly	-	medium
V9-R3	Fed rates that are high and steady or rising mean short-term gold weakness	macro	Gold	monthly	number not given	number not given	number not given	-	Fed funds rate, gold	partly	-	low
V9-R4	Buy gold after a fall of more than 20% once the price is steady for 2 sessions (each under 1% change); stop 3% below, target 10-15%	swing	Gold	daily	Buy after 2 consecutive sessions with < 1% change, following a > 20% drop	3% below entry	+10-15%, or a retest of the prior high	These numbers (20% in a week, 2 sessions < 1%, 3% stop, 10-15% target) were very likely added by the summariser, not said by the speaker. The real fall was about 30% over months, not a week	Gold daily	yes	-	low

C. Forecasts to track

Long-term: inflation and distrust of fiat money support gold (no date, no level).

D. Comment: This is useful mainly as data (Q3 2026 central-bank buying by country). Gemini's other rules (inflation > 4%, deficit > 5% of GDP, the 20%-in-a-week dip-buy with a 3% stop) look invented by the summariser, so verify them before testing.

Video 10: Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest | Trading with Groww | 6f53ODFClJk

Useful: YES

A. Key points

The video tests three VWAP intraday strategies on Nifty futures with 5-min candles. VWAP resets each session.
Strategy 1: after the first 15 minutes, go long if the third 5-min candle closes above VWAP and short if it closes below. Gemini says this candle 'ends at 9:25', which is wrong: the candles start at 9:15, 9:20 and 9:25, so the third one closes at 9:30.
Hold while price stays on the same side of VWAP. Exit when a 5-min candle closes on the other side, or at 15:15.
Strategy 2: if the opening direction fails, enter the other way at the close of the candle that crosses VWAP, with the same exits.
Strategy 3 is only mentioned briefly: re-enter when VWAP is reclaimed after a weak opening move (details: number not given).
Backtest: 6 years and about 10,600 trades. About 70% of opening signals reverse quickly, but the roughly 30% that last produce about 4-5x the total profit.
The average losing trade lasts about 23 minutes; winners that last more than 2 hours make most of the points.
All positions are flat by 15:15.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V10-R1	Opening VWAP direction: at the close of the 09:25-09:30 5-min candle, go long if close > VWAP, short if close < VWAP	futures	Nifty futures	5-min intraday	Market order at 09:30 (close of the third candle)	Exit when any 5-min candle closes on the other side of VWAP	VWAP cross, or forced exit at 15:15	Session VWAP from 09:15	Nifty futures 5-min OHLCV (volume is needed for VWAP)	yes	CLAIM: ~70% of opening signals fail fast; the ~30% that survive give ~4-5x the profit	high
V10-R2	VWAP stop-and-reverse: after a VWAP-cross exit, enter in the opposite direction at the close of that crossing candle	futures	Nifty futures	5-min intraday	At the close of a 5-min candle that closes on the opposite side of VWAP	The next close on the opposite side	Opposite VWAP close, or 15:15	Implied by ~10,600 trades in 6 years (~7 trades a day)	Nifty futures 5-min OHLCV	yes	CLAIM: the average loser lasts ~23 min; winners lasting > 2 h make most of the points	high
V10-R3	Hard time exit: close all intraday positions at 15:15	intraday	Nifty futures	intraday	N/A	N/A	Close at 15:15	-	5-min data	yes	-	high
V10-R4	Treat the opening signal as unreliable: prefer or hold the trades that survive beyond the first 30 minutes	intraday	Nifty futures	5-min intraday	Testable form: only count or size up trades still open after 30 min (the summariser's inference)	VWAP cross	VWAP cross, or 15:15	-	Nifty futures 5-min	partly	-	low

C. Forecasts to track

None (no dated forecast).

D. Comment: This is the most valuable video in the packet: the channel coded and backtested the strategy and shared trade-duration stats. Weakness: about 7 round trips a day means brokerage, STT and slippage could wipe out the edge, so check whether the backtest is net of costs. '4-5x profit' is also ambiguous: it could mean the profit factor or the share of gross profit.

Video 11: 30 Years of Stock Market Knowledge in 1hr 26 mins | Ft. Krishan Sharma | Investing With Upsurge | 6xmfg5bICd4

Useful: NO. The video is generic philosophy only: beat inflation, buy below intrinsic value, profits drive prices. One fact to note: it says Japan took 33 years (1989-2022) to regain its peak, but the Nikkei actually passed its 1989 high in Feb 2024.

Video 12: How India's Wealthiest Investors Think About Money | Raamdeo Agrawal | Angel One Podcasts | 73WonWUCjcU

Useful: PARTLY

A. Key points

Buy dips: buy when the price is below a recent higher level (the previous buy price or a swing high).
The market moves in cycles of about 10 steps up, then 4-10 steps down. After a strong rally, expect a Nifty pull-back of 2-3k points.
The entry level matters: buying with Nifty at ~22-23k (depressed) gives about 14-15% a year, while buying near ~25k (the peak) gives about 9-10%.
The index can double in 5-6 years, which is about 12-15% CAGR (doubling in 5 years = 14.9%, in 6 years = 12.2%).
His compounding example in the notes says Rs 1 lakh at 15% for 10 years becomes about Rs 2.5 lakh. That is wrong: 15% for 10 years gives about Rs 4.05 lakh (transcript may be wrong).

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V12-R1	Expected return depends on the entry level: Nifty bought ~8-12% below its high earns ~14-15% a year, vs ~9-10% when bought at the high	investing	Nifty 50	3-5 years	Buy in the 'depressed' zone (video: 22-23k vs a 25k peak, i.e. ~8-12% below)	N/A	Hold (horizon: number not given)	-	Nifty TRI daily since 1999	yes	CLAIM: 14-15% vs 9-10% a year	medium
V12-R2	Buy dips below the previous buy price or a recent swing high	investing	Indian equities	multi-month	Add when price < recent high (dip size: number not given)	number not given	Prior high	-	Price history	partly	-	low
V12-R3	Expect a 2-3k point Nifty pull-back after a strong rally (the 10 up / 4-10 down cycle)	investing	Nifty 50	months	number not given	number not given	number not given	-	Nifty daily	no	-	low

C. Forecasts to track

The Indian index doubles in 5-6 years from the video date. The video date is not given, so track from 2026-12-05: Nifty at about 2x by 2031-2032.

D. Comment: The idea that entry level drives forward returns can be tested with Nifty history. Weakness: '22-23k vs 25k' is a fixed level, not a rule, so it should be turned into a % below the ATH or a P/E band. The compounding example in the notes is also arithmetically wrong.

Video 13: INTRADAY TRADING STRATEGY | VWAP + RSI SETUP FOR STOCK MARKET | Intraday Hunter | 7ESEwigIxkg

Useful: YES

A. Key points

Indicators: VWAP and RSI with period 6.
Enter only between 11:00 and 11:30 AM. If the breakout comes after 12:00 PM, don't trade.
Only 1 trade a day, and ignore the first 3 candles after the open (candle timeframe: number not given).
Long: price crosses above VWAP and RSI(6) is above 50 (or makes its first breakout above 50).
Stop Rs 5 below entry; target Rs 10 above entry (1:2).
No trade if price stays below VWAP or the breakout comes after 12:00.
Position size: number not given. The short side is not described.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V13-R1	Stock long: price crosses above VWAP with RSI(6) > 50 between 11:00 and 11:30; one trade a day	intraday	Indian stocks (cash)	candle timeframe: number not given	Buy on the candle that crosses above VWAP with RSI(6) > 50, only between 11:00 and 11:30	Entry - Rs 5	Entry + Rs 10	Max 1 trade a day; ignore the first 3 candles; no entries after 12:00; skip if price stays below VWAP	Stock intraday OHLCV (1/5-min)	yes	-	medium
V13-R2	Time filter: no new intraday breakout trades after 12:00 PM	intraday	Indian stocks	intraday	N/A	N/A	N/A	-	Intraday data	yes	-	high

C. Forecasts to track

None (no dated forecast).

D. Comment: The mid-morning window (11:00-11:30) is unusual. Weakness: a fixed Rs 5 stop and Rs 10 target ignore the price level (0.25% on a Rs 2,000 stock but 5% on a Rs 100 stock), so test a % or ATR version. 'Ignore the first 3 candles' doesn't matter if entries only start at 11:00.

Video 14: Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni | Kitco NEWS | 7Gd693CeVCM

Useful: PARTLY

A. Key points

Gold can fall when risk assets fall (example: an Nvidia decline), because investors sell gold to raise cash. He calls gold a liquidity tool.
Lower central-bank buying can lower prices.
A strong dollar means lower gold.
ETF flows slowed in Q3 but were still significant.
Large short positions in futures can keep the price down while they stay open.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V14-R1	Gold may also fall on days of sharp risk-asset sell-offs (liquidity selling); don't treat that as a broken hedge	macro	Gold vs Nasdaq/Nvidia	daily	Testable form: gold's same-day return when Nasdaq falls more than X% (X: number not given)	N/A	N/A	-	Gold, Nasdaq daily	partly	-	low
V14-R2	A rising dollar is a headwind for gold	macro	Gold vs DXY	daily-monthly	number not given	number not given	number not given	-	DXY, gold	partly	-	low
V14-R3	Futures net short/long positioning and ETF flows drive gold's short-term direction	macro	Gold (COMEX)	weekly	number not given	number not given	number not given	-	CFTC COT, ETF holdings	partly	-	low

C. Forecasts to track

None (no dated forecast).

D. Comment: These are qualitative drivers only; Gemini's rules just restate the statements. They are worth testing as a correlation study (gold on big equity-down days, COT positioning), but there is no tradeable signal.

(Part 2 ends here. Type "continue" for Part 3, which covers Videos 15–28.)

continue

Planning how to split the video list across parts.
Part 3 of 4: Videos 15–28
Video 15: 200 Day Moving Average Investing Strategy | Kirubakaran Rajendran | 7eYYkoUdiik

Useful: NO. The transcript is incoherent filler. Despite the title, it contains no MA rule, level, entry or exit.

Video 16: FII Selling क्यों कर रहे हैं? | Indian Stock Market पर क्या होगा असर? | Wealth Insights | 7eeNkVQ0V_A

Useful: NO. The content doesn't match the title. It only defines order-flow tools (footprint, delta, cumulative delta, imbalance, volume profile) and promotes a platform, with no rules or numbers.

Video 17: Rakesh Jhunjhunwala talks about his trading setup/Exclusive Interview | share with care | 8jShwQkaiJ4

Useful: NO. The auto-captions are garbled. The only clear content is generic: a method that makes you money is right for you, and quit intraday if it isn't working.

Video 18: Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup | Dhan | 9hWKM8bAWl4

Useful: YES

A. Key points

Trade stocks, not index options. After 3:30 PM the US market drives the next day's gap, and that gap hurts options.
Indicators: VWAP and Opening Range Breakout. The ORB range is 9:15-9:30, i.e. the first 15 minutes.
Short setup: the range breaks to the downside, price is below VWAP, price bounces toward the moving averages, then a bearish engulfing forms, and you short. The long setup is the mirror image (implied by 'any side').
If the range doesn't break, there's no trade (Bajaj Finance example). In the Titan example, a breakdown plus a bearish engulfing gave a short.
Use a fixed watchlist of 6-7 stocks. Expect at most 3-4 positions open at the same time.
Risk: divide your maximum stop-loss for the day by 4 or 5 to get the risk per trade.
Example day: 3 trades, 1 stopped out, 2 worked.
Which moving averages, the chart timeframe, and the exact stop and target are all number not given. The kept lines say 'stop ... and target', but the values were cut.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V18-R1	ORB + VWAP pullback short: after price breaks the 9:15-9:30 range low and is below VWAP, short the bearish engulfing that forms on a pullback toward the MAs	intraday	Indian large-cap stocks (fixed watchlist; Titan example)	chart timeframe: number not given (likely 5-min)	Short when price breaks the low of the bearish engulfing after the pullback (exact trigger: number not given)	Above the engulfing high (my assumption; the speaker's value isn't given)	number not given	ORB = 9:15-9:30 high/low; price < VWAP; pullback toward the MAs (MA periods: number not given)	Stock 5-min OHLCV, VWAP	partly	-	medium
V18-R2	ORB + VWAP pullback long: the mirror image (price breaks the ORB high, is above VWAP, pulls back, forms a bullish engulfing)	intraday	Indian stocks (fixed watchlist)	number not given	Go long when price breaks the high of the bullish engulfing	Below the engulfing low (my assumption)	number not given	Mirror of the short rule; implied by 'any side'	Stock 5-min OHLCV, VWAP	partly	-	low
V18-R3	If the ORB doesn't break, don't trade that stock for the day	intraday	Indian stocks	intraday	N/A	N/A	N/A	-	Stock intraday OHLC	yes	-	high
V18-R4	Fixed 6-7 stock watchlist; max 3-4 open trades; risk per trade = max daily loss / 4 or 5	intraday	Indian stocks	intraday	Position size = (max daily loss / 4 or 5) / (entry - stop)	Per-trade stop	N/A	-	Watchlist intraday data	yes	-	high

C. Forecasts to track

None (no dated forecast).

D. Comment: The most specific part is the practical portfolio-level risk sizing (max daily loss divided by 4-5). Weakness: the MA periods, timeframe, stop and target values were cut from the transcript, so the setup can only partly be coded. The long side is implied, not shown.

Video 19: VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading | Himanshu Arora | AO0RVAuXfEE

Useful: PARTLY

A. Key points

Shown on a 5-min Bank Nifty chart, and also on stocks, MCX crude and natural gas.
Short: VWAP acts as resistance, lower highs are forming, and MACD gives a sell signal (example around 11:00 AM).
Long: VWAP acts as support and MACD gives a buy signal (example at 9:25 AM, a move of about 1.5% in 1.5 hours).
Key condition: VWAP must be acting as support or resistance (price touches it and holds).
Example moves (anecdotes):
35 points in 20 minutes after a sell signal at 'sava 5'. That means 5:15, which only fits an MCX evening session; it could also be 2:15 (transcript may be wrong).
Bank Nifty down 160 points in 40 minutes.
Crude down about 3.5% in about 1 hour.
'11% in 3 hours' (transcript may be wrong), and 2% in 30 minutes.
20 points in 20 minutes and 0.4% in 1 hour in 'Divis Lab', heard as 'डिवइस लैब' (transcript may be wrong).
Natural gas down 1%, twice.
A +5.5% rally.
MACD settings, stop-loss and target: number not given.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V19-R1	VWAP resistance + a lower high + a MACD sell crossover = short	intraday	Bank Nifty, stocks, MCX crude/natural gas	5-min	Short on the MACD bearish crossover while price is below VWAP, after a rejection from VWAP and a lower high	number not given	number not given	MACD settings: number not given (default 12,26,9 assumed). A VWAP rejection needs a definition, e.g. the high touches VWAP and the candle closes below it	5-min OHLCV	partly	CLAIM: example moves (cherry-picked)	medium
V19-R2	VWAP support + a MACD buy crossover = long	intraday	Bank Nifty, stocks, MCX	5-min	Go long on the MACD bullish crossover while price holds above VWAP after touching it	number not given	number not given	Same as above	5-min OHLCV	partly	-	medium

C. Forecasts to track

None (no dated forecast).

D. Comment: The idea (VWAP as support/resistance plus a MACD trigger) is clean, but there is no stop, no target and no MACD setting. All the results are hand-picked chart examples, not statistics.

Video 20: VWAP Indicator Strategy for Profitable Intraday Trading | Learn Technical Analysis Malayalam Ep 60 | Sharique Samsudheen | BNd9SSOnskc

Useful: NO. The Malayalam audio was auto-captioned as meaningless Hindi, so no rule or number can be recovered. Re-run it with proper Malayalam captions.

Video 21: Powerful Intraday Strategy with Proper Entry & Exit (Nifty & BankNifty) - VWAP RSI EMA CrossOver | Trader Chitra | BPF2RjINDeI

Useful: YES

A. Key points

Indicators: VWAP, EMA 5, EMA 13, and RSI showing only the 50 line (RSI period: number not given; the default is 14). Timeframe is 5-min.
The video gives the VWAP formula: sum(typical price x volume) / sum(volume), where typical price = (H+L+C)/3.
Long: price is above VWAP, EMA5 crosses above EMA13, and RSI is above 50. Enter above the high of the green signal candle; the stop is the low of that candle.
Short: price is below VWAP, EMA5 crosses below EMA13, and RSI is below 50. Enter below the low of the red signal candle; the stop is the high of that candle.
Exit/trail: book profit when a candle closes on the other side of EMA5 (a red close below EMA5 for longs, a green close above EMA5 for shorts), or at a chosen RR.
All three conditions are needed. A 9:15 candle that closes above VWAP is not a buy if RSI is below 50 and price is below the EMAs. On gap days, wait.
Option buyers use an ITM strike. The same setup can be run on the option chart itself (example: the 42,800 PE, held till 3:00 PM).
Claimed examples: Bank Nifty 400 pts target vs a 100 pt SL (1:4), 290 vs 33 (1:8), and 75 vs 20 (1:4). Mentions of '15 EMA' or '30 EMA' are probably mishearings of 13 (transcript may be wrong).

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V21-R1	Long: close > VWAP, EMA5 crosses above EMA13, RSI > 50; buy above the signal candle's high	intraday	Nifty, Bank Nifty (spot/futures; ITM options)	5-min	Buy-stop above the high of the green signal candle	Low of the signal candle	First red candle that closes below EMA5 (trail), or a fixed RR	All 3 conditions on the same candle. How many bars back the EMA crossover may be: number not given. RSI period: number not given (default 14)	Index 5-min OHLCV (volume from futures for VWAP)	yes	CLAIM: example RR of 1:4 to 1:8	high
V21-R2	Short: close < VWAP, EMA5 crosses below EMA13, RSI < 50; sell below the signal candle's low	intraday	Nifty, Bank Nifty	5-min	Sell-stop below the low of the red signal candle	High of the signal candle	First green candle that closes above EMA5, or a fixed RR	Same as the long rule	Index 5-min OHLCV	yes	-	high
V21-R3	Option execution: buy an ITM strike; the same rules can be run on the option premium chart	options	Nifty/Bank Nifty options	5-min	ITM CE for long signals, ITM PE for short signals	Signal-candle stop	EMA5 trail; the example was held till 3:00 PM	How deep ITM: number not given	Option 5-min OHLCV	partly	-	medium

C. Forecasts to track

None (no dated forecast).

D. Comment: This is one of the clearest rule sets in the packet: every entry, stop and trail is defined. Weakness: the EMA5/13 crossover lags in choppy sessions, and the 1:4 to 1:8 RR figures come from hand-picked trending days, not from a backtest.

Video 22: 10 and 20 EMA Bumper strategy | Anant Ladha | G4DPwn0dE1o

Useful: YES

A. Key points

A marubozu is a candle that opens at its low and closes at its high (bullish), or opens at its high and closes at its low (bearish). One side wins all day.
Trigger: the 10 EMA crosses above the 20 EMA, and a bullish marubozu appears at the crossover.
Wait for one more candle as confirmation. The stop is the low of the marubozu or of the candle before it. The target is at least 1:2 or 1:3.
Short: the 10 EMA crosses below the 20 EMA with a red, bearish marubozu.
After a cross, price keeps pulling back to the 10/20 EMA. You can re-enter near the 10 EMA on a candle in the trend direction.
Timeframe: daily for stocks (swing trading); 15-min or daily for indices.
Claimed win rate is about 35% (35-40%). He says 6 of 10 trades may hit the stop, and at this RR even a 25% win rate is profitable.
The speaker says '10 day moving average' but means the 10 EMA.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V22-R1	Long: the 10 EMA crosses above the 20 EMA with a bullish marubozu at the cross; enter after one confirming candle	swing	Indian stocks (also indices)	daily (indices: 15-min or daily)	Buy after the next candle confirms (testable form: the next candle breaks the marubozu high; exact confirmation: number not given)	Low of the marubozu or of the previous candle	1:2 or 1:3 RR	Marubozu tolerance (wick as % of range): number not given; the crossover is on the same or the previous bar	Daily OHLC	yes	CLAIM: ~35-40% win rate	high
V22-R2	Short: the 10 EMA crosses below the 20 EMA with a bearish marubozu	swing	Indian stocks/indices (F&O for shorts)	daily or 15-min	Sell after one confirming candle	High of the marubozu or of the previous candle	1:2 or 1:3 RR	Same as the long rule	Daily OHLC	yes	-	high
V22-R3	Re-entry: in an established 10>20 EMA trend, buy the pullback to the 10 EMA (mirror for shorts)	swing	Indian stocks/indices	daily or 15-min	A trend-direction candle near the 10 EMA (how near: number not given)	Beyond the 20 EMA (my assumption; not stated)	1:2 or 1:3 RR	-	Daily OHLC	partly	-	low

C. Forecasts to track

None (no dated forecast).

D. Comment: The setup is simple, codable and honest about its low win rate. Weakness: the breakeven win rate at 1:2 is 33.3%, so a 35% hit rate is barely positive before costs. A strict marubozu with no wicks is rare, so the tolerance you choose will drive the results.

Video 23: Intraday Trading कैसे करते है | Intraday Trading For Beginners | SAGAR SINHA | Sagar Sinha | GTOyBPNPk5c

Useful: PARTLY

A. Key points

The intraday deadline is 3:15 PM: if you don't square off by then, the broker does it for you (the market runs 9:15-3:30).
Avoid penny stocks and low-volume stocks, because you need liquidity. The penny-stock price limit was heard as '00 से कम', so the number is lost (transcript may be wrong).
He makes a contrarian claim: avoid the top-50 (Nifty 50) stocks for intraday because they move only about 1-2% a day. His example is Wipro at +3.88% as an outlier, with the others at 0.1-2%.
Use the morning top-gainers list to find the stocks that are moving.
The rest is beginner basics (margin, leverage, short selling, candles) and promotion of the Lemon broker.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V23-R1	Intraday universe: skip Nifty 50 and penny stocks; pick liquid stocks from the morning top-gainers list	intraday	Indian stocks	intraday	Select from the top gainers after the open (time and % thresholds: number not given)	number not given	Square off before 3:15 PM	Minimum volume: number not given; the penny-stock price cut-off was lost in the transcript	Stock intraday data, gainers list	partly	CLAIM: Nifty 50 stocks move only ~1-2% a day	low

C. Forecasts to track

None (no dated forecast).

D. Comment: This is only a stock-selection idea with no setup. Chasing top gainers without an entry rule is momentum-chasing. The 'avoid Nifty 50' claim can be tested by comparing the average daily range across index groups.

Video 24: Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller | Macro Tradecraft | LIODnh9ZSyE

Useful: PARTLY

A. Key points

Central banks bought 321 t in Q3, up 42% YoY and far above the 5-year quarterly average of 227 t. Only 120 t of the 321 t was officially disclosed.
On 12 November, gold fell 3% in one session while oil rose.
Opportunity cost: the US 10-year Treasury pays about 5% ($1m earns $50,000 a year), while gold pays nothing.
Headwinds listed: yields near 5%, a strong dollar, inflation that triggers rate hikes, and forced selling to raise cash after a tech sell-off.
Poland's central bank targets gold at about 30% of reserves and 700 t (target set in January). This is a portfolio-weight rule, not a price call.
Bar and coin demand fell 19% globally even as China bought a record amount. ETF gold is 'one phone call from the exit', i.e. fast money.
A line says '675 tons bought a price around $3,770', near a 1-year low and about 1/3 below January's record. The context is unclear (transcript may be wrong).
Sizing test: if another 10% fall next month would break your plan, your position is too big.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V24-R1	A US 10-year yield near or above 5% plus a strong USD is a headwind for gold (opportunity cost)	macro	Gold	monthly	Lower the gold allocation, or take no new longs, when the US 10y is >= 5% and DXY is rising	number not given	number not given	-	US 10y yield, DXY, gold	yes	-	medium
V24-R2	Quarterly CB buying above the 5-year quarterly average (227 t) gives gold structural support	macro	Gold	quarterly	Long-term bullish bias when CB buying is > 227 t a quarter	number not given	number not given	Reported figures understate buying (only 120 of 321 t was disclosed)	WGC quarterly data	yes	CLAIM: Q3 321 t, +42% YoY	medium
V24-R3	Central banks with weight targets (Poland: 30% of reserves, 700 t) buy more tonnes when the price falls	macro	Gold	quarterly	N/A (a demand-floor idea)	N/A	N/A	-	NBP reserves data	partly	-	medium
V24-R4	Size a gold position so that an extra 10% fall doesn't break your plan	investing	Gold	any	Position size such that a 10% fall is acceptable	N/A	N/A	-	N/A	no	-	medium

C. Forecasts to track

Poland: a target of 700 t and about 30% of reserves (track NBP progress through 2027).

D. Comment: The data points are good (the 5-year average of 227 t, the undisclosed buying, Poland's weight target). The channel uses Druckenmiller's name in the headline, so the views may not be his. The '675 tons' line is unclear.

Video 25: VWAP + PIVOT most powerful intraday trading strategy | used by professional traders | Saloni Gandhi | SZ4XUqEDcn4

Useful: YES

A. Key points

At most 3 entries a day.
No new trade after 2:30 PM. Any open trade that hasn't hit its stop or target is closed before 2:30 PM.
The Pivot Point indicator gives support/resistance and targets (pivot type not given; standard daily pivots assumed).
Timeframe is 5-min. The target is always 1:2.
Use a stop buffer of at least 0.25% (it seems to apply to the stop placed beyond the candle).
Take retest entries only when a marubozu forms near VWAP and its high/low breaks. A marubozu far from VWAP doesn't count.
Main entry: price breaks VWAP (up = buy a call, down = buy a put), and you enter on the next candle. The stop goes just beyond the breakout candle (with buffer) or beyond the nearest pivot.
If the breakout candle is larger than 100 points, put the stop at 50% of that candle plus the buffer.
Examples: SL 20, target 40; SL 30, target 60; SL 55, target about 100-110; SL 40, target 80. In one example she says target = SL (about 50 for 50), which contradicts the 1:2 rule.
The instrument isn't named in the kept lines. The points scale (100-pt candles) suggests the Bank Nifty or Nifty index traded via CE/PE options; she notes premium decay when the trade is flat at 2:30.
Claim: accuracy is higher than her other strategies (number not given).

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V25-R1	VWAP breakout: when a 5-min candle crosses VWAP, enter in that direction on the next candle; stop beyond the breakout candle with a >= 0.25% buffer; target 1:2	options	Index (likely Bank Nifty/Nifty) via CE/PE	5-min	Next candle after the VWAP-cross candle (call if up, put if down)	Beyond the breakout candle (or the nearest pivot) with a >= 0.25% buffer; if the candle is > 100 pts, at 50% of the candle + buffer	1:2 RR, or close by 2:30 PM	Max 3 entries a day; no entries after 2:30 PM	Index 5-min OHLCV, daily pivots, option premiums	yes	CLAIM: higher accuracy than her other strategies	high
V25-R2	VWAP retest entry only when a marubozu near VWAP breaks out	options	Index via options	5-min	Break of the marubozu high (long) or low (short) when the marubozu is near VWAP	Beyond the marubozu with buffer	1:2 RR, or 2:30 PM	'Near VWAP' distance: number not given; marubozu tolerance: number not given	Index 5-min OHLCV	partly	-	medium
V25-R3	Time rules: max 3 trades a day, no entries after 2:30 PM, force-exit open trades by 2:30 PM	intraday	Index options	intraday	N/A	N/A	Exit by 2:30 PM	-	Intraday data	yes	-	high
V25-R4	Big-candle stop: if the breakout candle is > 100 points, put the stop at 50% of the candle plus the buffer	intraday	Index (Bank Nifty scale)	5-min	N/A	50% of the candle + buffer	1:2 of that stop	-	5-min OHLC	yes	-	high

C. Forecasts to track

None (no dated forecast).

D. Comment: This setup is well specified, with useful extras: the 2:30 PM cut-off, the 3-trade cap and the 50% stop for big candles. Weakness: price crosses VWAP many times on sideways days, and only the 3-trade cap limits the whipsaw. One example uses 1:1, which contradicts her own 1:2 rule.

Video 26: How to Use VWAP for Intraday Trading? || Beginner's Guide | Booming Bulls | T04vDiuAG4w

Useful: PARTLY

A. Key points

Turn off the VWAP bands (upper, lower, fill) so that only a single line is left. VWAP moves less than a normal MA.
Use 1, dynamic support/resistance. Never buy the direct VWAP breakout. Instead, buy the retest of VWAP after a breakout (sell the retest after a breakdown), or trade the breakout after a liquidity sweep.
Use 2, mean reversion. When price is far from VWAP and a liquidity sweep happens, VWAP becomes the target; take the trade if it gives 1:2.
Move the stop to breakeven once price covers 50% of the distance to the target.
Timeframe: 5-min for new traders, 3-min for experienced traders, 15-min for a slower or swing style.
The examples are dated 6 October and 4 June 2026, 11:45.
The promotion (a broker's brokerage pool) is excluded.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V26-R1	VWAP breakout-retest: after price breaks above VWAP, buy when a pullback retests VWAP and holds (mirror for shorts); never enter on the first breakout candle	intraday	Nifty/Bank Nifty and stocks (options used in the examples)	5-min (3-min if experienced, 15-min for slower trading)	On a retest of VWAP that holds (definition of 'holds': number not given)	number not given	1:2 RR; stop to breakeven at 50% of target	-	5-min OHLCV	partly	-	medium
V26-R2	A liquidity sweep followed by a VWAP breakout = enter in the breakout direction	intraday	Index/stocks	5-min	After price takes out a prior swing low/high and closes back, enter on a break of the nearby VWAP	number not given	1:2 RR	'Liquidity sweep' needs an objective definition (e.g. a new 20-bar low, then a close back above it); not given	5-min OHLCV	partly	-	low
V26-R3	Mean reversion to VWAP: when price is stretched far from VWAP and a sweep occurs, trade back toward VWAP if the RR is >= 1:2	intraday	Index/stocks	5-min	After the sweep, trade toward VWAP	number not given	VWAP	Distance-from-VWAP threshold: number not given	5-min OHLCV	partly	-	low
V26-R4	Move the stop to breakeven once 50% of the target is reached	intraday	Any	intraday	N/A	Breakeven after 50% of target	N/A	-	Intraday data	yes	-	high

C. Forecasts to track

None (no dated forecast).

D. Comment: The video gives two clear uses of VWAP (retest vs mean-reversion target) and a concrete breakeven rule. Weakness: 'liquidity sweep', 'the retest holds' and 'far from VWAP' are discretionary, so each rule needs an objective definition before it can be tested.

Video 27: क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH? | Ghanshyam Tech | VSG42zBFtBo

Useful: YES

A. Key points

Nifty closed at 25,670, down 223 points. The day's high was about 25,813 and the low about 25,536; it formed a hammer, closing about 130 points above the low.
For the first time since 29 October (about 22-25 sessions), two red candles came in a row, and the second one opened below the first one's low.
Pattern: in a strong uptrend, people wait after the first red day. If day 2 opens below day 1's low and stays below it for 5-7 minutes, profit booking speeds up, with recent buyers exiting first.
Nifty consolidated at about 25,500-26,150 for 7-8 days, mostly below 26,000.
Supports, in order:
25,500 (a round figure and the base of the last 5-6 sessions).
25,550-25,200 as the 'best support' (heard as '2555 से 25200'; transcript may be wrong).
24,800.
A close below the big red candle would mean aggressive profit booking.
Resistance is 26,000-26,375 (the lifetime high), with several resistances inside that band. No new buyers will come in until it breaks.
An open in the middle of the range is a trap on both sides, so wait the first 15-20 minutes to see whether the day is a range or a breakout.
Today's high (and the first 15-min high) is resistance for tomorrow. Momentum turns fast only on a gap-up of about 70% of today's fall (about 150-160 pts of the 223) that holds.
Crowd logic: after 2-3 falling days followed by consolidation near the top of the range, most people expect a bounce, so the market may do the opposite.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V27-R1	After a long run with no two consecutive red days, if day 2 opens below day 1's red-candle low and stays below it for 5-7 minutes, expect selling to speed up	intraday	Nifty 50 (futures/options)	daily + 1-min	Short (or exit longs) after the first 5-7 minutes if price is still below the previous day's low	Back above the previous day's low (my assumption; not stated)	Next support / end of day (number not given)	The streak before it: about 22-25 sessions without 2 red days in a row (minimum streak: number not given)	Nifty daily + 1-min OHLC	yes	-	high
V27-R2	If Nifty opens inside the prior range (between yesterday's high and support), wait 15-20 minutes before trading	intraday	Nifty	intraday	No trade in the first 15-20 min	N/A	N/A	-	Nifty 1-min	yes	-	medium
V27-R3	Upside momentum turns fast only if the next day gaps up by >= 70% of today's fall and holds; otherwise today's high is resistance	intraday	Nifty	daily/15-min	Go long only if the gap-up is >= 0.7 x the previous day's fall and price holds above the open (how long it must hold: number not given)	number not given	number not given	-	Nifty daily and 15-min OHLC	yes	-	medium
V27-R4	A close below the low of the previous 5-6 sessions (and below the big red candle) means exits plus new shorts toward the next zone	swing	Nifty	daily	Short on a daily close below the 5-6 session low	number not given	Next support zone (25,200-25,550, then 24,800)	-	Nifty daily	yes	-	medium

C. Forecasts to track

Nifty supports at 25,500, then 25,200-25,550, then about 24,800; resistance at 26,000-26,375. The video date is not given (about 22-25 sessions after 29 Oct), so track from the packet date, 2026-12-05.

D. Comment: The rule about a gap below a red day's low after a long streak is new, specific and easy to backtest. Weakness: it rests on a single instance, and the 70%-gap rule and the support-zone digits may be mis-transcribed.

Video 28: Why Central Banks Are Shifting To Gold | WION News | WION | WADrihZtckk

Useful: PARTLY

A. Key points

The video says the USD share of global FX reserves fell to about 40%, the lowest in more than 20 years. Check this: IMF COFER data shows the USD share of allocated FX reserves well above 50%, so the ~40% probably uses total reserves including gold. Verify.
Central banks raised gold's share of reserves by 12 percentage points to 28%, the highest since the early 1990s.
In 2025, gold rose 65%, its best year since 1979, while the USD index fell 9.4%, its worst year in 8 years.

B. Rules

#	Rule	Type	Market	Timeframe	Entry	Stop	Exit	Conditions	Data needed	Testable	Claim	Clarity
V28-R1	A rising gold share of global reserves plus a falling USD share is a structural tailwind for gold	macro	Gold vs DXY	yearly	Keep a long-term bias toward a gold allocation while gold's share of reserves rises	number not given	number not given	-	IMF COFER, WGC reserve data, DXY	partly	CLAIM: gold share 28% (+12 pp); USD share ~40%	medium

C. Forecasts to track

None (no dated forecast).

D. Comment: These are pure macro facts with no trade rule. The ~40% USD-share figure needs checking against IMF COFER, because it probably uses a different definition.

(Part 3 ends here. Type "continue" for Part 4, the last part: the Top 10, the full CSV block (87 rules) and the final line.)

continue

Part 4 of 4: Top 10, CSV and final line
1. Top 10 most promising rules
V10-R1/R2: opening VWAP direction plus VWAP stop-and-reverse on Nifty futures (5-min, exit at 15:15). The channel already backtested it on about 10,600 trades and shared duration stats. It can be coded completely; just add costs.
V21-R1/R2: VWAP + EMA5/13 crossover + RSI 50 (5-min). Every entry, stop and trail is defined, so it is easy to code on Nifty and Bank Nifty.
V25-R1: VWAP cross with next-candle entry. Stop has a 0.25% buffer, target is 1:2, maximum 3 trades a day, and everything is closed by 2:30 PM. The risk and time rules are precise, including the 50% stop for candles larger than 100 points.
V27-R1: gap-open below a red day's low after a long streak without two red days in a row. If price stays below for 5-7 minutes, expect faster selling. New and specific, and a simple daily plus 1-min test.
V1-R1/R2: Bank Nifty Renko (Traditional brick) + Supertrend(10,3) + Awesome Oscillator. Entry and stop are clear. Test both the fixed 50-point brick and a %-scaled brick.
V22-R1: 10/20 EMA crossover + marubozu on daily stock charts, target 1:2 to 1:3. A simple swing rule. Check its claimed 35-40% hit rate against the 33% breakeven.
V18-R4 + R1: fixed watchlist of 6-7 stocks, ORB 9:15-9:30 + VWAP + engulfing candle. Risk per trade = daily loss limit / 4-5. A realistic portfolio-level intraday system.
V5-R4: deploy cash only when Nifty is at least 15-20% below its all-time high. A simple test over long history against a plain SIP.
V6-R1: gold/silver ratio at or above 88. Buy silver in stages over 3-6 months and exit at a ratio of 69-70. A clean mean-reversion rule with 50 years of data.
V3-R1: capital goods imports growing at least 20% YoY plus rising bank credit means a capex upcycle. A testable leading macro signal for rotating into capital goods.
2. CSV
csv
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,"Bank Nifty Renko long: buy ATM CE when brick is green AND Supertrend(10,3) is bullish AND AO bar is green",options,Bank Nifty index (ATM CE),Renko 50-pt Traditional brick built from 3-min or 5-min data; intraday,Buy ATM CE when index breaks above signal brick high (in Renko terms: next green brick prints),Signal brick low (= 1 brick = 50 index pts) or previous brick low,First of: 1:2 or 1:3 RR on index points; Supertrend flips to sell; 2 consecutive red AO bars,"AO 'green bar' must be defined: AO[t] > AO[t-1] (video does not say AO > 0); skip in sideways filter; intraday only, square off same day","Bank Nifty 1-min OHLC (to build Renko), ATM CE premiums",yes,,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,"Bank Nifty Renko short: buy ATM PE when brick is red AND Supertrend(10,3) is bearish AND AO bar is red",options,Bank Nifty index (ATM PE),Renko 50-pt Traditional brick from 3/5-min data; intraday,Buy ATM PE when index breaks below signal brick low,Signal brick high or previous brick high,"First of: 1:2 or 1:3 RR; Supertrend flips to buy; AO turns green (Gemini adds this, video says ride while Supertrend sell)",AO red bar = AO[t] < AO[t-1]; skip in sideways filter,"Bank Nifty 1-min OHLC, ATM PE premiums",yes,,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,"Nifty version: same Renko + Supertrend(10,3) + AO rules with 25-pt Traditional brick",options,Nifty index (ATM CE/PE),Renko 25-pt brick from 3/5-min data; intraday,CE above signal brick high / PE below signal brick low when all three indicators agree,"Opposite extreme of signal brick (low for CE, high for PE)",1:2 or 1:3 RR or opposite Supertrend flip,Same AO definition as above,"Nifty 1-min OHLC, ATM option premiums",yes,,high
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,Sideways filter: skip Renko signals when Supertrend is whipsawing and AO bars are tiny near zero,intraday,Bank Nifty / Nifty,Renko intraday,No trade,N/A,N/A,"Testable form: skip if Supertrend flipped >= X times in last Y bricks OR abs(AO) < Z (X, Y, Z: number not given)","Renko bricks, Supertrend, AO series",partly,,low
Packet_2026-12-05_01,-9XnwDiX-ow,RENKO Advance Trading Strategy || Best Intraday Bank Nifty Strategy For Beginners || Trade4Wealth,"Use the Renko setup only on high-momentum, high-beta liquid instruments",intraday,"Bank Nifty, Nifty, Fin Nifty, Sensex, high-beta stocks (Titan, Apollo Hospitals)",intraday,Universe filter only,N/A,N/A,Beta / ATR% threshold number not given,Beta or ATR% per stock,partly,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",Bearish engulfing after >=4 up days on weak volume at resistance = short/profit-booking signal (general form of the Nifty call),swing,Nifty 50 (index/futures),daily,"Sell at close of bearish engulfing day formed after >=4 consecutive up days near resistance (video level 23,475-23,490)","Daily close above 23,600 (general form: above engulfing high)","Targets 23,200 then 23,070 (general form: prior swing lows)","'No volume confirmation' needs a definition, e.g. volume of rally days below 20-day average (number not given)",Nifty daily OHLCV,yes,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup","Bank Nifty: buy bounce at the multi-tested 56,000 base; below 56,000 expect 55,750",swing,Bank Nifty (index/futures),daily,"Long on bounce confirmation at 56,000 (confirmation candle type: number not given)","Daily close below 56,000","56,730 then 57,300","Double top at 56,670-56,750 caps upside",Bank Nifty daily OHLC,partly,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",WTI crude below $90/bbl = positive bias for Indian equities,macro,Nifty / Indian equities,daily-monthly,Keep long equity bias while WTI < $90,number not given,Turn cautious if WTI > $90 (Gemini's 'start macro hedge' is not clearly from the speaker),,"WTI daily price, Nifty daily",yes,CLAIM: WTI < $90 is a tailwind,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup","Nifty Realty: after 200 DMA bounce, buy dips above 840 for 880",swing,Nifty Realty index (via realty stocks/ETF),daily,Buy pullback holding above 840 after 200 DMA bounce,Daily close below 840,880 (21 DMA + breakdown level),,"Nifty Realty daily, 21/200 DMA",partly,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup","Nifty Defence: daily close below 9,390 = expect deeper fall",swing,Nifty India Defence index,daily,"Avoid longs / short on close below 9,390",number not given,number not given,Pullback on weak volume after 15 Sept panic sell-off,Defence index daily OHLCV,partly,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",Sector below all major MAs and making lower swing lows = no dip-buying until bullish reversal candle,swing,Sector indices (Nifty IT example) and stocks,daily/weekly,No long until bullish reversal candle appears,N/A,N/A,'Major MAs' not named; testable form uses 20/50/100/200 DMA (choice not given by speaker),"Index daily OHLC, DMAs, swing lows",partly,,medium
Packet_2026-12-05_01,-nj9f2sRiO4,"23,500 से लुढ़का Nifty!, कहाँ बनेगा Support Base? | IT, Realty, Capital Market & Defence Setup",Stock above 200 DMA for 1 year that corrects 15-20% into the 50-100 DMA zone = buy (Netweb example),positional,Indian stocks (Netweb Technologies),daily,"Buy near support (Netweb 4,220) when price is between 50 DMA and 100 DMA after 15-20% fall from high","Close below support (Netweb 4,220)","Prior resistance (Netweb 5,200) then all-time high",Stock above 200 DMA continuously for 1 year,"Stock daily OHLC, 50/100/200 DMA",yes,,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",Capital goods imports YoY >= 20-25% plus accelerating bank credit growth = private capex upcycle; overweight capex beneficiaries,macro,India: capital goods / industrials stocks,monthly,Overweight capital goods/industrials when capital goods imports YoY >= 20% (persistence in months: number not given) AND bank credit growth rising,number not given,Reduce when import growth falls back to trend or credit growth slows,"Check import growth in volume/constant prices, not only value (Gemini's commodity-inflation 'stop' is a summariser addition)","Monthly trade data (capital goods imports), RBI bank credit growth, Nifty capital goods/industrials index",yes,CLAIM: capital goods imports are a real-time capex proxy,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",Accumulate beaten-down sector leaders at multi-year valuation lows before earnings recover,investing,"Indian sectors (banks, IT services examples)",quarterly-yearly,Buy when sector P/E or P/B is near multi-year low (testable form: bottom decile of 10-yr range; threshold number not given) even if earnings are weak,Exit if industry ROE is permanently impaired (summariser's addition),Trim when valuations return to upper range (summariser's addition; speaker gave no exit),,"Sector P/E, P/B history, sector index returns",partly,CLAIM: prices re-rate before fundamentals turn,medium
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",Index multiple is set by perceived terminal growth; de-rate the index when long-term growth faces structural doubt,investing,Nifty / broad market,multi-year,Valuation filter only,N/A,N/A,,"Index P/E, long-term growth estimates",no,,low
Packet_2026-12-05_01,0qMfGoyON9k,"Ridham Desai's Stock Market Analysis For 2027: Markets Vs Macro, LTCG & His Top Bets",INR depreciation reduces FPI equity flows (tax on rupee gains + FX loss),macro,Indian equities / FPI flows,monthly,Expect weaker FPI flows when USD/INR is rising (threshold number not given),N/A,N/A,,"Monthly USD/INR, NSDL FPI equity flows",yes,CLAIM,medium
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,"Monthly cycle entry: short 2x CE and 3x PE 1000 pts OTM in far expiry, long 1x ATM CE + 1x ATM PE in next-to-next expiry",options,Nifty options,~3-month cycle,First trading day of month ~10:00 AM. Short CE strike = spot+1000 rounded to a 1000 multiple (2 lots); short PE strike = spot-1000 rounded to a 1000 multiple (3 lots); far expiry = 'December' (exact rule for choosing far expiry unclear). Long ATM CE 1 lot + ATM PE 1 lot in next-to-next monthly expiry,Optional 4-5% of strategy capital (MTM),Close everything on the long legs' expiry day,No adjustment in month 1,"Daily option prices for far-month Nifty strikes (bid/ask), margin data",partly,,medium
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,"Month-2 hedge: on first working day of month 2, buy 1 CE and 1 PE of ~Rs 50 premium in the long-leg expiry",options,Nifty options,~3-month cycle,"Buy strikes whose premium is closest to Rs 50 (CE and PE, 1 lot each)",None mentioned,Closed with whole position,,Option chain prices,yes,,high
Packet_2026-12-05_01,25YH-SrzzVI,Wide Range Passive Nifty Option Selling Strategy | Stress-Free Trading,"Month-2 de-risk: on last trading day of month 2, buy back 1 of the 3 short PE lots",options,Nifty options,~3-month cycle,Buy back 1 short far-expiry PE lot,None mentioned,Remaining 2 CE + 2 PE closed at long-leg expiry,,Option prices,yes,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"Horizon < 2 years: equity max 10%, rest in debt/FD/cash",investing,Indian MF/FD,< 2 years,"Equity <= 10%, debt >= 90%",N/A,Redeem at goal,,Nifty and debt index returns over 2-yr windows,yes,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"Horizon 7 years: 50-60% equity deployed over 12-18 months, 10% gold, 30-40% debt/liquid",investing,"Indian MF, gold ETF/FoF",7 years,Stagger equity part over 12-18 months; 10% gold,N/A,Rebalance periodically (frequency number not given); redeem at goal,,"Nifty TRI, gold INR, debt index",yes,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"33-33-33 equity split: flexi/large cap, mid cap, small cap",investing,Indian equity MFs,10-20 years,Equal 1/3 weights in three categories,N/A,Hold long term (rebalancing rule number not given),,"Nifty 100, Midcap 150, Smallcap 250 TRI history",yes,CLAIM: ~16% CAGR with large-cap-like volatility,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,Keep 20-25% cash and deploy only after Nifty is >= 15-20% below its all-time high,investing,Nifty 50 / equity MFs,multi-year,Deploy cash when Nifty drawdown from ATH >= 15% (scale more at 20%),N/A,Hold through recovery,"Do not deploy on 5-10% dips. Gemini's example (below 20,000 vs 22,500 peak) is only an 11% fall, so it is wrong","Nifty daily close, ATH series",yes,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"Expect a 30-50% crash every 6-8 years with 19-46 month recovery; hold quality, keep dry powder",investing,Indian equities,multi-year,Build cash before/into crash,Do not panic-sell,Hold through 19-46 month recovery,,Sensex/Nifty since 1979,yes,"CLAIM: 1992 -43%, 2000 -57%, 2008 -64%, 2020 -38%",medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,SIP day-of-month does not matter,investing,Equity SIP,monthly / 25 years,Fixed SIP date (salary date),N/A,N/A,,Nifty daily TRI 25 years,yes,CLAIM: 13.5% (monthly lows) vs 13.1% (monthly highs) CAGR,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,Hold 10-15% gold to limit portfolio drawdown in a 50% equity crash,investing,Gold ETF/FoF + equity,long term,10-15% of savings into gold,N/A,Rebalance when gold exceeds target weight,With 85-90% equity a 50% crash alone gives a 42-45% fall; reaching 30-35% needs gold to rise or debt/cash in the mix,"Nifty TRI, gold INR, debt index",yes,CLAIM: max drawdown <= 30-35%,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"Retirement corpus = annual expense x 4 x 33 (= 132x annual expense); 30% liquid, 70% growth",investing,Personal finance,20 years,Target corpus = 132 x current annual expense,N/A,Withdraw from 30% liquid bucket,x4 implies ~7.2% yearly inflation over 20 years; x33 implies ~3% withdrawal rate,Inflation series,partly,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,"Income split 30-30-40: max 30% expenses, max 30% EMIs, min 40% investing",investing,Personal finance,monthly,Invest >= 40% of net income,Stop new debt if EMI > 30% of income,N/A,,N/A,no,,high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,Expect >= 10% fall from the yearly high every year; do not treat it as trend reversal,investing,Nifty/Sensex,yearly,Don't sell 10-15% dips,N/A,N/A,,Index daily since 1979,yes,CLAIM: 41 of 45 years (~91%),high
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,Crude > $100 = INR weakness and FII outflows; crude < $90-95 = relief,macro,"USD/INR, Indian equities",monthly,Reduce risk when Brent/WTI > $100; add when < $90-95,number not given,number not given,Base trend USD/INR ~3.5% a year depreciation,"Crude, USD/INR, FII flows",yes,CLAIM: INR falls ~3.5% a year on average,medium
Packet_2026-12-05_01,3JXwgqNulGQ,Is the Indian Market on Its Deathbed? What Should You Do Next? w/ Abhishek Kar | TAMS 340,Picks-and-shovels filter: prefer ancillary suppliers over hyped end-products or raw commodities,investing,Indian stocks,long term,"Screen for component/ancillary makers (examples: brakes, tyres)",N/A,"Exit at extreme retail FOMO (Gemini's 'PE > 60' is likely a summariser addition, verify)",,"Sector P/E, supplier lists",no,,low
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,Gold/silver ratio >= 88 = silver cheap; accumulate silver in stages over 3-6 months,positional,"Silver (spot, MCX, silver ETF)",monthly,"Start staggered buying when ratio >= 88, spread over 3-6 months",number not given,"Ratio reverts to 69-70, or 3-5 year holding ends",,"Daily gold and silver prices (USD), ratio history 50 years",yes,CLAIM: 40-50 year average ratio 69-70,high
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,"After a 60-67% crash from peak, buy silver tactically for a 1-3 year rebound",positional,Silver,1-3 years,Buy when drawdown from cycle peak >= 60%,number not given,Sell into rally within 1-3 years; do not wait for old peak,,Silver price since 1970,yes,CLAIM: 1-3 yr forward returns +18% to +278% after past crashes,high
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,Shrinking annual silver deficit for 2+ years = do not buy on the 'cumulative deficit' story; hedge/exit longs,macro,Silver,yearly,Avoid/exit longs when annual deficit falls 2+ years in a row,number not given,Exit longs,,Silver Institute supply-demand data by year,partly,,medium
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,"Silver above $100/oz = avoid buying on the industrial story (copper substitution, demand destruction)",macro,Silver,monthly,No new longs at >= $100 (Gemini frames it as a short signal; speaker framing unclear),number not given,Liquidate industrial-momentum longs,,"Silver price, solar silver demand data",partly,"CLAIM: solar demand -6% 2025, est. -20% 2026",medium
Packet_2026-12-05_01,3Vrj13T3exg,Silver Prices Explained: What's Happening in 2026?,Gold is the only core precious-metal holding; silver only as a tactical bet with full exit into rallies,investing,Gold / silver,multi-year,Core = gold; silver only after deep crash,N/A,Full exit of silver at target,"Notes say recovery to old high takes 2.5-45 years but Gemini's rule says 14-45 years: inconsistent, use 2.5-45",Gold/silver history,no,,medium
Packet_2026-12-05_01,3abC63KJ38A,Central Banks Stop Buying Gold: What It Means For the Gold Price,Central-bank buying slowing after a big price rise is not a sell signal while ETF/investor inflows are rising,macro,"Gold (spot, ETF, MCX)",quarterly,Hold/add gold longs when CB demand drops but ETF inflows rise,number not given,Exit when ETF/investor inflows peak and reverse,Price-rise threshold for CB slowdown: >20% per notes (verify),"WGC quarterly CB demand, monthly ETF flows, gold price",partly,"CLAIM: CB buying vs price correlation -0.56 (2008-2019, CPM Group)",medium
Packet_2026-12-05_01,3abC63KJ38A,Central Banks Stop Buying Gold: What It Means For the Gold Price,Do not short gold on weaker CB demand while private investment flows are positive,macro,Gold,quarterly,No short when ETF flows > 0,number not given,number not given,,"WGC demand trends, ETF holdings",partly,,medium
Packet_2026-12-05_01,3abC63KJ38A,Central Banks Stop Buying Gold: What It Means For the Gold Price,EM central banks with weak currencies keep buying at high prices; oil/resource exporters stop when revenue drops,macro,Gold demand by country,quarterly,N/A (demand forecasting input),N/A,N/A,,"Country CB gold reserves (IMF IFS), FX, oil prices",partly,,low
Packet_2026-12-05_01,61_ouz8Rr4s,"Stock Market Crash, Gold, US Stocks & Bulletproof Portfolio | Saurabh Mukherjea | FO573 Raj Shamani","Thematic: overweight private healthcare delivery, diagnostics, insurance and pharma as public services privatise",investing,"Indian stocks (healthcare, insurance)",multi-year,Theme allocation (size number not given),N/A,N/A,,Sector index returns,no,,low
Packet_2026-12-05_01,61_ouz8Rr4s,"Stock Market Crash, Gold, US Stocks & Bulletproof Portfolio | Saurabh Mukherjea | FO573 Raj Shamani",Rising US 10-year yield regime (post-2020) = end of cheap money; hold global diversification + gold + bonds + cash,macro,Portfolio allocation,multi-year,Weights number not given,N/A,N/A,,"US 10y yield, asset returns",no,,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,Quarterly CB net gold buying up > 40% YoY = bullish pressure on gold,macro,Gold,quarterly,Bullish bias after WGC report shows CB buying +40% YoY,number not given,number not given,,"WGC quarterly CB demand, gold price",yes,"CLAIM: Q3 2026 321 t, +42% YoY",medium
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,"If CB net buying in a quarter exceeds the estimated retail/ETF selling, expect price support/reversal",macro,Gold,quarterly,Long when CB buying > ETF + bar/coin outflows,number not given,number not given,,"WGC demand trends (CB, ETF, bar/coin)",partly,,medium
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,High and steady/rising Fed rates = short-term gold weakness,macro,Gold,monthly,number not given,number not given,number not given,,"Fed funds rate, gold",partly,,low
Packet_2026-12-05_01,6boOT2CnrU0,Gold Price Crash: Why Central Banks Are Buying While Investors Sell,"Buy gold after a > 20% fall once price is steady for 2 sessions (each < 1% change); stop 3% below, target 10-15%",swing,Gold,daily,Buy after 2 consecutive sessions with < 1% change following a > 20% drop,3% below entry,+10-15% or retest of prior high,"These numbers (20% in a week, 2 sessions < 1%, 3% stop, 10-15% target) are very likely added by the summariser, not the speaker; the real fall was ~30% over months, not a week",Gold daily,yes,,low
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,"Opening VWAP direction: at close of the 09:25-09:30 5-min candle, go long if close > VWAP, short if close < VWAP",futures,Nifty futures,5-min intraday,Market order at 09:30 (close of third candle),Exit when any 5-min candle closes on the other side of VWAP,VWAP cross or 15:15 forced exit,Session VWAP from 09:15,Nifty futures 5-min OHLCV (volume needed for VWAP),yes,CLAIM: ~70% of opening signals fail fast; ~30% survivors give ~4-5x the profit,high
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,"VWAP stop-and-reverse: after a VWAP-cross exit, enter the opposite direction at the close of that crossing candle",futures,Nifty futures,5-min intraday,At close of a 5-min candle that closes on the opposite side of VWAP,Next opposite-side close,Opposite VWAP close or 15:15,"Implied by ~10,600 trades in 6 years (~7 trades/day)",Nifty futures 5-min OHLCV,yes,CLAIM: avg loser ~23 min; winners > 2 h make bulk of points,high
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,Hard time exit: flat all intraday positions at 15:15,intraday,Nifty futures,intraday,N/A,N/A,15:15 close,,5-min data,yes,,high
Packet_2026-12-05_01,6f53ODFClJk,Does VWAP Trading Strategy Really Work? 6-Year Nifty Backtest,Low trust in the opening signal: prefer/hold trades that survive beyond the first 30 minutes,intraday,Nifty futures,5-min intraday,Testable form: only count/size up trades still open after 30 min (summariser's inference),VWAP cross,VWAP cross or 15:15,,Nifty futures 5-min,partly,,low
Packet_2026-12-05_01,73WonWUCjcU,How India's Wealthiest Investors Think About Money | Raamdeo Agrawal,Expected return depends on entry: Nifty bought ~8-12% below the high earns ~14-15% a year vs ~9-10% when bought at the high,investing,Nifty 50,3-5 years,"Buy in the 'depressed' zone (video: 22-23k vs 25k peak, i.e. ~8-12% below)",N/A,Hold (horizon number not given),,Nifty TRI daily since 1999,yes,CLAIM: 14-15% vs 9-10% a year,medium
Packet_2026-12-05_01,73WonWUCjcU,How India's Wealthiest Investors Think About Money | Raamdeo Agrawal,Buy dips below the previous buy price or recent swing high,investing,Indian equities,multi-month,Add when price < recent high (dip size number not given),number not given,Prior high,,Price history,partly,,low
Packet_2026-12-05_01,73WonWUCjcU,How India's Wealthiest Investors Think About Money | Raamdeo Agrawal,Expect a 2-3k point Nifty pull-back after a strong rally (10 up / 4-10 down cycle),investing,Nifty 50,months,number not given,number not given,number not given,,Nifty daily,no,,low
Packet_2026-12-05_01,7ESEwigIxkg,INTRADAY TRADING STRATEGY | VWAP + RSI SETUP FOR STOCK MARKET,Stock long: price crosses above VWAP with RSI(6) > 50 between 11:00 and 11:30; one trade a day,intraday,Indian stocks (cash),candle timeframe number not given,"Buy on the candle that crosses above VWAP with RSI(6) > 50, only 11:00-11:30",Entry - Rs 5,Entry + Rs 10,Max 1 trade/day; ignore first 3 candles; no entries after 12:00; skip if price stays below VWAP,Stock intraday OHLCV (1/5-min),yes,,medium
Packet_2026-12-05_01,7ESEwigIxkg,INTRADAY TRADING STRATEGY | VWAP + RSI SETUP FOR STOCK MARKET,Time filter: no new intraday breakout trades after 12:00 PM,intraday,Indian stocks,intraday,N/A,N/A,N/A,,Intraday data,yes,,high
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,On sharp risk-asset sell-off days gold may fall too (liquidity selling); do not treat it as a broken hedge,macro,Gold vs Nasdaq/Nvidia,daily,Testable form: gold same-day return when Nasdaq falls > X% (X number not given),N/A,N/A,,"Gold, Nasdaq daily",partly,,low
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,Rising dollar = headwind for gold,macro,Gold vs DXY,daily-monthly,number not given,number not given,number not given,,"DXY, gold",partly,,low
Packet_2026-12-05_01,7Gd693CeVCM,Why Gold Is Falling While Central Banks Keep Buying | World Gold Council's Joe Cavatoni,Futures net short/long positioning and ETF flows drive short-term gold direction,macro,Gold (COMEX),weekly,number not given,number not given,number not given,,"CFTC COT, ETF holdings",partly,,low
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,"ORB + VWAP pullback short: after break of the 9:15-9:30 range low with price below VWAP, short the bearish engulfing on a pullback toward the MAs",intraday,Indian large-cap stocks (fixed watchlist; Titan example),chart timeframe number not given (likely 5-min),Short at break of bearish engulfing low after pullback (exact trigger number not given),Above engulfing high (assumed; speaker's value not given),number not given,ORB = 9:15-9:30 high/low; price < VWAP; pullback toward MAs (MA periods number not given),"Stock 5-min OHLCV, VWAP",partly,,medium
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,"ORB + VWAP pullback long: mirror (break of ORB high, price above VWAP, pullback, bullish engulfing)",intraday,Indian stocks (fixed watchlist),number not given,Long at break of bullish engulfing high,Below engulfing low (assumed),number not given,Mirror of short rule; implied by 'any side',"Stock 5-min OHLCV, VWAP",partly,,low
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,No ORB break = no trade in that stock for the day,intraday,Indian stocks,intraday,N/A,N/A,N/A,,Stock intraday OHLC,yes,,high
Packet_2026-12-05_01,9hWKM8bAWl4,Fixed Watchlist Intraday Trading Strategy | ORB + VWAP Pullback Setup,Fixed 6-7 stock watchlist; max 3-4 open trades; per-trade risk = max daily loss / 4 or 5,intraday,Indian stocks,intraday,Position size = (max daily loss / 4 or 5) / (entry - stop),Per-trade stop,N/A,,Watchlist intraday data,yes,,high
Packet_2026-12-05_01,AO0RVAuXfEE,VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading,VWAP resistance + lower high + MACD sell crossover = short,intraday,"Bank Nifty, stocks, MCX crude/natural gas",5-min,Short on MACD bearish crossover while price is below VWAP after a rejection from VWAP and a lower high,number not given,number not given,"MACD settings number not given (default 12,26,9 assumed); define VWAP rejection, e.g. high touches VWAP and close below",5-min OHLCV,partly,CLAIM: example moves (cherry-picked),medium
Packet_2026-12-05_01,AO0RVAuXfEE,VWAP Intraday Trading Strategy | Himanshu Arora Explains Volume-Based Trading,VWAP support + MACD buy crossover = long,intraday,"Bank Nifty, stocks, MCX",5-min,Long on MACD bullish crossover while price holds above VWAP after touching it,number not given,number not given,Same as above,5-min OHLCV,partly,,medium
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit (Nifty & BankNifty) - VWAP RSI EMA CrossOver,"Long: close > VWAP, EMA5 crosses above EMA13, RSI > 50; buy above signal candle high",intraday,"Nifty, Bank Nifty (spot/futures; ITM options)",5-min,Buy-stop above high of the green signal candle,Low of signal candle,"First red candle that closes below EMA5 (trail), or fixed RR",All 3 conditions on same candle; how many bars back the EMA crossover may be: number not given; RSI period number not given (14 default),Index 5-min OHLCV (volume from futures for VWAP),yes,CLAIM: example RR 1:4 to 1:8,high
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit (Nifty & BankNifty) - VWAP RSI EMA CrossOver,"Short: close < VWAP, EMA5 crosses below EMA13, RSI < 50; sell below signal candle low",intraday,"Nifty, Bank Nifty",5-min,Sell-stop below low of the red signal candle,High of signal candle,"First green candle that closes above EMA5, or fixed RR",Same as long,Index 5-min OHLCV,yes,,high
Packet_2026-12-05_01,BPF2RjINDeI,Powerful Intraday Strategy with Proper Entry & Exit (Nifty & BankNifty) - VWAP RSI EMA CrossOver,Option execution: buy ITM strike; may run the same rules on the option premium chart,options,Nifty/Bank Nifty options,5-min,"ITM CE for long signals, ITM PE for short signals",Signal-candle stop,EMA5 trail; example held till 3:00 PM,Depth of ITM number not given,Option 5-min OHLCV,partly,,medium
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,Long: 10 EMA crosses above 20 EMA with a bullish marubozu at the cross; enter after one confirming candle,swing,Indian stocks (also indices),daily (index: 15-min or daily),Buy after the next candle confirms (testable: next candle breaks marubozu high; exact confirmation number not given),Low of marubozu or of the previous candle,1:2 or 1:3 RR,Marubozu tolerance (wick % of range) number not given; crossover within same/previous bar,Daily OHLC,yes,CLAIM: ~35-40% win rate,high
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,Short: 10 EMA crosses below 20 EMA with a bearish marubozu,swing,Indian stocks/indices (F&O for shorts),daily or 15-min,Sell after one confirming candle,High of marubozu or previous candle,1:2 or 1:3 RR,Same as long,Daily OHLC,yes,,high
Packet_2026-12-05_01,G4DPwn0dE1o,10 and 20 EMA Bumper strategy,"Re-entry: in an established 10>20 EMA trend, buy the pullback to the 10 EMA (mirror for shorts)",swing,Indian stocks/indices,daily or 15-min,Trend-direction candle near 10 EMA (distance number not given),Beyond 20 EMA (assumed; not stated),1:2 or 1:3 RR,,Daily OHLC,partly,,low
Packet_2026-12-05_01,GTOyBPNPk5c,Intraday Trading कैसे करते है | Intraday Trading For Beginners | SAGAR SINHA,Intraday universe: skip Nifty 50 and penny stocks; pick liquid stocks from the morning top-gainers list,intraday,Indian stocks,intraday,Select from top gainers after open (time and % thresholds number not given),number not given,Square off before 3:15 PM,Minimum volume number not given; penny price cut-off lost in transcript,"Stock intraday data, gainers list",partly,CLAIM: Nifty 50 stocks move only ~1-2% a day,low
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,US 10-year yield near/above 5% + strong USD = headwind for gold (opportunity cost),macro,Gold,monthly,Lower gold allocation / no new longs when US 10y >= 5% and DXY rising,number not given,number not given,,"US 10y yield, DXY, gold",yes,,medium
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,CB quarterly buying above the 5-year quarterly average (227 t) = structural support for gold,macro,Gold,quarterly,Bullish long-term bias when CB buying > 227 t a quarter,number not given,number not given,Reported figures understate buying (only 120 of 321 t disclosed),WGC quarterly data,yes,"CLAIM: Q3 321 t, +42% YoY",medium
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,"Weight-target central banks (Poland: 30% of reserves, 700 t) buy more tonnes when price falls",macro,Gold,quarterly,N/A (demand floor idea),N/A,N/A,,NBP reserves data,partly,,medium
Packet_2026-12-05_01,LIODnh9ZSyE,Gold Hit a 1-Year Low. Why Are Central Banks Still Buying? | Stanley Druckenmiller,Size a gold position so an extra 10% fall does not break your plan,investing,Gold,any,Position size such that a 10% fall is acceptable,N/A,N/A,,N/A,no,,medium
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders,"VWAP breakout: when a 5-min candle crosses VWAP, enter in that direction on the next candle; stop beyond breakout candle with >= 0.25% buffer; target 1:2",options,Index (likely Bank Nifty/Nifty) via CE/PE,5-min,"Next candle after the VWAP cross candle (call if up, put if down)","Beyond breakout candle (or nearest pivot) with >= 0.25% buffer; if candle > 100 pts, at 50% of candle + buffer","1:2 RR, or close by 2:30 PM",Max 3 entries/day; no entries after 2:30 PM,"Index 5-min OHLCV, daily pivots, option premiums",yes,CLAIM: higher accuracy than her other strategies,high
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders,VWAP retest entry only on a marubozu near VWAP breaking out,options,Index via options,5-min,Break of marubozu high (long) or low (short) when the marubozu is near VWAP,Beyond marubozu with buffer,1:2 RR or 2:30 PM,'Near VWAP' distance number not given; marubozu tolerance number not given,Index 5-min OHLCV,partly,,medium
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders,"Time rules: max 3 trades/day, no entries after 2:30 PM, force-exit open trades by 2:30 PM",intraday,Index options,intraday,N/A,N/A,Exit by 2:30 PM,,Intraday data,yes,,high
Packet_2026-12-05_01,SZ4XUqEDcn4,VWAP + PIVOT most powerful intraday trading strategy | used by professional traders,"Big-candle stop: if the breakout candle is > 100 points, put the stop at 50% of the candle plus buffer",intraday,Index (Bank Nifty scale),5-min,N/A,50% of candle + buffer,1:2 of that stop,,5-min OHLC,yes,,high
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,"VWAP breakout-retest: after price breaks above VWAP, buy when a pullback retests VWAP and holds (mirror for shorts); never enter on the first breakout candle",intraday,Nifty/Bank Nifty and stocks (options used in examples),"5-min (3-min experienced, 15-min slower)",On retest of VWAP that holds (hold definition number not given),number not given,1:2 RR; stop to breakeven at 50% of target,,5-min OHLCV,partly,,medium
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,Liquidity sweep then VWAP breakout = enter in breakout direction,intraday,Index/stocks,5-min,"After price takes out a prior swing low/high and closes back, enter on break of nearby VWAP",number not given,1:2 RR,'Liquidity sweep' needs an objective definition (e.g. new 20-bar low then close back above it); not given,5-min OHLCV,partly,,low
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,"Mean reversion to VWAP: when price is stretched far from VWAP and a sweep occurs, trade back toward VWAP if RR >= 1:2",intraday,Index/stocks,5-min,"After sweep, toward VWAP",number not given,VWAP,Distance from VWAP threshold number not given,5-min OHLCV,partly,,low
Packet_2026-12-05_01,T04vDiuAG4w,How to Use VWAP for Intraday Trading? || Beginner's Guide,Move stop to breakeven once 50% of target is reached,intraday,Any,intraday,N/A,Breakeven after 50% of target,N/A,,Intraday data,yes,,high
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,"After a long run with no two consecutive red days, if day 2 opens below day 1's red-candle low and stays below for 5-7 minutes, expect accelerated selling",intraday,Nifty 50 (futures/options),daily + 1-min,Short (or exit longs) after first 5-7 minutes if price is still below previous day's low,Back above previous day's low (assumed; not stated),Next support / day end (number not given),Preceding streak: ~22-25 sessions without 2 red days in a row (minimum streak number not given),Nifty daily + 1-min OHLC,yes,,high
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,"If Nifty opens inside the prior range (between yesterday's high and support), wait 15-20 minutes before trading",intraday,Nifty,intraday,No trade first 15-20 min,N/A,N/A,,Nifty 1-min,yes,,medium
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,Fast upside momentum only if next day gaps up by >= 70% of today's fall and holds; otherwise today's high is resistance,intraday,Nifty,daily/15-min,Long only if gap-up >= 0.7 x previous day's fall and price holds above open (hold duration number not given),number not given,number not given,,Nifty daily and 15-min OHLC,yes,,medium
Packet_2026-12-05_01,VSG42zBFtBo,क्या NIFTY ने बना लिया अपना TOP? अब बड़ा REVERSAL या नया ALL TIME HIGH?,Close below the previous 5-6 sessions' low (and below the big red candle) = exits plus new shorts toward the next zone,swing,Nifty,daily,Short on daily close below the 5-6 session low,number not given,"Next support zone (25,200-25,550, then 24,800)",,Nifty daily,yes,,medium
Packet_2026-12-05_01,WADrihZtckk,Why Central Banks Are Shifting To Gold | WION News,Rising gold share of global reserves + falling USD share = structural tailwind for gold,macro,Gold vs DXY,yearly,Long-term gold allocation bias while gold share of reserves rises,number not given,number not given,,"IMF COFER, WGC reserve data, DXY",partly,CLAIM: gold share 28% (+12 pp); USD ~40%,medium
3. Self-check
All 28 videos are covered. Five were marked NO: 11, 15, 16, 17 and 20.
There are 87 rules in the tables and 87 rows in the CSV (I checked that every row has 15 columns).

```
ALL VIDEOS DONE: 28
