# Packet_2026-12-01_03 — Answer

Source: 17 videos. Rules are numbered R<video>.<n>. 'number not given' = the speaker gave no number.

---
### Video 1: LONG TERM STRATEGY FOR 3X, 5X, 10X RETURNS | Aapka Investments | RL8mTpVqgBs
Useful: YES

**A. Key points**
1. Long-term setup uses two timeframes: weekly chart first, then daily chart for the entry.
2. Condition 1: price above the 100-period SIMPLE moving average on the WEEKLY chart (not EMA/WMA).
3. Condition 2: price breaks above the 200-period SMA on the DAILY chart. Reason given for 200: roughly the number of trading days in a year.
4. Buy only when BOTH conditions are met. The daily-200 break is the trigger, and it comes after the weekly-100 condition is already true.
5. CDSL example: weekly 100 SMA break on '49202' / '9422' (date garbled; likely Sept 2022) (transcript may be wrong); daily 200 SMA break on 28-06-2023 ('286 2023'); bought at '₹10' (transcript may be wrong; CDSL was ~₹1,000 then). Claim: more than doubled within 1 year, and 'still a buy'.
6. HAL example: daily 200 SMA breakout at 1366; an earlier hammer candle at about 649-650 roughly 2 years earlier; stock now about 4000 (claim).
7. Do not enter late after a big run ('wrong entry = wrong exit'). Wait for a fresh signal.
8. No stop-loss, exit or position size was given.

**B. Rules**
- **R1.1: Weekly close above 100 SMA AND daily close crossing above 200 SMA = long-term buy**  
  Type: positional | Market: Indian stocks (NSE cash) | Timeframe: Weekly + Daily  
  Entry: Buy on daily close above 200 SMA while weekly close is above 100 SMA | Stop: number not given | Exit: number not given (still holding while above MAs implied)  
  Conditions: SMA only (not EMA); signal must be fresh, not long after the cross | Data needed: Weekly + daily OHLC, SMA100(W), SMA200(D)  
  Testable: yes | Claim: Gives 2x-10x long-term; CDSL doubled within 1 year; HAL 1366 to ~4000 | Clarity: medium
- **R1.2: Avoid entering a stock that already ran far above its 200 DMA breakout price (chasing)**  
  Type: positional | Market: Indian stocks | Timeframe: Daily  
  Entry: Only near a fresh breakout | Stop: number not given | Exit: number not given  
  Conditions: Distance from breakout price not quantified | Data needed: Daily OHLC, SMA200  
  Testable: partly | Claim: Late entry gives a bad exit | Clarity: low

**C. Forecasts to track**
- None with a date (CDSL called 'still in buy', no target).

**D. Comment**
A classic trend filter (weekly 100 SMA plus daily 200 SMA). It is easy to backtest, but no exit or stop is given, so the full edge is undefined. Example dates and prices are garbled, and the examples are hand-picked winners (survivorship bias). The rule needs an exit to test, e.g. a weekly close below the 100 SMA.

---

### Video 2: In 13 Minutes, I'll Show You Exactly How I Pick (Best) Stocks | Dipan Mehta | Paisasmart | PaisaSmart | Sw5NHOp0qxQ
Useful: YES

**A. Key points**
1. Criterion 1, growth: at least 15-20% earnings growth; ideally at least 20% compounded, year after year.
2. Says GDP is growing at '12-13%' (probably nominal GDP; transcript may be wrong). The company must beat that clearly.
3. Do not trust management guidance of 15-40% alone. It must be supported by the order book or the industry trend for the next 2-4 years.
4. Criterion 2, valuation (a): compare PE with listed peers in the same industry. Example: Titan at 80x vs a similar small jeweller at 30x means the smaller one is relatively cheap.
5. Valuation (b), if there are no peers or the whole sector is expensive: PEG (PE / growth) below 2, preferably about 1.5-1.7 ('1/2 1.7' in transcript, may be wrong).
6. PEG examples: 15% growth at 100 PE gives PEG above 6 = too expensive (100/15 = 6.7). 30% growth at 50 PE gives PEG 1.6 (50/30 = 1.67) = cheap.
7. Criterion 3: corporate governance and ethics, judged from industry reputation (qualitative).

**B. Rules**
- **R2.1: Minimum 20% EPS CAGR (15% absolute floor), sustained year after year**  
  Type: investing | Market: Indian stocks | Timeframe: Multi-year (3-5 yr history)  
  Entry: Include only if EPS CAGR >= 20% | Stop: number not given | Exit: number not given  
  Conditions: Growth must be consistent each year, not one-off | Data needed: EPS history 3-5+ years  
  Testable: yes | Claim: Needed to beat ~12-13% GDP growth | Clarity: high
- **R2.2: PEG filter: buy if PE / EPS growth < 2 (ideal 1.5-1.7); reject if PEG > ~6**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: PEG < 2 | Stop: number not given | Exit: number not given  
  Conditions: Use when no cheap peer exists; growth = forward 2-3 yr growth backed by order book | Data needed: PE, forward EPS growth estimate, order book  
  Testable: yes | Claim: PEG < 2 = reasonably valued | Clarity: high
- **R2.3: Relative PE vs best-in-class peer: a big PE gap (e.g. 30x vs leader at 80x) = cheap candidate**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: Stock PE far below sector leader PE | Stop: number not given | Exit: number not given  
  Conditions: Similar business in same industry; size of gap not fixed | Data needed: Peer PE table  
  Testable: partly | Claim: Large gap to leader = value | Clarity: medium
- **R2.4: Accept guidance of 30-40% growth only if backed by order book or industry trend for the next 2-3 years**  
  Type: investing | Market: Indian stocks | Timeframe: 2-4 years  
  Entry: Order book / revenue covers guided growth | Stop: number not given | Exit: number not given  
  Conditions: Order-book coverage ratio not specified | Data needed: Order book, revenue, guidance  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
PEG with a peer cross-check is clear and testable with a stock screener. Weakness: the forward growth estimate drives PEG, and the 'GDP 12-13%' figure is probably nominal or a mishearing. Governance is not quantified.

---

### Video 3: EP8 (Part 1) Business Principles (Owner's Manual) of Warren Buffett at Berkshire Hathaway | Jun Kim, CFA | U2FJXMz_OrU
Useful: PARTLY

**A. Key points**
1. A consolidated PE is misleading for diversified conglomerates such as Berkshire. Value each segment separately (sum of the parts).
2. For retail businesses, the key metrics are inventory management, profit margin and debt level.
3. Buffett uses debt conservatively. Number not given (transcript cut).

**B. Rules**
- **R3.1: Value conglomerates by segment (sum of parts), not by consolidated PE**  
  Type: investing | Market: Global / Indian conglomerates | Timeframe: Annual  
  Entry: Sum-of-parts value > market cap | Stop: number not given | Exit: number not given  
  Conditions: Diversified holding companies only | Data needed: Segment financials  
  Testable: partly | Claim: number not given | Clarity: medium
- **R3.2: Retail stocks: judge inventory management (turns), margin and debt**  
  Type: investing | Market: Global | Timeframe: Annual  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Thresholds not given | Data needed: Inventory turns, margins, D/E  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Mostly principles. The filtered transcript lost the numbers. Sum-of-parts for conglomerates is the only usable idea.

---

### Video 4: The Easiest Way to Find Multibagger Stocks | Mohnish Pabrai | Stocks | Investment | The Financial Economics | UcjXxEcQevE
Useful: PARTLY

**A. Key points**
1. Prefers businesses with zero debt (IKEA founder never borrowed: 'to survive 500 years, no debt'; a debt-free Turkish warehouse REIT as an example).
2. Default allocation is 100% in Berkshire Hathaway (index-like default). Move 10% into a single idea ONLY when it is extremely cheap; the other 90% stays in the default.
3. Cheapness example: Apple at 17x trailing earnings is 'not that cheap'. At 3x trailing earnings it would be 'very cheap'.
4. Claim: bought a business at 2% of its value (anecdote).
5. Burger King sales rose 10% in a quarter after turnaround actions (example of a turnaround thesis).
6. Story: two FMCG stocks bought because the buyer used the products; +16% and +45% within 8 months (anecdote, not a rule).

**B. Rules**
- **R4.1: Barbell allocation: keep 90% in a quality default holding; put 10% in a single stock only at extreme cheapness (~3x trailing PE)**  
  Type: investing | Market: Global / Indian stocks | Timeframe: Years  
  Entry: Trailing PE ~3 (very low) | Stop: number not given | Exit: number not given  
  Conditions: Only when you are 'convinced it is very cheap'; 17x PE does not qualify | Data needed: Trailing EPS, price  
  Testable: partly | Claim: Very low PE = margin of safety | Clarity: medium
