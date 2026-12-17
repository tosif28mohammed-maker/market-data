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
