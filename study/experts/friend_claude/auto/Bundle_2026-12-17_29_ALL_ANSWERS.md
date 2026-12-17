# Packet_2026-12-12_10 — answer

Notes: every source here is a filtered transcript or article extract, so some context is missing. "Number not given" means the source gave none. Items marked "analyst test" or "analyst-derived" are added to make a rule testable and are not the speaker's. Claims are unverified unless stated.

### Video 1: Mark Minervini: SEPA and Risk First | Trading Lives Ep 23 | Trading Right EN | 1RRmstfgRcA

Useful: YES

**A. Key points**

1. SEPA checks five things together: trend, fundamentals, catalyst, entry point, exit point.
2. Trend filter: price above the 150-day and 200-day MA, and 150-day above 200-day.
3. Price at least 30% above the 52-week low and within 25% of the 52-week high.
4. VCP: each pullback is shallower than the one before and volume dries up. The buy is the break above the earlier high with volume swelling.
5. Warning given: the template works in bull markets and can fail repeatedly in bear or choppy markets. Pattern reading is subjective.

**B. Rules**

**Rule 1.1: Trend Template filter (30%-above-low version)**
- Type: swing / positional
- Market: stocks (US origin; test on NSE)
- Timeframe: daily
- Entry: Filter only: close > 150DMA, close > 200DMA, 150DMA > 200DMA, close >= 1.30 x 52-week low, close >= 0.75 x 52-week high
- Stop: number not given
- Exit: number not given (analyst test: drop the stock when any condition fails)
- Conditions: Use in a bull market only; the source gives no exact market filter
- Data needed: Daily OHLC, 52-week high/low, index series
- Testable: yes
- Claim: Works well in bull markets, may fail again and again in bear/choppy ones
- Clarity: high

**Rule 1.2: VCP breakout**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Buy the break above the earlier high after 2+ successively shallower pullbacks, with volume rising
- Stop: number not given
- Exit: number not given
- Conditions: Stock already passes the Trend Template; volume contracts during the pullbacks; breakout volume threshold: number not given
- Data needed: Daily OHLCV, swing-high/low detection
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

New: states openly that the edge depends on the market regime, which most VCP videos skip.  
Weakness: the MA conditions overlap heavily, so they are not independent confirmations. No stop, exit or volume number.

### Video 2: ZOMATO vs ASIAN PAINTS Valuation | Lessons from Rakesh Jhunjhunwala Ji | Vikas Agrawal | IrfTBVVqLxE

Useful: YES

**A. Key points**

1. Jhunjhunwala's yardstick as reported: a market cap of ₹1,00,000 cr needs about ₹3,000 cr of yearly cash, i.e. 33.3x.
2. The presenter turns it into a band: fair market cap = yearly cash flow x 30 to x 35. Above the band = expensive, wait. Inside = fair. Below = cheap.
3. Cash flow must be consistent year after year. Cyclicals (auto, tyres) swing, so the multiple misleads there.
4. Asian Paints: market cap ~₹2,14,000 cr, cash flow ~₹6,100 cr (Mar 2024), band ~₹1,83,000–2,13,000 cr.
5. Zomato: market cap ~₹2,08,000 cr, cash flow ₹646 cr, needs ~₹6,000 cr, so about 10x overpriced on this test. Share price then ₹216.
6. Tata Motors: market cap ~₹2,50,000 cr, needs ~₹7,500 cr, had ~₹67,000 cr, but the presenter discounts it as cyclical.
7. MRF: market cap ~₹46,000 cr (once heard as 4,600; transcript may be wrong), cash flow ~₹3,300 cr, share price ~₹1,09,000. A high share price does not mean an expensive company; compare market cap.
8. Zomato's IPO price is heard as ₹776 (transcript may be wrong; the public IPO price was ₹76). '₹46 cr' in one line is most likely the same ₹646 cr.

**B. Rules**

**Rule 2.1: Cash-flow valuation band 30–35x**
- Type: investing
- Market: Indian stocks (non-financial)
- Timeframe: yearly
- Entry: Buy zone when market cap < 30 x yearly cash flow; fair at 30–35x
- Stop: number not given
- Exit: Avoid, or wait, when market cap > 35 x cash flow (the source gives no sell rule)
- Conditions: Cash flow consistent and rising over several years (number of years not given); not cyclical (auto, tyre)
- Data needed: Yearly cash flow from operations, market cap (screener.in)
- Testable: yes
- Claim: ₹3,000 cr of cash justifies ₹1 lakh cr of market cap (attributed to Rakesh Jhunjhunwala)
- Clarity: high

**Rule 2.2: Cyclical exclusion for cash-flow valuation**
- Type: investing
- Market: auto, tyre and other cyclicals
- Timeframe: yearly
- Entry: Do not buy on the 30–35x test alone when cash flow rises and falls with the cycle
- Stop: number not given
- Exit: number not given
- Conditions: Analyst test version: flag as cyclical when cash flow fell year-on-year by >30% in 2 of the last 10 years
- Data needed: 10 years of cash-flow data
- Testable: partly
- Claim: Tata Motors and MRF look cheap on the multiple but are cyclical
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Unusual: one simple, fully testable number (a 3% cash yield) instead of PE.  
Weakness: screener.in shows operating cash flow, before capex. Free cash flow is the fairer input. Zomato, a growing company, will always fail the test.  
Unsuitable for banks/NBFCs; one year of data (Mar 2024) is too thin. The figures are old, so recompute before use.

### Video 3: 🆕 Mark Minervini's Trend Template | Christopher Uhl - OVTLYR | KueHQxyvHcA

Useful: YES

**A. Key points**

1. 1) Price above the 150-day and 200-day simple MA. 2) 150-day above 200-day. 3) 200-day rising for at least 1 month; 4–5 months preferred.
2. 4) 50-day above both the 150-day and the 200-day. 5) Price at least 25% above the 52-week low. 6) Price within 25% of the 52-week high.
3. 8) Price above the 50-day as the stock comes out of a base. The seventh condition is missing from the filtered text (in the book it is the relative-strength ranking).
4. Worked example: 60% above the 52-week low, 13% below the high, yet it fails because price is under the 50-day.

**B. Rules**

**Rule 3.1: Trend Template, full version**
- Type: swing / positional
- Market: stocks
- Timeframe: daily
- Entry: Filter: close > 50, 150 and 200SMA; 50SMA > 150SMA > 200SMA; 200SMA higher than 1 month ago (preferably 4–5 months); close >= 1.25 x 52-week low; close >= 0.75 x 52-week high
- Stop: number not given
- Exit: number not given (analyst test: remove when close < 50SMA)
- Conditions: All conditions true together; relative-strength condition missing from the text
- Data needed: Daily OHLC, 52-week high/low
- Testable: yes
- Claim: No statistic given
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Cleanest version of the template in this packet, with a useful near-miss example.  
Conflict: this video uses 25% above the low, Video 1 uses 30%. Test both; the difference is probably small.  
It is a filter, not a trade: no entry trigger, stop or exit.

### Video 4: How to Find Winning Stocks with US Investing Champion Mark Minervini | Richard Moglen | WF_k4xwiduY

Useful: PARTLY

**A. Key points**

1. Minervini separates his method from O'Neil's: O'Neil's charts are weekly and suit longer-term holding, his own aim at precise low-risk entry points.
2. When trading from the chart, look for very high relative strength, 'high alpha' names.
3. The FDA approval process is mentioned as something to look at, apparently for drug stocks. Context is cut.

**B. Rules**

**Rule 4.1: High relative-strength shortlist**
- Type: swing
- Market: US stocks
- Timeframe: daily / weekly
- Entry: Shortlist only stocks with very high relative strength; number not given (analyst test: top 10% by 6-month return)
- Stop: number not given
- Exit: number not given
- Conditions: Applies when trading from the chart rather than from fundamentals
- Data needed: Daily prices of the full universe, including delisted stocks
- Testable: partly
- Claim: No statistic given
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Only a few lines survived the filter, so little can be concluded. Nothing here that Videos 1, 3 and 21 do not cover better.

### Video 5: VCP Pattern से Momentum Trading कैसे करें | Hindi में Mark Minervini Strategy | Trading Chanakya | XAm1n5hVYrw

Useful: YES

**A. Key points**

1. Stock no more than 20–25% below its all-time high (said first) or 52-week high (said later). Preferred zone: 10–20% below. Example: high ₹1,000, not below ₹750. Reason: fewer trapped buyers.
2. Price above the 200MA, with the 200MA turning up (example: price had been above it for 2 months).
3. 50MA above 200MA, sloping clearly up, with the gap between them widening.
4. Price above both the 20MA and the 10MA. The 10MA is the presenter's own addition.
5. Close under the 10MA = alert. Under the 20MA = exit.
6. Entry: an inside bar (one or more small candles inside a long 'mother' candle), ideally near the 10MA. Buy the break of the high, stop under the low; typical stop 3–5%. Skip when the mother candle is too large.
7. Volume should rise on advances and dry up in the correction.
8. Management: sell half at +10% (range given 10–15%), move the stop on the rest to entry, and trail with the 10MA or 20MA, whichever the stock respects.
9. Average loss ~4–5%; minimum reward about double (4% risk, 8% reward). Hit rate rarely above 40–50%.
10. Loss on one trade at most 1–1.5% of capital. Avoid stocks that jump 4–5% up and down suddenly.
11. Claims: in strong markets such stocks move 5–10–15% in 1–2 days. Example: entry 10,000, exit 16,000–17,000.

**B. Rules**

**Rule 5.1: Momentum stock filter 10/20/50/200 MA**
- Type: swing
- Market: Indian stocks
- Timeframe: daily
- Entry: Filter: close > 10, 20 and 200MA; 50MA > 200MA; 50MA and 200MA rising; close >= 0.75–0.80 x 52-week high (best zone 10–20% below the high)
- Stop: number not given
- Exit: Alert when close < 10MA; exit when close < 20MA
- Conditions: Gap between 50MA and 200MA widening; avoid stocks with sudden 4–5% swings
- Data needed: Daily OHLC
- Testable: yes
- Claim: Strong momentum stocks stay above the 10MA and 20MA
- Clarity: high

**Rule 5.2: Inside-bar breakout in a strong trend**
- Type: swing
- Market: Indian stocks
- Timeframe: daily
- Entry: Buy the break of the mother candle's high after 1 or more (example 3–4) candles stay inside it
- Stop: Below the mother candle's low; usually 3–5%; skip if the mother candle is very large (analyst test: skip if > 5%)
- Exit: Half at +10% (10–15%), rest per the trail rule
- Conditions: Passes the momentum filter; near the 10MA preferred, not compulsory; volume dry in the correction
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Hit rate 40–50%, average loss 4–5%
- Clarity: high

**Rule 5.3: Half at +10%, breakeven, then MA trail**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Applies after any entry
- Stop: Original stop; after the first sale move the rest to the entry price
- Exit: Sell 50% at +10%; sell the rest on a close below the 10MA, or the 20MA if the stock has been respecting the 20MA
- Conditions: Choose the MA from past pullbacks before entry, not afterwards
- Data needed: Daily OHLC
- Testable: yes
- Claim: Example: entry 10,000, exit 16,000–17,000, total return 25–30%
- Clarity: high

**Rule 5.4: Risk cap 1–1.5% per trade**
- Type: other (position size)
- Market: stocks
- Timeframe: any
- Entry: Quantity = (1 to 1.5% of capital) / (entry - stop)
- Stop: As per setup
- Exit: As per setup
- Conditions: Do not over-diversify (number of positions not given)
- Data needed: Account size, entry, stop
- Testable: yes
- Claim: No statistic given
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Most complete ruleset in the packet: filter, trigger, stop, partial and trail are all codable. The inside bar is the presenter's trigger, not a true VCP.  
Arithmetic does not match: half at +10% and half at +60–70% gives about 35–40%, not 25–30%. He also quotes 50% for the second half.  
Choosing the 10MA or 20MA by 'behaviour' invites hindsight. He also admits one example broke both ways and hit the stop.

### Video 6: 334% Return in 1 Year | Interview with US Investing Champion Mark Minervini. | Richard Moglen | YW9neZJzYIE

Useful: YES

**A. Key points**

1. Loss-cap study on his own trades: he reset every loss to 10% (5–7% losses enlarged, big losses cut). The account went from about -15% to about +80%.
2. He treats 10% as the practical limit. If you cannot be right within 10%, the problem is timing.
3. Recovery arithmetic: lose 5%, need ~5.3% (heard 5.4; transcript may be wrong); lose 10%, need 11%; lose 90%, need 900%.
4. 50/80 rule: after a secular leader tops, 50% chance it falls 80% and 80% chance it falls 50%. Average fall about 70%.
5. Progressive exposure: start small, let gains finance larger positions, and cut size when trades are not working.
6. Allowed loss should scale with your own average gain. A 50% average gain tolerates more loss than a 5% average gain.
7. Do not wait for a 50-day MA break when the stock is already far above it (example 40% above).
8. In a weak-follow-through market, breakouts ran 1–3 days, sometimes 5–7, and gained 5–20% before failing. So he sold into strength.
9. About 80% of drug stocks do not trade on earnings, so he does not look at earnings there.
10. Avoid stocks under heavy institutional distribution, however good the story.
11. He dislikes hedging a losing stock with options: both legs can lose.

**B. Rules**

**Rule 6.1: Hard 10% maximum loss**
- Type: other (risk)
- Market: stocks
- Timeframe: any
- Entry: As per setup
- Stop: Never more than 10% below entry
- Exit: As per setup
- Conditions: Applies to every trade
- Data needed: Own trade log, or backtest trades with intraday lows
- Testable: yes
- Claim: Capping all losses at 10% turned about -15% into about +80%
- Clarity: high

**Rule 6.2: 50/80 rule: do not bottom-fish former leaders**
- Type: positional / investing
- Market: stocks (secular leaders)
- Timeframe: weekly / monthly
- Entry: Avoid buying a former leader after a major top; number of months to wait not given
- Stop: number not given
- Exit: Exit on confirmation of a top; signal not given
- Conditions: Leader that has made a very big advance (analyst test: rose 300%+ in 3 years, then closed under the 200DMA)
- Data needed: 20+ years of prices including delisted stocks
- Testable: yes
- Claim: 50% fall 80%; 80% fall 50%; average fall ~70%
- Clarity: medium

**Rule 6.3: Progressive exposure**
- Type: other (position size)
- Market: stocks
- Timeframe: daily
- Entry: Start with small positions; raise size only after recent trades are profitable
- Stop: Total risk limited to part of the accumulated gains; number not given
- Exit: Cut size when recent trades lose; number not given
- Conditions: Analyst test: 25% exposure, then 50%, then 100%, stepping up after 2 net-profitable trades and down after 2 losses
- Data needed: Trade list from any base system
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**Rule 6.4: Sell into strength when far above the 50-day**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Already long
- Stop: Not applicable
- Exit: Take profit when price is 40% above the 50DMA instead of waiting for a break of the 50DMA
- Conditions: 40% was an example, not a fixed threshold; test 20–50%
- Data needed: Daily OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 6.5: Quick profit in weak-follow-through markets**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Breakout entry
- Stop: As per setup
- Exit: Sell at +5% to +20%, within about 1–7 days
- Conditions: Only when recent breakouts are failing (analyst test: under 40% of the last 20 breakouts reached +10%)
- Data needed: Daily OHLC, universe-wide breakout list
- Testable: partly
- Claim: Many breakouts gained 5–20% in 1–7 days and then failed
- Clarity: medium

**Rule 6.6: Ignore earnings for drug stocks**
- Type: investing / swing
- Market: pharma / biotech (US)
- Timeframe: any
- Entry: Do not use earnings as a filter for these stocks
- Stop: number not given
- Exit: number not given
- Conditions: US biotech context; Indian generics companies mostly do trade on earnings
- Data needed: Sector tag, earnings data
- Testable: partly
- Claim: 80% of them do not trade on earnings
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

New: the loss-cap experiment and the 50/80 rule are numeric and rarely tested on Indian stocks.  
Weakness: the loss-cap result comes from one trader. It also ignores winners that first dipped more than 10% and would have been stopped out, so +80% is overstated.  
The two 50/80 probabilities roughly fit a 70% average fall, but the result depends on how 'secular leader' is defined.

### Video 7: Result of the Overnight Variable Rate Repo (VRR) auction held on December 01, 2026 | RBI press releases (article) | prid=64089

Useful: PARTLY

**A. Key points**

1. RBI overnight VRR, 1 Dec 2026: notified ₹1,00,000 cr, bids ₹34,492 cr, all allotted.
2. Cut-off 5.51%, weighted average 5.51%. Partial allotment: NA.
3. Bid-to-notified ratio 0.34: banks had little need for funds that day.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

Data point only. It becomes useful when combined with Videos 8, 11, 13, 16, 17 and 20; see the rule under Video 13.

### Video 8: Result of the Overnight Variable Rate Repo (VRR) auction held on December 07, 2026 | RBI press releases (article) | prid=64134

Useful: PARTLY

**A. Key points**

1. RBI overnight VRR, 7 Dec 2026: notified ₹75,000 cr, bids ₹65,169 cr, all allotted. Ratio 0.87.
2. Cut-off 6.01%, weighted average 6.01%, against 5.51% on 3 Dec.
3. Checked outside the packet: RBI raised the repo rate by 50 bps to 6.00% on 4 Dec 2026 (RBI press release 2026-2027/1638). The jump is the policy hike, not a liquidity squeeze.

**B. Rules**

**Rule 8.1: Read VRR cut-off as a spread over repo (analyst-derived, not stated in the source)**
- Type: macro
- Market: Indian money market, bank stocks, short-term debt
- Timeframe: daily
- Entry: No trade signal by itself: compute spread = VRR cut-off - policy repo rate
- Stop: Not applicable
- Exit: Not applicable
- Conditions: A spread near 1 bp means normal conditions; only a widening spread signals stress
- Data needed: RBI VRR results, repo rate history
- Testable: yes
- Claim: 5.51% over 5.50% and 6.01% over 6.00%: spread 1 bp both before and after the hike
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Important trap: the raw cut-off rose 50 bps, but the spread over repo did not change. Any model using raw VRR rates would give a false stress signal.

### Video 9: Suggestions as a customer to zerodha for US stocks platform | TradingQnA (article) | 199909

Useful: PARTLY

**A. Key points**

1. Mostly a customer's wish list for a broker's US-stocks platform, not a method.
2. Claim: one GIFT City route credited about $20 within 20 minutes (3 Dec 2026).
3. Claim: extended-hours trading on Nasdaq/NYSE sometimes shows very low or very high prices that reverse in normal hours.

**B. Rules**

**Rule 9.1: Fade extreme extended-hours moves**
- Type: swing / intraday
- Market: US stocks
- Timeframe: intraday
- Entry: Buy at very low, or sell at very high, extended-hours prices; threshold not given (analyst test: move >= 5% from the last close without news)
- Stop: number not given
- Exit: During the next regular session; time not given
- Conditions: Needs a platform that allows extended-hours orders; exclude earnings and news moves
- Data needed: US extended-hours quotes with bid/ask
- Testable: partly
- Claim: Such moves 'may reverse' in normal hours
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

A forum user's impression, with no data. Extended-hours spreads are wide and most big moves come from news, which often continue rather than reverse.

### Video 10: Auction of Government of India Dated Securities | RBI press releases (article) | prid=64029

Useful: PARTLY

**A. Key points**

1. Government bond auction on 27 Nov 2026 (Friday), result the same day, payment on 30 Nov 2026 (Monday).
2. RBI may keep up to ₹2,000 cr extra per security.
3. Up to 5% of each security's notified amount is reserved for non-competitive bidders, which is the retail route.
4. Security names, maturities and total size were removed by the filter: number not given.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