- **R4.2: Prefer zero-debt companies**  
  Type: investing | Market: Any | Timeframe: Annual  
  Entry: Debt = 0 | Stop: number not given | Exit: number not given  
  Conditions: Qualitative | Data needed: Balance sheet  
  Testable: yes | Claim: Survives long term | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The 90/10 default-plus-cheap-bet structure is unusual and testable on a screen with PE < 3-5. Weakness: very low PE stocks are often value traps or cyclicals at peak earnings. The FMCG returns are anecdotes over 8 months.

---

### Video 5: Multibagger Stocks पहचानने का सही तरीका | Vijay Kedia Strategy | Wealth Bearers | Rupee Decoding | WuFlkRZlBLI
Useful: PARTLY

**A. Key points**
1. High promoter holding signals the promoter's faith in the company. Threshold: number not given.
2. Low or no debt helps companies survive recessions.
3. Says there are '5 points'; only 2 survived the transcript filter. Claim: a stock meeting all 5 will be a multibagger.

**B. Rules**
- **R5.1: High promoter holding + low/no debt**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Promoter % threshold and D/E threshold not given | Data needed: Shareholding pattern, D/E  
  Testable: partly | Claim: Stocks meeting all 5 points become multibaggers | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Generic, with no numbers. The claim that all 5 points mean a multibagger is overconfident and untestable as stated.

---

### Video 6: 5 Stocks that could be the Next Multibaggers? | How to find these? | Angel One for Investors (English) | XB0x58os8PA
Useful: YES

**A. Key points**
1. Cites a study of 62 Indian 'superhero' stocks from 2010 to ~2025 (15 years). Top: Apar Industries 65x, Persistent Systems 60x, Trent 47x.
2. None came from the top 10% of companies by market cap in 2010. 57% came from the three smallest market-cap buckets. Median starting market cap was about ₹1,200 cr.
3. Starting valuation: median PE 14.2 vs the rest of the market at 18.4 (popular names carried ~30% premium). After 15 years the winners traded at a ~60% premium to the market.
4. Return source: ~15% from earnings growth plus ~11% from re-rating (probably per year; transcript unclear).
5. Low dilution: share count up only 14% over 15 years vs 35% for the rest of the market.
6. Pain: the median winner spent 39% of the 15 years in a drawdown of 20% or worse. All 62 had at least one full year in which a 5% savings account beat them. Only 6 of 62 compounded smoothly.
7. Stock 1 (name not in transcript; solar module/cell maker): FY26 revenue more than doubled, ROCE 38%, ROE >51%, capacity target 16.3 GW and 8.9 GW by FY28, net debt/equity -0.06.
8. Stock 2, CPCL: FY26 crude throughput 11.7 MMT at 112% utilisation, GRM $9.2/bbl (above Singapore benchmark), gross D/E 0.18, net debt < ₹1,000 cr, net debt/EBITDA 0.6x, working capital days 196 to 176.
9. Stock 3 (visa/passport services for 46 governments, 80+ countries, 490M+ applications; name not in transcript): FY26 OCF ₹903 cr, FY22-26 revenue CAGR 37% and EBITDA CAGR 66%. Risk: visa volumes follow travel cycles.
10. Stock 4 (pharma, 3,011 product registrations in 80+ countries plus 1,004 pending; name not in transcript): FY26 OCF ₹655 cr, debt-free; FY26 revenue +22%, EBITDA +69%, PAT +124%.

**B. Rules**
- **R6.1: Multibagger screen: small cap (start mcap ~₹1,200 cr; exclude top 10% by mcap) + PE below market (~14 vs 18) + low dilution (<~1%/yr share growth)**  
  Type: investing | Market: Indian stocks | Timeframe: 10-15 years  
  Entry: Buy when all three filters pass | Stop: number not given | Exit: number not given (hold through 20%+ drawdowns)  
  Conditions: Exclude top-10% mcap; dilution share-count growth <14% over 15 yr | Data needed: Historical mcap, PE, share count  
  Testable: yes | Claim: 57% of winners came from 3 smallest mcap buckets; winners had median PE 14.2 vs 18.4 | Clarity: high
- **R6.2: Expect and tolerate drawdowns: a winner spends ~39% of the time 20%+ below its peak and has at least one year below a 5% FD return**  
  Type: investing | Market: Indian stocks | Timeframe: 15 years  
  Entry: number not given | Stop: Do not use a tight stop on long-term multibagger candidates | Exit: number not given  
  Conditions: Behavioural / sizing rule | Data needed: Daily price history  
  Testable: yes | Claim: Median superhero: 39% of days in >=20% drawdown; 62/62 had a year below 5% savings | Clarity: high
- **R6.3: Quality filter on picks: net debt/equity <= 0.2, positive OCF, ROCE > 30% or revenue/EBITDA CAGR > 30%**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: Meets balance-sheet + growth filters | Stop: number not given | Exit: number not given  
  Conditions: Thresholds inferred from examples given, not stated as rules | Data needed: D/E, OCF, ROCE, CAGR  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Solar company (name not in transcript): capacity 16.3 GW and 8.9 GW by FY28 (check FY28 annual report).

**D. Comment**
The most data-driven video in this packet. The base-rate statistics (39% of time in drawdown, PE discount, low dilution) are excellent priors to test. Weakness: survivorship bias (the study starts from known winners), and the 15%+11% decomposition is unclear (CAGR or total?). The stock picks are sponsored-style showcases without a valuation.

---

### Video 7: How to Identify Multi-bagger Stocks in 2025 | Ep. 48 | Finance With Sharan | ZJX3IFFThvk
Useful: YES

**A. Key points**
1. SEBI study cited: 93% of F&O traders lost money over 3 years (~1 crore people, average loss ₹2 lakh). The top 4% of loss-makers lost ₹25 lakh on average.
2. Derivatives share: US F&O '65%' vs India '99%' (transcript may be wrong; likely F&O share of turnover).
3. Regulatory 'sin' stocks (ITC, cigarette excise ~70%) trade at 20-25x PE vs HUL/Tata Consumer at 60-70x, because of permanent regulatory risk.
4. Theme: alcohol premiumisation (popular to prestige brands); Indian single malts (Indri by Piccadily, Rampur).
5. IndiGo: 64% market share; operating efficiency (saves 10-15 min per flight; '10 min saved = 200 extra flights a year'; no hot food saves '₹400 cr a year' (claim)); stock 5x since IPO.
6. Value-chain mapping: find the supplier with 50-60% market share to all car makers (stock up 20x in 6-7 years). Electronics content in a car: 10% five years ago, 30% now, 60% by 2027 (forecast).
7. Vande Bharat trains: ~50 now, target 900 by 2029. Look for who makes the components.
8. Titan: the jewellery market was 90-95% family jewellers. Profit margin was ~1%; now ~₹4,000 cr profit; stock ~100x.
9. Position sizing: the portfolio should fit on one page (~20 lines). Minimum 3-4% per stock (1% does not move the needle). Maximum 10% per stock for retail.
10. No time for research → 100% mutual funds (MF returns ~15% over 30 years, claim).
11. Patience: Reliance gave ~0% for 8 years after 2003-07 (Sensex 5k to 21k). Accept 10-30% falls and years of no move while the thesis (topline) holds.
12. Maruti margin fell from 18% to 11% (even 8%) by missing the SUV shift. Watch product-mix and margin.
13. Peter Lynch: 28% CAGR for 20 years with ~100 stocks. Buffett: Apple was ~45% of the portfolio (concentration needs pro-level conviction).

**B. Rules**
- **R7.1: Position sizing: 15-25 stocks; min 3-4% per stock, max 10% per stock**  
  Type: investing | Market: Indian stocks | Timeframe: Long term  
  Entry: Initial position 3-4% of corpus | Stop: number not given | Exit: number not given  
  Conditions: Cap any single stock at 10% | Data needed: Portfolio weights  
  Testable: yes | Claim: number not given | Clarity: high
- **R7.2: Value-chain mapping: identify the dominant supplier (50-60% market share) to a growing end-industry (auto electronics, Vande Bharat)**  
  Type: investing | Market: Indian stocks | Timeframe: 3-7 years  
  Entry: Buy dominant supplier early in the theme | Stop: number not given | Exit: Exit if thesis (topline growth) breaks  
  Conditions: Market share >= 50%; end-market growth visible | Data needed: Market share data, industry targets  
  Testable: partly | Claim: Auto supplier up 20x in 6-7 years | Clarity: medium
