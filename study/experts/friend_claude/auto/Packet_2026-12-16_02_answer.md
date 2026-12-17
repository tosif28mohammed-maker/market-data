# Packet_2026-12-16_02 — Answer

Source: 54 items: 2 YouTube videos (Videos 1 and 54) and 52 news/press articles, nearly all summarised by Gemini (Video 30 is a filtered transcript). 'video_id' = the YouTube ID or the article's numeric ID/slug.

Abbreviations: R:R = reward:risk (my arithmetic from the given numbers). Missing numbers are written as 'number not given'.


### Video 1: Paul Tudor Jones' 200-Day Rule. Does It Work? | Hype Forensics | GjpehrgIjhw
Useful: YES

**A. Key points**
1. Tested PTJ's 200-day rule (out to cash on a close below the 200-DMA, back in on a close above) on 20 markets, daily data, 2010 to Nov 2026.
2. As offence it fails: it beat buy-and-hold in only 2 of 20 markets (CLAIM).
3. As defence it works: it roughly halved max drawdown in 19 of 20 markets (CLAIM).
4. Golden cross (50/200 SMA) and the 10-month MA also trail buy-and-hold on 33 years of S&P 500 data (CLAIM).
5. MA lag in V-shaped rebounds (e.g. after the COVID crash) means late exits and late re-entries: sell low, buy high.
6. Even with T-bill interest on cash, the rule ends with about half the wealth of buy-and-hold but cuts the worst crash from 55% to 25% (CLAIM).

**B. Rules**
- **R1. PTJ 200-DMA defence: exit to cash/T-bills at the next open after a daily close below the 200-day SMA; re-enter at the next open after a close above it**
  - Type: positional | Market: Indices (test on Nifty 50, Nifty 500) | Timeframe: months-years
  - Entry: Next open after a close above the 200-DMA | Stop: None | Exit: Next open after a close below the 200-DMA
  - Conditions: Cash earns the T-bill rate
  - Data needed: Daily index closes, T-bill rates
  - Testable: yes | Claim: Underperforms in 18/20 markets but halves drawdown in 19/20; worst crash 55% → 25% | Clarity: high
- **R2. Golden cross: long when the 50-SMA crosses above the 200-SMA; flat when it crosses below**
  - Type: positional | Market: Indices | Timeframe: months-years
  - Entry: Next open after the bullish cross | Stop: None | Exit: Next open after the bearish cross
  - Conditions: —
  - Data needed: Daily closes
  - Testable: yes | Claim: Trails buy-and-hold on 33 years of S&P | Clarity: high
- **R3. 10-month MA (monthly check): invested if the month-end close is above the 10-month SMA, else cash**
  - Type: positional | Market: Indices | Timeframe: months-years
  - Entry: Month-end close above the 10-month SMA | Stop: None | Exit: Month-end close below the 10-month SMA
  - Conditions: —
  - Data needed: Monthly closes
  - Testable: yes | Claim: Trails buy-and-hold on 33 years of S&P | Clarity: high

**C. Forecasts to track**
- None.

**D. Your comment**
- A good honest test: trend filters are insurance (lower drawdown), not alpha.
- Weakness: the 2010-2026 window starts after 2008, the very crash where trend filters help most, so results understate the defensive value. Re-test on Nifty from 2000 with whipsaw costs and taxes (Indian STCG matters).

### Video 2: Nifty 500: APL Apollo rises as Tata Steel scales back deal; Emcure, Paytm fall on block deals | CNBC-TV18 market (article) | 20046064
Useful: PARTLY

**A. Key points**
1. Techno Electric +9% at the open; >20 lakh shares traded = 21.96x its 10-day average.
2. APL Apollo +3% even though Tata Steel scaled back: it terminated the ₹16,300 cr SPA and ₹11,700 cr BTA, cut stake tranches, and cancelled its MoU with SG Tech.
3. Emcure -4.6% after a block of 56.84 lakh shares (2.9% of equity, ₹1,280 cr) at ₹2,253; volume 41.93x its 10-day average.
4. Afcons -4.6%, giving back part of Tuesday's 14% rally (on hopes of Tata support for the SP Group).
5. Paytm -4% after a block of 1.3 crore shares (₹2,233 cr) at ₹1,761.60.

**B. Rules**
- **R1. Block-deal open reaction: for blocks ≥2% of equity or ≥₹1,000 cr, measure the open-to-close and 5-day return vs the block price; avoid new longs on the block day**
  - Type: swing | Market: NSE | Timeframe: 1-5 days
  - Entry: N/A (avoid longs on the day) | Stop: number not given | Exit: number not given
  - Conditions: Block ≥2% of equity or ≥₹1,000 cr (from these examples)
  - Data needed: NSE block-deal file, intraday/daily prices
  - Testable: yes | Claim: Blocks pressure prices at the open | Clarity: high
- **R2. Opening volume shock: stock up ≥5% at the open with early volume ≥20x its 10-day average → test the open-to-close and 5-day continuation**
  - Type: intraday | Market: NSE | Timeframe: intraday-5 days
  - Entry: After the first 15 min if price holds above the open | Stop: Day's low | Exit: Close / 5 days
  - Conditions: Volume ≥20x 10-day average (from the example)
  - Data needed: Intraday volume, 10-day average
  - Testable: yes | Claim: — | Clarity: medium
- **R3. News-rally give-back: after a ≥14% one-day rally on speculative news (Afcons), measure the next-day and 5-day mean reversion**
  - Type: swing | Market: NSE | Timeframe: 1-5 days
  - Entry: Next day open (short/avoid) | Stop: Rally-day high | Exit: 5 days
  - Conditions: Rally driven by unconfirmed news
  - Data needed: Daily OHLC, news
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Gemini's rules had no numbers; I attached thresholds from the article's own examples.
- Note that '21.96x the 10-day average' at the open probably compares early cumulative volume to a full-day average.

### Video 3: A new ₹2,100 crore fund is wooing PEs looking for an exit | CNBC-TV18 market (article) | 20047410
Useful: NO
News about a ₹2,100 cr PE secondaries fund; no trading rule.

### Video 4: Asian markets rise for fifth consecutive session as US chip rally revives AI optimism | CNBC-TV18 market (article) | 20045922
Useful: PARTLY

**A. Key points**
1. Nifty support 25,800-25,850; resistance 26,000.
2. US10Y 5.06% is an equity headwind.
3. Brent near $95 on Gulf supply fears (inflationary).
4. Sentiment tracks the US semiconductor index (+4.7%).
5. Asia up for a 5th straight session.

**B. Rules**
- **R1. Nifty range: buy 25,800-25,850, target 26,000, stop below 25,800**
  - Type: swing | Market: Nifty 50 | Timeframe: 1-3 days
  - Entry: 25,800-25,850 | Stop: Close below 25,800 | Exit: 26,000
  - Conditions: —
  - Data needed: Nifty daily
  - Testable: yes | Claim: — | Clarity: medium
- **R2. US10Y regime test: compare Nifty 20-day forward returns when US10Y is above 5% vs below 5%**
  - Type: macro | Market: Nifty 50 | Timeframe: 1 month
  - Entry: N/A (study) | Stop: N/A | Exit: N/A
  - Conditions: —
  - Data needed: US10Y, Nifty daily
  - Testable: yes | Claim: High US yields pressure equities | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Buffett's ~20% CAGR is generic and was excluded. The Nifty range is tight (risk ~50+ pts, reward 150-200).

### Video 5: Multibagger defence stock Paras Defence shares jump 11% to new high on Airbus drone partnership; up 124% in 1 year | LiveMint markets (article) | 11796358132222
Useful: NO
News recap (+11% to a new high, +124% in 1 year, Airbus drone tie-up); no levels or rule.

### Video 6: Inflation puts central banks in a spot as RBI, US Fed rate decisions approach | CNBC-TV18 market (article) | 20047312
Useful: NO
Headline roundup; no numbers or setups.

### Video 7: Nvidia plunges 50% from high as Huang scrutiny lingers over firm | ET Markets (article) | 136775999
Useful: PARTLY

**A. Key points**
1. Nvidia fell 50% from its ATH of $239.24 (6 Oct) to close at $119.18, on regulatory probes, export-control compliance and controversy around CEO Jensen Huang.
2. Its 30-day realised volatility is the highest in 20 years, excluding 2020 and 2008.
3. FY ending 31 Jan 2028 estimates: revenue +73%, profit +61%; the stock is below 8x forward 12-month earnings.

**B. Rules**
- **R1. Quality-crash buy: a mega-cap down ≥50% from ATH on governance/regulatory (not demand) news, with forward EPS growth >50% and forward P/E <8x; buy in tranches; test on historical analogues**
  - Type: investing | Market: US mega-caps | Timeframe: 6-24 months
  - Entry: Tranches once all conditions are met | Stop: number not given | Exit: Re-rating (number not given)
  - Conditions: Non-fundamental cause of the fall
  - Data needed: Forward EPS estimates, prices, news classification
  - Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- <8x forward earnings with 61% growth is extreme; the market is signalling that the estimates may be wrong (e.g. export bans). Treat the 'cheapness' as an unverified claim.
- Very few historical analogues, so this is hard to backtest.

### Video 8: 51% rally in a week! Small-cap textile stock skyrockets 20% on huge trading volume | Is it time to book profits? | LiveMint markets (article) | 11796285699990
Useful: YES

**A. Key points**
1. Kitex Garments +20% on 3 Dec on ~502.58 lakh shares; +51% in a week.
2. Zara, H&M, M&S and Celio shifted ~10% of monthly orders (~$254 M, 1-18 Nov) from Bangladesh to India over labour unrest and costs.
3. Mahesh Ojha: support ₹160-168; holding it keeps momentum; a decisive break below ₹160 weakens the structure.
4. Sudeep Shah: the stock recovered from ₹120-115, the 78.6% Fibonacci retracement of the ₹59 → ₹324 weekly rally. Check: 324 − 0.786 × 265 = ₹115.7.
5. Strong bullish candle back above the 200-day EMA on a big volume jump.

**B. Rules**
- **R1. Kitex: buy in the ₹160-168 support zone while it holds**
  - Type: swing | Market: NSE: KITEX | Timeframe: weeks
  - Entry: ₹160-168 | Stop: Decisive close below ₹160 | Exit: number not given
  - Conditions: —
  - Data needed: Daily OHLC
  - Testable: yes | Claim: — | Clarity: high