Calendar information; the event is already over. The 5% non-competitive quota is useful for anyone buying government bonds directly.

### Video 11: Result of the Second Overnight Variable Rate Repo (VRR) auction held on December 07, 2026 | RBI press releases (article) | prid=64138

Useful: PARTLY

**A. Key points**

1. Second overnight VRR, 7 Dec 2026: notified ₹50,000 cr, bids only ₹5,000 cr, all allotted. Ratio 0.10.
2. Cut-off and weighted average 6.01%.
3. Both auctions that day: bids ₹70,169 cr against ₹1,25,000 cr offered, ratio 0.56.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

Very weak demand in the second auction suggests banks had covered their needs in the first. Data point only.

### Video 12: Reserve Bank of India (Universal Banks – Licensing) Amendment Guidelines, 2026 | RBI notifications (article) | Id=13774

Useful: YES

**A. Key points**

1. RBI's conditions for a small finance bank (SFB) to become a universal bank:
2. Minimum net worth ₹1,000 cr and average total assets of ₹50,000 cr or more over the previous four quarters.
3. Net profit in each of the last two financial years; GNPA <= 3% and NNPA <= 1% in the last two financial years; CRAR requirement met.
4. Shares listed on a recognised stock exchange.
5. No identified promoter is needed. No promoter may be added or changed during the transition. No new lock-in. The existing promoter dilution plan stays.
6. All figures are as assessed by RBI in its supervisory review, so published numbers may not be enough.

**B. Rules**

**Rule 12.1: Screen for SFBs eligible to become universal banks**
- Type: investing
- Market: listed Indian small finance banks
- Timeframe: quarterly
- Entry: Watchlist when net worth >= ₹1,000 cr, 4-quarter average total assets >= ₹50,000 cr, net profit in the last 2 FYs, GNPA <= 3% and NNPA <= 1% in the last 2 FYs, CRAR met
- Stop: number not given
- Exit: number not given
- Conditions: Eligibility conditions are from RBI; using them as a stock idea is the analyst's addition. Analyst test: excess return vs Bank Nifty from first meeting all conditions until the licence decision
- Data needed: Quarterly bank results, RBI announcements
- Testable: yes
- Claim: None: RBI makes no claim about share prices
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Exact official thresholds make a clean event-driven watchlist. ₹50,000 cr of assets is the hardest hurdle and cuts the list to a few names.  
Weakness: very few past cases, approval is at RBI's discretion, and the market may price eligibility in early.

### Video 13: Result of the Overnight Variable Rate Repo (VRR) auction held on December 02, 2026 | RBI press releases (article) | prid=64098

Useful: PARTLY

**A. Key points**

1. Overnight VRR, 2 Dec 2026: notified ₹1,00,000 cr, bids ₹1,39,279 cr, allotted ₹1,00,004 cr. Ratio 1.39.
2. Cut-off 5.53%, weighted average 5.56%. Bids at the cut-off received 95.46%.
3. The tightest auction before the 4 Dec hike: spread over repo 3 bps at the cut-off and 6 bps on average.

**B. Rules**

**Rule 13.1: VRR demand ratio as a liquidity gauge (analyst-derived, not stated in the source)**
- Type: macro
- Market: Bank Nifty, bank/NBFC stocks, short-term debt
- Timeframe: daily
- Entry: Flag tight liquidity when bids / notified amount > 1.0 AND cut-off is >= 3 bps above repo; test next 1, 5 and 10-day returns of Bank Nifty
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Compare only auctions of the same tenor; add up all auctions held on the same day
- Data needed: RBI VRR results since 2022, repo rate, Bank Nifty daily
- Testable: yes
- Claim: Packet data, first/only auction of the day: 0.34 (1 Dec), 1.39 (2 Dec), 0.88 (3 Dec), 0.87 (7 Dec); 14-day: 1.33 (8 Dec)
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Best of the RBI items, because demand exceeded supply.  
Weakness: quickly reversed, with a ratio of 0.88 the next day. One day says little, and tax dates and month-ends distort it.

### Video 14: Reserve Bank of India (Urban Co-operative Banks – Licensing, Scheduling and Regulatory Classification) Guidelines, 2026 | RBI notifications (article) | Id=13772

Useful: NO — licensing procedure for co-operative societies becoming urban co-operative banks; these are not listed and no financial threshold survived the filter.

### Video 15: Implementation of Section 51A of UAPA, 1967: Updates to UNSC’s 1267/ 1989 ISIL (Da'esh) & Al-Qaida Sanctions List: Amendment of 01 Entry | RBI notifications (article) | Id=13758

Useful: NO — sanctions-list compliance notice for banks; no market content.

### Video 16: Result of the Second Overnight Variable Rate Repo (VRR) auction held on December 02, 2026 | RBI press releases (article) | prid=64100

Useful: PARTLY

**A. Key points**

1. Second overnight VRR, 2 Dec 2026: notified ₹50,000 cr, bids ₹19,300 cr, all allotted. Ratio 0.39.
2. Cut-off and weighted average 5.51%.
3. Both auctions that day: bids ₹1,58,579 cr against ₹1,50,000 cr. Some second-auction bids may repeat unmet first-auction demand.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

The second auction at 5.51% shows the morning's tightness was cleared the same day. This is why same-day auctions must be read together.

### Video 17: Result of the Overnight Variable Rate Repo (VRR) auction held on December 03, 2026 | RBI press releases (article) | prid=64109

Useful: PARTLY

**A. Key points**

1. Overnight VRR, 3 Dec 2026: notified ₹1,00,000 cr, bids ₹88,150 cr, all allotted. Ratio 0.88.
2. Cut-off 5.51%, weighted average 5.52%.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

Demand almost matched supply the day before the policy decision. Data point only.

### Video 18: Guidance on Responsible Adoption of Artificial Intelligence (RAAI Guidance) in the Financial Sector, 2026 | RBI press releases (article) | prid=64170

Useful: NO — principle-based RBI guidance on using AI in finance; no numbers or investable rule in the text.

### Video 19: RBI to conduct Overnight Variable Rate Repo (VRR) auction under LAF on November 26, 2026 | RBI press releases (article) | prid=64043

Useful: PARTLY

**A. Key points**

1. RBI notice: 1-day VRR of ₹75,000 cr on Thursday 26 Nov 2026, window 09:30–10:00 AM, reversal on 27 Nov 2026.

**B. Rules**

No tradable rule in this source.

**C. Forecasts to track**

None.

**D. Comment**

Useful only for timing: the result comes after the 10:00 AM close, so it cannot inform a trade at the 9:15 market open.

### Video 20: Result of the 14-day Variable Rate Repo (VRR) auction held on December 08, 2026 | RBI press releases (article) | prid=64147

Useful: PARTLY

**A. Key points**

1. 14-day VRR, 8 Dec 2026: amount ₹1,00,000 cr, bids ₹1,32,690 cr, allotted ₹1,00,016 cr. Ratio 1.33.
2. Cut-off 6.01%, weighted average 6.02%. Bids at the cut-off received 60.82%.
3. Banks asked for more 14-day money than was offered, while overnight auctions on 7 Dec were under-subscribed.

**B. Rules**

**Rule 20.1: Term vs overnight demand gap (analyst-derived, not stated in the source)**
- Type: macro
- Market: money market, bank stocks
- Timeframe: fortnightly
- Entry: Flag expected tightness when the 14-day VRR ratio > 1.0 while the latest overnight ratio < 1.0; test Bank Nifty over the next 14 days
- Stop: Not applicable
- Exit: Not applicable
- Conditions: 14-day auctions only; adjust for mid-month tax outflows
- Data needed: RBI VRR results, Bank Nifty daily
- Testable: yes
- Claim: Packet data: 14-day ratio 1.33 (8 Dec) vs overnight 0.87 and 0.10 (7 Dec)
- Clarity: medium

**C. Forecasts to track**