- **R7.3: Regulated 'sin' stocks deserve a permanent PE discount (~20-25x vs 60-70x for FMCG peers); do not expect re-rating**  
  Type: investing | Market: Indian stocks | Timeframe: Long term  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Regulatory/tax risk sector | Data needed: PE history of ITC vs HUL  
  Testable: yes | Claim: number not given | Clarity: medium
- **R7.4: Margin watch: a sharp fall in operating margin (e.g. 18% to 11%) despite volume growth signals product-mix failure; review the thesis**  
  Type: investing | Market: Indian stocks | Timeframe: Quarterly/Annual  
  Entry: number not given | Stop: number not given | Exit: Review/exit on structural margin decline  
  Conditions: Volume up while margin down | Data needed: Margins, volumes  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Electronics share of car value: 60% by 2027 (now 30%).
- Vande Bharat trains: 900 by 2029 (now ~50) — govt target.

**D. Comment**
Good practical sizing numbers (3-4% min, 10% max, ~20 stocks) and a value-chain idea. The IndiGo figures ('200 flights', '₹400 cr') are unverified anecdotes. The 93% F&O loss statistic is a useful reality check before options trading.

---

### Video 8: Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS | Neeraj Bajpai | _Y_YPggw69Y
Useful: PARTLY

**A. Key points**
1. Book review of Fisher's 'Common Stocks and Uncommon Profits' (15 points + scuttlebutt method).
2. R&D test: ~10% of sales should come from products that were not available 3 years ago.
3. Margin should improve through efficiency (volume, cost, logistics), NOT through price hikes. Price-led margin gains are a bad long-term sign.
4. Labour/industrial relations and the cost of employee churn matter. Example: Motorola (highly unionised Chicago) vs Texas Instruments.
5. Check whether the company has cash for future growth without heavy equity dilution.
6. Example: after a strike ended (with insider buying during it), the stock rose 55-60% within 12 months. A 40-50% drop in a GOOD company is 'no problem' (buying opportunity).
7. Fisher avoids dividend stocks for growth. Dividend yield names suit people happy with 5-7% returns.
8. 'Don't quibble over eighths and quarters': do not miss a good stock to save a few paise on a limit order (e.g. a ₹21.50 bid).
9. Diversification: '20% in large companies, 8-10% in small companies, not more' (transcript may be wrong; likely max per-position sizes).
10. Do not buy just because the stock is near its 52-week or 5-year low.
11. High PE alone is not a buy or sell signal; do your own research.
12. Hosts' own view (not Fisher): avoid companies whose promoters appear on TV every 10-15 days.

**B. Rules**
- **R8.1: New-product test: >= ~10% of sales from products launched within the last 3 years**  
  Type: investing | Market: Global / Indian stocks | Timeframe: Annual  
  Entry: Pass filter | Stop: number not given | Exit: number not given  
  Conditions: Needs segment/product disclosure | Data needed: Product-wise revenue  
  Testable: partly | Claim: number not given | Clarity: medium
- **R8.2: Margin quality: margin expansion must come with flat/low price increases (volume + cost efficiency)**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Compare realisation growth vs margin growth | Data needed: Price realisation, volume, margins  
  Testable: partly | Claim: number not given | Clarity: medium
- **R8.3: Buy a quality company after a 40-50% fall caused by a temporary event (strike/product failure), especially with insider buying**  
  Type: investing | Market: Indian stocks | Timeframe: 12 months  
  Entry: After 40-50% drawdown + insider buying during temporary problem | Stop: number not given | Exit: Expected 55-60% rebound within 12 months  
  Conditions: Company must pass quality checklist | Data needed: Price, insider trades (SAST/PIT disclosures)  
  Testable: yes | Claim: Example stock rose 55-60% in 12 months after strike ended | Clarity: medium
- **R8.4: Do not use 52-week low or 5-year low as a buy reason**  
  Type: investing | Market: Indian stocks | Timeframe: Any  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Negative rule | Data needed: Price  
  Testable: yes | Claim: number not given | Clarity: high