- **R2. Deep-retracement reclaim: buy when the weekly chart holds the 78.6% Fibonacci retracement of the prior impulse AND the daily close reclaims the 200-EMA on volume ≥2x average (multiple number not given)**
  - Type: swing | Market: NSE | Timeframe: weeks-months
  - Entry: Close above the 200-EMA after a 78.6% hold | Stop: Below the 78.6% level (Kitex ₹115) | Exit: number not given
  - Conditions: —
  - Data needed: Weekly/daily OHLC, volume
  - Testable: yes | Claim: — | Clarity: medium
- **R3. Supply-chain shift theme: overweight Indian garment exporters when global retailers announce order diversion from Bangladesh**
  - Type: positional | Market: NSE textiles | Timeframe: months
  - Entry: On confirmed order-diversion reports | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: News, sector index
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- The 78.6% Fib plus 200-EMA reclaim is a generalisable setup and the arithmetic checks out.
- After +51% in a week, the ₹160 support is far above the ₹115 Fib level, so the two analysts imply very different risk.

### Video 9: Gold, silver prices today, 7 December: How may US Fed rate hike affect gold, silver rates in India on MCX? Explained | LiveMint markets (article) | 11796613372637
Useful: NO
Expert opinion without levels or rules.

### Video 10: Rupee edges higher to 91.93 against dollar: Factors to watch amid global market volatility | CNBC-TV18 market (article) | 20055320
Useful: PARTLY

**A. Key points**
1. INR +6 paise to 91.93 on lower crude and investor preference for India.
2. Brent below $83, -12% over the month.
3. Nifty +12% since November as money rotated out of AI-heavy markets (South Korea -15%, Taiwan -24%).
4. Goal of $500 bn bilateral trade by 2030 is positive, though more US imports raise the import bill.
5. DXY 105.97 (21-month high); 81% probability of a January US hike; core PPI +0.4%; annual PPI eased to 5.7%.
6. FPI equity +$2.3 bn in December; debt -$700 M.
7. Forex reserves $698.59 bn (4 Dec) vs a $785.71 bn September peak (-$87 bn, my arithmetic). RBI may buy USD on INR strength to rebuild them.

**B. Rules**
- **R1. RBI cap on INR strength: when INR appreciates sharply while reserves are well below their peak, expect RBI dollar buying; don't chase USD/INR shorts (Gemini's 'long USD/INR when crude falls' had the logic backwards)**
  - Type: macro | Market: USD/INR | Timeframe: weeks
  - Entry: N/A (filter against aggressive USD/INR shorts) | Stop: number not given | Exit: number not given
  - Conditions: Reserves ≥$50 bn below peak (my threshold; gap here $87 bn)
  - Data needed: RBI weekly reserves, USD/INR
  - Testable: partly | Claim: — | Clarity: medium
- **R2. AI-rotation relative trade: long Nifty vs KOSPI/TAIEX when Asian AI-heavy indices are in a ≥15% drawdown; measure the monthly relative return**
  - Type: macro | Market: Nifty vs KOSPI/TAIEX | Timeframe: 1-3 months
  - Entry: Month-end with the drawdown condition | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: Index levels
  - Testable: yes | Claim: — | Clarity: medium
- **R3. Long DXY while the next-meeting hike probability is >80% and core PPI is sticky**
  - Type: macro | Market: DXY | Timeframe: weeks
  - Entry: DXY at a multi-month high with probability >80% | Stop: number not given | Exit: Dovish Fed shift
  - Conditions: —
  - Data needed: FedWatch, DXY, PPI
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Fixed Gemini's contradiction (falling crude strengthens INR; the RBI is the brake, not crude).
- The reserve gap ($87 bn) is a concrete reason the RBI will lean against INR gains.

### Video 11: Biggest fall since June 2024! PSU Bank stock Bank of Maharashtra share price crashes 11% - What's spooking investors? | LiveMint markets (article) | 11797397324134
Useful: YES