- Liquidity over the 14-day tenor, until about 22 Dec 2026: watch whether overnight VRR ratios rise above 1.0 (analyst's item, not a speaker forecast).

**D. Comment**

Banks wanted funds across the mid-December tax date, a likely seasonal reason. It is not necessarily a sign of stress.

### Video 21: The Single Trading Pattern That Made Mark Minervini 33,500% Return | AKTV | bgLRxI78JT0

Useful: YES

**A. Key points**

1. Buy only in Stage 2, the advancing phase. Claim: 95% of the biggest gainers made most of their gain there.
2. Typical VCP: pullbacks of 20–25%, then 12–15%, then single digits, finally 4–5%. Price is very tight just before the breakout.
3. Example 1: 28%, 16%, 6%, then +465% in 10 months. Example 2: 15%, 10%, 5%.
4. Price within 25% of the 52-week high ('one week high' in the text; transcript may be wrong). 'RSI above 70' is stated.
5. Entry: breakout above the VCP with volume 40–50% above average.
6. Stop: just below the low of the last contraction, said to be about 7–8% from entry.
7. Risk per trade 1–2% of the account. Example: entry ₹50, stop ₹46 (heard '46%'; transcript may be wrong), risk ₹4, maximum 250 shares at 1% risk. That implies a ₹1,00,000 account.
8. Raise the stop once profit is 2–3x the initial risk (example: ₹10,000 risk, ₹20,000 profit after 20 weeks). Move it along technical levels.
9. Final exit: a close below the 200DMA.
10. Claims: 60–70% of trades fail, yet 7 losses of 8% (-56%) and 3 wins of 100% (+300%) net +244%.
11. Fundamentals: earnings growth above 25% and accelerating; net profit margin also checked. The second item was cut by the filter.
12. Claim: the template removes about 90% of stocks.
13. Loss arithmetic: 10 losses at 1% cost about 10%; 3 losses at 10% cost about a quarter and need +37%; -50% needs +100%.

**B. Rules**

**Rule 21.1: VCP breakout with numbers**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Buy the break above the last contraction's high after 3–4 shrinking pullbacks (about 20–25%, 12–15%, under 10%, 4–5%) on volume >= 1.4–1.5 x average
- Stop: Just below the low of the last contraction (claimed 7–8% from entry)
- Exit: Raise the stop after profit reaches 2–3 x initial risk; final exit on a close below the 200DMA
- Conditions: Stage 2 uptrend; within 25% of the 52-week high; average-volume period not given (analyst test: 50 days)
- Data needed: Daily OHLCV, swing detection
- Testable: yes
- Claim: 95% of the biggest gainers made most of their gain in Stage 2; example +465% in 10 months
- Clarity: high

**Rule 21.2: Strength above 70**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Stated: RSI > 70
- Stop: number not given
- Exit: number not given
- Conditions: Probably a mix-up: Minervini's condition is a relative-strength RANK >= 70, not the RSI oscillator. Test both separately
- Data needed: Daily close; full-universe returns for the rank
- Testable: yes
- Claim: No statistic given
- Clarity: low

**Rule 21.3: Earnings acceleration filter**
- Type: investing / swing
- Market: stocks
- Timeframe: quarterly
- Entry: Earnings growth >= 25% and higher than in the previous quarter
- Stop: number not given
- Exit: number not given
- Conditions: Combine with VCP; net profit margin also checked (number not given)
- Data needed: Quarterly EPS with announcement dates
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 21.4: Risk-based share quantity 1–2%**
- Type: other (position size)
- Market: stocks
- Timeframe: any
- Entry: Shares = (1–2% of account) / (entry - stop). Example: ₹1,000 / ₹4 = 250
- Stop: As per setup
- Exit: As per setup
- Conditions: Any setup with a defined stop
- Data needed: Account size, entry, stop
- Testable: yes
- Claim: 10 straight 1% losses cost only ~10%
- Clarity: high

**Rule 21.5: Trail after 2–3R**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Already long
- Stop: Initial stop until profit = 2–3 x risk
- Exit: Then raise the stop under successive technical lows; final exit on a close below the 200DMA
- Conditions: Swing-low definition not given (analyst test: lowest low of 10 days)
- Data needed: Daily OHLC
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Best numeric version of the VCP in this packet.  
Contradictions: a last contraction of 4–5% puts the stop about 5% away, not 7–8%. Waiting for the 200DMA gives back a large part of any big gain.  
The +244% adds percentages and assumes every winner doubles. With +20% winners, the same 30% hit rate gives about +4%.

### Video 22: 35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G | Good 2 Great By Rahul Jain | c7W6EioQcgM

Useful: YES

**A. Key points**

1. Do not buy on PE alone. His phrase is buy high, sell higher. Combine fundamental and technical methods.
2. Three horizons: 3–5 years, 3–6 months for themes, and very short term. Small accounts: 90% long term, 10% short-term trades.
3. Promoter buying is the stronger signal: there is one reason to buy and many reasons to sell. His case: promoters took warrants at around ₹130–140 (heard 13040; transcript may be wrong) in a severe bear market of about 2 years.
4. Sector first. If the sector is weak, about 80% of its stocks do badly.
5. Tool shown: relative-strength matrix of 52 sectors at three settings, heard as 25%, 1% and 3% and described as daily, weekly, monthly (the first is probably 0.25%; transcript may be wrong). IT outperformed 41 (43 at another point) of 52 on the short setting, and 52 of 52 on the medium and long ones, as heard.
6. Inside the sector: rank by RSI, price above the 200DMA, then check fundamentals.
7. 'Delta' matters more than level: profit ₹20 cr to ₹30 cr, or -10 to +10, beats a steady ₹20 cr. Margin -5% to +4%, or 10% to 12%. Or 15% margin against 12% for the industry.
8. Money rotates: IT's index weight is about 17% now (said as an example), peaked at 32%, and he expects a floor of 5–7%.
9. Big winners come from something new: product, scale, regulation or market-share shift. Private banks started at 10% share against 90% for public banks.
10. Winning profile: gross margin 60–70%, net margin 30%, turnover ₹50 cr at break-even. Claim: rose 50–100x. Another stock rose 506x, but he kept only a tiny quantity.
11. Discretionary trading breaks down with size (1, 10, 100, 1,000 lots), so use a system to scale.
12. Claims: Rakesh Jhunjhunwala's CAGR 65–66%; Jim Simons over 60%. The text ends mid-sentence in the management section.

**B. Rules**

**Rule 22.1: Sector relative-strength rotation**
- Type: positional
- Market: NSE sector indices
- Timeframe: daily / weekly / monthly
- Entry: Buy stocks from sectors that outperform most of the 52 sectors on all three settings; number of sectors to hold not given (analyst test: top 5 by average rank of 1, 3 and 6-month returns)
- Stop: number not given
- Exit: When the sector's rank falls; number not given (analyst test: leaves the top 15)
- Conditions: Short setting strong but long setting weak = tactical trade only
- Data needed: Daily data for 52 sector indices
- Testable: yes
- Claim: If a sector is bad, 80% of its stocks do badly
- Clarity: medium

**Rule 22.2: Strongest stock in the strongest sector**
- Type: positional
- Market: Indian stocks
- Timeframe: daily
- Entry: Inside a leading sector, rank by RSI (period not given) and buy the top stocks trading above the 200DMA
- Stop: number not given
- Exit: number not given
- Conditions: Fundamental check follows: quarterly/yearly growth and margin expansion
- Data needed: Daily OHLC, sector membership history
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 22.3: Delta rule: buy the rate of change**
- Type: investing
- Market: Indian stocks
- Timeframe: quarterly
- Entry: Profit growth accelerating (example ₹20 cr to ₹30 cr, +50%) or turning from loss to profit (-10 to +10)
- Stop: number not given
- Exit: When profit goes flat (₹20 cr to ₹20 cr is not wanted)
- Conditions: Operating margin expanding (examples -5% to +4%, 10% to 12%) or above industry (15% vs 12%)
- Data needed: Quarterly results with announcement dates
- Testable: yes
- Claim: Market rewards change, not the absolute level
- Clarity: high

**Rule 22.4: Promoter warrants or buying in a bear market**
- Type: investing
- Market: Indian small/mid caps
- Timeframe: event
- Entry: Buy after promoters buy shares or subscribe to warrants during a weak market (analyst test: only when the warrant price is at or above the market price)
- Stop: number not given
- Exit: number not given (horizon 3–5 years)
- Conditions: Ignore promoter selling as a signal; confirm with fundamentals and management quality
- Data needed: Exchange filings: insider trades, preferential issues
- Testable: yes
- Claim: 'Only one reason to buy'; his example stock rose many times
- Clarity: medium

**Rule 22.5: Core and satellite 90/10**
- Type: investing
- Market: stocks
- Timeframe: any
- Entry: 90% in long-term holdings, 10% in short-term trades
- Stop: number not given
- Exit: number not given
- Conditions: For small accounts
- Data needed: Portfolio log
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**Rule 22.6: Operating-leverage profile**
- Type: investing
- Market: Indian small caps
- Timeframe: yearly
- Entry: Turnover just crossing break-even (example ₹50 cr) with gross margin 60–70% and net margin potential of 30%
- Stop: number not given
- Exit: number not given
- Conditions: Sector tailwind plus something new (product, regulation, scale)
- Data needed: Annual reports, segment margins
- Testable: partly
- Claim: Example stock rose 50–100x
- Clarity: low

**C. Forecasts to track**

- Money will rotate from crowded sectors or markets to lagging ones (South Korea used as an example; its current direction is unclear in the text). No time frame.
- IT's index weight will not fall below about 5–7% (recent ~17%, peak 32%). No time frame.
- IT looked like a short-term tactical buy on relative strength, with cement, pharma and healthcare named next. Video date not given; check the result from its upload date.

**D. Comment**

Strong points: top-down relative strength, the 'delta' rule and promoter warrants. All can be tested with Indian data.  
Weakness: no stops, exits or holding rules, and examples are hand-picked winners (506x) from the 2003–08 bull market. Failed cases are not mentioned.  
Promoter warrants need care: only 25% is paid upfront, and some lapse unpaid. The CAGR figures are popular claims, not audited here.

### Video 23: Excerpts of Q&A with trader Mark Minervini | Guby | cABScWMFEVU

Useful: PARTLY

**A. Key points**

1. Write the plan and contingencies before the trade; that removes most of the emotion.
2. At a gain of about 15%, compare it with (a) what was risked and (b) your own average gain.
3. If it is already a good multiple, sell the majority, keep a small remainder and never let the trade turn into a loss. That remainder is how a 50% gain sometimes happens.
4. High turnover with small gains and low turnover with large gains can both work. What matters is reward as a multiple of risk and the hit rate.

**B. Rules**

**Rule 23.1: Sell most at your own average gain**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Already long
- Stop: Move the stop on the remainder to entry or better
- Exit: At about +15%, sell the majority (share not given; analyst test: 75%) if the gain is a good multiple of risk and >= your average gain; keep the rest for a larger move (example +50%)
- Conditions: Needs a personal log of average gain and hit rate
- Data needed: Own trade log or backtest trades
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Unusual: the target comes from your own trade statistics, not from the chart.  
Weakness: capping winners at the average gain slowly lowers that average. Test it against a pure trailing stop.

### Video 24: Mark Minervini: Determining Proper Buy Points | IBD Live | Investor's Business Daily | uaN9MXJQ9Ts

Useful: YES

**A. Key points**

1. The pivot is not automatically the old high. From a pivot high on the right side, draw a horizontal line across the base and count how much trading happened above it.
2. Little trading above the line = valid buy point, even below the old high. Example: level 64.05, traded above on two days, closed above on only one.
3. If a lot of trading happened above the line, the level is not yet a clean pivot.
4. Reason: buyers near the old high (example 900) are trapped after a fall and sell when price returns.

**B. Rules**

**Rule 24.1: Least-overhead pivot**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Buy the break above a right-side pivot high when only about 2 days in the base traded above it and 1 closed above it
- Stop: number not given
- Exit: number not given
- Conditions: Analyst test: at most 2 days with high > pivot and at most 1 close > pivot during the whole base; compare with buying at the old high
- Data needed: Daily OHLC, base start and end
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

New and valuable: it turns the 'buy point' into something countable, and gives an earlier entry than the old high.  
Weakness: the tolerance (2 days, 1 close) comes from one example. The result also depends on where the base is said to start.

## Top 10 most promising rules

1. **Video 24, least-overhead pivot:** turns a subjective buy point into a day count, and gives an earlier entry than the old high.
2. **Video 21, VCP breakout with numbers:** contraction sizes, 1.4–1.5x volume and stop location are all codable.
3. **Video 3, full Trend Template:** completely mechanical filter. Test it first, because the other Minervini rules depend on it.
4. **Video 22, delta rule (profit and margin acceleration):** close to the well-studied earnings-momentum effect, and Indian data is available.
5. **Video 22, sector relative-strength rotation:** objective ranking, few trades, and testable on NSE sector indices.
6. **Video 5, inside-bar breakout in a strong trend:** exact trigger with a small 3–5% stop.
7. **Video 6, hard 10% maximum loss:** easy to add to any system and measure the difference.
8. **Video 22, promoter warrants in a bear market:** public filings and a clear motive, though warrants need a check that they were fully paid.
9. **Video 2, 30–35x cash-flow band:** one number, simple to backtest; use free cash flow and exclude financials and cyclicals.
10. **Video 12, SFB to universal bank screen:** official thresholds give a small, precise event watchlist.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_10,1RRmstfgRcA,Mark Minervini: SEPA and Risk First | Trading Lives Ep 23,Trend Template filter (30%-above-low version),swing / positional,stocks (US origin; test on NSE),daily,"Filter only: close > 150DMA, close > 200DMA, 150DMA > 200DMA, close >= 1.30 x 52-week low, close >= 0.75 x 52-week high",number not given,number not given (analyst test: drop the stock when any condition fails),Use in a bull market only; the source gives no exact market filter,"Daily OHLC, 52-week high/low, index series",yes,"Works well in bull markets, may fail again and again in bear/choppy ones",high
Packet_2026-12-12_10,1RRmstfgRcA,Mark Minervini: SEPA and Risk First | Trading Lives Ep 23,VCP breakout,swing,stocks,daily,"Buy the break above the earlier high after 2+ successively shallower pullbacks, with volume rising",number not given,number not given,Stock already passes the Trend Template; volume contracts during the pullbacks; breakout volume threshold: number not given,"Daily OHLCV, swing-high/low detection",partly,No statistic given,medium
Packet_2026-12-12_10,IrfTBVVqLxE,ZOMATO vs ASIAN PAINTS Valuation | Lessons from Rakesh Jhunjhunwala Ji,Cash-flow valuation band 30–35x,investing,Indian stocks (non-financial),yearly,Buy zone when market cap < 30 x yearly cash flow; fair at 30–35x,number not given,"Avoid, or wait, when market cap > 35 x cash flow (the source gives no sell rule)","Cash flow consistent and rising over several years (number of years not given); not cyclical (auto, tyre)","Yearly cash flow from operations, market cap (screener.in)",yes,"₹3,000 cr of cash justifies ₹1 lakh cr of market cap (attributed to Rakesh Jhunjhunwala)",high
Packet_2026-12-12_10,IrfTBVVqLxE,ZOMATO vs ASIAN PAINTS Valuation | Lessons from Rakesh Jhunjhunwala Ji,Cyclical exclusion for cash-flow valuation,investing,"auto, tyre and other cyclicals",yearly,Do not buy on the 30–35x test alone when cash flow rises and falls with the cycle,number not given,number not given,Analyst test version: flag as cyclical when cash flow fell year-on-year by >30% in 2 of the last 10 years,10 years of cash-flow data,partly,Tata Motors and MRF look cheap on the multiple but are cyclical,medium
Packet_2026-12-12_10,KueHQxyvHcA,🆕 Mark Minervini's Trend Template,"Trend Template, full version",swing / positional,stocks,daily,"Filter: close > 50, 150 and 200SMA; 50SMA > 150SMA > 200SMA; 200SMA higher than 1 month ago (preferably 4–5 months); close >= 1.25 x 52-week low; close >= 0.75 x 52-week high",number not given,number not given (analyst test: remove when close < 50SMA),All conditions true together; relative-strength condition missing from the text,"Daily OHLC, 52-week high/low",yes,No statistic given,high
Packet_2026-12-12_10,WF_k4xwiduY,How to Find Winning Stocks with US Investing Champion Mark Minervini,High relative-strength shortlist,swing,US stocks,daily / weekly,Shortlist only stocks with very high relative strength; number not given (analyst test: top 10% by 6-month return),number not given,number not given,Applies when trading from the chart rather than from fundamentals,"Daily prices of the full universe, including delisted stocks",partly,No statistic given,low
Packet_2026-12-12_10,XAm1n5hVYrw,VCP Pattern से Momentum Trading कैसे करें | Hindi में Mark Minervini Strategy,Momentum stock filter 10/20/50/200 MA,swing,Indian stocks,daily,"Filter: close > 10, 20 and 200MA; 50MA > 200MA; 50MA and 200MA rising; close >= 0.75–0.80 x 52-week high (best zone 10–20% below the high)",number not given,Alert when close < 10MA; exit when close < 20MA,Gap between 50MA and 200MA widening; avoid stocks with sudden 4–5% swings,Daily OHLC,yes,Strong momentum stocks stay above the 10MA and 20MA,high
Packet_2026-12-12_10,XAm1n5hVYrw,VCP Pattern से Momentum Trading कैसे करें | Hindi में Mark Minervini Strategy,Inside-bar breakout in a strong trend,swing,Indian stocks,daily,Buy the break of the mother candle's high after 1 or more (example 3–4) candles stay inside it,Below the mother candle's low; usually 3–5%; skip if the mother candle is very large (analyst test: skip if > 5%),"Half at +10% (10–15%), rest per the trail rule","Passes the momentum filter; near the 10MA preferred, not compulsory; volume dry in the correction",Daily OHLCV,yes,"Hit rate 40–50%, average loss 4–5%",high
Packet_2026-12-12_10,XAm1n5hVYrw,VCP Pattern से Momentum Trading कैसे करें | Hindi में Mark Minervini Strategy,"Half at +10%, breakeven, then MA trail",swing,stocks,daily,Applies after any entry,Original stop; after the first sale move the rest to the entry price,"Sell 50% at +10%; sell the rest on a close below the 10MA, or the 20MA if the stock has been respecting the 20MA","Choose the MA from past pullbacks before entry, not afterwards",Daily OHLC,yes,"Example: entry 10,000, exit 16,000–17,000, total return 25–30%",high
Packet_2026-12-12_10,XAm1n5hVYrw,VCP Pattern से Momentum Trading कैसे करें | Hindi में Mark Minervini Strategy,Risk cap 1–1.5% per trade,other (position size),stocks,any,Quantity = (1 to 1.5% of capital) / (entry - stop),As per setup,As per setup,Do not over-diversify (number of positions not given),"Account size, entry, stop",yes,No statistic given,high
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,Hard 10% maximum loss,other (risk),stocks,any,As per setup,Never more than 10% below entry,As per setup,Applies to every trade,"Own trade log, or backtest trades with intraday lows",yes,Capping all losses at 10% turned about -15% into about +80%,high
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,50/80 rule: do not bottom-fish former leaders,positional / investing,stocks (secular leaders),weekly / monthly,Avoid buying a former leader after a major top; number of months to wait not given,number not given,Exit on confirmation of a top; signal not given,"Leader that has made a very big advance (analyst test: rose 300%+ in 3 years, then closed under the 200DMA)",20+ years of prices including delisted stocks,yes,50% fall 80%; 80% fall 50%; average fall ~70%,medium
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,Progressive exposure,other (position size),stocks,daily,Start with small positions; raise size only after recent trades are profitable,Total risk limited to part of the accumulated gains; number not given,Cut size when recent trades lose; number not given,"Analyst test: 25% exposure, then 50%, then 100%, stepping up after 2 net-profitable trades and down after 2 losses",Trade list from any base system,partly,No statistic given,medium
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,Sell into strength when far above the 50-day,swing,stocks,daily,Already long,Not applicable,Take profit when price is 40% above the 50DMA instead of waiting for a break of the 50DMA,"40% was an example, not a fixed threshold; test 20–50%",Daily OHLC,yes,No statistic given,medium
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,Quick profit in weak-follow-through markets,swing,stocks,daily,Breakout entry,As per setup,"Sell at +5% to +20%, within about 1–7 days",Only when recent breakouts are failing (analyst test: under 40% of the last 20 breakouts reached +10%),"Daily OHLC, universe-wide breakout list",partly,Many breakouts gained 5–20% in 1–7 days and then failed,medium
Packet_2026-12-12_10,YW9neZJzYIE,334% Return in 1 Year | Interview with US Investing Champion Mark Minervini.,Ignore earnings for drug stocks,investing / swing,pharma / biotech (US),any,Do not use earnings as a filter for these stocks,number not given,number not given,US biotech context; Indian generics companies mostly do trade on earnings,"Sector tag, earnings data",partly,80% of them do not trade on earnings,low
Packet_2026-12-12_10,prid=64134,"Result of the Overnight Variable Rate Repo (VRR) auction held on December 07, 2026","Read VRR cut-off as a spread over repo (analyst-derived, not stated in the source)",macro,"Indian money market, bank stocks, short-term debt",daily,No trade signal by itself: compute spread = VRR cut-off - policy repo rate,Not applicable,Not applicable,A spread near 1 bp means normal conditions; only a widening spread signals stress,"RBI VRR results, repo rate history",yes,5.51% over 5.50% and 6.01% over 6.00%: spread 1 bp both before and after the hike,high
Packet_2026-12-12_10,199909,Suggestions as a customer to zerodha for US stocks platform,Fade extreme extended-hours moves,swing / intraday,US stocks,intraday,"Buy at very low, or sell at very high, extended-hours prices; threshold not given (analyst test: move >= 5% from the last close without news)",number not given,During the next regular session; time not given,Needs a platform that allows extended-hours orders; exclude earnings and news moves,US extended-hours quotes with bid/ask,partly,Such moves 'may reverse' in normal hours,low
Packet_2026-12-12_10,Id=13774,"Reserve Bank of India (Universal Banks – Licensing) Amendment Guidelines, 2026",Screen for SFBs eligible to become universal banks,investing,listed Indian small finance banks,quarterly,"Watchlist when net worth >= ₹1,000 cr, 4-quarter average total assets >= ₹50,000 cr, net profit in the last 2 FYs, GNPA <= 3% and NNPA <= 1% in the last 2 FYs, CRAR met",number not given,number not given,Eligibility conditions are from RBI; using them as a stock idea is the analyst's addition. Analyst test: excess return vs Bank Nifty from first meeting all conditions until the licence decision,"Quarterly bank results, RBI announcements",yes,None: RBI makes no claim about share prices,high
Packet_2026-12-12_10,prid=64098,"Result of the Overnight Variable Rate Repo (VRR) auction held on December 02, 2026","VRR demand ratio as a liquidity gauge (analyst-derived, not stated in the source)",macro,"Bank Nifty, bank/NBFC stocks, short-term debt",daily,"Flag tight liquidity when bids / notified amount > 1.0 AND cut-off is >= 3 bps above repo; test next 1, 5 and 10-day returns of Bank Nifty",Not applicable,Not applicable,Compare only auctions of the same tenor; add up all auctions held on the same day,"RBI VRR results since 2022, repo rate, Bank Nifty daily",yes,"Packet data, first/only auction of the day: 0.34 (1 Dec), 1.39 (2 Dec), 0.88 (3 Dec), 0.87 (7 Dec); 14-day: 1.33 (8 Dec)",high
Packet_2026-12-12_10,prid=64147,"Result of the 14-day Variable Rate Repo (VRR) auction held on December 08, 2026","Term vs overnight demand gap (analyst-derived, not stated in the source)",macro,"money market, bank stocks",fortnightly,Flag expected tightness when the 14-day VRR ratio > 1.0 while the latest overnight ratio < 1.0; test Bank Nifty over the next 14 days,Not applicable,Not applicable,14-day auctions only; adjust for mid-month tax outflows,"RBI VRR results, Bank Nifty daily",yes,Packet data: 14-day ratio 1.33 (8 Dec) vs overnight 0.87 and 0.10 (7 Dec),medium
Packet_2026-12-12_10,bgLRxI78JT0,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",VCP breakout with numbers,swing,stocks,daily,"Buy the break above the last contraction's high after 3–4 shrinking pullbacks (about 20–25%, 12–15%, under 10%, 4–5%) on volume >= 1.4–1.5 x average",Just below the low of the last contraction (claimed 7–8% from entry),Raise the stop after profit reaches 2–3 x initial risk; final exit on a close below the 200DMA,Stage 2 uptrend; within 25% of the 52-week high; average-volume period not given (analyst test: 50 days),"Daily OHLCV, swing detection",yes,95% of the biggest gainers made most of their gain in Stage 2; example +465% in 10 months,high
Packet_2026-12-12_10,bgLRxI78JT0,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Strength above 70,swing,stocks,daily,Stated: RSI > 70,number not given,number not given,"Probably a mix-up: Minervini's condition is a relative-strength RANK >= 70, not the RSI oscillator. Test both separately",Daily close; full-universe returns for the rank,yes,No statistic given,low
Packet_2026-12-12_10,bgLRxI78JT0,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Earnings acceleration filter,investing / swing,stocks,quarterly,Earnings growth >= 25% and higher than in the previous quarter,number not given,number not given,Combine with VCP; net profit margin also checked (number not given),Quarterly EPS with announcement dates,yes,No statistic given,medium
Packet_2026-12-12_10,bgLRxI78JT0,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Risk-based share quantity 1–2%,other (position size),stocks,any,"Shares = (1–2% of account) / (entry - stop). Example: ₹1,000 / ₹4 = 250",As per setup,As per setup,Any setup with a defined stop,"Account size, entry, stop",yes,10 straight 1% losses cost only ~10%,high
Packet_2026-12-12_10,bgLRxI78JT0,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Trail after 2–3R,swing,stocks,daily,Already long,Initial stop until profit = 2–3 x risk,Then raise the stop under successive technical lows; final exit on a close below the 200DMA,Swing-low definition not given (analyst test: lowest low of 10 days),Daily OHLC,partly,No statistic given,medium
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Sector relative-strength rotation,positional,NSE sector indices,daily / weekly / monthly,"Buy stocks from sectors that outperform most of the 52 sectors on all three settings; number of sectors to hold not given (analyst test: top 5 by average rank of 1, 3 and 6-month returns)",number not given,When the sector's rank falls; number not given (analyst test: leaves the top 15),Short setting strong but long setting weak = tactical trade only,Daily data for 52 sector indices,yes,"If a sector is bad, 80% of its stocks do badly",medium
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Strongest stock in the strongest sector,positional,Indian stocks,daily,"Inside a leading sector, rank by RSI (period not given) and buy the top stocks trading above the 200DMA",number not given,number not given,Fundamental check follows: quarterly/yearly growth and margin expansion,"Daily OHLC, sector membership history",yes,No statistic given,medium
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Delta rule: buy the rate of change,investing,Indian stocks,quarterly,"Profit growth accelerating (example ₹20 cr to ₹30 cr, +50%) or turning from loss to profit (-10 to +10)",number not given,When profit goes flat (₹20 cr to ₹20 cr is not wanted),"Operating margin expanding (examples -5% to +4%, 10% to 12%) or above industry (15% vs 12%)",Quarterly results with announcement dates,yes,"Market rewards change, not the absolute level",high
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Promoter warrants or buying in a bear market,investing,Indian small/mid caps,event,Buy after promoters buy shares or subscribe to warrants during a weak market (analyst test: only when the warrant price is at or above the market price),number not given,number not given (horizon 3–5 years),Ignore promoter selling as a signal; confirm with fundamentals and management quality,"Exchange filings: insider trades, preferential issues",yes,'Only one reason to buy'; his example stock rose many times,medium
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Core and satellite 90/10,investing,stocks,any,"90% in long-term holdings, 10% in short-term trades",number not given,number not given,For small accounts,Portfolio log,partly,No statistic given,medium
Packet_2026-12-12_10,c7W6EioQcgM,35 Years of Investing Experience! Find Multibagger Stocks Before They Explode | Rahul Jain G2G,Operating-leverage profile,investing,Indian small caps,yearly,Turnover just crossing break-even (example ₹50 cr) with gross margin 60–70% and net margin potential of 30%,number not given,number not given,"Sector tailwind plus something new (product, regulation, scale)","Annual reports, segment margins",partly,Example stock rose 50–100x,low
Packet_2026-12-12_10,cABScWMFEVU,Excerpts of Q&A with trader Mark Minervini,Sell most at your own average gain,swing,stocks,daily,Already long,Move the stop on the remainder to entry or better,"At about +15%, sell the majority (share not given; analyst test: 75%) if the gain is a good multiple of risk and >= your average gain; keep the rest for a larger move (example +50%)",Needs a personal log of average gain and hit rate,Own trade log or backtest trades,partly,No statistic given,medium
Packet_2026-12-12_10,uaN9MXJQ9Ts,Mark Minervini: Determining Proper Buy Points | IBD Live,Least-overhead pivot,swing,stocks,daily,Buy the break above a right-side pivot high when only about 2 days in the base traded above it and 1 closed above it,number not given,number not given,Analyst test: at most 2 days with high > pivot and at most 1 close > pivot during the whole base; compare with buying at the old high,"Daily OHLC, base start and end",yes,No statistic given,medium
```

ALL VIDEOS DONE: 24

---

# Packet_2026-12-12_11 — answer

Notes: every source here is a filtered transcript, so some context is missing. "Number not given" means the source gave none. Items marked "analyst test" are added to make a rule testable and are not the speaker's. Claims are unverified.

### Video 1: Page Industries (Jockey India) चे Business Model आणि Value Chain Analysis | Textile Sector Analysis | Thodkyat Sangato | 4FVtrTx1Tow

Useful: PARTLY

**A. Key points**

1. Business study of Page Industries (Jockey in India, in Marathi). The filter left almost no numbers, so all points are qualitative.
2. Biggest structural risk: the core asset, the Jockey brand, belongs to someone else. Page only holds the licence.
3. Raw material comes from scattered suppliers, so quality could vary. Page answers this by keeping production in its own hands, with material brought to Bengaluru.
4. It never tries to be the cheapest and stays deliberately premium.
5. Fashion stock that does not sell needs heavy discounts, and discounts damage a premium brand. Innerwear carries less of this risk than visible fashion.
6. Its formula: a dull product nobody watches, turned into a daily habit, then protected by a deep distribution network.
7. Quick commerce (Zepto, Blinkit, about 10-minute delivery) is raised as the challenge to physical stores.

**B. Rules**

**Rule 1.1: Boring habit product with a distribution moat**
- Type: investing
- Market: Indian consumer stocks
- Timeframe: yearly
- Entry: Shortlist when the product is a repeat daily purchase, priced at a premium, made in-house and sold through wide distribution
- Stop: Not applicable
- Exit: Review when heavy discounting starts; number not given (analyst test: gross margin down 2+ points for 2 straight years)
- Conditions: Analyst test version: gross margin above the sector median and ROCE > 20% in each of the last 5 years
- Data needed: Annual reports, gross margin, ROCE, outlet count
- Testable: partly
- Claim: No statistic given
- Clarity: low

**Rule 1.2: Licence-dependency check**
- Type: investing
- Market: companies built on a licensed brand
- Timeframe: yearly
- Entry: Before buying, read the licence term, renewal date, royalty rate and exclusivity
- Stop: Not applicable
- Exit: Reassess on a licence dispute or non-renewal; number not given
- Conditions: Applies when most of the revenue comes from a brand the company does not own
- Data needed: Annual report, licence agreement disclosures
- Testable: no
- Claim: Page's main pillar is owned by another party
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Useful reminder that a strong company may not own its main asset.  
Weakness: no valuation, growth or return figures in the text, so this is a business description, not a reason to buy.

### Video 2: The Perfect VCP Trading Setup with Mark Minervini | TraderLion | M_tD6X0CSOI

Useful: YES

**A. Key points**

1. Breadth warning: the index makes new highs while fewer than 50% of stocks are above their 200-day MA. In his example the figure later fell to the 30s, and he expected the index to fall toward its own 200DMA.
2. He watches the percentage of stocks above both the 50-day and the 200-day MA. Things improve once the figure is back well above 50%.
3. Concentration at the time: megacaps about 25% of market value, and 20 names 42% of the indices.
4. Selling into strength means selling while up 10%, 15% or 20%, not after a 25% gain has shrunk to 5%.
5. If normal risk is 5–8% and you are up 12–20%, lock in part. He recommends this for beginners.
6. He sometimes enters with a tight stop, risking only 2%. He says people misread this.
7. Progressive exposure: start around 25% of the account (four or five positions of 5%, or one or two larger ones; first pilot total may be only 5–20%). If it works go to 50% with larger 10% positions, then quickly to 75–100%.
8. He adds rather than selling the early positions to move on.
9. After a follow-through day, buy only if a stock is properly set up. Look for those first to leave bases and reach new highs.
10. Leader clue: holds up while the market falls. Amgen barely broke its 50DMA while the market was about 25–30% down, then rose about 360% in 12–18 months.
11. Buy within 25% of the new high, the nearer the better. Avoid stocks 40–50% down because of overhead supply.
12. Recent IPOs leaving their first ('primary') base as a correction ends: Cisco, Peloton, and Dick's before +500%.
13. Claim: such leaders double or triple while the market gains 15–30%.

**B. Rules**

**Rule 2.1: Breadth divergence warning**
- Type: macro / positional
- Market: index (test on Nifty 50 with Nifty 500 breadth)
- Timeframe: daily
- Entry: Reduce longs when the index is at a new high and < 50% of stocks are above their 200DMA
- Stop: Not applicable
- Exit: Return to normal when breadth is back above 50%; how far above not given
- Conditions: Also watch % of stocks above the 50DMA. Analyst test: index within 2% of its 52-week high
- Data needed: Daily closes of Nifty 500 members with historical membership
- Testable: yes
- Claim: Was followed by a fall, with breadth reaching the 30s
- Clarity: high

**Rule 2.2: Progressive exposure 25/50/100**
- Type: other (position size)
- Market: stocks
- Timeframe: daily
- Entry: Start at 25% invested (4–5 positions of 5%); then 50% (10% positions); then 75–100%
- Stop: As per each trade
- Exit: Do not step up unless existing trades are in profit; cut back when they lose (amount not given)
- Conditions: Analyst test: step up only when open trades are net positive and at least 2 new setups exist
- Data needed: Trade list from any base system
- Testable: yes
- Claim: No statistic given
- Clarity: high

**Rule 2.3: Lock part profit at 2x or more of risk**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Already long
- Stop: 5–8% initial stop
- Exit: Sell part when up 12–20%; share not given (analyst test: 50%)
- Conditions: Suggested for beginners in particular
- Data needed: Daily OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: high

**Rule 2.4: Relative resilience leader in a correction**
- Type: positional
- Market: stocks
- Timeframe: daily
- Entry: Buy when a stock leaves its base near a new high as the market turns up, having stayed close to its 50DMA during the fall
- Stop: number not given (normal risk 5–8%)
- Exit: Sell into strength, as in the rule above
- Conditions: Market far below its 200DMA; stock within 25% of its 52-week high; not a stock 40–50% down. Analyst test: stock's fall less than half the index's fall
- Data needed: Daily OHLC, index, historical membership
- Testable: yes
- Claim: Amgen +360% in 12–18 months; leaders double while the market gains 15–30%
- Clarity: medium

**Rule 2.5: IPO primary base breakout**
- Type: swing / positional
- Market: recent IPOs
- Timeframe: daily
- Entry: Buy the breakout from the first base after listing, as the market leaves a correction
- Stop: number not given
- Exit: number not given
- Conditions: Analyst test: listed under 12 months, base of 3+ weeks, depth under 35%, breakout to a new post-listing high
- Data needed: Daily OHLCV from the listing date
- Testable: partly
- Claim: Dick's +500%; Cisco +70,000–80,000% (heard; transcript may be wrong)
- Clarity: medium

**Rule 2.6: Follow-through day needs a setup**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: After a follow-through day, buy only stocks already breaking out of a sound base; exposure 5–20%
- Stop: number not given
- Exit: number not given
- Conditions: The text gives no follow-through definition. Analyst test: index up >= 1.25% on higher volume on day 4 or later of a rally attempt
- Data needed: Index OHLCV, stock OHLCV
- Testable: yes
- Claim: Attributed to O'Neil; no statistic given
- Clarity: medium

**C. Forecasts to track**

- Index expected to fall toward its 200-day MA because breadth had already dropped below 50%. Recording date not given, so it can only be checked after finding the upload date.

**D. Comment**

Best item: the exact 25%, 50%, 100% ladder and the 50% breadth line. Both are fully testable in India.  
Weakness: examples are all giant winners (Amgen, Cisco). Breadth can stay weak for months while the index keeps rising, so timing is poor.  
Peloton is a mixed example: it later lost most of its value, which supports selling into strength.

### Video 3: The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke | TraderLion | Ne3X-l6W4CQ

Useful: YES

**A. Key points**

1. 5-SMA model: a strong leader closes above its 5-day SMA many days in a row. Buy the first close below it and exit on the first close back above, usually within 2–3 days.
2. The study used no stop. After a blow-off top the exit could take 20 days. She calls it a model, not a mechanical system.
3. Part-time version: scan at night, buy calls at the open, then go to work.
4. One trader's options style: call spreads, straddles or plain calls, held 2–5 days, closed if the trade loses 50%, 2–3 trades a week.
5. Session timing: she starts the US session at 8:00 AM Eastern, before the 9:30 open, and looks for what trends from that point. Holding time 20–30 minutes with a trailing stop.
6. Gap and go: the market opens with a gap and continues with consecutive bars in the same direction.
7. Another trader uses three patterns, 5–7 trades a week, average hold 7 minutes, scales out, and has a hard stop.
8. Mixing styles hurts: one skilled trader with fully quantified strategies has been flat for 4 years because he mixes time frames.
9. Claims: under 8% of accounts profitable in one study; 97% of day traders lose in another.
10. A simple model on liquid large caps had one losing year in 20 (2022). Its rules are not given.
11. Fewer trades, and statistics by time of day, raise the odds.

**B. Rules**

**Rule 3.1: First close below the 5-SMA**
- Type: swing
- Market: strong stocks, liquid large caps
- Timeframe: daily
- Entry: Buy at the first close below the 5-day SMA after a run of closes above it; run length not given (analyst test: 5+ closes)
- Stop: None in the original study (analyst test: with and without a 7% stop)
- Exit: First close back above the 5-day SMA, usually 2–3 days, worst case about 20
- Conditions: Stock has relative strength and leadership; avoid after a blow-off spike
- Data needed: Daily OHLC, relative-strength rank
- Testable: yes
- Claim: She asks what percentage is profitable; the answer is not in the text
- Clarity: high

**Rule 3.2: Overnight scan, calls at the open**
- Type: options
- Market: stock options
- Timeframe: daily
- Entry: Scan at night, buy calls, call spreads or straddles at the next open; strike and expiry not given
- Stop: Close at 50% loss of premium
- Exit: After 2–5 days
- Conditions: 2–3 setups a week; pair with a tested pattern such as the 5-SMA
- Data needed: Option prices at the open, bid/ask, IV
- Testable: partly
- Claim: 'Bread and butter' for one trader
- Clarity: medium

**Rule 3.3: Trend from the 8:00 AM reference price**
- Type: intraday / futures
- Market: US index and other futures
- Timeframe: intraday
- Entry: Trade in the direction the market moves away from its 8:00 AM ET price; trigger not given (analyst test: above/below the first 15-minute range)
- Stop: Trailing stop; size not given
- Exit: Hold 20–30 minutes
- Conditions: 8:00 AM ET is 5:30 PM IST in US summer time and 6:30 PM IST in winter
- Data needed: 1 or 5-minute futures data
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**Rule 3.4: Gap and go**
- Type: intraday
- Market: index futures (test on Nifty/Bank Nifty from 9:15 AM)
- Timeframe: intraday
- Entry: Gap at the open, then consecutive bars in the gap direction; bar size and count not given (analyst test: gap > 0.3%, first three 5-minute bars in the same direction)
- Stop: number not given (analyst test: other side of the opening bars)
- Exit: number not given (analyst test: close of day)
- Conditions: Gap not filled in the opening bars
- Data needed: 5-minute index data
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 3.5: One style only**
- Type: other (process)
- Market: any
- Timeframe: any
- Entry: Trade 2–3 proven patterns in one time frame
- Stop: As per pattern
- Exit: As per pattern
- Conditions: Keep statistics by time of day and drop the weak hours
- Data needed: Own trade log
- Testable: partly
- Claim: A trader with many quantified strategies was flat over 4 years
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

The 5-SMA pullback is the most testable idea in the packet: entry and exit are exact and it trades often.  
Weakness: no stop. A high hit rate with occasional 20-day drawdowns is the classic profile that looks safe until a crash.  
The 50% premium stop is hard to execute on illiquid Indian stock options, where spreads are wide.

### Video 4: Linda Raschke - She MASTERED Trading | Top 20 World Trader & Market Wizard | Words of Rizdom | RSAEh1qKjxo

Useful: PARTLY

**A. Key points**

1. Mostly an interview about her life. Few rules survive.
2. Turtle Soup (from Street Smarts, written with Larry Connors, 1996): trade the failure of a Turtle-style trend-following breakout.
3. She is a pure technician: no news and no order flow needed.
4. Learning method: see a pattern such as a trend day, then find 20 past examples yourself before trusting it.
5. Watch whether two related markets are converging or diverging. An abnormal relationship is a signal in itself, and arbitrage trades that bet on a return to normal can fail.
6. After about 5 minutes in a trade you often understand the market better than before entry.
7. Starting with $20,000–30,000 and without 1.5–2 years of living costs is a serious handicap.

**B. Rules**

**Rule 4.1: Turtle Soup: failed breakout**
- Type: swing
- Market: futures, index, stocks
- Timeframe: daily
- Entry: Trade against a breakout that fails. Numbers not given in this video. Analyst test (from the published version): price makes a new 20-day low, the earlier 20-day low is at least 4 sessions old, buy when price recovers above that earlier low
- Stop: Just below the new low (analyst test)
- Exit: number not given (analyst test: trail, or exit after 3–5 days)
- Conditions: Mirror rule for 20-day highs
- Data needed: Daily OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 4.2: 20-example rule**
- Type: other (research)
- Market: any
- Timeframe: any
- Entry: Trade a new pattern only after finding 20 past examples
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Count failures as well as successes
- Data needed: Chart history
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Turtle Soup is worth testing on gold and Nifty. It is close to the 'liquidity sweep' idea used by many price-action traders.  
Weakness: exact rules come from her book, not from this text. Twenty examples are enough to learn a pattern, not to prove an edge.

### Video 5: The 3 Entry Secrets of Mark Minervini (Explained Simply) | TheMintCode | ej706_GiC5k

Useful: YES

**A. Key points**

1. Three entries inside a cup pattern: low cheat, mid cheat and pivot.
2. Low cheat: cup about 60% complete. Earliest entry, no breakout sign yet, so small size.
3. Mid cheat: about 70% complete, middle to upper part of the base. Add here if the first entry is working.
4. Pivot: about 90% complete. Buy the break of the pivot on volume, with the heaviest size.
5. Profit on the low-cheat entry pays for the risk of the mid-cheat entry.

**B. Rules**

**Rule 5.1: Staged cup entry: low cheat, mid cheat, pivot**
- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Buy 1: small size at ~60% of the cup. Buy 2: add at ~70%. Buy 3: largest size on the break of the pivot (~90%) with volume
- Stop: number not given (analyst test: below the low of the latest tight area)
- Exit: number not given
- Conditions: Add only when the earlier entry is in profit. Analyst test: % complete = (price - cup low) / (cup high - cup low); sizes 25/25/50
- Data needed: Daily OHLCV, cup detection
- Testable: partly
- Claim: After the pivot the stock 'often moves quickly and strongly'
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

New: puts percentages on each stage, so the early entries can be compared with the normal breakout.  
Weakness: it is not said whether 60/70/90% refers to time or to price recovery. 'Percent complete' is only known afterwards.  
Putting the largest size at the highest price raises the average cost, so one failed breakout can wipe out the early gains.

### Video 6: The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke | TraderLion | kTqKRi-j9kM

Useful: YES

**A. Key points**

1. The longer the hold, the lower the win rate. Trend followers win only about 32% of the time.
2. Box structure: at least two touches for resistance and two for support. Watch the middle of the box.
3. A breakout that falls back into the box is a trap. If you are stopped out of a good breakout, re-entering is fine.
4. Preferred chart: 240 minutes. Uses 120 minutes for grains, because trading hours differ. Daily works but gives far fewer setups.
5. Three-bar pattern: a bar stays inside the previous two days' high and low, then the break of that range is the trigger.
6. Frequency: about 3 choice setups per market per year, of which she may catch one. In 100 setups she may capture 65, and about 10 are home runs.
7. Only about 25% of conditions justify a trailing stop. Otherwise exit at the end of the day, next morning, at the previous day's high, or into a rally. Typical hold 1–3 days.
8. Climax pattern: range expansion plus a close outside the Keltner channel, then expect a reaction back.
9. Breadth: 5-day and 10-day MAs of market breadth for overbought/oversold. When the 10-day averages of the NYSE TICK high and low narrow, it signals complacency, like a low VIX.
10. Floor trick: buy very cheap far OTM options (1/16) so you can trade against the trend with limited risk.
11. Warning from experience: short straddles on a takeover stock lost about $80,000 against a $45,000 account.

**B. Rules**

**Rule 6.1: Two-day range (three-bar) breakout**
- Type: swing / futures
- Market: futures (test on Nifty, gold)
- Timeframe: daily, entry on 240-minute
- Entry: After a bar that stays inside the previous two days' high-low range, buy the break of the two-day high or sell the break of the two-day low
- Stop: number not given (analyst test: other side of the inside bar)
- Exit: Same-day close, next morning or the previous day's high; hold 1–3 days
- Conditions: Better when it comes out of a tight coil
- Data needed: Daily and 240-minute OHLC
- Testable: yes
- Claim: 10 of 100 trades are home runs
- Clarity: medium

**Rule 6.2: Box breakout with re-entry**
- Type: swing / futures
- Market: futures, index
- Timeframe: 240-minute (120 for grains)
- Entry: Breakout from a box with at least 2 resistance and 2 support touches; re-enter if stopped and price breaks out again
- Stop: Exit when price falls back inside the box (analyst test: close below the box midpoint)
- Exit: Trail only in strong cases (~25%); otherwise 1–3 days
- Conditions: Volume and prior structure should support it; volume number not given
- Data needed: 240-minute OHLCV
- Testable: partly
- Claim: Captures about 65 of 100 setups; ~3 choice setups per market per year
- Clarity: medium

**Rule 6.3: Keltner climax fade**
- Type: swing
- Market: futures
- Timeframe: 240-minute / daily
- Entry: After range expansion and a close outside the Keltner channel, trade the reaction back; channel settings not given (analyst test: 20 EMA, 2.5 ATR, range >= 2 x ATR)
- Stop: number not given (analyst test: beyond the climax bar)
- Exit: number not given (analyst test: 20 EMA)
- Conditions: Not in a fresh breakout from a long box
- Data needed: OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 6.4: Exit rule: trail in only 25% of cases**
- Type: other (exit)
- Market: futures, stocks
- Timeframe: daily
- Entry: Already in a trade
- Stop: Volatility stop; size not given
- Exit: Default: exit at end of day, next morning or the previous day's high. Trail only on exceptional initial conditions
- Conditions: 'Exceptional' is not defined (analyst test: breakout from a 20-day low-volatility range)
- Data needed: Trade list plus OHLC
- Testable: partly
- Claim: Only ~25% of conditions demand a trailing stop
- Clarity: medium

**Rule 6.5: TICK range complacency signal**
- Type: macro / intraday
- Market: US index
- Timeframe: daily
- Entry: Be cautious on longs when the 10-day averages of the daily TICK high and TICK low narrow; threshold not given
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Read with the 5 and 10-day breadth averages. India has no official TICK; test with Nifty 500 advance/decline
- Data needed: NYSE TICK daily high/low, breadth
- Testable: partly
- Claim: Compared to a low VIX
- Clarity: medium

**Rule 6.6: No short straddles on takeover candidates**
- Type: options
- Market: stock options
- Timeframe: event
- Entry: Do not sell straddles on a stock with takeover or similar gap risk
- Stop: Not applicable
- Exit: Not applicable
- Conditions: In India also results day, court orders and regulatory decisions
- Data needed: Event calendar
- Testable: partly
- Claim: One such trade lost ~$80,000
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Most valuable: the 25% figure. It says a quick exit should be the default and trailing the exception, the reverse of common advice.  
Conflict: Minervini-type rules trail winners for months. They are different styles, so do not mix them in one system.  
Patterns are described from her charts, so most stops and settings are missing. Around 3 setups a year per market needs many markets.

### Video 7: Claude Tested Over 9,000 Trading Strategies (Here's What Works) | AI Pathways | nLQhKkjkuWI

Useful: YES

**A. Key points**

1. Over 9,000 strategy versions tested on 30 assets and 15 years of data (about 2010–2025). No intraday, futures or options.
2. Pass conditions: Sharpe above 0.5 on unseen data and maximum drawdown not above 35%.
3. Only 44% of strategies that looked strong in-sample stayed strong out of sample. The rest were overfitted.
4. 478 strategies survived, and 64% of those were mean reversion.
5. Mean reversion was the only family positive on average in raw form. Trend, volume, composite, volatility and pattern families averaged negative.
6. RSI mean reversion survived on 20 different tickers.
7. Dual momentum on Nvidia and similar names had drawdowns of 61% and 51%.
8. ETFs with short history were dropped: XLC started in mid-2018, leaving about 6.5 years.
9. He calls this a floor: raw signals before risk management and position sizing.

**B. Rules**

**Rule 7.1: RSI mean reversion**
- Type: swing
- Market: US stocks and ETFs (test on Nifty 50 stocks and ETFs)
- Timeframe: daily
- Entry: Buy when RSI is oversold; period and level not given (analyst test: RSI(2) < 10, and RSI(14) < 30)
- Stop: number not given
- Exit: When RSI recovers; level not given (analyst test: RSI(2) > 70 or close > 5SMA)
- Conditions: Analyst test: with and without the filter close > 200DMA; include costs
- Data needed: Daily OHLC for 15 years, including delisted stocks
- Testable: yes
- Claim: Survived on 20 of 30 assets; 64% of 478 survivors were mean reversion
- Clarity: medium

**Rule 7.2: Strategy acceptance filter**
- Type: other (research)
- Market: any
- Timeframe: any
- Entry: Accept a strategy only if out-of-sample Sharpe > 0.5 and maximum drawdown <= 35%
- Stop: Not applicable
- Exit: Retire it if live results break the limits (analyst addition)
- Conditions: Keep unseen data untouched until the final test; split dates not given
- Data needed: Backtest results in-sample and out-of-sample
- Testable: yes
- Claim: Only 44% of good in-sample strategies held up
- Clarity: high

**Rule 7.3: Bollinger Band reversion**
- Type: swing
- Market: US stocks and ETFs
- Timeframe: daily
- Entry: Fade a move outside the band; settings not given (analyst test: close below the 20-day, 2 SD lower band)
- Stop: number not given
- Exit: number not given (analyst test: middle band)
- Conditions: Named as part of the mean-reversion family
- Data needed: Daily OHLC
- Testable: yes
- Claim: Family positive on average; no separate figure
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Useful filter numbers, and an honest point that 56% of good backtests fail on new data.  
Weakness: 478 of 9,000 is about 5%, close to what luck alone could produce. No correction for the number of tests, and trading costs are not mentioned in the text.  
Dip-buying looks good on assets that rose for 15 years. Thirty US assets are not 'unrelated', and Nvidia was picked with hindsight.

## Top 10 most promising rules

1. **Video 3, first close below the 5-SMA:** exact entry and exit, frequent trades, and easy to run on Nifty 100 stocks.
2. **Video 7, RSI mean reversion:** survived on 20 assets in a large test; needs an independent check with costs and delisted stocks.
3. **Video 2, breadth divergence at 50%:** one clear threshold and a useful risk switch for Nifty traders.
4. **Video 2, progressive exposure 25/50/100:** can be added to any system, and the effect on drawdown can be measured.
5. **Video 6, two-day range breakout:** simple range rule with a 1–3 day hold, testable on Nifty and gold.
6. **Video 4, Turtle Soup failed breakout:** fully mechanical in its published form and trades against crowded breakouts.
7. **Video 7, strategy acceptance filter:** use it on every other rule here before risking money.
8. **Video 2, resilient leader in a correction:** measures strength when it matters most; needs exact definitions.
9. **Video 2, lock part profit at 12–20%:** direct comparison with a pure trailing exit is easy.
10. **Video 6, trail in only 25% of cases:** challenges the usual advice, and exit styles can be compared on the same entries.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_11,4FVtrTx1Tow,Page Industries (Jockey India) चे Business Model आणि Value Chain Analysis | Textile Sector Analysis,Boring habit product with a distribution moat,investing,Indian consumer stocks,yearly,"Shortlist when the product is a repeat daily purchase, priced at a premium, made in-house and sold through wide distribution",Not applicable,Review when heavy discounting starts; number not given (analyst test: gross margin down 2+ points for 2 straight years),Analyst test version: gross margin above the sector median and ROCE > 20% in each of the last 5 years,"Annual reports, gross margin, ROCE, outlet count",partly,No statistic given,low
Packet_2026-12-12_11,4FVtrTx1Tow,Page Industries (Jockey India) चे Business Model आणि Value Chain Analysis | Textile Sector Analysis,Licence-dependency check,investing,companies built on a licensed brand,yearly,"Before buying, read the licence term, renewal date, royalty rate and exclusivity",Not applicable,Reassess on a licence dispute or non-renewal; number not given,Applies when most of the revenue comes from a brand the company does not own,"Annual report, licence agreement disclosures",no,Page's main pillar is owned by another party,medium
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,Breadth divergence warning,macro / positional,index (test on Nifty 50 with Nifty 500 breadth),daily,Reduce longs when the index is at a new high and < 50% of stocks are above their 200DMA,Not applicable,Return to normal when breadth is back above 50%; how far above not given,Also watch % of stocks above the 50DMA. Analyst test: index within 2% of its 52-week high,Daily closes of Nifty 500 members with historical membership,yes,"Was followed by a fall, with breadth reaching the 30s",high
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,Progressive exposure 25/50/100,other (position size),stocks,daily,Start at 25% invested (4–5 positions of 5%); then 50% (10% positions); then 75–100%,As per each trade,Do not step up unless existing trades are in profit; cut back when they lose (amount not given),Analyst test: step up only when open trades are net positive and at least 2 new setups exist,Trade list from any base system,yes,No statistic given,high
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,Lock part profit at 2x or more of risk,swing,stocks,daily,Already long,5–8% initial stop,Sell part when up 12–20%; share not given (analyst test: 50%),Suggested for beginners in particular,Daily OHLC,yes,No statistic given,high
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,Relative resilience leader in a correction,positional,stocks,daily,"Buy when a stock leaves its base near a new high as the market turns up, having stayed close to its 50DMA during the fall",number not given (normal risk 5–8%),"Sell into strength, as in the rule above",Market far below its 200DMA; stock within 25% of its 52-week high; not a stock 40–50% down. Analyst test: stock's fall less than half the index's fall,"Daily OHLC, index, historical membership",yes,Amgen +360% in 12–18 months; leaders double while the market gains 15–30%,medium
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,IPO primary base breakout,swing / positional,recent IPOs,daily,"Buy the breakout from the first base after listing, as the market leaves a correction",number not given,number not given,"Analyst test: listed under 12 months, base of 3+ weeks, depth under 35%, breakout to a new post-listing high",Daily OHLCV from the listing date,partly,"Dick's +500%; Cisco +70,000–80,000% (heard; transcript may be wrong)",medium
Packet_2026-12-12_11,M_tD6X0CSOI,The Perfect VCP Trading Setup with Mark Minervini,Follow-through day needs a setup,swing,stocks,daily,"After a follow-through day, buy only stocks already breaking out of a sound base; exposure 5–20%",number not given,number not given,The text gives no follow-through definition. Analyst test: index up >= 1.25% on higher volume on day 4 or later of a rally attempt,"Index OHLCV, stock OHLCV",yes,Attributed to O'Neil; no statistic given,medium
Packet_2026-12-12_11,Ne3X-l6W4CQ,The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke,First close below the 5-SMA,swing,"strong stocks, liquid large caps",daily,Buy at the first close below the 5-day SMA after a run of closes above it; run length not given (analyst test: 5+ closes),None in the original study (analyst test: with and without a 7% stop),"First close back above the 5-day SMA, usually 2–3 days, worst case about 20",Stock has relative strength and leadership; avoid after a blow-off spike,"Daily OHLC, relative-strength rank",yes,She asks what percentage is profitable; the answer is not in the text,high
Packet_2026-12-12_11,Ne3X-l6W4CQ,The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke,"Overnight scan, calls at the open",options,stock options,daily,"Scan at night, buy calls, call spreads or straddles at the next open; strike and expiry not given",Close at 50% loss of premium,After 2–5 days,2–3 setups a week; pair with a tested pattern such as the 5-SMA,"Option prices at the open, bid/ask, IV",partly,'Bread and butter' for one trader,medium
Packet_2026-12-12_11,Ne3X-l6W4CQ,The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke,Trend from the 8:00 AM reference price,intraday / futures,US index and other futures,intraday,Trade in the direction the market moves away from its 8:00 AM ET price; trigger not given (analyst test: above/below the first 15-minute range),Trailing stop; size not given,Hold 20–30 minutes,8:00 AM ET is 5:30 PM IST in US summer time and 6:30 PM IST in winter,1 or 5-minute futures data,partly,No statistic given,medium
Packet_2026-12-12_11,Ne3X-l6W4CQ,The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke,Gap and go,intraday,index futures (test on Nifty/Bank Nifty from 9:15 AM),intraday,"Gap at the open, then consecutive bars in the gap direction; bar size and count not given (analyst test: gap > 0.3%, first three 5-minute bars in the same direction)",number not given (analyst test: other side of the opening bars),number not given (analyst test: close of day),Gap not filled in the opening bars,5-minute index data,yes,No statistic given,medium
Packet_2026-12-12_11,Ne3X-l6W4CQ,The 10 Lessons Part Time Traders NEED to Learn to be Successful - From Market Wizard Linda Raschke,One style only,other (process),any,any,Trade 2–3 proven patterns in one time frame,As per pattern,As per pattern,Keep statistics by time of day and drop the weak hours,Own trade log,partly,A trader with many quantified strategies was flat over 4 years,medium
Packet_2026-12-12_11,RSAEh1qKjxo,Linda Raschke - She MASTERED Trading | Top 20 World Trader & Market Wizard,Turtle Soup: failed breakout,swing,"futures, index, stocks",daily,"Trade against a breakout that fails. Numbers not given in this video. Analyst test (from the published version): price makes a new 20-day low, the earlier 20-day low is at least 4 sessions old, buy when price recovers above that earlier low",Just below the new low (analyst test),"number not given (analyst test: trail, or exit after 3–5 days)",Mirror rule for 20-day highs,Daily OHLC,yes,No statistic given,medium
Packet_2026-12-12_11,RSAEh1qKjxo,Linda Raschke - She MASTERED Trading | Top 20 World Trader & Market Wizard,20-example rule,other (research),any,any,Trade a new pattern only after finding 20 past examples,Not applicable,Not applicable,Count failures as well as successes,Chart history,partly,No statistic given,medium
Packet_2026-12-12_11,ej706_GiC5k,The 3 Entry Secrets of Mark Minervini (Explained Simply),"Staged cup entry: low cheat, mid cheat, pivot",swing,stocks,daily,Buy 1: small size at ~60% of the cup. Buy 2: add at ~70%. Buy 3: largest size on the break of the pivot (~90%) with volume,number not given (analyst test: below the low of the latest tight area),number not given,Add only when the earlier entry is in profit. Analyst test: % complete = (price - cup low) / (cup high - cup low); sizes 25/25/50,"Daily OHLCV, cup detection",partly,After the pivot the stock 'often moves quickly and strongly',medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,Two-day range (three-bar) breakout,swing / futures,"futures (test on Nifty, gold)","daily, entry on 240-minute","After a bar that stays inside the previous two days' high-low range, buy the break of the two-day high or sell the break of the two-day low",number not given (analyst test: other side of the inside bar),"Same-day close, next morning or the previous day's high; hold 1–3 days",Better when it comes out of a tight coil,Daily and 240-minute OHLC,yes,10 of 100 trades are home runs,medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,Box breakout with re-entry,swing / futures,"futures, index",240-minute (120 for grains),Breakout from a box with at least 2 resistance and 2 support touches; re-enter if stopped and price breaks out again,Exit when price falls back inside the box (analyst test: close below the box midpoint),Trail only in strong cases (~25%); otherwise 1–3 days,Volume and prior structure should support it; volume number not given,240-minute OHLCV,partly,Captures about 65 of 100 setups; ~3 choice setups per market per year,medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,Keltner climax fade,swing,futures,240-minute / daily,"After range expansion and a close outside the Keltner channel, trade the reaction back; channel settings not given (analyst test: 20 EMA, 2.5 ATR, range >= 2 x ATR)",number not given (analyst test: beyond the climax bar),number not given (analyst test: 20 EMA),Not in a fresh breakout from a long box,OHLC,yes,No statistic given,medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,Exit rule: trail in only 25% of cases,other (exit),"futures, stocks",daily,Already in a trade,Volatility stop; size not given,"Default: exit at end of day, next morning or the previous day's high. Trail only on exceptional initial conditions",'Exceptional' is not defined (analyst test: breakout from a 20-day low-volatility range),Trade list plus OHLC,partly,Only ~25% of conditions demand a trailing stop,medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,TICK range complacency signal,macro / intraday,US index,daily,Be cautious on longs when the 10-day averages of the daily TICK high and TICK low narrow; threshold not given,Not applicable,Not applicable,Read with the 5 and 10-day breadth averages. India has no official TICK; test with Nifty 500 advance/decline,"NYSE TICK daily high/low, breadth",partly,Compared to a low VIX,medium
Packet_2026-12-12_11,kTqKRi-j9kM,The 5 Essential Sell Rules from a Market Wizard - Linda Bradford Raschke,No short straddles on takeover candidates,options,stock options,event,Do not sell straddles on a stock with takeover or similar gap risk,Not applicable,Not applicable,"In India also results day, court orders and regulatory decisions",Event calendar,partly,"One such trade lost ~$80,000",high
Packet_2026-12-12_11,nLQhKkjkuWI,"Claude Tested Over 9,000 Trading Strategies (Here's What Works)",RSI mean reversion,swing,US stocks and ETFs (test on Nifty 50 stocks and ETFs),daily,"Buy when RSI is oversold; period and level not given (analyst test: RSI(2) < 10, and RSI(14) < 30)",number not given,When RSI recovers; level not given (analyst test: RSI(2) > 70 or close > 5SMA),Analyst test: with and without the filter close > 200DMA; include costs,"Daily OHLC for 15 years, including delisted stocks",yes,Survived on 20 of 30 assets; 64% of 478 survivors were mean reversion,medium
Packet_2026-12-12_11,nLQhKkjkuWI,"Claude Tested Over 9,000 Trading Strategies (Here's What Works)",Strategy acceptance filter,other (research),any,any,Accept a strategy only if out-of-sample Sharpe > 0.5 and maximum drawdown <= 35%,Not applicable,Retire it if live results break the limits (analyst addition),Keep unseen data untouched until the final test; split dates not given,Backtest results in-sample and out-of-sample,yes,Only 44% of good in-sample strategies held up,high
Packet_2026-12-12_11,nLQhKkjkuWI,"Claude Tested Over 9,000 Trading Strategies (Here's What Works)",Bollinger Band reversion,swing,US stocks and ETFs,daily,"Fade a move outside the band; settings not given (analyst test: close below the 20-day, 2 SD lower band)",number not given,number not given (analyst test: middle band),Named as part of the mean-reversion family,Daily OHLC,yes,Family positive on average; no separate figure,low
```

ALL VIDEOS DONE: 7

---

# Packet_2026-12-13_01 — answer

Notes: every source here is a filtered transcript, so some context is missing. "Number not given" means the source gave none. Items marked "analyst test" are added to make a rule testable and are not the speaker's. Claims are unverified. US times are converted to Indian time (IST).

### Video 1: Learning to Love Investment Bubbles | The Meb Faber Show | 2Na40XL-3eo

Useful: YES

**A. Key points**

1. Faber's 2011 paper asks what a trend follower would have earned in history's great bubbles, defined as markets that later fell at least 90%.
2. Rule: hold a market when its price is above the 10-month simple moving average, otherwise hold T-bills (also tested with plain cash). The 10-month SMA is the monthly version of the 200-day MA.
3. S&P 500 over the bubble period: buy and hold ~7% a year, timing ~10%. He says this is not typical; usually returns are similar and the gain is lower risk. Volatility ~14% fell to ~10%. Drawdown is usually cut in half.
4. Bubble markets: volatility ~22% a year (normal stocks 17–18%) and maximum drawdown ~2/3. A return of '32% nominal' is heard, with the context cut (transcript may be wrong).
5. Timing on those markets added over 2 percentage points a year, cut volatility by about a third and drawdown by almost half (to about 40%).
6. South Sea Company: buy and hold about -3% a year, ~-15% in total, ~90% maximum loss for late buyers. Trend following still had a 44% drawdown.
7. Investors start to feel uncomfortable at about -10%.

**B. Rules**

**Rule 1.1: 10-month SMA timing**
- Type: positional / investing
- Market: any index, gold, commodities
- Timeframe: monthly
- Entry: Buy at month-end when the close is above the 10-month SMA
- Stop: None inside the month
- Exit: Sell at month-end when the close is below the 10-month SMA; hold T-bills or a liquid fund
- Conditions: Check once a month only; apply to each market separately
- Data needed: Monthly closes, T-bill or liquid-fund returns
- Testable: yes
- Claim: Return +2 points a year, volatility -1/3, drawdown almost halved in bubble markets
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

The clearest rule in this packet, with over a decade of follow-up. Works on gold and Nifty with free data.  
Weakness: bubbles were chosen because they later crashed, which flatters any exit rule.  
It whipsaws in sideways markets, and every switch can trigger capital gains tax in India.

### Video 2: How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google | Talks at Google | B1RhAWzUCsc

Useful: YES

**A. Key points**

1. CAPE = price divided by 10-year average inflation-adjusted earnings. Low CAPE has led to better 10-year returns.
2. Buying a market below CAPE 10 gave very good returns. He quotes about 16% a year after inflation for a top bucket; the table context is cut.
3. Inflation matters: investors pay higher multiples when inflation is 1–4%. Above roughly 3–4%, multiples fall.
4. Strategy: each year own the cheapest 25% of countries by CAPE, about 10 countries in a basket. Returns heard as about 20% a year over 1, 3 and 5 years for the extreme cheap cases.
5. 2013 example: the cheapest countries returned 10–20%; the most expensive returned -5% to -18%. Colombia's CAPE was then in the mid to high 30s.
6. Do not simply short expensive countries: the shorts can rise 80% while the longs gain 30%. Do not short what is already down 50%.
7. Home bias is about 70% almost everywhere (US 78%), even in Canada, which is about 4% of world value.
8. The largest stock in each sector later lagged the market by about 3% a year for 10 years.
9. Copying Buffett's top 10 disclosed holdings each quarter beat the market by ~7% a year since 1999. Two other managers are quoted at 14% and 18% a year.
10. High-dividend stocks worked because they were cheap. When they trade at a premium to the market, that reason is gone.
11. Loss arithmetic: pain accelerates after 10–15%. -50% needs +100%, -75% needs +300%.
12. Currencies can move 20–30% in a year.

**B. Rules**

**Rule 2.1: Cheapest 25% of countries by CAPE**
- Type: investing
- Market: country indices / country ETFs
- Timeframe: yearly
- Entry: Once a year buy the cheapest 25% of countries by CAPE, equal weight, about 10 countries
- Stop: number not given
- Exit: Rebalance yearly; sell countries that leave the cheapest 25%
- Conditions: Long only; do not short the expensive ones
- Data needed: CAPE by country, country total returns
- Testable: yes
- Claim: Extreme cheap cases compounded ~20% a year over 1, 3 and 5 years
- Clarity: high

**Rule 2.2: Buy a market when CAPE is under 10**
- Type: investing
- Market: country indices
- Timeframe: yearly
- Entry: CAPE < 10
- Stop: number not given
- Exit: number not given (analyst test: hold 10 years, or sell above CAPE 20)
- Conditions: Stronger when inflation is 1–4%
- Data needed: CAPE and CPI history
- Testable: yes
- Claim: 'Great' future returns; about 16% a year real heard for a top bucket
- Clarity: medium

**Rule 2.3: Avoid the largest stock in each sector**
- Type: investing
- Market: stocks (US; test on NSE sectors)
- Timeframe: yearly
- Entry: Exclude or underweight the biggest company by market value in each sector
- Stop: Not applicable
- Exit: Review yearly
- Conditions: Measure over the next 10 years
- Data needed: Historical market cap and sector membership
- Testable: yes
- Claim: Lags the market by 3% a year for 10 years
- Clarity: high

**Rule 2.4: Clone a top investor's 10 largest disclosed holdings**
- Type: investing
- Market: US stocks
- Timeframe: quarterly
- Entry: After each 13F filing buy the manager's top 10 holdings, equal weight
- Stop: number not given
- Exit: Replace at the next filing
- Conditions: Choose low-turnover value managers; trade after the filing date, not the quarter-end. Indian version: shareholding above 1% in quarterly filings
- Data needed: 13F history, prices
- Testable: yes
- Claim: Buffett clone +7% a year over the market since 1999
- Clarity: high

**Rule 2.5: Skip high-dividend stocks when they are expensive**
- Type: investing
- Market: stocks
- Timeframe: yearly
- Entry: Buy high-dividend stocks only when the group's valuation is below the market's
- Stop: Not applicable
- Exit: Leave when the group trades at a premium to the market
- Conditions: Valuation measure not specified (analyst test: median P/E and P/B)
- Data needed: Dividend yield, P/E, P/B
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

- US stocks about 4–5% a year over 10 years; US 10-year bond at 2.5% (talk appears to date from about 2014; the date is not in the text).
- 'Likely eventually go broke' for some large US pension funds within 10–30 years.

**D. Comment**

Good range of testable investing rules with numbers. The sector-leader and dividend-valuation rules are rarely tested in India.  
Weakness: the 4–5% US forecast turned out far too low over the next decade. CAPE says little about timing.  
Cheap countries can have capital controls or sanctions: Russia was on such lists, and foreign holders were later locked out.

### Video 3: Andreas Clenow - Trend Following Is…About Taking A Lot Of Bets On A Very Large Number Of Ma | The Meb Faber Show | CQC_GGLtfXo

Useful: YES

**A. Key points**

1. Trend following is a portfolio method. On one market the result is mostly luck.
2. Core model (about 80% of his first book): a breakout entry with a moving-average trend filter. The same rules run on gold, soybeans, bonds, currencies and equity indices.
3. More than 70% of trades can be small losses.
4. Entry and exit details matter little. Diversification and position size matter far more.
5. Small changes in risk level and sector weights reproduce big trend-following funds with a 0.7–0.9 correlation.
6. Long-only gives perhaps more return, but the short side pays in crises and makes it a diversifier.
7. Typical allocations: about 5%. He knows no institution above 20%. Trend returns have fallen over the last decade.
8. Expect 5–7% a year from equities over 30–40 years, with falls of 50–60%. 20% a year is not realistic for long.
9. An index of 500 stocks is not equal: some weigh over 5%, the smallest around 0.001%.
10. A system with 500 variables is curve-fitted. Test every claim yourself.

**B. Rules**

**Rule 3.1: Diversified breakout with trend filter**
- Type: positional / futures
- Market: many futures: metals, farm goods, bonds, currencies, indices
- Timeframe: daily
- Entry: Breakout in the direction of the moving-average trend; lengths not given here. Analyst test (from the published version): 50-day closing high with 50EMA > 100EMA; reverse for shorts
- Stop: number not given (analyst test: 3 ATR trailing)
- Exit: Trailing stop only, no target
- Conditions: Same rules on every market; at least 20–30 markets; equal volatility per position
- Data needed: Daily continuous futures data, ATR
- Testable: yes
- Claim: Up to or above 70% losing trades; 0.7–0.9 correlation with large funds
- Clarity: medium

**Rule 3.2: Trend-following share of portfolio**
- Type: investing
- Market: managed futures / trend strategy
- Timeframe: yearly
- Entry: Allocate about 5%, at most 20%
- Stop: Not applicable
- Exit: Rebalance yearly (analyst test)
- Conditions: Alongside equities; keep both long and short sides
- Data needed: Equity and trend index returns
- Testable: yes
- Claim: No institution he knows exceeds 20%
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Strong message for gold-only or Nifty-only traders: a trend system on one market has no statistical safety.  
Weakness: 20–30 futures need large capital. MCX and NSE offer only a few liquid, unrelated contracts.  
The transcript stops before 'Stocks on the Move' rules are explained.

### Video 4: How a Pro Starts the Trading Day | MoneyShow | Do157OHOxxw

Useful: PARTLY

**A. Key points**

1. Linda Raschke: the opportunity is in the morning session. She starts at 6:00 AM Central; activity picks up at 7:00 AM Central (5:30 PM IST in US summer time, 6:30 PM in winter).
2. Preparation the evening before takes about 30 minutes: go through each market and note simple signs, such as a small coil that may break out.
3. Plan for both cases: after a gap down the low may come first, with a trend up and a close near the high.

**B. Rules**

**Rule 4.1: Gap down, low first, trend up**
- Type: intraday
- Market: index futures
- Timeframe: intraday
- Entry: After a gap down, buy when the early low holds and price turns up; trigger not given (analyst test: gap < -0.3%, then a break above the first 30-minute high)
- Stop: Below the early low (analyst test)
- Exit: Close of day, near the high
- Conditions: Not if the low breaks again
- Data needed: 5-minute data
- Testable: yes
- Claim: No statistic given
- Clarity: low

**Rule 4.2: Nightly coil list**
- Type: swing / intraday
- Market: futures, stocks
- Timeframe: daily
- Entry: List markets in a small coil; trade the breakout next morning (analyst test: narrowest range of 7 days, break of that day's high or low)
- Stop: number not given (analyst test: other side of the coil)
- Exit: number not given
- Conditions: About 30 minutes of preparation
- Data needed: Daily OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Short routine video. The coil idea is sound and easy to scan; the rest needs definitions that the text does not give.

### Video 5: #100: Leadership Chat: Trend-following With Meb Faber | Accelerate Financial Technologies Inc. | GyWwfkV0GRY

Useful: YES

**A. Key points**

1. Monthly rule again: at month-end, is the S&P above its 10-month average? In or out, nothing else. The exact indicator hardly matters.
2. It is meant to avoid the 60–90% losses, not the 5–20% ones.
3. Speed matters in crashes: a 200-day MA or faster was out before the one-day -20% crash of 1987; a much slower one stayed in.
4. Almost every asset has lost 50–90% after inflation at some point.
5. Valuation in late 2020: US CAPE ~33 (1999 peak 45), other developed markets ~20, emerging in the low teens. US ~55% of world market value.
6. Bogle formula: 10-year return = dividend yield + earnings growth + change in valuation.
7. Tail-hedge idea: 90% in 10-year US government bonds and the rest in stock-index puts.
8. Chasing performance: CGM Focus rose ~10% a year over a decade, while its average investor lost money after joining following a +70% year and leaving after -50%.
9. One asset for the very long term: small-cap value, everywhere.
10. A fund that buys the 10–12 cheapest country markets yielded over 4%.

**B. Rules**

**Rule 5.1: 10-month SMA timing, month-end only**
- Type: positional / investing
- Market: S&P 500; test on Nifty 50 and gold
- Timeframe: monthly
- Entry: Month-end close above the 10-month SMA
- Stop: None inside the month
- Exit: Month-end close below the 10-month SMA; move to cash or bonds
- Conditions: Analyst test: compare 6, 8, 10 and 12 months to check that the length hardly matters
- Data needed: Monthly closes
- Testable: yes
- Claim: Avoids the 60–90% losses; 200-day or faster was out before the 1987 crash
- Clarity: high

**Rule 5.2: Bogle expected-return formula**
- Type: investing
- Market: equity indices
- Timeframe: yearly
- Entry: Expected 10-year return = dividend yield + earnings growth + yearly change in valuation; raise equity when high, cut when low; cut-off not given
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Use conservative valuation at the end of the period (analyst test: long-term average P/E)
- Data needed: Dividend yield, EPS growth, P/E
- Testable: yes
- Claim: US stocks 1–4% a year from late 2020
- Clarity: high

**Rule 5.3: Tail hedge: bonds plus puts**
- Type: options / investing
- Market: US Treasuries and index puts
- Timeframe: monthly
- Entry: 90% in 10-year government bonds, remaining 10% in index puts; strike and expiry not given
- Stop: Premium is the maximum loss on puts
- Exit: Roll regularly; interval not given
- Conditions: Held as insurance beside equities
- Data needed: Option prices, bond returns
- Testable: partly
- Claim: No statistic given
- Clarity: medium

**Rule 5.4: Small-cap value, worldwide**
- Type: investing
- Market: global small caps (test on Nifty Smallcap 250 value)
- Timeframe: yearly
- Entry: Buy the cheapest small companies; valuation measure not given
- Stop: number not given
- Exit: Yearly rebalance (analyst test)
- Conditions: Very long holding period; US small value had fallen ~50% in Q1 2020
- Data needed: Fundamentals including delisted stocks
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

- US stocks most likely 1–4% a year for the 10 years from late 2020, i.e. until about late 2030. Possible range given: -5 to -10% up to +10% a year.

**D. Comment**

Useful honesty: the edge is avoiding very large falls, not higher return.  
So far the 1–4% forecast has been far too low, since US stocks rose strongly after 2020. It cannot be judged finally before 2030.  
The bond and put mix failed in 2022, when long bonds fell together with stocks.

### Video 6: Ep.110 — Two Quants Walk Into a Bar w/ Meb Faber | Infinite Loops | K9ayA28eWGY

Useful: YES

**A. Key points**

1. What companies do with cash, return versus large US stocks per year: share issuers -3.9%, heavy new borrowers -3.0%, big capital expansion -4.5%, acquisitions -1.6%.
2. Positive: paying down debt (slightly) and buybacks; the buyback number is cut.
3. For taxable investors, value stocks with low or no dividends beat both the S&P and high-dividend stocks.
4. A screen he likes: cheap stocks that have started to recover ('on the mend'), i.e. value plus trend.
5. US is ~60% of world market value but only ~25% of world GDP. Russians hold ~95% in their own market: home bias can ruin you.
6. If the US falls 50%, foreign stocks will probably fall too, even if cheaper.
7. The 10-month average rule, published in 2007, is simple. Following it is the hard part.
8. Stated opinions are unreliable: surveys were extremely bearish with the index down only in the low to mid teens. Watch what people do, not what they say.
9. He thinks Buffett's 90% stocks and 10% T-bills is bad advice for most people.
10. Copying disclosed holdings (13F) makes it hard to justify paying 2% and 20% fees.

**B. Rules**

**Rule 6.1: Avoid share issuers and empire builders**
- Type: investing
- Market: stocks (US; test on NSE 500)
- Timeframe: yearly
- Entry: Exclude companies with a large rise in share count, debt, capital spending or acquisitions; cut-offs not given (analyst test: worst 10% on each measure)
- Stop: Not applicable
- Exit: Re-check yearly
- Conditions: Prefer falling share count and falling debt. Exclude banks from the debt test
- Data needed: Share count, debt, capex, acquisitions from annual reports
- Testable: yes
- Claim: Per year vs large stocks: issuers -3.9%, borrowers -3.0%, expansion -4.5%, acquirers -1.6%
- Clarity: high

**Rule 6.2: Cheap and on the mend**
- Type: investing / positional
- Market: stocks
- Timeframe: monthly
- Entry: Cheap on valuation AND price trend has turned up; numbers not given (analyst test: cheapest 20% on EV/EBIT with close > 10-month SMA)
- Stop: number not given
- Exit: Exit when no longer cheap or when trend breaks (analyst test)
- Conditions: Rebalance monthly or quarterly
- Data needed: Fundamentals with dates, prices
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 6.3: Low-dividend value for taxable accounts**
- Type: investing
- Market: stocks
- Timeframe: yearly
- Entry: Among value stocks, buy those with low or no dividend yield
- Stop: number not given
- Exit: Yearly rebalance
- Conditions: Tax rules differ in India; test after Indian dividend and capital gains tax
- Data needed: Yield, valuation, tax rates
- Testable: yes
- Claim: Beats the S&P and high-dividend stocks in taxable accounts
- Clarity: medium

**Rule 6.4: Survey pessimism versus real positions**
- Type: macro
- Market: index
- Timeframe: weekly
- Entry: Give more weight to actual positions than to opinion surveys; trigger not given
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Analyst test: extreme bearish survey AND high equity allocation = do not treat as a buy signal
- Data needed: Sentiment survey, fund flows, equity allocation
- Testable: partly
- Claim: Surveys very bearish with the index down only in the low to mid teens
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Best item: the capital-allocation table. The numbers are specific and Indian annual reports contain every input.  
Weakness: growing Indian companies often need capital spending and share issues (QIPs), so the US penalty may not carry over.  
The figures come from the speakers' own research; period and method are not in the text.

### Video 7: Linda Raschke on Having an Edge in Trading and the Importance of Data | Crowded Market Report | KJAiBfjaEY0

Useful: YES

**A. Key points**

1. Setup prepared the night before: if price trades below the previous day's low and then comes back above it, go long.
2. When something moves out of a long-standing relationship or range, the cause is usually strong. Go with it, not against it.
3. Exit classes: for day trades, play for small targets 80% of the time, because markets are choppy. Use trailing stops in only 6–7 structures, about 30% of the time.
4. Holding: in one day and out the next, or 2–3 days. About 7 choice chances per market per year.
5. Realistic capture: of 120 system trades you may take 60%. Getting 80% of the system's profit is very good. People do worse than the system 99% of the time.
6. A past win rate of 85% may be only 60% in future, so spread it over about 20 markets.
7. Edges have a half-life: others find them and they fade. A 5/25-day moving-average cross is not an edge.
8. Pooling too much data hides the skew, which is the useful part.
9. Opening trade: a small breakout from the first 15-minute range in the S&P, taken for 2 points.
10. Large winners: heard as '2% of every 10 trades' (transcript may be wrong; probably 2 of 10).
11. VIX falls to single digits roughly once every 10 years.

**B. Rules**

**Rule 7.1: Previous-day low reclaim**
- Type: swing / intraday
- Market: futures, index, gold, stocks
- Timeframe: daily levels, intraday entry
- Entry: Price trades below the previous day's low, then comes back above it: buy. Exact trigger left to judgement (analyst test: 15-minute close back above the level)
- Stop: Below the new low (analyst test)
- Exit: Small target, next-day exit, or 2–3 days
- Conditions: Plan the night before. Analyst test: mirror rule at the previous day's high; add a 20EMA trend filter
- Data needed: Daily and 5 or 15-minute data
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 7.2: Break from a long-standing relationship: follow it**
- Type: swing / macro
- Market: spreads, yields, currencies
- Timeframe: daily
- Entry: When a spread or ratio leaves its long-term range, trade in the direction of the break; range length not given (analyst test: 250-day high or low of the ratio)
- Stop: Back inside the old range (analyst test)
- Exit: number not given
- Conditions: Opposite of the usual mean-reversion pairs trade
- Data needed: Two price series
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 7.3: Win-rate haircut across 20 markets**
- Type: other (research)
- Market: any
- Timeframe: any
- Entry: Assume a backtested 85% win rate becomes 60%; trade it only if it is still profitable, and over ~20 markets
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Out-of-sample check required
- Data needed: Backtest results by market
- Testable: yes
- Claim: 85% past, 60% forward
- Clarity: high

**Rule 7.4: First 15-minute range breakout, small target**
- Type: intraday
- Market: S&P futures; test on Nifty
- Timeframe: intraday
- Entry: Break of the first 15-minute high or low
- Stop: number not given (analyst test: other side of the range)
- Exit: About 2 S&P points; Nifty equivalent not given (analyst test: 0.25 x the daily ATR)
- Conditions: Mentioned only as a small trade to start the day
- Data needed: 1 or 5-minute data
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

- VIX expected to reach single digits about once in 10 years (last widely known time 2017–18). Interview date not given.

**D. Comment**

The previous-day low reclaim is simple, exact enough to code, and directly usable on gold and Nifty.  
Her numbers vary by interview: trailing stops are best 30% of the time here, 15% in Video 11. Treat them as 'rarely'.  
A 2-point S&P target is very sensitive to costs, and worse with Indian transaction taxes.

### Video 8: Trading Secrets from a Market Wizard: Insights with Linda Raschke | Trading Game | SzJ0EkZVAz8

Useful: PARTLY

**A. Key points**

1. One concrete setup: a stock with an unusually large first 5-minute bar and double the normal volume at the open can run for about 30 minutes.
2. Stay with classic chart tools: support, resistance, false breakouts and trend lines.
3. Claim: only about 5% of accounts are profitable enough to pay the bills.

**B. Rules**

**Rule 8.1: Large first 5-minute bar with double volume**
- Type: intraday
- Market: stocks
- Timeframe: 5-minute
- Entry: Trade in the direction of an extra-large first 5-minute bar with volume >= 2x normal; size not given (analyst test: bar range >= 2x its 20-day average, enter on the break of the bar)
- Stop: number not given (analyst test: other end of the bar or its midpoint)
- Exit: After about 30 minutes
- Conditions: Specialise in this one pattern. Exclude stocks locked in circuit limits
- Data needed: 5-minute OHLCV, 20-day history of the 9:15–9:20 bar
- Testable: yes
- Claim: A ride of about 30 minutes
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

One good setup in a long interview. Testable on NSE F&O stocks from the 9:15 AM open.  
Weakness: no stop and no bar-size definition. Slippage in the first minutes can eat the edge.

### Video 9: Stop Chasing Performance: Meb Faber's Advice for Financial Advisors - Part 1 | Adrenaline Advisor Consulting | VXeztGFCgKI

Useful: YES

**A. Key points**

1. 'Not much good happens' below the 10-month moving average, roughly the 200-day MA.
2. Falls get disproportionately worse every 10 points after about -20%.
3. Most long-run stock wealth comes from the top 5–10% of stocks.
4. The best US stock in history made only about 16% a year, compounding to ~265 million %.
5. The traditional 10% stock return needs reinvested dividends. Yield was historically 3–5% and is now ~1.2%.
6. Dividend trap: a stock yielded 24% only because its price had halved from a 12% yield.
7. In the mid-2000s high-dividend stocks traded at a premium to the market, so they were no longer value.
8. In a 100-stock equal portfolio, one stock doubling adds only 1%.
9. Missing both the best and the worst days often beats staying fully invested, because both cluster in bad markets.
10. Bonds do not always protect: 2022 and the early 20th century. A 5% yield is far better than 0%.
11. Famous model portfolios differ widely, for example 25% in gold, or US stocks from 25% to almost everything.
12. Diversified portfolios have just had their worst relative run against the S&P in about 100 years.
13. Sentiment peaks with prices: the highest readings were in the late 1990s. Write the process down.

**B. Rules**

**Rule 9.1: Trend regime filter for other strategies**
- Type: positional
- Market: index, stocks
- Timeframe: monthly
- Entry: Take long trades only when the index is above its 10-month SMA (or 200-day SMA)
- Stop: Not applicable
- Exit: Reduce or stop new longs below it
- Conditions: Use as an on/off switch on top of other rules in this bundle
- Data needed: Index closes
- Testable: yes
- Claim: 'Not much good happens' below the 10-month average
- Clarity: high

**Rule 9.2: Dividend-trap filter**
- Type: investing
- Market: stocks
- Timeframe: yearly
- Entry: Reject a high yield caused by a falling price (example: 12% became 24% as the price halved)
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Analyst test: exclude when the yield rose mainly because price fell > 30% in 12 months
- Data needed: Dividend and price history
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 9.3: Avoid the best and worst days through trend**
- Type: positional
- Market: index
- Timeframe: daily
- Entry: Stay out while the index is below its 200-day SMA; the source gives the idea, not the trigger
- Stop: Not applicable
- Exit: Return above the 200-day SMA
- Conditions: Analyst test: count how many of the 25 best and 25 worst Nifty days fell below the 200-day SMA
- Data needed: Daily index closes
- Testable: yes
- Claim: Avoiding both best and worst days often beats holding
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Most useful as a filter: it can be switched on over every stock rule from the other two packets and measured.  
Weakness: mostly repeats Videos 1 and 5. The text ends mid-sentence.  
'Avoid best and worst days' cannot be traded directly; only the trend filter makes it practical.

### Video 10: Meb Faber's Market Outlook Sept 2022 | YouTube AAIISV | bMho4tYBZE0

Useful: YES

**A. Key points**

1. September 2022 outlook. US CAPE ~30, after ~40 at the end of 2021. History: average ~18, ~22 in low inflation, low 5, high 45.
2. Multiples fall when inflation rises above 4%, and above 7% to the low teens. US inflation was ~8%.
3. Conclusion: US stocks were expensive AND below the 10-month average, historically a poor combination.
4. The 10-month rule whipsawed at the end of 2015, in 2018 and in 2020.
5. 60/40 has lost over half after inflation at some point in every country studied.
6. Maximum losses after inflation: stocks 80%, 10-year bonds 60%, foreign bonds 80%, gold 85%. The T-bill figure is cut.
7. After one of the best 10-year periods for 60/40, weaker periods usually follow.
8. Other developed markets: CAPE in the high teens. Emerging: low teens, with some funds yielding 7%.
9. Nasdaq-type growth and the S&P took turns by decade; one swing was 9 points a year.
10. Bonds helped in the last six big falls but not reliably before that. Trend following has helped historically. Puts obviously help.
11. Crypto was ~0.5% of the global portfolio, so a neutral holding is $500 in $100,000.
12. Closed-end funds sometimes sell far below asset value (his example: $100 of assets for $50), though fees are high.

**B. Rules**

**Rule 10.1: Valuation and trend grid**
- Type: positional / investing
- Market: equity indices
- Timeframe: monthly
- Entry: Full weight when cheap and above the 10-month SMA; smallest weight when expensive and below it. Middle cases not specified (analyst test: 100%, 50%, 50%, 0%)
- Stop: Not applicable
- Exit: Move when either condition changes at month-end
- Conditions: Analyst test for expensive: CAPE above its long-term average (US 18; use Nifty's own average)
- Data needed: CAPE or P/E history, monthly closes
- Testable: yes
- Claim: Expensive plus downtrend has historically been a poor place to be
- Clarity: high

**Rule 10.2: Inflation-adjusted fair multiple**
- Type: macro / investing
- Market: equity indices
- Timeframe: yearly
- Entry: Compare CAPE with the norm for the inflation level: ~22 at low inflation, low teens above 7%; avoid when far above
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Inflation breakpoints: 4% and 7%. Indian levels must be estimated separately
- Data needed: CPI, CAPE
- Testable: yes
- Claim: US at ~30 with ~8% inflation was far above the norm
- Clarity: high

**Rule 10.3: Deep-discount closed-end funds**
- Type: investing
- Market: closed-end funds
- Timeframe: event
- Entry: Buy well below net asset value; minimum discount not given (example 50%)
- Stop: number not given
- Exit: When the discount closes; number not given
- Conditions: He dislikes them long term because of high fees. Indian parallel: holding companies, where discounts can last for decades
- Data needed: NAV and price history
- Testable: partly
- Claim: No statistic given
- Clarity: low

**Rule 10.4: Neutral crypto weight**
- Type: investing
- Market: crypto
- Timeframe: yearly
- Entry: Hold crypto at its share of global assets (~0.5% in Sept 2022)
- Stop: Not applicable
- Exit: Rebalance yearly (analyst test)
- Conditions: Update the share; check local tax and legal rules
- Data needed: Global market-value estimates
- Testable: yes
- Claim: No statistic given
- Clarity: high

**C. Forecasts to track**

- Sept 2022: US stocks expensive and in a downtrend, so caution. Known result: the S&P 500 bottomed in October 2022 and then rose strongly, so the caution was soon wrong.
- Sept 2022: value and foreign stocks favoured over expensive US growth for the coming years. Check on total returns to 2032.

**D. Comment**

Good framework: valuation sets the size, trend sets the timing. Both inputs are available for Nifty.  
Weakness: valuation kept investors out of the US for most of 2012–2021. The October 2022 low came weeks after this talk.  
His rule itself would have re-entered in 2023, which is the argument for following price and not the story.

### Video 11: The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke | Titans Of Tomorrow | caLSbXnkaj4

Useful: YES

**A. Key points**

1. Intraday volume spikes: 80% happen at a previous small swing high or low, because algorithms trigger there. Look on the 5-minute, then the 1-minute chart.
2. Exits in three classes. Small target: 0.5 ATR of the time frame traded. Large target: ~3 ATR. Trailing stop: best only ~15% of the time.
3. Trailing methods: parabolic, a moving average of the last 10 days' lows, or Wilder's volatility stop-and-reverse, which she calls the most consistent.
4. Good case for trailing: a false downside breakout with a V-shaped spike that flushes out longs and leaves a vacuum above.
5. Breakout and range-expansion trades should be measured from the session open.
6. Time of day (US): opening push often ends after ~25 minutes; lull before 12:00; second move around 2:00 PM. The S&P has 2–3 balanced swings a day of 60–90 minutes each.
7. Volume rises at the Asian, European and US opens and at the close, and dries up before news. Monday is quieter than Tuesday and Wednesday.
8. Three bars in a row in one direction suggest continuation, even on a 5-minute chart. Such clean moves come only 2–3 times a day.
9. Three 'profit centres': day trades; in one day and out the next (volatility breakout, Taylor rhythm); and weekly pullback with a daily buy divergence.
10. Aberrations deserve attention: huge gaps, volume or bars, or a relationship at a multi-year extreme (example: 30-year yield crossing 5%).
11. Use ATR or percentage, not fixed points, in models. Almost every trend follower has had a 40% drawdown.
12. Claim: even with a 90% win rate you will see six losses in a row.

**B. Rules**

**Rule 11.1: ATR exit classes**
- Type: other (exit)
- Market: any
- Timeframe: any
- Entry: Any entry
- Stop: number not given
- Exit: Default small target = 0.5 ATR; large target = 3 ATR in strong conditions; trail only in ~15% of trades
- Conditions: ATR of the chart being traded; ATR length not given (analyst test: 14)
- Data needed: OHLC
- Testable: yes
- Claim: Trailing is the best exit only ~15% of the time
- Clarity: high

**Rule 11.2: Time-of-day map**
- Type: intraday
- Market: US index; adapt to Nifty
- Timeframe: intraday
- Entry: Avoid chasing after the first 25 minutes; look for a second move about 2:00 PM
- Stop: number not given
- Exit: Expect swings of 60–90 minutes
- Conditions: US times. Indian session (9:15–3:30) must be measured separately; the European open falls in the Indian afternoon
- Data needed: 5-minute data for 3+ years
- Testable: yes
- Claim: 2–3 balanced swings a day; opening move often over after 25 minutes
- Clarity: high

**Rule 11.3: Volume spike at a prior swing**
- Type: intraday
- Market: futures, liquid stocks
- Timeframe: 5-minute / 1-minute
- Entry: Expect a volume spike when price breaks a previous small swing high or low; direction to trade not given (analyst test: follow if 3 bars hold beyond the level, fade if price is back inside within 3 bars)
- Stop: number not given
- Exit: number not given
- Conditions: Exclude open, close and news times
- Data needed: 1-minute volume data
- Testable: yes
- Claim: 80% of spikes occur at a previous swing high or low
- Clarity: medium

**Rule 11.4: Weekly pullback with daily buy divergence**
- Type: swing
- Market: futures, index, stocks
- Timeframe: weekly and daily
- Entry: Weekly chart has pulled back; daily chart makes a lower low while momentum does not: buy. Indicator not given (analyst test: 3/10 oscillator)
- Stop: Below the divergence low (analyst test)
- Exit: Larger target or trail
- Conditions: Best reward for risk of her three styles, not the most frequent
- Data needed: Weekly and daily OHLC
- Testable: yes
- Claim: 'Excellent' reward for risk
- Clarity: medium

**Rule 11.5: False breakdown with V spike**
- Type: swing / intraday
- Market: futures, index
- Timeframe: any
- Entry: Price breaks below a range, spikes back inside quickly: buy
- Stop: Below the spike low (analyst test)
- Exit: Trail: 10-day average of lows or volatility stop
- Conditions: One of the few cases where trailing suits
- Data needed: OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Most complete exit framework in the bundle. The 0.5 ATR, 3 ATR and 15% numbers can be tested on any entry rule.  
Illogical claim: at a 90% win rate, six straight losses have a chance of one in a million per sequence. It only happens if trades are related or the true rate is lower.  
A 0.5 ATR target needs a win rate well above 50% once costs are included.

### Video 12: Understanding Trade Management | MoneyShow | hFrRWnI762Q

Useful: YES

**A. Key points**

1. Management matters more than entry: random entries with good management can be profitable, while good entries with random exits fail.
2. Entry location still matters, because it sets the stop distance and therefore position size.
3. Sequence: initial stop with room; after a move of X units, stop to breakeven; after a little more, start a tight trailing stop.
4. Scale in: if a breakout works, add small units, each with its own trailing stop. A false breakout then costs only one small unit.

**B. Rules**

**Rule 12.1: Breakeven, then tight trail**
- Type: other (exit)
- Market: any
- Timeframe: any
- Entry: Any entry
- Stop: Initial stop with room; after +X units move to breakeven; X not given (analyst test: 1R)
- Exit: After a further move start a tight trailing stop (analyst test: at 1.5R, trail 1 ATR)
- Conditions: Compare with a fixed target on the same entries
- Data needed: OHLC, intraday for accuracy
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 12.2: Add small units to a working breakout**
- Type: swing / intraday
- Market: futures, stocks
- Timeframe: any
- Entry: Small first unit on the breakout; add equal small units as it moves on; spacing not given (analyst test: every 0.5 ATR, up to 4 units)
- Stop: Separate trailing stop per unit
- Exit: Trailing stops
- Conditions: No adds if price returns into the range
- Data needed: OHLC
- Testable: yes
- Claim: A false breakout loses only a small amount
- Clarity: medium

**Rule 12.3: Random-entry benchmark**
- Type: other (research)
- Market: any
- Timeframe: any
- Entry: Replace your entry with random entries and keep the same exits; keep the setup only if it clearly beats the random version
- Stop: Same as tested
- Exit: Same as tested
- Conditions: Analyst test: 1,000 random runs; require better than 95% of them
- Data needed: OHLC
- Testable: yes
- Claim: Random entry plus good management can be profitable
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

The random-entry test is a powerful quality check for every entry rule in this bundle.  
Weakness: 'random entry can be profitable' mostly holds in trending or rising markets and before costs.  
Early breakeven stops feel safe but often cut winners. Measure this before using it.

### Video 13: The Reality of Relative Strength Based Trading with Linda Raschke | TraderLion | jD4nynuWfEU

Useful: YES

**A. Key points**

1. Three relative-strength windows: long (120 days, about 6 months), intermediate (length not given) and 1 day.
2. Stocks that led for the past six months tend to keep leading.
3. Market type gauge: in a universe of 200–300 stocks, subtract the basket of the weakest 10% from the strongest 10%. When laggards jump as much as leaders (heard: +5.7% vs +6%), it is a trading-range market.
4. In a range market, buy oversold stocks ready to turn instead of chasing leaders. She saw a possible recovery of 50% of the fall.
5. Momentum crash risk: since the 1920s there were five separate months in which the trend-following strategy lost over 40%.
6. Her main tool, the 3/10 oscillator: 3-period SMA minus 10-period SMA, with a 16-period smoothing line. The trend of the slow line matters most.
7. Similar signals: price above the 20EMA, or a positive slope in the 2-period rate of change (today's close minus the close two days ago). Alternative: 7-period stochastic, %D of 3 or 4, with a 12–16 period slow line.
8. Scan: new 30-day momentum high. Then wait for a consolidation and the next push.
9. Count closes above the 5SMA: persistence shows trend (S&P then had five).
10. 8:00 AM Eastern rule: a gap up followed by three consecutive 5-minute bars above the opening price often means a strong trend. Large turns are common within 20 minutes either side of 8:00.
11. 'Three Little Indians': three pushes at the end of a swing, then a reversal.
12. Other opening scans: biggest % gap up, largest first 5-minute bar, biggest % gain in the first 15 minutes.
13. Balanced, high-volume areas suit selling option premium. Contracting daily ranges come before breakouts.
14. Workflow: a list of 10–12 setups, of which 2–3 get traded.

**B. Rules**

**Rule 13.1: Six-month relative-strength leaders**
- Type: positional
- Market: stocks, universe of 200–300
- Timeframe: daily
- Entry: Buy the top 10% by 120-day return
- Stop: number not given
- Exit: When the stock leaves the top group; number not given (analyst test: leaves the top 30%)
- Conditions: Analyst test: index above its 200-day SMA, because of crash risk
- Data needed: Daily closes including delisted stocks
- Testable: yes
- Claim: Six-month leaders tend to keep leading; five months with losses over 40% since the 1920s
- Clarity: high

**Rule 13.2: Leader minus laggard regime gauge**
- Type: macro / swing
- Market: stocks
- Timeframe: daily
- Entry: Compute top 10% basket return minus bottom 10% basket return. Rising = trade momentum; falling or flat = trade oversold reversals
- Stop: Not applicable
- Exit: Switch when the gauge changes; threshold not given (analyst test: 20-day slope)
- Conditions: 200–300 liquid stocks ranked by 120-day return
- Data needed: Daily closes
- Testable: yes
- Claim: Laggards +5.7% vs leaders +6% in one day was read as a range-market sign
- Clarity: medium

**Rule 13.3: 3/10 oscillator trend and pullback**
- Type: swing
- Market: futures, stocks, gold
- Timeframe: daily or intraday
- Entry: Slow line (16-period average of 3SMA - 10SMA) rising and price above the 20EMA: buy a pullback after a new momentum high; pullback trigger not given (analyst test: fast line below zero, then turning up)
- Stop: Below the pullback low (analyst test)
- Exit: Previous high, or trail
- Conditions: Momentum high = highest reading in 30 days
- Data needed: OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 13.4: Three 5-minute bars above the opening price**
- Type: intraday
- Market: index futures; test on Nifty and gold
- Timeframe: 5-minute
- Entry: Gap up at the session start, then three consecutive 5-minute bars above the opening price: buy
- Stop: Below the opening price (analyst test)
- Exit: number not given (analyst test: close of the session)
- Conditions: Her reference is 8:00 AM ET (5:30 PM IST in summer, 6:30 PM in winter); for Nifty use 9:15 AM. Mirror for shorts
- Data needed: 5-minute data
- Testable: yes
- Claim: 'Very likely' a strong trend
- Clarity: high

**Rule 13.5: Three pushes reversal**
- Type: swing / intraday
- Market: futures, stocks
- Timeframe: any
- Entry: After three successive pushes to new highs (or lows) at the end of a swing, trade the reversal; spacing not given (analyst test: three swing highs with lower momentum each time)
- Stop: Beyond the third push (analyst test)
- Exit: number not given (analyst test: start of the first push)
- Conditions: Not against a strong fresh trend
- Data needed: OHLC
- Testable: partly
- Claim: No statistic given
- Clarity: low

**C. Forecasts to track**

- She expected a partial recovery, possibly 50% of the decline, in oversold stocks, with the long bull market close to its end. S&P was near 4,215 (probably spring 2023; date not given). Result: the S&P rose well beyond that level.

**D. Comment**

Richest video in the packet. The leader-minus-laggard gauge tells you which kind of rule to use, and few traders track it.  
Weakness: the intermediate window and several triggers are missing.  
'Five months of over 40% loss' fits the long-short momentum factor, not simple long-only buying. Do not mix the two.

### Video 14: How She Made MILLIONS Using The MACD | TradingLab | mJqnG6-7kSs

Useful: YES

**A. Key points**

1. MACD settings 3, 10, 16, with the histogram removed. This is Raschke's 3/10 oscillator.
2. Long: the MACD line makes a new high above its previous high, then price pulls back and the buy follows. The exact trigger steps were cut by the filter.
3. Stop just below the recent low. Target at the recent high.
4. Short is the mirror: MACD makes a new low, stop at the recent high, target at the recent low.

**B. Rules**

**Rule 14.1: MACD 3-10-16 new high, buy the pullback**
- Type: swing / intraday
- Market: stocks, futures, gold
- Timeframe: any
- Entry: MACD(3,10,16) line makes a new high vs its previous high; buy the following pullback. Trigger missing (analyst test: MACD line falls to or below its signal line, then turns up)
- Stop: Just below the low of the pullback
- Exit: Previous high
- Conditions: Analyst test: skip if the target is closer than the stop. Standard MACD uses EMAs; Raschke's version uses SMAs, so test both
- Data needed: OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**Rule 14.2: MACD 3-10-16 new low, sell the rally**
- Type: swing / intraday
- Market: futures, gold, F&O stocks
- Timeframe: any
- Entry: MACD line makes a new low vs its previous low; sell the following rally. Trigger missing (analyst test: mirror of the long rule)
- Stop: At the recent high
- Exit: Recent low
- Conditions: As above
- Data needed: OHLC
- Testable: yes
- Claim: No statistic given
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Clear, codable setup that agrees with Raschke's own description in Video 13.  
Weakness: target at the previous high often gives a reward close to or below 1:1. Trends are cut short.  
The video's results are the presenter's, and no tested statistic is in the text.

## Top 10 most promising rules

1. **Videos 1 and 5, 10-month SMA timing:** one exact rule, free data, and a clear purpose: avoiding very large falls.
2. **Video 13, six-month relative-strength leaders:** a long-studied effect; run it on NSE stocks with a market filter.
3. **Video 7, previous-day low reclaim:** exact level, small stop, and suited to gold and Nifty.
4. **Video 14, MACD 3-10-16 pullback:** codable on any time frame and confirmed by Raschke's own talk.
5. **Video 6, avoid share issuers and empire builders:** specific yearly numbers and all inputs are in annual reports.
6. **Video 13, three 5-minute bars above the opening price:** exact intraday trigger; quick to test on Nifty from 9:15 AM.
7. **Video 11, ATR exit classes:** tests 0.5 ATR, 3 ATR and trailing exits on any entry.
8. **Video 10, valuation and trend grid:** combines size and timing in one simple monthly table.
9. **Video 8, large first 5-minute bar with double volume:** clear intraday scan with a 30-minute time exit.
10. **Video 12, random-entry benchmark:** not a trade, but it shows quickly which entry rules have real value.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-13_01,2Na40XL-3eo,Learning to Love Investment Bubbles,10-month SMA timing,positional / investing,"any index, gold, commodities",monthly,Buy at month-end when the close is above the 10-month SMA,None inside the month,Sell at month-end when the close is below the 10-month SMA; hold T-bills or a liquid fund,Check once a month only; apply to each market separately,"Monthly closes, T-bill or liquid-fund returns",yes,"Return +2 points a year, volatility -1/3, drawdown almost halved in bubble markets",high
Packet_2026-12-13_01,B1RhAWzUCsc,"How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google",Cheapest 25% of countries by CAPE,investing,country indices / country ETFs,yearly,"Once a year buy the cheapest 25% of countries by CAPE, equal weight, about 10 countries",number not given,Rebalance yearly; sell countries that leave the cheapest 25%,Long only; do not short the expensive ones,"CAPE by country, country total returns",yes,"Extreme cheap cases compounded ~20% a year over 1, 3 and 5 years",high
Packet_2026-12-13_01,B1RhAWzUCsc,"How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google",Buy a market when CAPE is under 10,investing,country indices,yearly,CAPE < 10,number not given,"number not given (analyst test: hold 10 years, or sell above CAPE 20)",Stronger when inflation is 1–4%,CAPE and CPI history,yes,'Great' future returns; about 16% a year real heard for a top bucket,medium
Packet_2026-12-13_01,B1RhAWzUCsc,"How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google",Avoid the largest stock in each sector,investing,stocks (US; test on NSE sectors),yearly,Exclude or underweight the biggest company by market value in each sector,Not applicable,Review yearly,Measure over the next 10 years,Historical market cap and sector membership,yes,Lags the market by 3% a year for 10 years,high
Packet_2026-12-13_01,B1RhAWzUCsc,"How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google",Clone a top investor's 10 largest disclosed holdings,investing,US stocks,quarterly,"After each 13F filing buy the manager's top 10 holdings, equal weight",number not given,Replace at the next filing,"Choose low-turnover value managers; trade after the filing date, not the quarter-end. Indian version: shareholding above 1% in quarterly filings","13F history, prices",yes,Buffett clone +7% a year over the market since 1999,high
Packet_2026-12-13_01,B1RhAWzUCsc,"How to Spot Bubbles, Avoid Market Crashes & Earn Big Returns | Mebane Faber | Talks at Google",Skip high-dividend stocks when they are expensive,investing,stocks,yearly,Buy high-dividend stocks only when the group's valuation is below the market's,Not applicable,Leave when the group trades at a premium to the market,Valuation measure not specified (analyst test: median P/E and P/B),"Dividend yield, P/E, P/B",yes,No statistic given,medium
Packet_2026-12-13_01,CQC_GGLtfXo,Andreas Clenow - Trend Following Is…About Taking A Lot Of Bets On A Very Large Number Of Ma,Diversified breakout with trend filter,positional / futures,"many futures: metals, farm goods, bonds, currencies, indices",daily,Breakout in the direction of the moving-average trend; lengths not given here. Analyst test (from the published version): 50-day closing high with 50EMA > 100EMA; reverse for shorts,number not given (analyst test: 3 ATR trailing),"Trailing stop only, no target",Same rules on every market; at least 20–30 markets; equal volatility per position,"Daily continuous futures data, ATR",yes,Up to or above 70% losing trades; 0.7–0.9 correlation with large funds,medium
Packet_2026-12-13_01,CQC_GGLtfXo,Andreas Clenow - Trend Following Is…About Taking A Lot Of Bets On A Very Large Number Of Ma,Trend-following share of portfolio,investing,managed futures / trend strategy,yearly,"Allocate about 5%, at most 20%",Not applicable,Rebalance yearly (analyst test),Alongside equities; keep both long and short sides,Equity and trend index returns,yes,No institution he knows exceeds 20%,medium
Packet_2026-12-13_01,Do157OHOxxw,How a Pro Starts the Trading Day,"Gap down, low first, trend up",intraday,index futures,intraday,"After a gap down, buy when the early low holds and price turns up; trigger not given (analyst test: gap < -0.3%, then a break above the first 30-minute high)",Below the early low (analyst test),"Close of day, near the high",Not if the low breaks again,5-minute data,yes,No statistic given,low
Packet_2026-12-13_01,Do157OHOxxw,How a Pro Starts the Trading Day,Nightly coil list,swing / intraday,"futures, stocks",daily,"List markets in a small coil; trade the breakout next morning (analyst test: narrowest range of 7 days, break of that day's high or low)",number not given (analyst test: other side of the coil),number not given,About 30 minutes of preparation,Daily OHLC,yes,No statistic given,medium
Packet_2026-12-13_01,GyWwfkV0GRY,#100: Leadership Chat: Trend-following With Meb Faber,"10-month SMA timing, month-end only",positional / investing,S&P 500; test on Nifty 50 and gold,monthly,Month-end close above the 10-month SMA,None inside the month,Month-end close below the 10-month SMA; move to cash or bonds,"Analyst test: compare 6, 8, 10 and 12 months to check that the length hardly matters",Monthly closes,yes,Avoids the 60–90% losses; 200-day or faster was out before the 1987 crash,high
Packet_2026-12-13_01,GyWwfkV0GRY,#100: Leadership Chat: Trend-following With Meb Faber,Bogle expected-return formula,investing,equity indices,yearly,"Expected 10-year return = dividend yield + earnings growth + yearly change in valuation; raise equity when high, cut when low; cut-off not given",Not applicable,Not applicable,Use conservative valuation at the end of the period (analyst test: long-term average P/E),"Dividend yield, EPS growth, P/E",yes,US stocks 1–4% a year from late 2020,high
Packet_2026-12-13_01,GyWwfkV0GRY,#100: Leadership Chat: Trend-following With Meb Faber,Tail hedge: bonds plus puts,options / investing,US Treasuries and index puts,monthly,"90% in 10-year government bonds, remaining 10% in index puts; strike and expiry not given",Premium is the maximum loss on puts,Roll regularly; interval not given,Held as insurance beside equities,"Option prices, bond returns",partly,No statistic given,medium
Packet_2026-12-13_01,GyWwfkV0GRY,#100: Leadership Chat: Trend-following With Meb Faber,"Small-cap value, worldwide",investing,global small caps (test on Nifty Smallcap 250 value),yearly,Buy the cheapest small companies; valuation measure not given,number not given,Yearly rebalance (analyst test),Very long holding period; US small value had fallen ~50% in Q1 2020,Fundamentals including delisted stocks,yes,No statistic given,medium
Packet_2026-12-13_01,K9ayA28eWGY,Ep.110 — Two Quants Walk Into a Bar w/ Meb Faber,Avoid share issuers and empire builders,investing,stocks (US; test on NSE 500),yearly,"Exclude companies with a large rise in share count, debt, capital spending or acquisitions; cut-offs not given (analyst test: worst 10% on each measure)",Not applicable,Re-check yearly,Prefer falling share count and falling debt. Exclude banks from the debt test,"Share count, debt, capex, acquisitions from annual reports",yes,"Per year vs large stocks: issuers -3.9%, borrowers -3.0%, expansion -4.5%, acquirers -1.6%",high
Packet_2026-12-13_01,K9ayA28eWGY,Ep.110 — Two Quants Walk Into a Bar w/ Meb Faber,Cheap and on the mend,investing / positional,stocks,monthly,Cheap on valuation AND price trend has turned up; numbers not given (analyst test: cheapest 20% on EV/EBIT with close > 10-month SMA),number not given,Exit when no longer cheap or when trend breaks (analyst test),Rebalance monthly or quarterly,"Fundamentals with dates, prices",yes,No statistic given,medium
Packet_2026-12-13_01,K9ayA28eWGY,Ep.110 — Two Quants Walk Into a Bar w/ Meb Faber,Low-dividend value for taxable accounts,investing,stocks,yearly,"Among value stocks, buy those with low or no dividend yield",number not given,Yearly rebalance,Tax rules differ in India; test after Indian dividend and capital gains tax,"Yield, valuation, tax rates",yes,Beats the S&P and high-dividend stocks in taxable accounts,medium
Packet_2026-12-13_01,K9ayA28eWGY,Ep.110 — Two Quants Walk Into a Bar w/ Meb Faber,Survey pessimism versus real positions,macro,index,weekly,Give more weight to actual positions than to opinion surveys; trigger not given,Not applicable,Not applicable,Analyst test: extreme bearish survey AND high equity allocation = do not treat as a buy signal,"Sentiment survey, fund flows, equity allocation",partly,Surveys very bearish with the index down only in the low to mid teens,low
Packet_2026-12-13_01,KJAiBfjaEY0,Linda Raschke on Having an Edge in Trading and the Importance of Data,Previous-day low reclaim,swing / intraday,"futures, index, gold, stocks","daily levels, intraday entry","Price trades below the previous day's low, then comes back above it: buy. Exact trigger left to judgement (analyst test: 15-minute close back above the level)",Below the new low (analyst test),"Small target, next-day exit, or 2–3 days",Plan the night before. Analyst test: mirror rule at the previous day's high; add a 20EMA trend filter,Daily and 5 or 15-minute data,yes,No statistic given,medium
Packet_2026-12-13_01,KJAiBfjaEY0,Linda Raschke on Having an Edge in Trading and the Importance of Data,Break from a long-standing relationship: follow it,swing / macro,"spreads, yields, currencies",daily,"When a spread or ratio leaves its long-term range, trade in the direction of the break; range length not given (analyst test: 250-day high or low of the ratio)",Back inside the old range (analyst test),number not given,Opposite of the usual mean-reversion pairs trade,Two price series,yes,No statistic given,medium
Packet_2026-12-13_01,KJAiBfjaEY0,Linda Raschke on Having an Edge in Trading and the Importance of Data,Win-rate haircut across 20 markets,other (research),any,any,"Assume a backtested 85% win rate becomes 60%; trade it only if it is still profitable, and over ~20 markets",Not applicable,Not applicable,Out-of-sample check required,Backtest results by market,yes,"85% past, 60% forward",high
Packet_2026-12-13_01,KJAiBfjaEY0,Linda Raschke on Having an Edge in Trading and the Importance of Data,"First 15-minute range breakout, small target",intraday,S&P futures; test on Nifty,intraday,Break of the first 15-minute high or low,number not given (analyst test: other side of the range),About 2 S&P points; Nifty equivalent not given (analyst test: 0.25 x the daily ATR),Mentioned only as a small trade to start the day,1 or 5-minute data,yes,No statistic given,medium
Packet_2026-12-13_01,SzJ0EkZVAz8,Trading Secrets from a Market Wizard: Insights with Linda Raschke,Large first 5-minute bar with double volume,intraday,stocks,5-minute,"Trade in the direction of an extra-large first 5-minute bar with volume >= 2x normal; size not given (analyst test: bar range >= 2x its 20-day average, enter on the break of the bar)",number not given (analyst test: other end of the bar or its midpoint),After about 30 minutes,Specialise in this one pattern. Exclude stocks locked in circuit limits,"5-minute OHLCV, 20-day history of the 9:15–9:20 bar",yes,A ride of about 30 minutes,high
Packet_2026-12-13_01,VXeztGFCgKI,Stop Chasing Performance: Meb Faber's Advice for Financial Advisors - Part 1,Trend regime filter for other strategies,positional,"index, stocks",monthly,Take long trades only when the index is above its 10-month SMA (or 200-day SMA),Not applicable,Reduce or stop new longs below it,Use as an on/off switch on top of other rules in this bundle,Index closes,yes,'Not much good happens' below the 10-month average,high
Packet_2026-12-13_01,VXeztGFCgKI,Stop Chasing Performance: Meb Faber's Advice for Financial Advisors - Part 1,Dividend-trap filter,investing,stocks,yearly,Reject a high yield caused by a falling price (example: 12% became 24% as the price halved),Not applicable,Not applicable,Analyst test: exclude when the yield rose mainly because price fell > 30% in 12 months,Dividend and price history,yes,No statistic given,medium
Packet_2026-12-13_01,VXeztGFCgKI,Stop Chasing Performance: Meb Faber's Advice for Financial Advisors - Part 1,Avoid the best and worst days through trend,positional,index,daily,"Stay out while the index is below its 200-day SMA; the source gives the idea, not the trigger",Not applicable,Return above the 200-day SMA,Analyst test: count how many of the 25 best and 25 worst Nifty days fell below the 200-day SMA,Daily index closes,yes,Avoiding both best and worst days often beats holding,medium
Packet_2026-12-13_01,bMho4tYBZE0,Meb Faber's Market Outlook Sept 2022,Valuation and trend grid,positional / investing,equity indices,monthly,"Full weight when cheap and above the 10-month SMA; smallest weight when expensive and below it. Middle cases not specified (analyst test: 100%, 50%, 50%, 0%)",Not applicable,Move when either condition changes at month-end,Analyst test for expensive: CAPE above its long-term average (US 18; use Nifty's own average),"CAPE or P/E history, monthly closes",yes,Expensive plus downtrend has historically been a poor place to be,high
Packet_2026-12-13_01,bMho4tYBZE0,Meb Faber's Market Outlook Sept 2022,Inflation-adjusted fair multiple,macro / investing,equity indices,yearly,"Compare CAPE with the norm for the inflation level: ~22 at low inflation, low teens above 7%; avoid when far above",Not applicable,Not applicable,Inflation breakpoints: 4% and 7%. Indian levels must be estimated separately,"CPI, CAPE",yes,US at ~30 with ~8% inflation was far above the norm,high
Packet_2026-12-13_01,bMho4tYBZE0,Meb Faber's Market Outlook Sept 2022,Deep-discount closed-end funds,investing,closed-end funds,event,Buy well below net asset value; minimum discount not given (example 50%),number not given,When the discount closes; number not given,"He dislikes them long term because of high fees. Indian parallel: holding companies, where discounts can last for decades",NAV and price history,partly,No statistic given,low
Packet_2026-12-13_01,bMho4tYBZE0,Meb Faber's Market Outlook Sept 2022,Neutral crypto weight,investing,crypto,yearly,Hold crypto at its share of global assets (~0.5% in Sept 2022),Not applicable,Rebalance yearly (analyst test),Update the share; check local tax and legal rules,Global market-value estimates,yes,No statistic given,high
Packet_2026-12-13_01,caLSbXnkaj4,The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke,ATR exit classes,other (exit),any,any,Any entry,number not given,Default small target = 0.5 ATR; large target = 3 ATR in strong conditions; trail only in ~15% of trades,ATR of the chart being traded; ATR length not given (analyst test: 14),OHLC,yes,Trailing is the best exit only ~15% of the time,high
Packet_2026-12-13_01,caLSbXnkaj4,The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke,Time-of-day map,intraday,US index; adapt to Nifty,intraday,Avoid chasing after the first 25 minutes; look for a second move about 2:00 PM,number not given,Expect swings of 60–90 minutes,US times. Indian session (9:15–3:30) must be measured separately; the European open falls in the Indian afternoon,5-minute data for 3+ years,yes,2–3 balanced swings a day; opening move often over after 25 minutes,high
Packet_2026-12-13_01,caLSbXnkaj4,The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke,Volume spike at a prior swing,intraday,"futures, liquid stocks",5-minute / 1-minute,"Expect a volume spike when price breaks a previous small swing high or low; direction to trade not given (analyst test: follow if 3 bars hold beyond the level, fade if price is back inside within 3 bars)",number not given,number not given,"Exclude open, close and news times",1-minute volume data,yes,80% of spikes occur at a previous swing high or low,medium
Packet_2026-12-13_01,caLSbXnkaj4,The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke,Weekly pullback with daily buy divergence,swing,"futures, index, stocks",weekly and daily,Weekly chart has pulled back; daily chart makes a lower low while momentum does not: buy. Indicator not given (analyst test: 3/10 oscillator),Below the divergence low (analyst test),Larger target or trail,"Best reward for risk of her three styles, not the most frequent",Weekly and daily OHLC,yes,'Excellent' reward for risk,medium
Packet_2026-12-13_01,caLSbXnkaj4,The Woman Who Beat 99.6% Of Wall St: OrderFlow Is Noise! THIS Is 90% Of The Game! - Linda Raschke,False breakdown with V spike,swing / intraday,"futures, index",any,"Price breaks below a range, spikes back inside quickly: buy",Below the spike low (analyst test),Trail: 10-day average of lows or volatility stop,One of the few cases where trailing suits,OHLC,yes,No statistic given,medium
Packet_2026-12-13_01,hFrRWnI762Q,Understanding Trade Management,"Breakeven, then tight trail",other (exit),any,any,Any entry,Initial stop with room; after +X units move to breakeven; X not given (analyst test: 1R),"After a further move start a tight trailing stop (analyst test: at 1.5R, trail 1 ATR)",Compare with a fixed target on the same entries,"OHLC, intraday for accuracy",yes,No statistic given,medium
Packet_2026-12-13_01,hFrRWnI762Q,Understanding Trade Management,Add small units to a working breakout,swing / intraday,"futures, stocks",any,"Small first unit on the breakout; add equal small units as it moves on; spacing not given (analyst test: every 0.5 ATR, up to 4 units)",Separate trailing stop per unit,Trailing stops,No adds if price returns into the range,OHLC,yes,A false breakout loses only a small amount,medium
Packet_2026-12-13_01,hFrRWnI762Q,Understanding Trade Management,Random-entry benchmark,other (research),any,any,Replace your entry with random entries and keep the same exits; keep the setup only if it clearly beats the random version,Same as tested,Same as tested,"Analyst test: 1,000 random runs; require better than 95% of them",OHLC,yes,Random entry plus good management can be profitable,high
Packet_2026-12-13_01,jD4nynuWfEU,The Reality of Relative Strength Based Trading with Linda Raschke,Six-month relative-strength leaders,positional,"stocks, universe of 200–300",daily,Buy the top 10% by 120-day return,number not given,When the stock leaves the top group; number not given (analyst test: leaves the top 30%),"Analyst test: index above its 200-day SMA, because of crash risk",Daily closes including delisted stocks,yes,Six-month leaders tend to keep leading; five months with losses over 40% since the 1920s,high
Packet_2026-12-13_01,jD4nynuWfEU,The Reality of Relative Strength Based Trading with Linda Raschke,Leader minus laggard regime gauge,macro / swing,stocks,daily,Compute top 10% basket return minus bottom 10% basket return. Rising = trade momentum; falling or flat = trade oversold reversals,Not applicable,Switch when the gauge changes; threshold not given (analyst test: 20-day slope),200–300 liquid stocks ranked by 120-day return,Daily closes,yes,Laggards +5.7% vs leaders +6% in one day was read as a range-market sign,medium
Packet_2026-12-13_01,jD4nynuWfEU,The Reality of Relative Strength Based Trading with Linda Raschke,3/10 oscillator trend and pullback,swing,"futures, stocks, gold",daily or intraday,"Slow line (16-period average of 3SMA - 10SMA) rising and price above the 20EMA: buy a pullback after a new momentum high; pullback trigger not given (analyst test: fast line below zero, then turning up)",Below the pullback low (analyst test),"Previous high, or trail",Momentum high = highest reading in 30 days,OHLC,yes,No statistic given,medium
Packet_2026-12-13_01,jD4nynuWfEU,The Reality of Relative Strength Based Trading with Linda Raschke,Three 5-minute bars above the opening price,intraday,index futures; test on Nifty and gold,5-minute,"Gap up at the session start, then three consecutive 5-minute bars above the opening price: buy",Below the opening price (analyst test),number not given (analyst test: close of the session),"Her reference is 8:00 AM ET (5:30 PM IST in summer, 6:30 PM in winter); for Nifty use 9:15 AM. Mirror for shorts",5-minute data,yes,'Very likely' a strong trend,high
Packet_2026-12-13_01,jD4nynuWfEU,The Reality of Relative Strength Based Trading with Linda Raschke,Three pushes reversal,swing / intraday,"futures, stocks",any,"After three successive pushes to new highs (or lows) at the end of a swing, trade the reversal; spacing not given (analyst test: three swing highs with lower momentum each time)",Beyond the third push (analyst test),number not given (analyst test: start of the first push),Not against a strong fresh trend,OHLC,partly,No statistic given,low
Packet_2026-12-13_01,mJqnG6-7kSs,How She Made MILLIONS Using The MACD,"MACD 3-10-16 new high, buy the pullback",swing / intraday,"stocks, futures, gold",any,"MACD(3,10,16) line makes a new high vs its previous high; buy the following pullback. Trigger missing (analyst test: MACD line falls to or below its signal line, then turns up)",Just below the low of the pullback,Previous high,"Analyst test: skip if the target is closer than the stop. Standard MACD uses EMAs; Raschke's version uses SMAs, so test both",OHLC,yes,No statistic given,medium
Packet_2026-12-13_01,mJqnG6-7kSs,How She Made MILLIONS Using The MACD,"MACD 3-10-16 new low, sell the rally",swing / intraday,"futures, gold, F&O stocks",any,MACD line makes a new low vs its previous low; sell the following rally. Trigger missing (analyst test: mirror of the long rule),At the recent high,Recent low,As above,OHLC,yes,No statistic given,medium
```

ALL VIDEOS DONE: 14