- **R8.5: Avoid companies whose promoters appear on business TV every 10-15 days (hosts' heuristic)**  
  Type: investing | Market: Indian stocks | Timeframe: Any  
  Entry: number not given | Stop: number not given | Exit: Sell if held (host says)  
  Conditions: Frequency of media appearances | Data needed: Media appearance log  
  Testable: partly | Claim: Host can name 10 such underperformers | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
The 'insider buying during a temporary crisis' rule and the media-exposure red flag are testable and less common. The diversification numbers sound garbled; check them against the book. The gold comment is vague.

---

### Video 9: How to Identify Multibagger Stocks Early (Step-by-Step) | Ft. Nooresh Merani | MastersInOne | EP-71 | Vijay Thakkar | eIkgaYbROxw
Useful: YES

**A. Key points**
1. Beginners using technicals: equal weight. 5 positions × 20%, or a 20-stock portfolio at 5% each. Do not put ₹5 lakh of a ₹10 lakh portfolio into one breakout.
2. Claimed hit rate: ~40% in sideways cycles vs ~80% in good (bull) cycles. The cycle, not skill, drives the hit rate.
3. Sequence: cycle awareness first, then analysis, then execution. In a confirmed new up-cycle, push harder (even leverage); people wrongly stay at 60% cash.
4. Capitalise when right: e.g. 5% stop and 20% target, but in a good cycle let winners run to ~50%. One 50% winner covers ~10 stop-losses.
5. Use relative strength / ratio charts (stock ÷ index) to find outperformers early. A RS breakout can fail (e.g. 27 Feb breakout flipped next day).
6. A bull market often STARTS with a breakdown (false breakdown) of a long consolidation (e.g. 5 touch points). Then a breakout to new highs, consolidation, and a final move 3-4 months later.
7. History: 2007 strong year, then 2008 fell ~70%. Smallcap index Jan 2018 to Jan 2020: ~18-24 months bear; COVID fell 40%; year ended +25%. Smallcap index +65% in 1 year from the false breakdown point.
8. Recent: market rose ~11% in 3 weeks after the Sept 2024 top and correction.

**B. Rules**
- **R9.1: Equal-weight positions: N positions × (100/N)% (e.g. 20 × 5%)**  
  Type: positional | Market: Indian stocks | Timeframe: Any  
  Entry: Equal size each | Stop: number not given | Exit: number not given  
  Conditions: Beginners / pure technical traders | Data needed: Capital  
  Testable: yes | Claim: number not given | Clarity: high
- **R9.2: Swing/positional: 5% stop-loss; base target 20%; in a confirmed bull cycle trail to let winners reach ~50%**  
  Type: positional | Market: Indian stocks (mid/small caps) | Timeframe: Weeks-months  
  Entry: Breakout entry | Stop: 5% below entry | Exit: 20% target; extend toward 50% in good cycle  
  Conditions: Market cycle = bullish (index above rising MAs / Dow theory higher highs) | Data needed: Daily OHLC, index trend  
  Testable: yes | Claim: One 50% winner offsets ~10 stop-losses; hit rate 80% in good cycles vs 40% sideways | Clarity: medium
- **R9.3: Relative-strength breakout: buy when stock/index ratio chart breaks out of its range**  
  Type: positional | Market: Indian stocks vs Nifty/Smallcap index | Timeframe: Daily/Weekly  
  Entry: Ratio-chart breakout | Stop: number not given | Exit: number not given  
  Conditions: Can fail in volatile markets | Data needed: Stock and index closes  
  Testable: yes | Claim: number not given | Clarity: medium
- **R9.4: False-breakdown reversal: index breaks below a multi-touch (e.g. 5 touches) support then quickly recovers = start of bull leg**  
  Type: positional | Market: Indian indices (Smallcap) | Timeframe: Weekly  
  Entry: Close back above broken support | Stop: number not given | Exit: number not given  
  Conditions: Prior long downtrend/consolidation | Data needed: Index weekly OHLC  
  Testable: partly | Claim: Smallcap index +65% in 1 year after such a point | Clarity: medium

**C. Forecasts to track**
- None dated.

**D. Comment**
The hit-rate dependence on the cycle (40% vs 80%) is a useful claim to test with any breakout system across regimes. The false-breakdown idea is interesting but defined loosely. Cycle detection is not given as an exact rule.

---

### Video 10: How to Find Undiscovered Multibagger Stocks | Mohnish Pabrai | Investment | The Financial Economics | egTssqEYhHE
Useful: PARTLY

**A. Key points**
1. You can find stocks at any PE you want (50, 3, 1, even 0.1) if you search widely. Cheapness exists globally.
2. Buffett: investing has no 'called strike'. You can wait for the perfect pitch without penalty.
3. Read short investment pitches (5 min each; e.g. idea-sharing sites) to quickly learn a business and why the market misprices it.
4. Example downside protection: '10% a year coming back as dividend' if the thesis fails.

**B. Rules**
- **R10.1: Downside-protected value: buy very low PE stocks where the dividend yield is ~10% so you are paid while waiting**  
  Type: investing | Market: Global | Timeframe: Years  
  Entry: Dividend yield ~10% + low PE | Stop: number not given | Exit: number not given  
  Conditions: Thesis-based | Data needed: PE, dividend yield  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Mostly philosophy (patience, wide search). The 10% dividend-yield cushion is the only concrete filter.

---

### Video 11: Multibagger Stocks Checklist: What to Look For Right Now | Abdul Rehman Najam | fst1PY4sby0
Useful: YES

**A. Key points**
1. Market context is Pakistan (PSX), not India. The market compounds at ~16-18% long term (claim).
2. Business must earn 25-30% a year on incremental capital (ROIC/ROE 25-30%) to compound heavily.
3. Market PE over ~20 years ranged around 7-8 (PSX).
4. Banks: high CASA (current account %), low cost-to-deposits (~3% vs 4.5% for weaker banks), low bad loans.
5. Cement: cost edge from coal, power and plant location. Pharma: MNCs with international portfolios have pricing power. Local generics: past track record likely repeats.
6. Entry: buy a good company when its PE is at or below the sector average (e.g. bank sector 8-9). Avoid when it is at 13-14 (30-40% above average).
7. Keep a pool of 30-35 multibagger-quality companies. Hold the top 7-8 that are cheapest vs fair value. Rotate: if one is 50% above its valuation and another with the same 30% ROIC is cheap, switch.
8. Do not trade 20% swings in long-term holdings (take profit at +20%, buy at -20% is discouraged).

**B. Rules**
- **R11.1: Quality filter: ROIC/ROE 25-30%+**  
  Type: investing | Market: Pakistan PSX (applicable to India) | Timeframe: Annual  
  Entry: ROIC >= 25% | Stop: number not given | Exit: number not given  
  Conditions: Sustained over years | Data needed: ROIC history  
  Testable: yes | Claim: Needed to beat 16-18% market CAGR | Clarity: high
- **R11.2: Entry: buy quality stock only when PE <= sector average PE; avoid when 30-40% above sector PE**  
  Type: investing | Market: PSX / India | Timeframe: Annual/quarterly  
  Entry: PE <= sector avg | Stop: number not given | Exit: number not given  
  Conditions: Sector avg example: banks 8-9 (PSX) | Data needed: Stock PE, sector median PE  
  Testable: yes | Claim: number not given | Clarity: high
- **R11.3: Rotation: from a 30-35 stock pool hold top 7-8 by discount to fair value; switch when a holding is >= 50% above fair value and an equal-ROIC peer is cheaper**  
  Type: investing | Market: PSX / India | Timeframe: Years  
  Entry: Top 7-8 by valuation gap | Stop: number not given | Exit: Sell when >= 50% above fair value and better alternative exists  
  Conditions: Same ROIC (~30%) for swap candidate | Data needed: Fair value model, ROIC  
  Testable: partly | Claim: number not given | Clarity: medium
- **R11.4: Banks: rank by high CASA %, low cost-to-deposits (~3%), low NPL**  
  Type: investing | Market: PSX / Indian banks | Timeframe: Annual  
  Entry: Top-ranked banks | Stop: number not given | Exit: number not given  
  Conditions: Thresholds partly given (3% vs 4.5% opex/deposits) | Data needed: CASA, opex/deposits, NPL  
  Testable: yes | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
A clear, testable buy-cheap-quality-and-rotate framework. Note the numbers are PSX numbers (PE 8-9, 16-18% CAGR), so Indian thresholds differ. The video ends with an SECP-registered service promo (excluded).

---

### Video 12: 10 Stocks to Buy Before Nifty Hits 30,000! | RangaOne Finance By Sanika | i7oeTIkYsDg
Useful: PARTLY

**A. Key points**
1. Forecast: Nifty to 30,000 in the next 12-18 months.
2. Says Nifty PE fell from 29 to 19 over ~3 years while earnings grew (transcript may be wrong; verify the actual Nifty PE).
3. By March 2026, DIIs owned ~19.24% of Indian equities vs FPIs ~16.13%.
4. Motilal Oswal: repeated resistance near ₹1,100, with two 45-50% corrections; now an all-time-high breakout. Claim: sustained ATH breakouts historically gave 20-30% rallies.
5. Prudent Corporate: accumulating near the support zone 2850 rather than after a breakout.
6. KPIT Tech: down ~70% from ATH; the speaker holds at a 20-30% loss.
7. US: Google ~30% below its 52-week high (~$3.5T company); Meta 18-20% below its 52-week high.
8. Short-term picks: 3-6 month holding with buy zone, target and SL (numbers not given; paid service, excluded).

**B. Rules**
- **R12.1: ATH breakout after a long consolidation with repeated rejection at the same resistance: buy on a sustained close above it**  
  Type: swing | Market: Indian stocks | Timeframe: Daily/Weekly  
  Entry: Sustained close above ATH resistance (e.g. ₹1,100 for Motilal) | Stop: number not given | Exit: 20-30% expected rally  
  Conditions: Prior multiple tests of resistance; 'sustained' not defined | Data needed: Daily OHLC, ATH  
  Testable: yes | Claim: Sustained ATH breakouts historically gave 20-30% rallies | Clarity: medium
- **R12.2: Accumulate quality stocks near a major support zone in stages, not after the breakout**  
  Type: positional | Market: Indian stocks | Timeframe: Weeks-months  
  Entry: Near support (e.g. 2850 Prudent) | Stop: number not given | Exit: number not given  
  Conditions: Staggered buying | Data needed: Price levels  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Nifty 30,000 within 12-18 months from the video date (check ~Jun 2027 - Dec 2027; video date not given).

**D. Comment**
The ATH breakout claim (20-30%) is testable. The rest is stock tips plus service promotion. 'Nifty PE 29 to 19' looks doubtful; verify it. No stops given in the video.

---

### Video 13: He Found 45+ Multibagger Stocks! Here's How He Finds Them Early | Kushal Lodha #392 | Kushal Lodha | itEUG_YX6oo
Useful: YES

**A. Key points**
1. Guest: Amitabh Batsar (Sadhan channel), micro/small cap investor. Claims 45+ multibaggers and 100% XIRR 2020-2024 (claim).
2. Scuttlebutt: call a customer or supplier for feedback. This is also 'proof of existence' for tiny companies.
3. Supplier credit as a quality signal: JSW gave a small company (Krishca) 15-day credit like it gives Hyundai. Ecosystem trust = working-capital support.
4. EPC companies: a sudden large order book / very big order is a RED FLAG (execution shortcuts, acquisitions, 'financial shenanigans'); example: Jal Jeevan Mission water EPC firms in UP/Kanpur.
5. R&D as % of sales failed as a screen (he bought a company with 6-7% R&D/sales and exited at a 10-15% loss). Verify R&D in the annual report and ask management what it is for.
6. High PE can be fine when earnings are compressed by R&D/capex (Zen Tech bought at 239x PE: R&D ₹15 cr on ₹60 cr revenue = 25%; usually ~10% at ₹100 cr revenue; needed ~₹40 cr cash to survive). PTC Industries bought at ~300x PE.
7. Requirement for a high-PE buy: enough cash/cash flow to survive the R&D phase; the product past proof of concept.
8. Yash Highvoltage (BSE SME): bought ₹150-160, now ~₹1,000; 96% repeat customers.
9. Optionality example: titanium products sell at ₹1,000-₹1,00,000/kg vs iron ~₹40/kg.

**B. Rules**
- **R13.1: High-PE growth buy: allowed if earnings are depressed by R&D/capex (R&D >= ~10% of revenue) AND cash covers survival needs**  
  Type: investing | Market: Indian small/micro caps | Timeframe: 2-5 years  
  Entry: PE high (100-300x) but cash >= survival need and product validated | Stop: number not given | Exit: number not given  
  Conditions: Check actual R&D in annual report; product beyond proof of concept | Data needed: R&D spend, cash, cash burn, revenue  
  Testable: partly | Claim: Zen Tech at 239x and PTC at ~300x became multibaggers | Clarity: medium
- **R13.2: EPC red flag: avoid EPC stocks right after a sudden very large order win / order-book jump**  
  Type: investing | Market: Indian EPC stocks | Timeframe: Quarterly  
  Entry: number not given | Stop: number not given | Exit: Exit/avoid  
  Conditions: Order book jump vs history (size not quantified) | Data needed: Order book, revenue  
  Testable: partly | Claim: number not given | Clarity: medium
- **R13.3: Do not screen by R&D/sales % alone**  
  Type: investing | Market: Indian stocks | Timeframe: Annual  
  Entry: number not given | Stop: number not given | Exit: number not given  
  Conditions: Negative rule | Data needed: R&D  
  Testable: yes | Claim: His R&D-screen pick lost 10-15% | Clarity: high
- **R13.4: Scuttlebutt: verify with at least one customer or supplier before buying a microcap**  
  Type: investing | Market: Indian microcaps | Timeframe: Pre-buy  
  Entry: After positive feedback | Stop: number not given | Exit: number not given  
  Conditions: Supplier credit terms are a positive signal | Data needed: Calls with customers/suppliers  
  Testable: no | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The contrarian EPC 'big order = red flag' and supplier-credit signals are unusual and useful. Weakness: the high-PE wins are survivorship examples. 100% XIRR is self-reported. The rules need quantification.

---

### Video 14: NSE Website Secrets: Identify the Best Stocks for Swing Trading! | Vikas Agrawal | jgDOhpr57x4
Useful: YES

**A. Key points**
1. Use NSE 'Most Active' list sorted BY VALUE (₹ turnover), not by volume.
2. Click each stock and check the delivery % (deliverable qty / traded qty). Want >60-70%. Reject low delivery (example 29%) as intraday churn.
3. Examples: 62.6% delivery (good); Asian Paints ~60%; Wipro ~62% while IT was rising.
4. PE should be around 20. If much higher in a bear market, avoid (bigger falls).
5. Put candidates on a watchlist. Check over the next 10-20 days whether they reappear 2-3 times in Most Active by value with high delivery %.

**B. Rules**
- **R14.1: Swing screen: NSE most-active-by-value stock with delivery % >= 60-70%, repeating 2-3 times within 10-20 sessions; PE ~20**  
  Type: swing | Market: Indian stocks (NSE cash) | Timeframe: Daily, 10-20 sessions  
  Entry: Buy after stock appears 2-3 times in top most-active-by-value with delivery >= 60% | Stop: number not given | Exit: number not given  
  Conditions: Reject delivery < ~30%; avoid PE >> 20 in bear market | Data needed: NSE bhavcopy + delivery data (sec_bhavdata_full), PE  
  Testable: yes | Claim: High delivery = real accumulation, likely to go up | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Fully testable with free NSE delivery data. Weakness: no entry trigger, stop or exit given. Delivery % is high for large caps and in block deals; normalise vs the stock's own 20-day average delivery %.

---

### Video 15: How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409 | Kushal Lodha | kpEWglWTgQw
Useful: YES

**A. Key points**
1. Broad screens only: market cap < $100M (or < $50M) and revenue > 0. No ROE > 50% or PE < 25 style filters. Look at everything (brute force).
2. Biggest microcap mistake: averaging down. Instead average UP: pay ~30% more after ~3 months once execution/management builds conviction.
3. Blow-up pattern: a 3% position becomes 15% at cost by averaging down; the fund ends with 4 losers.
4. Undervalued to overvalued: a 10 PE stock can go to 100-150 PE in 1-2 years. Priced for perfection, one earnings miss cuts it 50-60%. Second chance after a 50-70% drawdown.
5. Position sizing: start positions at 2-6% at cost (earlier 10-12%); fund has 15 positions. Speculative bet: 1% position for 20% chance of 1,000% in 12 months.
6. Hit rate: mid-to-high 50s %.
7. '99 and 1 rule' of winners: 90% return 0-100%, 9% return 100-1,000%, 1% return >1,000%.
8. Never sell 100% of a big winner. Sell e.g. 80%, keep a tail.
9. Resources: buy at cyclical lows; can make 1,000% in a year when the commodity turns. Bet on management (e.g. CEO owns 28%, hates dilution).
10. Target: 25% net CAGR now (earlier 60-70% with high turnover, 3-12 month holds; 102% turnover in first year).

**B. Rules**
- **R15.1: Universe screen: mcap < $100M (Indian equivalent ~₹800 cr; < $50M ~₹400 cr) and revenue > 0; no quality filters at screen stage**  
  Type: investing | Market: Global / Indian microcaps | Timeframe: Annual  
  Entry: Research every name passing screen | Stop: number not given | Exit: number not given  
  Conditions: Revenue > 0 | Data needed: Mcap, revenue  
  Testable: yes | Claim: number not given | Clarity: high
- **R15.2: Never average down in microcaps; average up ~30% higher after ~3 months of confirmed execution**  
  Type: investing | Market: Microcaps | Timeframe: Months  
  Entry: Add after +~30% price and confirmed execution | Stop: Thesis broken (no number) | Exit: number not given  
  Conditions: Do not let a 3% position grow to 15% at cost by adding to losers | Data needed: Price, results  
  Testable: partly | Claim: Averaging down is how funds blow up | Clarity: high
- **R15.3: Initial position 2-6% at cost; speculative lottery bets 1%; ~15 positions**  
  Type: investing | Market: Microcaps | Timeframe: Any  
  Entry: Size by risk-reward | Stop: number not given | Exit: number not given  
  Conditions: 1% for ~20% probability of 10x | Data needed: Capital  
  Testable: yes | Claim: number not given | Clarity: high
- **R15.4: Trim, don't exit winners: sell ~80% of a big winner, keep ~20% as a tail**  
  Type: investing | Market: Any | Timeframe: Years  
  Entry: number not given | Stop: number not given | Exit: Sell ~80%, hold remainder  
  Conditions: Only for multi-baggers | Data needed: Price  
  Testable: yes | Claim: Winner distribution 90/9/1 | Clarity: medium
- **R15.5: Commodity/resource stocks: buy only near cyclical lows**  
  Type: investing | Market: Global/Indian resources | Timeframe: Years  
  Entry: Commodity price at cyclical low | Stop: number not given | Exit: Sell into boom  
  Conditions: Management ownership high, low dilution | Data needed: Commodity price history  
  Testable: partly | Claim: Can make 1,000% in a year when cycle turns | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Rich, specific and unusual: average up not down, the 90/9/1 winner distribution, 2-6% initial sizes, and the trim-80% rule. Weakness: US microcap context; liquidity in Indian microcaps (SME, circuit limits) is worse.

---

### Video 16: Secret Framework to Find Hidden Microcap Multibagger Stocks | Shashank Udupa | oUc5NaCPbQQ
Useful: YES

**A. Key points**
1. 5,000+ listed companies in India; 4,000+ are microcaps. Practical universe: ~200-500 quality names with market cap ~₹100-3,000 cr.
2. Theme: turnarounds/restructuring = 'high convexity'. Loss-making to profit, or low ROE to 15-20% ROE, after 5-15 years of poor performance.
3. Uses 'fundamental patterns' (repeatable setups) like technical patterns. Top-down: 4 mental models (not all listed in transcript).
4. Red flag: falling guidance (revenue growth guidance 20-25%, then 15%, now 10-12%). B2B firms have customer concentration risk. One firm earns 98% of revenue outside India (geopolitical risk).
5. Monopoly under regulatory change: a power exchange with ~90% share (likely IEX; name unclear) may drop to 60-70% after market coupling but stay dominant. Valuation suggests limited downside.
6. Fallen-angel IPO: CarTrade listed ~₹1,600 (IPO at ~30x sales, 100% OFS), fell to ₹350 by March 2023 (−75%). Market cap ~₹1,800 cr with ~₹1,000 cr cash (>50-60% of mcap); core business growing 25-30% YoY.
7. Personal record: ~70% losers, 30% winners over 15 years (since 2010); works because winners are big and no leverage.

**B. Rules**
- **R16.1: Fallen-angel IPO: buy when stock is >= 70% below listing price, cash >= 50% of market cap, and core business growth >= 25%**  
  Type: investing | Market: Indian stocks (post-IPO) | Timeframe: 1-3 years  
  Entry: All three conditions met | Stop: number not given | Exit: number not given  
  Conditions: Original IPO overvalued (e.g. 30x sales, 100% OFS) | Data needed: Listing price, cash, mcap, segment growth  
  Testable: yes | Claim: CarTrade March 2023 example | Clarity: high
- **R16.2: Turnaround screen: ROE improving from low to >= 15-20% or loss-to-profit after 5+ years of underperformance**  
  Type: investing | Market: Indian small/micro caps (₹100-3,000 cr) | Timeframe: Annual  
  Entry: First evidence of profit/ROE turn | Stop: number not given | Exit: number not given  
  Conditions: Restructuring visible | Data needed: ROE history, PAT  
  Testable: yes | Claim: number not given | Clarity: medium
- **R16.3: Red flag: successive downgrades of revenue growth guidance (e.g. 20-25% to 15% to 10-12%)**  
  Type: investing | Market: Indian stocks | Timeframe: Quarterly  
  Entry: number not given | Stop: number not given | Exit: Avoid/exit  
  Conditions: Especially B2B with customer concentration | Data needed: Concall transcripts  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Power exchange (~90% share, likely IEX): share may fall to 60-70% after market coupling (no date).

**D. Comment**
The fallen-angel IPO with cash > 50% of mcap is specific and testable across Indian IPOs from 2021-22. The 70% loser rate is an honest base rate. The monopoly-share forecast is undated and the company is unnamed.

---

### Video 17: Warren Buffett & Charlie Munger: 100 Years of Financial Wisdom in 4 Hour | Aurinna | rEZukMdkQiA
Useful: PARTLY

**A. Key points**
1. Big opportunities come in panics (1974 low multiples; 2002 junk bonds; LTCM 1998). Courage matters more than IQ.
2. Default position: short-term instruments (cash/T-bills), not fixed 60/40 or 65/30 allocation. Deploy opportunistically.
3. Momentum (buy high, sell higher) is not a good long-term strategy.
4. Use filters to rule out most ideas; then decide in about 5 minutes.
5. Early career: stocks at 50% or less of intrinsic value were common. A diversified package of ~20 margin-of-safety stocks worked when knowledge of each was limited. Early returns ~50%/yr, ~37 points better than the Dow (claim).
6. Opportunity cost: if your best idea already beats 98% of others, skip the rest.
7. Derivatives: some Berkshire contracts run ~40 years. Margin and stop-loss cascades (1987 portfolio insurance) cause crashes.
8. Coke: ~30% of US liquid consumption (~18 of 64 oz/day). IPO 1919 at $40, fell >50% in the first year.

**B. Rules**
- **R17.1: Opportunistic allocation: hold short-term instruments by default; deploy into stocks/bonds during panics at very low multiples**  
  Type: macro | Market: Global / India | Timeframe: Years  
  Entry: Panic (e.g. crash, very low PE) | Stop: number not given | Exit: number not given  
  Conditions: Panic threshold not quantified | Data needed: Market PE, drawdown  
  Testable: partly | Claim: number not given | Clarity: low
- **R17.2: Graham-style basket: ~20 stocks each at <= 50% of intrinsic value**  
  Type: investing | Market: Any | Timeframe: Years  
  Entry: Price <= 50% of intrinsic value | Stop: number not given | Exit: Sell near intrinsic value (implied)  
  Conditions: Diversify when knowledge per stock is low | Data needed: Intrinsic value estimate  
  Testable: partly | Claim: Early partnership ~50%/yr, 37 pts over Dow | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Wisdom rather than rules. The 20-stock basket at <= 50% of value and 'cash as default' are the only concrete parts. Hard to backtest without an intrinsic-value model.

---

## 1. Top 10 most promising rules
1. [XB0x58os8PA] Multibagger base-rate screen: small cap (~₹1,200 cr), PE below market, low dilution — backed by a 62-stock study; easy to backtest on Indian data.
2. [jgDOhpr57x4] NSE most-active-by-value + delivery >= 60% repeating 2-3 times in 10-20 sessions — fully testable with free NSE bhavcopy data.
3. [RL8mTpVqgBs] Weekly 100 SMA + daily 200 SMA crossover buy — mechanical, needs only OHLC; add an exit and test.
4. [oUc5NaCPbQQ] Fallen-angel IPO (>=70% below listing, cash >= 50% mcap, core growth >= 25%) — specific, a natural experiment on 2021-22 IPOs.
5. [kpEWglWTgQw] Average up (~30% higher after ~3 months) and never average down; sizing 2-6% — strong risk rule, testable on any system.
6. [eIkgaYbROxw] 5% stop / 20% base target, extend to 50% in bull cycle — tests whether a regime filter lifts hit rate from 40% to 80%.
7. [Sw5NHOp0qxQ] EPS CAGR >= 20% + PEG < 2 (ideal 1.5-1.7) — clear growth-at-reasonable-price screen.
8. [fst1PY4sby0] ROIC >= 25% + buy only at or below sector PE, rotate when 50% over fair value — clean quality-value rule.
9. [i7oeTIkYsDg] ATH breakout after long consolidation → claimed 20-30% rally — easy event study.
10. [_Y_YPggw69Y] Quality stock down 40-50% on a temporary event + insider buying → claimed 55-60% rebound in 12 months — testable with SEBI insider data.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-01_03,RL8mTpVqgBs,"LONG TERM STRATEGY FOR 3X, 5X, 10X RETURNS",Weekly close above 100 SMA AND daily close crossing above 200 SMA = long-term buy,positional,Indian stocks (NSE cash),Weekly + Daily,Buy on daily close above 200 SMA while weekly close is above 100 SMA,number not given,number not given (still holding while above MAs implied),"SMA only (not EMA); signal must be fresh, not long after the cross","Weekly + daily OHLC, SMA100(W), SMA200(D)",yes,Gives 2x-10x long-term; CDSL doubled within 1 year; HAL 1366 to ~4000,medium
Packet_2026-12-01_03,RL8mTpVqgBs,"LONG TERM STRATEGY FOR 3X, 5X, 10X RETURNS",Avoid entering a stock that already ran far above its 200 DMA breakout price (chasing),positional,Indian stocks,Daily,Only near a fresh breakout,number not given,number not given,Distance from breakout price not quantified,"Daily OHLC, SMA200",partly,Late entry gives a bad exit,low
Packet_2026-12-01_03,Sw5NHOp0qxQ,"In 13 Minutes, I'll Show You Exactly How I Pick (Best) Stocks | Dipan Mehta | Paisasmart","Minimum 20% EPS CAGR (15% absolute floor), sustained year after year",investing,Indian stocks,Multi-year (3-5 yr history),Include only if EPS CAGR >= 20%,number not given,number not given,"Growth must be consistent each year, not one-off",EPS history 3-5+ years,yes,Needed to beat ~12-13% GDP growth,high
Packet_2026-12-01_03,Sw5NHOp0qxQ,"In 13 Minutes, I'll Show You Exactly How I Pick (Best) Stocks | Dipan Mehta | Paisasmart",PEG filter: buy if PE / EPS growth < 2 (ideal 1.5-1.7); reject if PEG > ~6,investing,Indian stocks,Annual,PEG < 2,number not given,number not given,Use when no cheap peer exists; growth = forward 2-3 yr growth backed by order book,"PE, forward EPS growth estimate, order book",yes,PEG < 2 = reasonably valued,high
Packet_2026-12-01_03,Sw5NHOp0qxQ,"In 13 Minutes, I'll Show You Exactly How I Pick (Best) Stocks | Dipan Mehta | Paisasmart",Relative PE vs best-in-class peer: a big PE gap (e.g. 30x vs leader at 80x) = cheap candidate,investing,Indian stocks,Annual,Stock PE far below sector leader PE,number not given,number not given,Similar business in same industry; size of gap not fixed,Peer PE table,partly,Large gap to leader = value,medium
Packet_2026-12-01_03,Sw5NHOp0qxQ,"In 13 Minutes, I'll Show You Exactly How I Pick (Best) Stocks | Dipan Mehta | Paisasmart",Accept guidance of 30-40% growth only if backed by order book or industry trend for the next 2-3 years,investing,Indian stocks,2-4 years,Order book / revenue covers guided growth,number not given,number not given,Order-book coverage ratio not specified,"Order book, revenue, guidance",partly,number not given,medium
Packet_2026-12-01_03,U2FJXMz_OrU,EP8 (Part 1) Business Principles (Owner's Manual) of Warren Buffett at Berkshire Hathaway,"Value conglomerates by segment (sum of parts), not by consolidated PE",investing,Global / Indian conglomerates,Annual,Sum-of-parts value > market cap,number not given,number not given,Diversified holding companies only,Segment financials,partly,number not given,medium
Packet_2026-12-01_03,U2FJXMz_OrU,EP8 (Part 1) Business Principles (Owner's Manual) of Warren Buffett at Berkshire Hathaway,"Retail stocks: judge inventory management (turns), margin and debt",investing,Global,Annual,number not given,number not given,number not given,Thresholds not given,"Inventory turns, margins, D/E",partly,number not given,low
Packet_2026-12-01_03,UcjXxEcQevE,The Easiest Way to Find Multibagger Stocks | Mohnish Pabrai | Stocks | Investment,Barbell allocation: keep 90% in a quality default holding; put 10% in a single stock only at extreme cheapness (~3x trailing PE),investing,Global / Indian stocks,Years,Trailing PE ~3 (very low),number not given,number not given,Only when you are 'convinced it is very cheap'; 17x PE does not qualify,"Trailing EPS, price",partly,Very low PE = margin of safety,medium
Packet_2026-12-01_03,UcjXxEcQevE,The Easiest Way to Find Multibagger Stocks | Mohnish Pabrai | Stocks | Investment,Prefer zero-debt companies,investing,Any,Annual,Debt = 0,number not given,number not given,Qualitative,Balance sheet,yes,Survives long term,medium
Packet_2026-12-01_03,WuFlkRZlBLI,Multibagger Stocks पहचानने का सही तरीका | Vijay Kedia Strategy | Wealth Bearers,High promoter holding + low/no debt,investing,Indian stocks,Annual,number not given,number not given,number not given,Promoter % threshold and D/E threshold not given,"Shareholding pattern, D/E",partly,Stocks meeting all 5 points become multibaggers,low
Packet_2026-12-01_03,XB0x58os8PA,5 Stocks that could be the Next Multibaggers? | How to find these?,"Multibagger screen: small cap (start mcap ~₹1,200 cr; exclude top 10% by mcap) + PE below market (~14 vs 18) + low dilution (<~1%/yr share growth)",investing,Indian stocks,10-15 years,Buy when all three filters pass,number not given,number not given (hold through 20%+ drawdowns),Exclude top-10% mcap; dilution share-count growth <14% over 15 yr,"Historical mcap, PE, share count",yes,57% of winners came from 3 smallest mcap buckets; winners had median PE 14.2 vs 18.4,high
Packet_2026-12-01_03,XB0x58os8PA,5 Stocks that could be the Next Multibaggers? | How to find these?,Expect and tolerate drawdowns: a winner spends ~39% of the time 20%+ below its peak and has at least one year below a 5% FD return,investing,Indian stocks,15 years,number not given,Do not use a tight stop on long-term multibagger candidates,number not given,Behavioural / sizing rule,Daily price history,yes,Median superhero: 39% of days in >=20% drawdown; 62/62 had a year below 5% savings,high
Packet_2026-12-01_03,XB0x58os8PA,5 Stocks that could be the Next Multibaggers? | How to find these?,"Quality filter on picks: net debt/equity <= 0.2, positive OCF, ROCE > 30% or revenue/EBITDA CAGR > 30%",investing,Indian stocks,Annual,Meets balance-sheet + growth filters,number not given,number not given,"Thresholds inferred from examples given, not stated as rules","D/E, OCF, ROCE, CAGR",partly,number not given,medium
Packet_2026-12-01_03,ZJX3IFFThvk,How to Identify Multi-bagger Stocks in 2025 | Ep. 48,"Position sizing: 15-25 stocks; min 3-4% per stock, max 10% per stock",investing,Indian stocks,Long term,Initial position 3-4% of corpus,number not given,number not given,Cap any single stock at 10%,Portfolio weights,yes,number not given,high
Packet_2026-12-01_03,ZJX3IFFThvk,How to Identify Multi-bagger Stocks in 2025 | Ep. 48,"Value-chain mapping: identify the dominant supplier (50-60% market share) to a growing end-industry (auto electronics, Vande Bharat)",investing,Indian stocks,3-7 years,Buy dominant supplier early in the theme,number not given,Exit if thesis (topline growth) breaks,Market share >= 50%; end-market growth visible,"Market share data, industry targets",partly,Auto supplier up 20x in 6-7 years,medium
Packet_2026-12-01_03,ZJX3IFFThvk,How to Identify Multi-bagger Stocks in 2025 | Ep. 48,Regulated 'sin' stocks deserve a permanent PE discount (~20-25x vs 60-70x for FMCG peers); do not expect re-rating,investing,Indian stocks,Long term,number not given,number not given,number not given,Regulatory/tax risk sector,PE history of ITC vs HUL,yes,number not given,medium
Packet_2026-12-01_03,ZJX3IFFThvk,How to Identify Multi-bagger Stocks in 2025 | Ep. 48,Margin watch: a sharp fall in operating margin (e.g. 18% to 11%) despite volume growth signals product-mix failure; review the thesis,investing,Indian stocks,Quarterly/Annual,number not given,number not given,Review/exit on structural margin decline,Volume up while margin down,"Margins, volumes",partly,number not given,medium
Packet_2026-12-01_03,_Y_YPggw69Y,Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS,New-product test: >= ~10% of sales from products launched within the last 3 years,investing,Global / Indian stocks,Annual,Pass filter,number not given,number not given,Needs segment/product disclosure,Product-wise revenue,partly,number not given,medium
Packet_2026-12-01_03,_Y_YPggw69Y,Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS,Margin quality: margin expansion must come with flat/low price increases (volume + cost efficiency),investing,Indian stocks,Annual,number not given,number not given,number not given,Compare realisation growth vs margin growth,"Price realisation, volume, margins",partly,number not given,medium
Packet_2026-12-01_03,_Y_YPggw69Y,Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS,"Buy a quality company after a 40-50% fall caused by a temporary event (strike/product failure), especially with insider buying",investing,Indian stocks,12 months,After 40-50% drawdown + insider buying during temporary problem,number not given,Expected 55-60% rebound within 12 months,Company must pass quality checklist,"Price, insider trades (SAST/PIT disclosures)",yes,Example stock rose 55-60% in 12 months after strike ended,medium
Packet_2026-12-01_03,_Y_YPggw69Y,Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS,Do not use 52-week low or 5-year low as a buy reason,investing,Indian stocks,Any,number not given,number not given,number not given,Negative rule,Price,yes,number not given,high
Packet_2026-12-01_03,_Y_YPggw69Y,Philip Fisher's 15 Rules to Pick Multibagger Stocks | Warren Buffett's Favorite Investing Book | TNS,Avoid companies whose promoters appear on business TV every 10-15 days (hosts' heuristic),investing,Indian stocks,Any,number not given,number not given,Sell if held (host says),Frequency of media appearances,Media appearance log,partly,Host can name 10 such underperformers,low
Packet_2026-12-01_03,eIkgaYbROxw,How to Identify Multibagger Stocks Early (Step-by-Step) | Ft. Nooresh Merani | MastersInOne | EP-71,Equal-weight positions: N positions × (100/N)% (e.g. 20 × 5%),positional,Indian stocks,Any,Equal size each,number not given,number not given,Beginners / pure technical traders,Capital,yes,number not given,high
Packet_2026-12-01_03,eIkgaYbROxw,How to Identify Multibagger Stocks Early (Step-by-Step) | Ft. Nooresh Merani | MastersInOne | EP-71,Swing/positional: 5% stop-loss; base target 20%; in a confirmed bull cycle trail to let winners reach ~50%,positional,Indian stocks (mid/small caps),Weeks-months,Breakout entry,5% below entry,20% target; extend toward 50% in good cycle,Market cycle = bullish (index above rising MAs / Dow theory higher highs),"Daily OHLC, index trend",yes,One 50% winner offsets ~10 stop-losses; hit rate 80% in good cycles vs 40% sideways,medium
Packet_2026-12-01_03,eIkgaYbROxw,How to Identify Multibagger Stocks Early (Step-by-Step) | Ft. Nooresh Merani | MastersInOne | EP-71,Relative-strength breakout: buy when stock/index ratio chart breaks out of its range,positional,Indian stocks vs Nifty/Smallcap index,Daily/Weekly,Ratio-chart breakout,number not given,number not given,Can fail in volatile markets,Stock and index closes,yes,number not given,medium
Packet_2026-12-01_03,eIkgaYbROxw,How to Identify Multibagger Stocks Early (Step-by-Step) | Ft. Nooresh Merani | MastersInOne | EP-71,False-breakdown reversal: index breaks below a multi-touch (e.g. 5 touches) support then quickly recovers = start of bull leg,positional,Indian indices (Smallcap),Weekly,Close back above broken support,number not given,number not given,Prior long downtrend/consolidation,Index weekly OHLC,partly,Smallcap index +65% in 1 year after such a point,medium
Packet_2026-12-01_03,egTssqEYhHE,How to Find Undiscovered Multibagger Stocks | Mohnish Pabrai | Investment,Downside-protected value: buy very low PE stocks where the dividend yield is ~10% so you are paid while waiting,investing,Global,Years,Dividend yield ~10% + low PE,number not given,number not given,Thesis-based,"PE, dividend yield",partly,number not given,low
Packet_2026-12-01_03,fst1PY4sby0,Multibagger Stocks Checklist: What to Look For Right Now,Quality filter: ROIC/ROE 25-30%+,investing,Pakistan PSX (applicable to India),Annual,ROIC >= 25%,number not given,number not given,Sustained over years,ROIC history,yes,Needed to beat 16-18% market CAGR,high
Packet_2026-12-01_03,fst1PY4sby0,Multibagger Stocks Checklist: What to Look For Right Now,Entry: buy quality stock only when PE <= sector average PE; avoid when 30-40% above sector PE,investing,PSX / India,Annual/quarterly,PE <= sector avg,number not given,number not given,Sector avg example: banks 8-9 (PSX),"Stock PE, sector median PE",yes,number not given,high
Packet_2026-12-01_03,fst1PY4sby0,Multibagger Stocks Checklist: What to Look For Right Now,Rotation: from a 30-35 stock pool hold top 7-8 by discount to fair value; switch when a holding is >= 50% above fair value and an equal-ROIC peer is cheaper,investing,PSX / India,Years,Top 7-8 by valuation gap,number not given,Sell when >= 50% above fair value and better alternative exists,Same ROIC (~30%) for swap candidate,"Fair value model, ROIC",partly,number not given,medium
Packet_2026-12-01_03,fst1PY4sby0,Multibagger Stocks Checklist: What to Look For Right Now,"Banks: rank by high CASA %, low cost-to-deposits (~3%), low NPL",investing,PSX / Indian banks,Annual,Top-ranked banks,number not given,number not given,Thresholds partly given (3% vs 4.5% opex/deposits),"CASA, opex/deposits, NPL",yes,number not given,medium
Packet_2026-12-01_03,i7oeTIkYsDg,"10 Stocks to Buy Before Nifty Hits 30,000!",ATH breakout after a long consolidation with repeated rejection at the same resistance: buy on a sustained close above it,swing,Indian stocks,Daily/Weekly,"Sustained close above ATH resistance (e.g. ₹1,100 for Motilal)",number not given,20-30% expected rally,Prior multiple tests of resistance; 'sustained' not defined,"Daily OHLC, ATH",yes,Sustained ATH breakouts historically gave 20-30% rallies,medium
Packet_2026-12-01_03,i7oeTIkYsDg,"10 Stocks to Buy Before Nifty Hits 30,000!","Accumulate quality stocks near a major support zone in stages, not after the breakout",positional,Indian stocks,Weeks-months,Near support (e.g. 2850 Prudent),number not given,number not given,Staggered buying,Price levels,partly,number not given,low
Packet_2026-12-01_03,itEUG_YX6oo,He Found 45+ Multibagger Stocks! Here's How He Finds Them Early | Kushal Lodha #392,High-PE growth buy: allowed if earnings are depressed by R&D/capex (R&D >= ~10% of revenue) AND cash covers survival needs,investing,Indian small/micro caps,2-5 years,PE high (100-300x) but cash >= survival need and product validated,number not given,number not given,Check actual R&D in annual report; product beyond proof of concept,"R&D spend, cash, cash burn, revenue",partly,Zen Tech at 239x and PTC at ~300x became multibaggers,medium
Packet_2026-12-01_03,itEUG_YX6oo,He Found 45+ Multibagger Stocks! Here's How He Finds Them Early | Kushal Lodha #392,EPC red flag: avoid EPC stocks right after a sudden very large order win / order-book jump,investing,Indian EPC stocks,Quarterly,number not given,number not given,Exit/avoid,Order book jump vs history (size not quantified),"Order book, revenue",partly,number not given,medium
Packet_2026-12-01_03,itEUG_YX6oo,He Found 45+ Multibagger Stocks! Here's How He Finds Them Early | Kushal Lodha #392,Do not screen by R&D/sales % alone,investing,Indian stocks,Annual,number not given,number not given,number not given,Negative rule,R&D,yes,His R&D-screen pick lost 10-15%,high
Packet_2026-12-01_03,itEUG_YX6oo,He Found 45+ Multibagger Stocks! Here's How He Finds Them Early | Kushal Lodha #392,Scuttlebutt: verify with at least one customer or supplier before buying a microcap,investing,Indian microcaps,Pre-buy,After positive feedback,number not given,number not given,Supplier credit terms are a positive signal,Calls with customers/suppliers,no,number not given,medium
Packet_2026-12-01_03,jgDOhpr57x4,NSE Website Secrets: Identify the Best Stocks for Swing Trading!,"Swing screen: NSE most-active-by-value stock with delivery % >= 60-70%, repeating 2-3 times within 10-20 sessions; PE ~20",swing,Indian stocks (NSE cash),"Daily, 10-20 sessions",Buy after stock appears 2-3 times in top most-active-by-value with delivery >= 60%,number not given,number not given,Reject delivery < ~30%; avoid PE >> 20 in bear market,"NSE bhavcopy + delivery data (sec_bhavdata_full), PE",yes,"High delivery = real accumulation, likely to go up",high
Packet_2026-12-01_03,kpEWglWTgQw,"How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409",Universe screen: mcap < $100M (Indian equivalent ~₹800 cr; < $50M ~₹400 cr) and revenue > 0; no quality filters at screen stage,investing,Global / Indian microcaps,Annual,Research every name passing screen,number not given,number not given,Revenue > 0,"Mcap, revenue",yes,number not given,high
Packet_2026-12-01_03,kpEWglWTgQw,"How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409",Never average down in microcaps; average up ~30% higher after ~3 months of confirmed execution,investing,Microcaps,Months,Add after +~30% price and confirmed execution,Thesis broken (no number),number not given,Do not let a 3% position grow to 15% at cost by adding to losers,"Price, results",partly,Averaging down is how funds blow up,high
Packet_2026-12-01_03,kpEWglWTgQw,"How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409",Initial position 2-6% at cost; speculative lottery bets 1%; ~15 positions,investing,Microcaps,Any,Size by risk-reward,number not given,number not given,1% for ~20% probability of 10x,Capital,yes,number not given,high
Packet_2026-12-01_03,kpEWglWTgQw,"How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409","Trim, don't exit winners: sell ~80% of a big winner, keep ~20% as a tail",investing,Any,Years,number not given,number not given,"Sell ~80%, hold remainder",Only for multi-baggers,Price,yes,Winner distribution 90/9/1,medium
Packet_2026-12-01_03,kpEWglWTgQw,"How to Find, Buy, Hold & Sell Multibagger Stocks | Ian Cassel Masterclass | Kushal Lodha #409",Commodity/resource stocks: buy only near cyclical lows,investing,Global/Indian resources,Years,Commodity price at cyclical low,number not given,Sell into boom,"Management ownership high, low dilution",Commodity price history,partly,"Can make 1,000% in a year when cycle turns",medium
Packet_2026-12-01_03,oUc5NaCPbQQ,Secret Framework to Find Hidden Microcap Multibagger Stocks,"Fallen-angel IPO: buy when stock is >= 70% below listing price, cash >= 50% of market cap, and core business growth >= 25%",investing,Indian stocks (post-IPO),1-3 years,All three conditions met,number not given,number not given,"Original IPO overvalued (e.g. 30x sales, 100% OFS)","Listing price, cash, mcap, segment growth",yes,CarTrade March 2023 example,high
Packet_2026-12-01_03,oUc5NaCPbQQ,Secret Framework to Find Hidden Microcap Multibagger Stocks,Turnaround screen: ROE improving from low to >= 15-20% or loss-to-profit after 5+ years of underperformance,investing,"Indian small/micro caps (₹100-3,000 cr)",Annual,First evidence of profit/ROE turn,number not given,number not given,Restructuring visible,"ROE history, PAT",yes,number not given,medium
Packet_2026-12-01_03,oUc5NaCPbQQ,Secret Framework to Find Hidden Microcap Multibagger Stocks,Red flag: successive downgrades of revenue growth guidance (e.g. 20-25% to 15% to 10-12%),investing,Indian stocks,Quarterly,number not given,number not given,Avoid/exit,Especially B2B with customer concentration,Concall transcripts,partly,number not given,medium
Packet_2026-12-01_03,rEZukMdkQiA,Warren Buffett & Charlie Munger: 100 Years of Financial Wisdom in 4 Hour,Opportunistic allocation: hold short-term instruments by default; deploy into stocks/bonds during panics at very low multiples,macro,Global / India,Years,"Panic (e.g. crash, very low PE)",number not given,number not given,Panic threshold not quantified,"Market PE, drawdown",partly,number not given,low
Packet_2026-12-01_03,rEZukMdkQiA,Warren Buffett & Charlie Munger: 100 Years of Financial Wisdom in 4 Hour,Graham-style basket: ~20 stocks each at <= 50% of intrinsic value,investing,Any,Years,Price <= 50% of intrinsic value,number not given,Sell near intrinsic value (implied),Diversify when knowledge per stock is low,Intrinsic value estimate,partly,"Early partnership ~50%/yr, 37 pts over Dow",medium
```

ALL VIDEOS DONE: 17