**A. Key points**
1. BoM -11.6% to an intraday low of ₹92.30 from ₹104.48; 3.2 crore shares in the first 30 minutes vs a 20-day average of 50 lakh/day (6.4x a full day's volume in 30 min).
2. PSU Bank index -3%, all 12 constituents down: Supreme Court pension-revision judgment, arrears (₹3,524 cr annual pension expense), coming provisioning-rule changes.
3. State relief packages (Maharashtra drought farm-loan waivers) hurt repayment discipline.
4. Biggest fall since June 2024.

**B. Rules**
- **R1. Early-volume shock on regulatory news: if first-30-minute volume is ≥6x the 20-day average daily volume AND price is down ≥5%, avoid longs/short; test whether the day closes near its low and the 5-day continuation**
  - Type: intraday | Market: NSE PSU banks / any stock | Timeframe: intraday-5 days
  - Entry: After the first 30 min, if the conditions hold | Stop: Previous close or intraday high | Exit: Close / 5 days (number not given)
  - Conditions: Negative regulatory/policy news
  - Data needed: Intraday volume, 20-day ADV
  - Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Your comment**
- A concrete, intraday-measurable trigger. Note that Video 52 reports BoM -9.5% (a different time of day).

### Video 12: Dollar near 21-month high ahead of Fed decision, kiwi jumps after RBNZ hike | ET Markets (article) | 136577556
Useful: PARTLY

**A. Key points**
1. DXY 105.31, its highest since March 2025 (rate expectations, haven demand).
2. Fed decision and dots are the key swing factor.
3. RBNZ +25 bp to 3.00% OCR with guidance for more.
4. US crude +0.85% on Middle East supply concerns.

**B. Rules**
- **R1. Long NZD/USD after an RBNZ hike with hawkish forward guidance**
  - Type: macro | Market: NZD/USD | Timeframe: 1-5 days
  - Entry: On the announcement | Stop: Below the post-announcement low | Exit: Resistance / rhetoric shift (number not given)
  - Conditions: —
  - Data needed: RBNZ decisions, NZD/USD
  - Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track**
- None.

**D. Your comment**
- A standard central-bank surprise trade. Measure it against how much of the hike was priced in OIS beforehand.

### Video 13: India's blue-chip comeback may gather pace after RBI rate hike | BusinessLine markets (article) | article71789884
Useful: YES

**A. Key points**
1. Nifty 50 +15% this quarter vs Nifty 500 +10%: the widest large-cap outperformance since 2008.
2. A 50 bp RBI hike pushes investors to balance-sheet-strong large caps; banks gain on margins.
3. Leadership is shifting to large caps after 3 years of small-cap outperformance.
4. Nifty +17% from its October lows but still below its 5-year average P/E.
5. 1 in 3 Nifty constituents is still below its 200-DMA.
6. FPI inflows >$15 bn this quarter (highest since 2020), partly from the global retreat from AI.
7. Risks: earnings, crude, credit, a strong USD, downgrades.
8. Picks: Citi (ICICI, Axis, Bajaj Fin, Maruti, Bharti); Emkay (HDFC Bank, Axis, SBI, L&T); Nomura (TCS, Infosys).

**B. Rules**
- **R1. Jumbo-hike size rotation: after an RBI hike ≥50 bp that follows ≥3 years of small-cap outperformance, overweight Nifty 50 vs Smallcap 250; test the 3/6-month relative return across past hike cycles**
  - Type: positional | Market: Nifty 50 vs Nifty Smallcap 250 | Timeframe: 3-6 months
  - Entry: Close of the policy day | Stop: number not given | Exit: Fixed 6 months or when FPI flows reverse
  - Conditions: —
  - Data needed: RBI decisions, index data
  - Testable: yes | Claim: — | Clarity: high
- **R2. Breadth headroom: track the % of Nifty constituents above their 200-DMA (now ~67%); test whether index rallies with <70% participation continue or fail**
  - Type: swing | Market: Nifty 50 | Timeframe: 1-2 months
  - Entry: N/A (study) | Stop: N/A | Exit: N/A
  - Conditions: —
  - Data needed: Constituent prices, 200-DMA
  - Testable: yes | Claim: — | Clarity: medium
- **R3. Brokerage-overlap basket: hold large caps recommended by ≥2 of Citi/Emkay/Nomura (currently Axis Bank)**
  - Type: investing | Market: NSE | Timeframe: 6-12 months
  - Entry: Basket formation | Stop: number not given | Exit: Rebalance when lists change
  - Conditions: —
  - Data needed: Broker model portfolios
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- The '+15% vs +10%, widest since 2008' statistic gives a measurable starting point for the rotation thesis.
- Survivorship caution: brokerage picks change often.

### Video 14: India bonds steady before RBI policy verdict | ET Markets (article) | 136407421
Useful: PARTLY

**A. Key points**
1. Bonds steady before RBI policy and ₹36,000 cr (360 bn) of supply on Friday.
2. US10Y 5.08%; Fed futures price 75-100 bp of hikes by end-2027.
3. Brent above $95.
4. November CPI projected at 6.30% (October 6.09%).
5. Three institutions see a 6.50% terminal rate after a 50 bp hike; others 6.25%.
6. SBI: 10Y G-sec at 7.1% by Dec-end and 6.75-7% by Mar 2027.
7. 6.94% 2036 at 7.3194% at 10:05 IST.
8. OIS: 1Y 6.6075%, 2Y 6.53%, 5Y 6.5575%. The 1Y is above the 2Y (an inverted front end).

**B. Rules**
- **R1. OIS front-end inversion: when 1Y OIS > 2Y OIS, the market sees the rate peak within a year; test whether 10Y G-sec yields fall over the next 3-6 months after an inversion first appears**
  - Type: macro | Market: Indian G-sec, OIS | Timeframe: 3-6 months
  - Entry: First day 1Y−2Y OIS > 0 | Stop: number not given | Exit: Fixed 6 months
  - Conditions: —
  - Data needed: OIS history, 10Y yield
  - Testable: yes | Claim: — | Clarity: high
- **R2. Duration long on SBI's forecast: buy 10Y G-sec/gilt funds near 7.32% for a move to 7.1% (Dec-end) / 6.75-7% (Mar 2027). Gemini's 'buy when the yield reaches the target' was circular**
  - Type: macro | Market: Indian G-sec | Timeframe: 3 months
  - Entry: ~7.32% yield | Stop: number not given | Exit: 7.1% / 6.75-7.0%
  - Conditions: —
  - Data needed: 10Y yield
  - Testable: partly | Claim: SBI forecast | Clarity: medium

**C. Forecasts to track**
- 10Y G-sec 7.1% by 31 Dec 2026; 6.75-7.0% by 31 Mar 2027 (SBI).
- Terminal repo 6.25-6.50%.
- Nov CPI ~6.30%.
- Fed +75-100 bp by end-2027 (futures).

**D. Your comment**
- Fixed Gemini's circular rule. The OIS inversion is an observable, testable signal.

### Video 15: Sebi demands Rs 10.3 cr from Avadhut Sathe, academy over unregistered advisory services | ET Markets (article) | 136763214
Useful: NO
Regulatory action; no trading content.

### Video 16: Gold, silver rates today, 6 December: Will MCX price rally in India continue after US Fed meeting? Experts views, target | LiveMint markets (article) | 11796491462827
Useful: NO
Gemini found no levels or rules in the summary.

### Video 17: Why is Bitcoin crashing? 5 factors that sent the crypto giant into a tailspin | ET Markets (article) | 136420070
Useful: NO
Explanatory factors only; no rules.

### Video 18: SoftBank credit risk is now at the highest in nearly 20 years on OpenAI concerns | CNBC-TV18 market (article) | 20049463
Useful: NO
Credit-risk news; no numbers given in the notes.

### Video 19: Explained: Why Morgan Stanley is Overweight on Jio Platforms, sees 21% upside | CNBC-TV18 market (article) | 20048245
Useful: PARTLY

**A. Key points**
1. Morgan Stanley initiated at Overweight, TP ₹1,700, >21% upside from the previous close (which implies a reference price below ~₹1,405, my arithmetic).

**B. Rules**
- **R1. Jio Platforms (Morgan Stanley): buy for TP ₹1,700**
  - Type: investing | Market: NSE: Jio Platforms | Timeframe: ~12 months
  - Entry: CMP (~₹1,400) | Stop: number not given | Exit: ₹1,700
  - Conditions: —
  - Data needed: Prices
  - Testable: partly | Claim: Brokerage target | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Gemini marked this not useful, but it does contain a dated, numeric target worth tracking.

### Video 20: How does RBI's repo rate actually work? | CNBC-TV18 market (article) | 20048184
Useful: NO
Explainer on repo mechanics; no rules.

### Video 21: Divi's Labs gains 2%, hits record high; Laurus Labs, Sai Life also shine | Business Standard markets (article) | 126120200579
Useful: YES

**A. Key points**
1. On a day the Sensex fell 1.2%: Divi's (+25% over the month) and Sai Life (+22%) outperformed; Laurus (+9%) 'moved in tandem with the Sensex' (unclear wording).
2. CDMOs benefit from China rebalancing and supply-chain de-risking.
3. Global biosimilars expected to grow at an 18.4% CAGR to 2033E; 118 biologics lose US patents in 2025-34E ($230 bn of originator sales).
4. India biosimilars at a 21.3% CAGR (fastest); Indian makers have a 30-35% cost advantage.
5. Jefferies: Sai Life TP ₹2,050 = 66x Dec-28 EPS (10% premium to the sector, which implies a sector multiple of ~60x).

**B. Rules**
- **R1. Relative strength on weak days: buy stocks up ≥2% on a day the Sensex falls ≥1%, if their 1-month return is ≥20%; test 10/20-day forward returns**
  - Type: swing | Market: NSE | Timeframe: 2-4 weeks
  - Entry: Close of the weak-market day | Stop: number not given | Exit: number not given (test 10/20 days)
  - Conditions: —
  - Data needed: Daily prices, index
  - Testable: yes | Claim: — | Clarity: high
- **R2. CDMO/biosimilar structural theme: accumulate leading Indian CDMO/biosimilar names**
  - Type: investing | Market: NSE pharma | Timeframe: years
  - Entry: On dips (number not given) | Stop: number not given | Exit: number not given
  - Conditions: 118 biologics, $230 bn patent cliff to 2034
  - Data needed: Sector data
  - Testable: partly | Claim: — | Clarity: low
- **R3. Sai Life Sciences (Jefferies): buy for TP ₹2,050**
  - Type: investing | Market: NSE: SAILIFE | Timeframe: ~24 months (Dec-28 EPS basis)
  - Entry: CMP | Stop: number not given | Exit: ₹2,050
  - Conditions: —
  - Data needed: Prices
  - Testable: partly | Claim: 66x EPS | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- The relative-strength screen is generalisable and testable. A 66x multiple leaves little room for execution misses.

### Video 22: NSE SME stock with 1:10 stock split history jumps despite weak bias on Dalal Street, gets BSE nod for mainboard listing | LiveMint markets (article) | 11796295738303
Useful: NO
Single-stock news; no data or rule in the notes.

### Video 23: S&P 500, Nasdaq extend rebound as AI trade continues to find buyers | CNBC-TV18 market (article) | 20045926
Useful: PARTLY

**A. Key points**
1. JOLTS 7.74 M (highest since May 2024).
2. ISM manufacturing 55.4 (expansion).
3. Prices paid at a 10-month low.
4. US10Y 5.06%.
5. FedWatch for 9 Dec: 88.4% 25 bp, 11.6% 50 bp.
6. USD/JPY above 160 raises intervention risk.
7. M&M November production +14.1%, sales +12.6%.

**B. Rules**
- **R1. USD/JPY 160 intervention zone: avoid new USD/JPY longs above 160; test the frequency and size of sharp yen reversals (≥2% in a day) when the pair is above 160**
  - Type: macro | Market: USD/JPY | Timeframe: days-weeks
  - Entry: N/A (filter) | Stop: N/A | Exit: N/A
  - Conditions: —
  - Data needed: USD/JPY daily, MoF intervention dates
  - Testable: yes | Claim: Intervention risk rises above 160 | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- The ISM >50 point is textbook and was excluded. The USD/JPY 160 line has real precedent (past MoF interventions).

### Video 24: Gold Steadies as Traders Weigh Lower Oil and Sticky US Inflation | LiveMint markets (article) | 11797380518240
Useful: PARTLY

**A. Key points**
1. Gold ~$3,700 after a 1% recovery on Tuesday.
2. Crude near a 4-month low; USD near a 20-month high.
3. Fed officials signal more tightening.
4. Next: US retail sales; BoE, ECB and BoJ decisions.

**B. Rules**
- **R1. Short/reduce gold on sticky-inflation data plus hawkish Fed commentary while DXY is near a multi-month high**
  - Type: macro | Market: XAUUSD / MCX Gold | Timeframe: weeks
  - Entry: After a sticky-inflation print | Stop: number not given | Exit: Policy shift
  - Conditions: —
  - Data needed: CPI/PPI, DXY, gold
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Duplicates Videos 53 and 12-style logic. There are no levels.

### Video 25: IT services is the top contrarian bet for 2027, says Alchemy Capital's Hiren Ved | CNBC-TV18 market (article) | 20049575
Useful: NO
Outlook commentary; no numbers in the notes.

### Video 26: Commodity Derivatives segment -Settlement calendar (Compulsory Delivery) & GST details reporting calendar for January 2027. | NSE circulars (article) | COM77990
Useful: NO
Gemini notes are empty; the circular is an administrative settlement calendar.

### Video 27: Gold, silver prices today, 8 December 2026: MCX gold, silver rates in India shine amid 25 bps US Fed's rate hike buzz | LiveMint markets (article) | 11796700877857
Useful: NO
Price report; no rules.

### Video 28: Stablecoin demand bolsters dollar, lowers Treasury yields, BIS study shows | CNBC-TV18 market (article) | 20047510
Useful: NO
Research summary (stablecoins ~$300 bn, 2/3-3/4 held outside the US); no trading rule.

### Video 29: Kospi, Nikkei rise; Asian markets edge higher even as chip sell-off weighs on AI stocks | CNBC-TV18 market (article) | 20046935
Useful: PARTLY

**A. Key points**
1. Nifty resistance 25,800-26,000; support 25,500. It reversed from 25,536 on Wednesday and closed ~25,700.
2. Dow up 7 days straight (longest since May 2025).
3. US10Y 5.04%; gold ~$3,640.
4. Brent $95.82; WTI >$87.
5. Nvidia invested ₹219 cr in L&T's AI/data-centre subsidiary.
6. FIIs + DIIs bought ₹2,554 cr on Monday.

**B. Rules**
- **R1. Nifty: buy near 25,500, target 25,800-26,000, stop below 25,500**
  - Type: swing | Market: Nifty 50 | Timeframe: days
  - Entry: Near 25,500 | Stop: Close below 25,500 | Exit: 25,800-26,000
  - Conditions: —
  - Data needed: Nifty daily
  - Testable: yes | Claim: — | Clarity: medium
- **R2. Strategic investment by a global leader into a listed company's subsidiary (Nvidia → L&T): event study at +1/+20 days**
  - Type: swing | Market: NSE | Timeframe: 1-20 days
  - Entry: Announcement close | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: News, prices
  - Testable: yes | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- The Brent-on-Hormuz-clash long from Gemini had no numbers and was dropped.

### Video 30: Money Market Operations as on December 11, 2026 | RBI press releases (article) | prid64190
Useful: PARTLY

**A. Key points**
1. Filtered transcript (RBI data table), 11 Dec 2026:
2. Overnight segment: volume ₹7,40,457.44 cr, weighted average rate 5.83%, range 4.50-7.75%.
3. Call money: ₹12,124.17 cr at 5.89% (4.80-5.95%).
4. Triparty repo: ₹5,26,065.15 cr at 5.82% (5.43-6.00%).
5. With repo at 6.00% (per other items), call rates (~5.89%) are below repo, which signals surplus liquidity (my interpretation).

**B. Rules**
- **R1. Liquidity gauge: when the weighted average call rate is below the repo rate (here 5.89% vs 6.00%), liquidity is in surplus, which supports short-end bonds/OIS receivers; test the 1Y OIS change over 1 month**
  - Type: macro | Market: Indian money market / short-end G-sec | Timeframe: weeks
  - Entry: WACR < repo for N days (N number not given) | Stop: number not given | Exit: WACR back at/above repo
  - Conditions: —
  - Data needed: RBI daily money-market releases, OIS
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Daily official data make this an easy, free series. The interpretation is mine; the release itself has no commentary.

### Video 31: RBI may front-load rate hikes with 50-bps move; markets should absorb it, says Motilal Oswal | CNBC-TV18 market (article) | 20048015
Useful: NO
Expectation commentary without numbers in the notes.

### Video 32: Indian stocks set for modest 2027 gains as macro support fades, Nomura says | BusinessLine markets (article) | article71786014
Useful: PARTLY

**A. Key points**
1. Nomura: Nifty 28,000 at end-2027 (~9% return, which implies ~25,700 now).
2. Valuation 17-19x one-year forward vs the 18-22x range of the past 4-5 years.
3. Mid-teen EPS growth in 2027; downside risk to 2028 consensus from higher rates.
4. Bear trigger: Brent at $120 plus an AI-driven global risk-off could take Indian equities 20% lower.
5. Overweight: banks, insurance, AMCs, capital goods, defence, pharma, auto ancillaries, EMS, power, telecom, internet, IT services.
6. Underweight: NBFCs, staples, autos, healthcare services, metals, real estate. Neutral: cement, oil & gas.

**B. Rules**
- **R1. Nomura sector-spread tracker: equal-weight long the overweight sector basket vs short the underweight basket through 2027; score at end-2027**
  - Type: positional | Market: NSE sector indices | Timeframe: 12 months
  - Entry: Start of 2027 | Stop: number not given | Exit: 31 Dec 2027
  - Conditions: —
  - Data needed: Sector indices
  - Testable: yes | Claim: — | Clarity: medium
- **R2. Stress trigger: if Brent ≥$120 coincides with a global AI risk-off, hedge Indian equity exposure (Nomura's -20% scenario)**
  - Type: macro | Market: Nifty | Timeframe: weeks
  - Entry: Brent closes ≥$120 + risk-off | Stop: number not given | Exit: Brent back below $120
  - Conditions: —
  - Data needed: Brent, global indices
  - Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- Nifty 28,000 at 31 Dec 2027 (Nomura); 17-19x forward P/E.

**D. Your comment**
- The sector lists make a clean, scoreable forecast. The 'Brent $120' trigger is specific and unusual.

### Video 33: Sensex today | Stock Market Live: Indian equities face cautious start as crude prices rise; Nifty's key support at 25,565 | BusinessLine markets (article) | article71765417
Useful: PARTLY

**A. Key points**
1. 2nd straight fall: Sensex -852.39 (-1.01%) to 83,630.69; Nifty -223.25 (-0.86%) to 25,670 on crude, US yields and pre-RBI caution. Key Nifty support 25,565 (title).
2. L&T: EPC order of ₹5,000-10,000 cr for Bengaluru airport Terminal 2 Phase II.
3. Diamond Power: MoU with Adani Energy Solutions ~₹2,314.38 cr ex-GST (~₹2,730.97 cr incl. GST).
4. MAN Industries: ~₹1,200 cr pipe orders; unexecuted book ₹4,500 cr over 6-9 months.
5. APSEZ: 50 MMT cargo in Nov 2026, +22% YoY.
6. Steel Exchange India: promoter entity Vizag Profiles bought 2.80 crore shares (~₹26.70 cr) at ₹9.52 average.

**B. Rules**
- **R1. Promoter open-market buying: buy after bulk/block disclosures of promoter-group purchases; test the 20/60-day excess return (classic insider-buying signal)**
  - Type: positional | Market: NSE | Timeframe: 1-3 months
  - Entry: Day after the disclosure | Stop: number not given | Exit: number not given (test 20/60 days)
  - Conditions: Purchase size vs market cap (number not given)
  - Data needed: Bulk-deal and SAST disclosures, prices
  - Testable: yes | Claim: — | Clarity: high
- **R2. Order-book event study: excess return after orders ≥X% of market cap (L&T, Diamond Power, MAN Industries)**
  - Type: swing | Market: NSE | Timeframe: 1-20 days
  - Entry: Announcement close | Stop: number not given | Exit: number not given
  - Conditions: X number not given
  - Data needed: Orders, market caps
  - Testable: partly | Claim: — | Clarity: low
- **R3. APSEZ: buy when monthly cargo volume grows >20% YoY**
  - Type: positional | Market: NSE: ADANIPORTS | Timeframe: 1 month
  - Entry: Day of the monthly release | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: Monthly cargo data
  - Testable: yes | Claim: — | Clarity: medium
- **R4. Nifty key support 25,565 (from the title): watch for a daily close below it**
  - Type: swing | Market: Nifty 50 | Timeframe: days
  - Entry: N/A | Stop: N/A | Exit: N/A
  - Conditions: —
  - Data needed: Nifty daily
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- Promoter buying is the strongest generalisable signal here. Diamond Power's MoU is non-binding until converted into an order.

### Video 34: RBI drops $2 million threshold for forex risk reserve, exempts small firms | BusinessLine markets (article) | article71774124
Useful: NO
Regulatory change for firms; no trading content.

### Video 35: Nifty IT index jumps 3% today | LTM, Tech Mahindra, TCS among top gainers - Which IT stock to buy? Experts' views | LiveMint markets (article) | 11796616425855
Useful: YES

**A. Key points**
1. Nifty IT +~3% to 34,033; LTM +6.47% to ₹4,536.30; Infosys, TechM, TCS, HCL up.
2. Rotation from expensive global AI/semis into Indian IT on valuations.
3. November FPI inflows ~$17.8 bn.
4. Gaurav Garg: TCS Buy for 12 months; trailing P/E ~17.8x vs a 5-year median of ~29x (0.61x the median, my arithmetic); accumulate on corrections.
5. Mahesh Ojha prefers TechM, Coforge, HCLTech. Garg prefers TCS, Infosys, HCLTech; TechM as a turnaround.

**B. Rules**
- **R1. Valuation reversion: buy a large-cap IT stock when its trailing P/E is ≤0.65x its own 5-year median P/E; hold 12 months**
  - Type: investing | Market: NSE large-cap IT | Timeframe: 12 months
  - Entry: P/E ratio ≤0.65 of the 5-year median (TCS now 0.61) | Stop: number not given | Exit: 12 months or P/E back at the median
  - Conditions: —
  - Data needed: Historical P/E series
  - Testable: yes | Claim: — | Clarity: high
- **R2. Tech Mahindra turnaround: buy on confirmation (margin improvement)**
  - Type: positional | Market: NSE: TECHM | Timeframe: months
  - Entry: Margin confirmation (number not given) | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: Quarterly margins
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- The P/E-vs-own-median rule is concrete. Weakness: IT's 5-year median includes the 2021-22 bubble, which flatters the discount.

### Video 36: Hong Kong investment banks expected to have 10% to 30% bonus growth due to strong IPOs | SCMP business (article) | 3377083
Useful: NO
HK banker bonus news; no trading content.

### Video 37: Sensex, Nifty open higher ahead of RBI policy decision | BusinessLine markets (article) | article71771806
Useful: NO
Opening market report; no numbers in the notes.

### Video 38: Multibagger small-cap stock hits 5% upper circuit despite fall in Sensex, Nifty; gives 142% YTD returns | Should you buy | LiveMint markets (article) | 11796194454644
Useful: YES

**A. Key points**
1. DEE Development: two international orders of ~₹30 cr ($3.3 M) for HRSG large-bore piping; deliveries 6 Jul and 21 Aug 2027 (order 1) and 19 Jul 2027 (order 2).
2. Bounced from ₹433 support; immediate hurdle ₹508-510; supply zone / falling trendline ₹555-575.
3. New buyers should wait for a sustained break above ₹575 on strong volume; target ₹650-675.
4. Supports ₹475 (intermediate) and ₹433 (crucial). 5% upper circuit; +142% YTD.

**B. Rules**
- **R1. DEE Development: buy on a sustained, high-volume close above ₹575; target ₹650-675**
  - Type: swing | Market: NSE: DEEDEV | Timeframe: weeks
  - Entry: Sustained close above ₹575 | Stop: Below ₹475 (or ₹433) | Exit: ₹650-675
  - Conditions: Strong volume (number not given)
  - Data needed: Daily OHLC, volume
  - Testable: yes | Claim: R:R only 0.75-1.0 with a ₹475 stop (my arithmetic) | Clarity: high

**C. Forecasts to track**
- None.

**D. Your comment**
- Levels are precise, but the reward-to-risk is poor: risking ₹100 to make ₹75-100. A tighter stop just below ₹555 would fix it (my suggestion).

### Video 39: India well positioned for 2027 as domestic growth gains pace: Geosphere's Arvind Sanger | CNBC-TV18 market (article) | 20049328
Useful: NO
General outlook (Fed +25 bp expected); no rules.

### Video 40: Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour? | CNBC-TV18 market (article) | 20049674
Useful: PARTLY

**A. Key points**
1. Late rally: Sensex +681; Nifty back above 25,900. IT +3-6%; Nifty Bank +560 from its intraday low.
2. Dr Reddy's and TechM at record highs (+4-5%); Laurus +6% to a record.
3. Bajaj Finance +2% from its lows on raised FY27 guidance and AI cost cuts. Muthoot +2% as gold rose. Bosch +4% before its bonus/split.
4. Nifty Realty -2% digesting the 50 bp hike. Hitachi Energy and GE Vernova T&D fell on global AI cues.
5. IDFC First -4%, below its preferential issue price. SpiceJet lower circuit after its auditor resigned (and weak results).
6. Black Box order ~₹5,000 cr from a global hyperscaler (very large vs its size; verify). Patanjali Foods buyback board meeting on 16 Dec. Sugar duty-free imports extended by 4 months.

**B. Rules**
- **R1. Auditor-resignation event: avoid/short on the disclosure; test the 1/5/20-day excess return after statutory-auditor resignations**
  - Type: swing | Market: NSE | Timeframe: 1-20 days
  - Entry: Open after the disclosure | Stop: Pre-news high | Exit: number not given
  - Conditions: —
  - Data needed: NSE auditor-change disclosures, prices
  - Testable: yes | Claim: — | Clarity: high
- **R2. Realty after jumbo hikes: Nifty Realty vs Nifty relative return over 1/20 days after RBI hikes ≥50 bp**
  - Type: swing | Market: Nifty Realty | Timeframe: 1-20 days
  - Entry: Policy day close (short/underweight) | Stop: number not given | Exit: 20 days
  - Conditions: Hike ≥50 bp
  - Data needed: RBI decisions, indices
  - Testable: yes | Claim: — | Clarity: medium
- **R3. Preferential-price line: when a stock closes below its recent preferential issue price, test whether that price acts as resistance over the next 20 days**
  - Type: swing | Market: NSE | Timeframe: 20 days
  - Entry: N/A (study) | Stop: N/A | Exit: N/A
  - Conditions: —
  - Data needed: Preferential allotment prices, OHLC
  - Testable: yes | Claim: — | Clarity: medium
- **R4. Gold-lender beta: measure Muthoot/Manappuram daily beta to MCX gold; trade lenders only when the beta is significant**
  - Type: swing | Market: NSE gold NBFCs | Timeframe: days
  - Entry: Gold up-days | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: Daily prices
  - Testable: yes | Claim: — | Clarity: low
- **R5. Pre-bonus/split run-up: excess return from announcement to the record date (Bosch +4%)**
  - Type: swing | Market: NSE | Timeframe: weeks
  - Entry: Announcement close | Stop: number not given | Exit: Record date
  - Conditions: —
  - Data needed: Corporate-action calendar
  - Testable: yes | Claim: — | Clarity: medium
- **R6. Avoid domestic sugar producers while duty-free raw-sugar imports are extended**
  - Type: positional | Market: NSE sugar stocks | Timeframe: 4 months
  - Entry: Extension notification | Stop: number not given | Exit: End of the 4-month extension
  - Conditions: —
  - Data needed: Notifications, sugar stocks
  - Testable: partly | Claim: More imports pressure domestic prices | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Auditor resignations are a strong, objective red-flag trigger. The Black Box ₹5,000 cr order size looks implausibly large; verify before using it.
- The Bajaj Finance and Patanjali items had no numbers and were not turned into rules.

### Video 41: Sensex, Nifty erase early gains, trade lower ahead of RBI policy | BusinessLine markets (article) | article71772268
Useful: NO
Market report; no rules.

### Video 42: Rico Auto Industries stock in fast lane: Shares jump 7%, gain 17% in a week; what's driving momentum? | Check key levels | LiveMint markets (article) | 11797394842941
Useful: YES

**A. Key points**
1. Breakout level ₹114-115 = the 200-day EMA.
2. Support ₹96-97 / ₹100; while above it the pullback can extend.
3. Pullback upside toward the 89-day EMA ~₹113.
4. RSI crossing 60 (also 54.78 cited); DI+ crossing above DI- on ADX.
5. Gemini's rule (enter above ₹114-115, target ₹113) is illogical: the target is below the entry. ₹113 belongs to the pullback trade from ~₹100.

**B. Rules**
- **R1. Rico Auto pullback trade: buy near ₹100 (support ₹96-97), target ₹113 (89-EMA), stop below ₹96**
  - Type: swing | Market: NSE: RICOAUTO | Timeframe: 1-3 weeks
  - Entry: ~₹100 | Stop: Below ₹96 (buffer number not given) | Exit: ₹113
  - Conditions: RSI >54.78-60; DI+ > DI-
  - Data needed: Daily OHLC, RSI, ADX
  - Testable: yes | Claim: R:R ≈2.6-3 (my arithmetic) | Clarity: medium
- **R2. Rico Auto breakout: buy on a decisive close above ₹115 (200-EMA)**
  - Type: swing | Market: NSE: RICOAUTO | Timeframe: weeks
  - Entry: Close above ₹115 | Stop: number not given | Exit: number not given
  - Conditions: —
  - Data needed: Daily OHLC
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Corrected Gemini's inverted entry/target. The RSI threshold is quoted two ways (60 vs 54.78), so the source is ambiguous.

### Video 43: India bonds fall as Treasury selloff adds to caution before RBI decision | ET Markets (article) | 136358616
Useful: PARTLY

**A. Key points**
1. G-secs fell with US Treasuries before the RBI decision.
2. October CPI above 6% raised the odds of outsized hikes.
3. US10Y ~5.07% on strong manufacturing (near 4-year highs) and job openings.
4. OIS up 2-4 bp; 2Y 6.53%, 5Y 6.54%.

**B. Rules**
- **R1. Cut duration / short bond futures when US10Y is rising AND Indian CPI is above 6% into an RBI meeting; cover when inflation eases or yields stabilise**
  - Type: macro | Market: Indian G-sec / bond futures | Timeframe: days-weeks
  - Entry: Pre-policy, when both conditions hold | Stop: number not given | Exit: After the policy or when CPI is <6%
  - Conditions: —
  - Data needed: US10Y, CPI, G-sec yields
  - Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Consistent with Video 14. 'Rising' needs a definition (e.g. a 5-day change) before testing.

### Video 44: Vodafone Idea shares jump 4% despite Sensex, Nifty crash | What's behind the rally? Check target price, stop-loss | LiveMint markets (article) | 11796273114821
Useful: YES

**A. Key points**
1. Nomura upgraded Vi to Buy, TP ₹16.70, citing a ~15% tariff hike expected by Dec 2026.
2. ARPU: Vi ₹178 vs Airtel ₹271 and Jio ₹219.
3. Vi's 'smaller equity base' makes the stock more sensitive to earnings changes (in practice this is leverage: equity is small relative to debt).
4. Motilal Oswal: Neutral, TP ₹11; Vi trades at ~27x FY29 pre-IndAS EBITDA vs peers at 12.5-14x.
5. Technical: SL ₹10.80; targets ₹12.60, ₹13.20, ₹14.50 (entry CMP not given).

**B. Rules**
- **R1. Vodafone Idea technical long**
  - Type: swing | Market: NSE: IDEA | Timeframe: weeks
  - Entry: CMP (number not given) | Stop: ₹10.80 | Exit: ₹12.60 / ₹13.20 / ₹14.50
  - Conditions: —
  - Data needed: Daily OHLC
  - Testable: yes | Claim: — | Clarity: high
- **R2. Tariff-hike leverage: around industry tariff hikes, the most leveraged/lowest-ARPU operator shows the largest equity move; test Vi vs Bharti returns around past hikes**
  - Type: positional | Market: NSE telecom | Timeframe: weeks
  - Entry: Before the expected hike | Stop: number not given | Exit: Hike effective date
  - Conditions: —
  - Data needed: Past hike dates, prices
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- ~15% mobile tariff hike by Dec 2026 (Nomura). The deadline is now (check by 31 Dec 2026).
- Vi TP ₹16.70 (Nomura) vs ₹11 (MOSL).

**D. Your comment**
- The Nomura and MOSL targets differ by ~50%. The real driver is debt-heavy leverage, not a 'small equity base' in share-count terms.

### Video 45: Indian shares may open higher after 2-day losses; RBI policy awaited | LiveMint markets (article) | 11796264871949
Useful: PARTLY

**A. Key points**
1. GIFT Nifty 25,883.5 at 7:42 AM IST vs a Nifty close of 25,670 (implied gap +0.83%, my arithmetic).
2. October retail inflation above RBI's 2-6% band (food, fuel).
3. Brent $95.5 on Hormuz attacks.
4. FIIs net bought ₹12.88 bn ($138.51 M) on Wednesday; December inflows $1.11 bn.
5. Jio Platforms + Accenture $480 M JV. BSE got approval for MSCI BSE India index derivatives. Voltas raising room AC prices 6-8% from 1 Jan.

**B. Rules**
- **R1. Durables price-hike announcement (Voltas 6-8% from 1 Jan): excess return from announcement to the effective date and to the next results**
  - Type: positional | Market: NSE consumer durables | Timeframe: weeks-1 quarter
  - Entry: Announcement close | Stop: Below recent consolidation support (number not given) | Exit: After results confirm margins
  - Conditions: —
  - Data needed: Announcements, prices
  - Testable: yes | Claim: — | Clarity: medium
- **R2. Exchange new-product approval (BSE MSCI India derivatives): event study on BSE stock; monitor product OI/turnover growth**
  - Type: positional | Market: NSE: BSE | Timeframe: 1-3 months
  - Entry: Approval announcement | Stop: Multi-week swing low (number not given) | Exit: When OI/turnover growth plateaus
  - Conditions: —
  - Data needed: Approval dates, product OI, prices
  - Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- The Jio-Accenture JV rule was dropped (no measurable trigger beyond the headline). The GIFT gap can feed the opening-gap test.

### Video 46: Dhanlaxmi Bank shares in focus as CEO Ajith Kumar to step down in June 2027; stock rebounds over 110% from March lows | LiveMint markets (article) | 11797355297528
Useful: NO
CEO-transition news; no rule.

### Video 47: Piccadily Agro Industries among 8 stocks that hit 52-week lows and fell up to 20% in a month | ET Markets (article) | 136562157
Useful: NO
List of 52-week-low stocks without data in the notes; no rule.

### Video 48: Small-cap AI-enabled IT stock under ₹50 jumps 10% despite Sensex, Nifty sell-off; do you have this in your portfolio? | LiveMint markets (article) | 11796280990435
Useful: PARTLY

**A. Key points**
1. Blue Cloud Softech +10% on a weak day after winning government orders as L1 bidder on GeM for AI platforms.
2. Platforms: social-media intelligence, dark-web search and threat intelligence, digital-evidence management.

**B. Rules**
- **R1. Small-cap GeM L1 order-win event study: excess return at +1/+20 days, split by order value as % of trailing revenue**
  - Type: swing | Market: NSE/BSE small caps | Timeframe: 1-20 days
  - Entry: Announcement close | Stop: number not given | Exit: number not given
  - Conditions: Order value vs revenue (number not given)
  - Data needed: Exchange announcements, financials, prices
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- Order values aren't given. Sub-₹50 small caps with frequent order announcements carry pump-and-dump risk, so require order value vs revenue before acting.

### Video 49: Tata Sons begins preparations for potential listing in H2 2027: Sources | CNBC-TV18 market (article) | 20047929
Useful: NO
Unconfirmed listing news (H2 2027); no rule.

### Video 50: Gold price forecast: Can it recover after worst year since 2013? Kitco expert says patience is your best trade right now | LiveMint markets (article) | 11797400211857
Useful: PARTLY

**A. Key points**
1. Gold -14% in 2026 after +60% in 2025: its first annual fall in 4 years and the worst since 2013.
2. Spot -0.6% to $3,682.05 (~₹1,08,946/10 g); US futures -0.9% to $3,702.60; MCX -1% to ₹1,26,006/10 g. The ~16% gap between the converted spot price and MCX exceeds duty+GST, so the conversion looks off.
3. Spot silver -0.6% to $42.58; MCX silver -2% to ₹1,48,922/kg (Gemini's '₹1,260 per 10 grams' looks garbled).
4. Fed at 4.00-4.25%; two hikes possible in 2027; FedWatch 83% for January.
5. Silver demand faces solar thrifting, offset by electronics, AI and data centres.
6. Silver downside to $30/oz (~₹88,800/kg); long-term recovery to $60 (~₹1,77,500/kg).

**B. Rules**
- **R1. Silver long-term zone: accumulate near $30/oz, target $60/oz**
  - Type: investing | Market: XAGUSD / silver ETF | Timeframe: years
  - Entry: Near $30 (−30% from here) | Stop: number not given | Exit: $60
  - Conditions: —
  - Data needed: Silver daily
  - Testable: partly | Claim: Expert range | Clarity: low

**C. Forecasts to track**
- Gold 2026 calendar return ~-14% (check 31 Dec 2026).
- Silver long-term range $30-60 (no date).
- 83% probability of a January 2027 Fed hike.

**D. Your comment**
- 'Patience' is generic and was excluded. The $30-60 silver range is so wide it is barely actionable.

### Video 51: Banks shrug off RBI's 50 bps hike, lead market recovery | BusinessLine markets (article) | article71777103
Useful: NO
Market recap; no numbers in the notes.

### Video 52: Nifty 500: Prime Focus jumps 6.8%; Bank of Maharashtra slumps 9.5% on state's farm relief package | CNBC-TV18 market (article) | 20055287
Useful: YES

**A. Key points**
1. Bank of Maharashtra -9.5% on the state farm relief package (volume 1.83x its 10-day average). Video 11 reports -11.6% at a different time.
2. Syngene fell after Goldman Sachs cut its FY estimates (sector recovery delays); volume 1.27x.
3. Sansera: block of 3.2% of equity at ₹5,400 near its 52-week high of ₹5,500, followed by a sharp drop.
4. Prime Focus +6.8%. Volume vs the 10-day average is used as an institutional-reaction gauge.

**B. Rules**
- **R1. State farm-relief/loan-waiver shock: avoid/short banks with high exposure to that state on the announcement; test the 1/5-day return**
  - Type: swing | Market: NSE PSU banks | Timeframe: 1-5 days
  - Entry: Announcement day | Stop: Pre-news high | Exit: After stabilisation (number not given)
  - Conditions: Bank's exposure to the state is high
  - Data needed: News dates, bank geographic mix, prices
  - Testable: yes | Claim: — | Clarity: high
- **R2. Block price as a ceiling near a 52-week high: after a block within ~2% of the 52-week high, sell if the stock can't hold above the block price; test 20-day behaviour**
  - Type: swing | Market: NSE | Timeframe: 20 days
  - Entry: N/A | Stop: Block price | Exit: Exit if it fails to hold the block price
  - Conditions: Block ≥3% of equity
  - Data needed: Block data, OHLC
  - Testable: yes | Claim: — | Clarity: medium
- **R3. Estimate-cut exit: reduce CRDMO/contract-manufacturing positions after a major broker cuts FY EPS estimates (Gemini's '>5%' threshold is not in the source)**
  - Type: positional | Market: NSE pharma services | Timeframe: days
  - Entry: N/A | Stop: N/A | Exit: Next open after the report
  - Conditions: —
  - Data needed: Broker estimate revisions
  - Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track**
- None.

**D. Your comment**
- The state-relief rule pairs with Video 11 (pension and provisioning shocks hit the same stock).

### Video 53: Gold, silver slide up to 2% on MCX amid rising US Fed rate hike bets: Gold Silver Prices Live Updates | ET Markets (article) | 136777005
Useful: PARTLY

**A. Key points**
1. When FedWatch prices a January hike at ≥82%, bullion faces selling.
2. DXY near a 21-month high weighs on gold/silver.
3. After the Fed moved to 4.00-4.25%, non-yielding metals saw downside momentum.
4. MCX gold and silver down up to 2%.

**B. Rules**
- **R1. Short/reduce MCX gold and silver futures when next-meeting hike probability is >80% AND DXY is at a multi-month high; exit on a DXY reversal or Fed shift**
  - Type: macro | Market: MCX Gold/Silver | Timeframe: weeks
  - Entry: Both conditions true | Stop: number not given | Exit: DXY reversal / dovish Fed
  - Conditions: —
  - Data needed: FedWatch history, DXY, MCX prices
  - Testable: yes | Claim: — | Clarity: medium

**C. Forecasts to track**
- None.

**D. Your comment**
- Same logic as Video 24, with a numeric threshold. It needs FedWatch history to backtest.

### Video 54: Inside a Tested Gold Trading Strategy (Logic, Rules, Results, Pseudocode) | Algo Trading Studio | oZHOOAjR3ms
Useful: YES

**A. Key points**
1. Gold (XAUUSD CFD) algorithmic breakout strategy: in-sample 2008-2011, out-of-sample to the present.
2. Long: when RSI turns up, place a buy-stop above the previous WEEK's high.
3. Short: when RSI turns down, place a sell-stop below the previous week's low.
4. Pending orders expire after 4.5 hours or 9 candles, which implies 30-minute candles (my inference).
5. Stop-loss 2.9 × ATR; target 4.8 × ATR (R:R ≈1.66).
6. All positions closed Friday 21:00 CET (15:00 New York).
7. One position at a time, no directional bias, no trailing stop or breakeven.
8. Not given: RSI period, ATR period, the definition of 'RSI turns', and the actual results (profit factor, drawdown).

**B. Rules**
- **R1. Gold weekly-level breakout with RSI turn: when RSI turns up (down), place a buy-stop above the prior week's high (sell-stop below the prior week's low); cancel if not filled within 9 bars (4.5 h); SL 2.9×ATR, TP 4.8×ATR; flat Friday 21:00 CET**
  - Type: intraday | Market: XAUUSD (CFD/futures; MCX Gold adaptable) | Timeframe: hours-days (max to Friday)
  - Entry: Stop order at the prior week's high/low after an RSI turn | Stop: 2.9 × ATR | Exit: 4.8 × ATR or Friday 21:00 CET
  - Conditions: One position at a time; RSI period number not given; ATR period number not given; bar size 30 min (inferred)
  - Data needed: 30-min XAUUSD OHLC 2008-present
  - Testable: yes | Claim: Robust in out-of-sample testing (results not given) | Clarity: high

**C. Forecasts to track**
- None.

**D. Your comment**
- The most complete mechanical system in the bundle and directly codeable.
- Weaknesses: an in-sample of only 3 years (2008-11, a gold bull run); a weekly-level stop order rarely fills within a 4.5-hour window unless price is already near it; no result numbers. Re-test with costs and parameter sensitivity.

---
## 1. Top 10 most promising rules
1. **V54 — Gold weekly-level breakout + RSI turn, ATR SL/TP, Friday flat**: A complete, codeable system with explicit exits.
2. **V1 — PTJ 200-DMA defence rule**: Proven drawdown reduction (19/20 markets); re-test on Nifty including 2008.
3. **V33 — Promoter open-market buying event study**: Objective disclosure trigger with strong prior evidence.
4. **V40 — Auditor-resignation short/avoid**: Hard red-flag event from NSE filings.
5. **V11 — First-30-min volume ≥6x ADV + ≥5% fall on regulatory news**: Intraday-measurable, precise thresholds.
6. **V8 — 78.6% Fib hold + 200-EMA reclaim on volume**: A generalisable setup whose arithmetic checks out.
7. **V21 — Relative strength on weak-market days (stock +2% when Sensex −1%)**: Simple, daily, testable screen.
8. **V14 — 1Y > 2Y OIS inversion as a rate-peak signal for G-secs**: Free daily data; a mechanism-based bond signal.
9. **V35 — IT P/E ≤0.65x its own 5-year median → 12-month hold**: A concrete valuation trigger.
10. **V2 — Block-deal open reaction (≥2% equity / ≥₹1,000 cr)**: Frequent events, NSE block file available.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-16_02,GjpehrgIjhw,Paul Tudor Jones' 200-Day Rule. Does It Work?,PTJ 200-DMA defence: exit to cash/T-bills at the next open after a daily close below the 200-day SMA; re-enter at the next open after a close above it,positional,"Indices (test on Nifty 50, Nifty 500)",months-years,Next open after a close above the 200-DMA,None,Next open after a close below the 200-DMA,Cash earns the T-bill rate,"Daily index closes, T-bill rates",yes,Underperforms in 18/20 markets but halves drawdown in 19/20; worst crash 55% → 25%,high
Packet_2026-12-16_02,GjpehrgIjhw,Paul Tudor Jones' 200-Day Rule. Does It Work?,Golden cross: long when the 50-SMA crosses above the 200-SMA; flat when it crosses below,positional,Indices,months-years,Next open after the bullish cross,None,Next open after the bearish cross,,Daily closes,yes,Trails buy-and-hold on 33 years of S&P,high
Packet_2026-12-16_02,GjpehrgIjhw,Paul Tudor Jones' 200-Day Rule. Does It Work?,"10-month MA (monthly check): invested if the month-end close is above the 10-month SMA, else cash",positional,Indices,months-years,Month-end close above the 10-month SMA,None,Month-end close below the 10-month SMA,,Monthly closes,yes,Trails buy-and-hold on 33 years of S&P,high
Packet_2026-12-16_02,20046064,"Nifty 500: APL Apollo rises as Tata Steel scales back deal; Emcure, Paytm fall on block deals","Block-deal open reaction: for blocks ≥2% of equity or ≥₹1,000 cr, measure the open-to-close and 5-day return vs the block price; avoid new longs on the block day",swing,NSE,1-5 days,N/A (avoid longs on the day),number not given,number not given,"Block ≥2% of equity or ≥₹1,000 cr (from these examples)","NSE block-deal file, intraday/daily prices",yes,Blocks pressure prices at the open,high
Packet_2026-12-16_02,20046064,"Nifty 500: APL Apollo rises as Tata Steel scales back deal; Emcure, Paytm fall on block deals",Opening volume shock: stock up ≥5% at the open with early volume ≥20x its 10-day average → test the open-to-close and 5-day continuation,intraday,NSE,intraday-5 days,After the first 15 min if price holds above the open,Day's low,Close / 5 days,Volume ≥20x 10-day average (from the example),"Intraday volume, 10-day average",yes,,medium
Packet_2026-12-16_02,20046064,"Nifty 500: APL Apollo rises as Tata Steel scales back deal; Emcure, Paytm fall on block deals","News-rally give-back: after a ≥14% one-day rally on speculative news (Afcons), measure the next-day and 5-day mean reversion",swing,NSE,1-5 days,Next day open (short/avoid),Rally-day high,5 days,Rally driven by unconfirmed news,"Daily OHLC, news",yes,,medium
Packet_2026-12-16_02,20045922,Asian markets rise for fifth consecutive session as US chip rally revives AI optimism,"Nifty range: buy 25,800-25,850, target 26,000, stop below 25,800",swing,Nifty 50,1-3 days,"25,800-25,850","Close below 25,800","26,000",,Nifty daily,yes,,medium
Packet_2026-12-16_02,20045922,Asian markets rise for fifth consecutive session as US chip rally revives AI optimism,US10Y regime test: compare Nifty 20-day forward returns when US10Y is above 5% vs below 5%,macro,Nifty 50,1 month,N/A (study),N/A,N/A,,"US10Y, Nifty daily",yes,High US yields pressure equities,medium
Packet_2026-12-16_02,136775999,Nvidia plunges 50% from high as Huang scrutiny lingers over firm,"Quality-crash buy: a mega-cap down ≥50% from ATH on governance/regulatory (not demand) news, with forward EPS growth >50% and forward P/E <8x; buy in tranches; test on historical analogues",investing,US mega-caps,6-24 months,Tranches once all conditions are met,number not given,Re-rating (number not given),Non-fundamental cause of the fall,"Forward EPS estimates, prices, news classification",partly,,medium
Packet_2026-12-16_02,11796285699990,51% rally in a week! Small-cap textile stock skyrockets 20% on huge trading volume | Is it time to book profits?,Kitex: buy in the ₹160-168 support zone while it holds,swing,NSE: KITEX,weeks,₹160-168,Decisive close below ₹160,number not given,,Daily OHLC,yes,,high
Packet_2026-12-16_02,11796285699990,51% rally in a week! Small-cap textile stock skyrockets 20% on huge trading volume | Is it time to book profits?,Deep-retracement reclaim: buy when the weekly chart holds the 78.6% Fibonacci retracement of the prior impulse AND the daily close reclaims the 200-EMA on volume ≥2x average (multiple number not given),swing,NSE,weeks-months,Close above the 200-EMA after a 78.6% hold,Below the 78.6% level (Kitex ₹115),number not given,,"Weekly/daily OHLC, volume",yes,,medium
Packet_2026-12-16_02,11796285699990,51% rally in a week! Small-cap textile stock skyrockets 20% on huge trading volume | Is it time to book profits?,Supply-chain shift theme: overweight Indian garment exporters when global retailers announce order diversion from Bangladesh,positional,NSE textiles,months,On confirmed order-diversion reports,number not given,number not given,,"News, sector index",partly,,low
Packet_2026-12-16_02,20055320,Rupee edges higher to 91.93 against dollar: Factors to watch amid global market volatility,"RBI cap on INR strength: when INR appreciates sharply while reserves are well below their peak, expect RBI dollar buying; don't chase USD/INR shorts (Gemini's 'long USD/INR when crude falls' had the logic backwards)",macro,USD/INR,weeks,N/A (filter against aggressive USD/INR shorts),number not given,number not given,Reserves ≥$50 bn below peak (my threshold; gap here $87 bn),"RBI weekly reserves, USD/INR",partly,,medium
Packet_2026-12-16_02,20055320,Rupee edges higher to 91.93 against dollar: Factors to watch amid global market volatility,AI-rotation relative trade: long Nifty vs KOSPI/TAIEX when Asian AI-heavy indices are in a ≥15% drawdown; measure the monthly relative return,macro,Nifty vs KOSPI/TAIEX,1-3 months,Month-end with the drawdown condition,number not given,number not given,,Index levels,yes,,medium
Packet_2026-12-16_02,20055320,Rupee edges higher to 91.93 against dollar: Factors to watch amid global market volatility,Long DXY while the next-meeting hike probability is >80% and core PPI is sticky,macro,DXY,weeks,DXY at a multi-month high with probability >80%,number not given,Dovish Fed shift,,"FedWatch, DXY, PPI",yes,,medium
Packet_2026-12-16_02,11797397324134,Biggest fall since June 2024! PSU Bank stock Bank of Maharashtra share price crashes 11% - What's spooking investors?,"Early-volume shock on regulatory news: if first-30-minute volume is ≥6x the 20-day average daily volume AND price is down ≥5%, avoid longs/short; test whether the day closes near its low and the 5-day continuation",intraday,NSE PSU banks / any stock,intraday-5 days,"After the first 30 min, if the conditions hold",Previous close or intraday high,Close / 5 days (number not given),Negative regulatory/policy news,"Intraday volume, 20-day ADV",yes,,high
Packet_2026-12-16_02,136577556,"Dollar near 21-month high ahead of Fed decision, kiwi jumps after RBNZ hike",Long NZD/USD after an RBNZ hike with hawkish forward guidance,macro,NZD/USD,1-5 days,On the announcement,Below the post-announcement low,Resistance / rhetoric shift (number not given),,"RBNZ decisions, NZD/USD",yes,,high
Packet_2026-12-16_02,article71789884,India's blue-chip comeback may gather pace after RBI rate hike,"Jumbo-hike size rotation: after an RBI hike ≥50 bp that follows ≥3 years of small-cap outperformance, overweight Nifty 50 vs Smallcap 250; test the 3/6-month relative return across past hike cycles",positional,Nifty 50 vs Nifty Smallcap 250,3-6 months,Close of the policy day,number not given,Fixed 6 months or when FPI flows reverse,,"RBI decisions, index data",yes,,high
Packet_2026-12-16_02,article71789884,India's blue-chip comeback may gather pace after RBI rate hike,Breadth headroom: track the % of Nifty constituents above their 200-DMA (now ~67%); test whether index rallies with <70% participation continue or fail,swing,Nifty 50,1-2 months,N/A (study),N/A,N/A,,"Constituent prices, 200-DMA",yes,,medium
Packet_2026-12-16_02,article71789884,India's blue-chip comeback may gather pace after RBI rate hike,Brokerage-overlap basket: hold large caps recommended by ≥2 of Citi/Emkay/Nomura (currently Axis Bank),investing,NSE,6-12 months,Basket formation,number not given,Rebalance when lists change,,Broker model portfolios,partly,,low
Packet_2026-12-16_02,136407421,India bonds steady before RBI policy verdict,"OIS front-end inversion: when 1Y OIS > 2Y OIS, the market sees the rate peak within a year; test whether 10Y G-sec yields fall over the next 3-6 months after an inversion first appears",macro,"Indian G-sec, OIS",3-6 months,First day 1Y−2Y OIS > 0,number not given,Fixed 6 months,,"OIS history, 10Y yield",yes,,high
Packet_2026-12-16_02,136407421,India bonds steady before RBI policy verdict,Duration long on SBI's forecast: buy 10Y G-sec/gilt funds near 7.32% for a move to 7.1% (Dec-end) / 6.75-7% (Mar 2027). Gemini's 'buy when the yield reaches the target' was circular,macro,Indian G-sec,3 months,~7.32% yield,number not given,7.1% / 6.75-7.0%,,10Y yield,partly,SBI forecast,medium
Packet_2026-12-16_02,20048245,"Explained: Why Morgan Stanley is Overweight on Jio Platforms, sees 21% upside","Jio Platforms (Morgan Stanley): buy for TP ₹1,700",investing,NSE: Jio Platforms,~12 months,"CMP (~₹1,400)",number not given,"₹1,700",,Prices,partly,Brokerage target,medium
Packet_2026-12-16_02,126120200579,"Divi's Labs gains 2%, hits record high; Laurus Labs, Sai Life also shine","Relative strength on weak days: buy stocks up ≥2% on a day the Sensex falls ≥1%, if their 1-month return is ≥20%; test 10/20-day forward returns",swing,NSE,2-4 weeks,Close of the weak-market day,number not given,number not given (test 10/20 days),,"Daily prices, index",yes,,high
Packet_2026-12-16_02,126120200579,"Divi's Labs gains 2%, hits record high; Laurus Labs, Sai Life also shine",CDMO/biosimilar structural theme: accumulate leading Indian CDMO/biosimilar names,investing,NSE pharma,years,On dips (number not given),number not given,number not given,"118 biologics, $230 bn patent cliff to 2034",Sector data,partly,,low
Packet_2026-12-16_02,126120200579,"Divi's Labs gains 2%, hits record high; Laurus Labs, Sai Life also shine","Sai Life Sciences (Jefferies): buy for TP ₹2,050",investing,NSE: SAILIFE,~24 months (Dec-28 EPS basis),CMP,number not given,"₹2,050",,Prices,partly,66x EPS,medium
Packet_2026-12-16_02,20045926,"S&P 500, Nasdaq extend rebound as AI trade continues to find buyers",USD/JPY 160 intervention zone: avoid new USD/JPY longs above 160; test the frequency and size of sharp yen reversals (≥2% in a day) when the pair is above 160,macro,USD/JPY,days-weeks,N/A (filter),N/A,N/A,,"USD/JPY daily, MoF intervention dates",yes,Intervention risk rises above 160,medium
Packet_2026-12-16_02,11797380518240,Gold Steadies as Traders Weigh Lower Oil and Sticky US Inflation,Short/reduce gold on sticky-inflation data plus hawkish Fed commentary while DXY is near a multi-month high,macro,XAUUSD / MCX Gold,weeks,After a sticky-inflation print,number not given,Policy shift,,"CPI/PPI, DXY, gold",yes,,medium
Packet_2026-12-16_02,20046935,"Kospi, Nikkei rise; Asian markets edge higher even as chip sell-off weighs on AI stocks","Nifty: buy near 25,500, target 25,800-26,000, stop below 25,500",swing,Nifty 50,days,"Near 25,500","Close below 25,500","25,800-26,000",,Nifty daily,yes,,medium
Packet_2026-12-16_02,20046935,"Kospi, Nikkei rise; Asian markets edge higher even as chip sell-off weighs on AI stocks",Strategic investment by a global leader into a listed company's subsidiary (Nvidia → L&T): event study at +1/+20 days,swing,NSE,1-20 days,Announcement close,number not given,number not given,,"News, prices",yes,,low
Packet_2026-12-16_02,prid64190,"Money Market Operations as on December 11, 2026","Liquidity gauge: when the weighted average call rate is below the repo rate (here 5.89% vs 6.00%), liquidity is in surplus, which supports short-end bonds/OIS receivers; test the 1Y OIS change over 1 month",macro,Indian money market / short-end G-sec,weeks,WACR < repo for N days (N number not given),number not given,WACR back at/above repo,,"RBI daily money-market releases, OIS",yes,,medium
Packet_2026-12-16_02,article71786014,"Indian stocks set for modest 2027 gains as macro support fades, Nomura says",Nomura sector-spread tracker: equal-weight long the overweight sector basket vs short the underweight basket through 2027; score at end-2027,positional,NSE sector indices,12 months,Start of 2027,number not given,31 Dec 2027,,Sector indices,yes,,medium
Packet_2026-12-16_02,article71786014,"Indian stocks set for modest 2027 gains as macro support fades, Nomura says","Stress trigger: if Brent ≥$120 coincides with a global AI risk-off, hedge Indian equity exposure (Nomura's -20% scenario)",macro,Nifty,weeks,Brent closes ≥$120 + risk-off,number not given,Brent back below $120,,"Brent, global indices",partly,,medium
Packet_2026-12-16_02,article71765417,"Sensex today | Stock Market Live: Indian equities face cautious start as crude prices rise; Nifty's key support at 25,565",Promoter open-market buying: buy after bulk/block disclosures of promoter-group purchases; test the 20/60-day excess return (classic insider-buying signal),positional,NSE,1-3 months,Day after the disclosure,number not given,number not given (test 20/60 days),Purchase size vs market cap (number not given),"Bulk-deal and SAST disclosures, prices",yes,,high
Packet_2026-12-16_02,article71765417,"Sensex today | Stock Market Live: Indian equities face cautious start as crude prices rise; Nifty's key support at 25,565","Order-book event study: excess return after orders ≥X% of market cap (L&T, Diamond Power, MAN Industries)",swing,NSE,1-20 days,Announcement close,number not given,number not given,X number not given,"Orders, market caps",partly,,low
Packet_2026-12-16_02,article71765417,"Sensex today | Stock Market Live: Indian equities face cautious start as crude prices rise; Nifty's key support at 25,565",APSEZ: buy when monthly cargo volume grows >20% YoY,positional,NSE: ADANIPORTS,1 month,Day of the monthly release,number not given,number not given,,Monthly cargo data,yes,,medium
Packet_2026-12-16_02,article71765417,"Sensex today | Stock Market Live: Indian equities face cautious start as crude prices rise; Nifty's key support at 25,565","Nifty key support 25,565 (from the title): watch for a daily close below it",swing,Nifty 50,days,N/A,N/A,N/A,,Nifty daily,partly,,low
Packet_2026-12-16_02,11796616425855,"Nifty IT index jumps 3% today | LTM, Tech Mahindra, TCS among top gainers - Which IT stock to buy? Experts' views",Valuation reversion: buy a large-cap IT stock when its trailing P/E is ≤0.65x its own 5-year median P/E; hold 12 months,investing,NSE large-cap IT,12 months,P/E ratio ≤0.65 of the 5-year median (TCS now 0.61),number not given,12 months or P/E back at the median,,Historical P/E series,yes,,high
Packet_2026-12-16_02,11796616425855,"Nifty IT index jumps 3% today | LTM, Tech Mahindra, TCS among top gainers - Which IT stock to buy? Experts' views",Tech Mahindra turnaround: buy on confirmation (margin improvement),positional,NSE: TECHM,months,Margin confirmation (number not given),number not given,number not given,,Quarterly margins,partly,,low
Packet_2026-12-16_02,11796194454644,"Multibagger small-cap stock hits 5% upper circuit despite fall in Sensex, Nifty; gives 142% YTD returns | Should you buy","DEE Development: buy on a sustained, high-volume close above ₹575; target ₹650-675",swing,NSE: DEEDEV,weeks,Sustained close above ₹575,Below ₹475 (or ₹433),₹650-675,Strong volume (number not given),"Daily OHLC, volume",yes,R:R only 0.75-1.0 with a ₹475 stop (my arithmetic),high
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?",Auditor-resignation event: avoid/short on the disclosure; test the 1/5/20-day excess return after statutory-auditor resignations,swing,NSE,1-20 days,Open after the disclosure,Pre-news high,number not given,,"NSE auditor-change disclosures, prices",yes,,high
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?",Realty after jumbo hikes: Nifty Realty vs Nifty relative return over 1/20 days after RBI hikes ≥50 bp,swing,Nifty Realty,1-20 days,Policy day close (short/underweight),number not given,20 days,Hike ≥50 bp,"RBI decisions, indices",yes,,medium
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?","Preferential-price line: when a stock closes below its recent preferential issue price, test whether that price acts as resistance over the next 20 days",swing,NSE,20 days,N/A (study),N/A,N/A,,"Preferential allotment prices, OHLC",yes,,medium
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?",Gold-lender beta: measure Muthoot/Manappuram daily beta to MCX gold; trade lenders only when the beta is significant,swing,NSE gold NBFCs,days,Gold up-days,number not given,number not given,,Daily prices,yes,,low
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?",Pre-bonus/split run-up: excess return from announcement to the record date (Bosch +4%),swing,NSE,weeks,Announcement close,number not given,Record date,,Corporate-action calendar,yes,,medium
Packet_2026-12-16_02,20049674,"Sensex jumps 681 points, Nifty reclaims 25,900: Why did stock market rally in last hour?",Avoid domestic sugar producers while duty-free raw-sugar imports are extended,positional,NSE sugar stocks,4 months,Extension notification,number not given,End of the 4-month extension,,"Notifications, sugar stocks",partly,More imports pressure domestic prices,medium
Packet_2026-12-16_02,11797394842941,"Rico Auto Industries stock in fast lane: Shares jump 7%, gain 17% in a week; what's driving momentum? | Check key levels","Rico Auto pullback trade: buy near ₹100 (support ₹96-97), target ₹113 (89-EMA), stop below ₹96",swing,NSE: RICOAUTO,1-3 weeks,~₹100,Below ₹96 (buffer number not given),₹113,RSI >54.78-60; DI+ > DI-,"Daily OHLC, RSI, ADX",yes,R:R ≈2.6-3 (my arithmetic),medium
Packet_2026-12-16_02,11797394842941,"Rico Auto Industries stock in fast lane: Shares jump 7%, gain 17% in a week; what's driving momentum? | Check key levels",Rico Auto breakout: buy on a decisive close above ₹115 (200-EMA),swing,NSE: RICOAUTO,weeks,Close above ₹115,number not given,number not given,,Daily OHLC,yes,,medium
Packet_2026-12-16_02,136358616,India bonds fall as Treasury selloff adds to caution before RBI decision,Cut duration / short bond futures when US10Y is rising AND Indian CPI is above 6% into an RBI meeting; cover when inflation eases or yields stabilise,macro,Indian G-sec / bond futures,days-weeks,"Pre-policy, when both conditions hold",number not given,After the policy or when CPI is <6%,,"US10Y, CPI, G-sec yields",partly,,medium
Packet_2026-12-16_02,11796273114821,"Vodafone Idea shares jump 4% despite Sensex, Nifty crash | What's behind the rally? Check target price, stop-loss",Vodafone Idea technical long,swing,NSE: IDEA,weeks,CMP (number not given),₹10.80,₹12.60 / ₹13.20 / ₹14.50,,Daily OHLC,yes,,high
Packet_2026-12-16_02,11796273114821,"Vodafone Idea shares jump 4% despite Sensex, Nifty crash | What's behind the rally? Check target price, stop-loss","Tariff-hike leverage: around industry tariff hikes, the most leveraged/lowest-ARPU operator shows the largest equity move; test Vi vs Bharti returns around past hikes",positional,NSE telecom,weeks,Before the expected hike,number not given,Hike effective date,,"Past hike dates, prices",yes,,medium
Packet_2026-12-16_02,11796264871949,Indian shares may open higher after 2-day losses; RBI policy awaited,Durables price-hike announcement (Voltas 6-8% from 1 Jan): excess return from announcement to the effective date and to the next results,positional,NSE consumer durables,weeks-1 quarter,Announcement close,Below recent consolidation support (number not given),After results confirm margins,,"Announcements, prices",yes,,medium
Packet_2026-12-16_02,11796264871949,Indian shares may open higher after 2-day losses; RBI policy awaited,Exchange new-product approval (BSE MSCI India derivatives): event study on BSE stock; monitor product OI/turnover growth,positional,NSE: BSE,1-3 months,Approval announcement,Multi-week swing low (number not given),When OI/turnover growth plateaus,,"Approval dates, product OI, prices",partly,,medium
Packet_2026-12-16_02,11796280990435,"Small-cap AI-enabled IT stock under ₹50 jumps 10% despite Sensex, Nifty sell-off; do you have this in your portfolio?","Small-cap GeM L1 order-win event study: excess return at +1/+20 days, split by order value as % of trailing revenue",swing,NSE/BSE small caps,1-20 days,Announcement close,number not given,number not given,Order value vs revenue (number not given),"Exchange announcements, financials, prices",partly,,low
Packet_2026-12-16_02,11797400211857,Gold price forecast: Can it recover after worst year since 2013? Kitco expert says patience is your best trade right now,"Silver long-term zone: accumulate near $30/oz, target $60/oz",investing,XAGUSD / silver ETF,years,Near $30 (−30% from here),number not given,$60,,Silver daily,partly,Expert range,low
Packet_2026-12-16_02,20055287,Nifty 500: Prime Focus jumps 6.8%; Bank of Maharashtra slumps 9.5% on state's farm relief package,State farm-relief/loan-waiver shock: avoid/short banks with high exposure to that state on the announcement; test the 1/5-day return,swing,NSE PSU banks,1-5 days,Announcement day,Pre-news high,After stabilisation (number not given),Bank's exposure to the state is high,"News dates, bank geographic mix, prices",yes,,high
Packet_2026-12-16_02,20055287,Nifty 500: Prime Focus jumps 6.8%; Bank of Maharashtra slumps 9.5% on state's farm relief package,"Block price as a ceiling near a 52-week high: after a block within ~2% of the 52-week high, sell if the stock can't hold above the block price; test 20-day behaviour",swing,NSE,20 days,N/A,Block price,Exit if it fails to hold the block price,Block ≥3% of equity,"Block data, OHLC",yes,,medium
Packet_2026-12-16_02,20055287,Nifty 500: Prime Focus jumps 6.8%; Bank of Maharashtra slumps 9.5% on state's farm relief package,Estimate-cut exit: reduce CRDMO/contract-manufacturing positions after a major broker cuts FY EPS estimates (Gemini's '>5%' threshold is not in the source),positional,NSE pharma services,days,N/A,N/A,Next open after the report,,Broker estimate revisions,partly,,low
Packet_2026-12-16_02,136777005,"Gold, silver slide up to 2% on MCX amid rising US Fed rate hike bets: Gold Silver Prices Live Updates",Short/reduce MCX gold and silver futures when next-meeting hike probability is >80% AND DXY is at a multi-month high; exit on a DXY reversal or Fed shift,macro,MCX Gold/Silver,weeks,Both conditions true,number not given,DXY reversal / dovish Fed,,"FedWatch history, DXY, MCX prices",yes,,medium
Packet_2026-12-16_02,oZHOOAjR3ms,"Inside a Tested Gold Trading Strategy (Logic, Rules, Results, Pseudocode)","Gold weekly-level breakout with RSI turn: when RSI turns up (down), place a buy-stop above the prior week's high (sell-stop below the prior week's low); cancel if not filled within 9 bars (4.5 h); SL 2.9×ATR, TP 4.8×ATR; flat Friday 21:00 CET",intraday,XAUUSD (CFD/futures; MCX Gold adaptable),hours-days (max to Friday),Stop order at the prior week's high/low after an RSI turn,2.9 × ATR,4.8 × ATR or Friday 21:00 CET,One position at a time; RSI period number not given; ATR period number not given; bar size 30 min (inferred),30-min XAUUSD OHLC 2008-present,yes,Robust in out-of-sample testing (results not given),high
```

ALL VIDEOS DONE: 54