# Packet_2026-12-03_03 — Analysis (17 videos)

Notes on the whole packet:
- All 17 inputs are FILTERED TRANSCRIPTS (no Gemini notes). Hindi auto-captions are garbled in places; numbers that look wrong are marked "(transcript may be wrong)".
- Video 8 and Video 15 are the same transcript. The content is Robert Kiyosaki (7,000 rental properties, the 1971 gold-standard point, US$300M bank loans), not Warren Buffett, even though the title says Buffett.
- Video 7 has no title or channel in the packet. The title column below says "(no title given)".
- Market-structure facts to keep in mind while testing (as of Dec 2026): NSE Nifty monthly and weekly expiries are now on Tuesday. Bank Nifty and FinNifty have no weekly expiry any more (monthly only). The Nifty lot size is 65. Several videos are older and assume Thursday expiry, weekly BankNifty/FinNifty, or old lot sizes.

---

### Video 1: Monthly Option Selling | Zero adjustment strategy for working people | nifty strategy |PSM1 gap down | Neu Markets | 8dNxQ_p0E-s
Useful: YES

A. Key points
1. Strategy "PSM" (monthly option selling, no adjustments). Base framework: in the current-month expiry, SELL a call and a put each 300 points away from ATM. In the next-month expiry, BUY a call and a put each 600 points away from ATM as hedges.
2. Entry is about 4 weeks before monthly expiry, i.e. right after the previous monthly expiry ends. Entry time is about 11:00 (10:00–12:00 is fine, but keep it the same every time). The reason given: the market settles after the open and far-month liquidity improves.
3. Use round-figure strikes (more liquidity). ATM is also taken as a round figure.
4. Advanced adjustment 1: also BUY a current-month call and put with about ₹10 premium each (tail hedge).
5. Advanced adjustment 2: place the next-month hedges only 200 points beyond the sold strikes (instead of 600 points from ATM). Example: sold 23,300 PE / 23,900 CE (ATM ≈ 23,600), bought next-month 23,100 PE / 24,100 CE.
6. Also buy current-WEEK call and put with about ₹2–3 premium (weekly tail hedge).
7. Backtest month: April expiry on the 24th, entry 28 March (Friday) about 11:00. That month had a "black swan" gap-down of about 5%.
8. Claim: during a 5% gap-down the hedged position gains on BOTH sides, because IV rises and next-month long premiums expand.
9. Exit after a black-swan move: do not be greedy. Book profit once the position shows more than 4% (3–4% acceptable). The simulated trade later reached about 7%, but the advice is to book above 4%.
10. After a big move, one or two follow-up moves either way are likely. Positions become hard to manage, which is another reason to book.
11. Normal-month target, stop-loss and lot sizing: number not given.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | PSM base: short current-month CE and PE at ATM±300, long next-month CE and PE at ATM±600 | options | Nifty | monthly (about 4 weeks) | Day after previous monthly expiry, about 11:00; round strikes | number not given | Hold to current-month expiry (target number not given) | Same entry time each month | Nifty monthly and next-month option chain at 11:00, historical | yes | Works for working people with zero adjustment | medium |
| 1.2 | PSM advanced: same shorts; next-month long hedges 200 pts beyond the short strikes; plus buy current-month ₹10 CE and PE; plus buy current-week ₹2–3 CE and PE | options | Nifty | monthly | Same as 1.1 | number not given | Same as 1.1 | Tail hedges for gap events | Same as 1.1 plus weekly chain | yes | Profits on both sides in a 5% gap-down | medium |
| 1.3 | Black-swan exit: if the hedged position shows ≥4% profit after a large gap (about 5%), book the whole position | options | Nifty | event | n/a (position already on) | n/a | Book at >4% (3–4% acceptable); do not wait for the 7% peak | Gap ≥ about 5% | Position P&L on margin | partly | 7% was reached in the April test | medium |

C. Forecasts to track: none.

D. Comment: The unusual part is using next-month long options as a vega hedge so that a crash becomes profitable, plus three layers of cheap tail hedges. Weakness: one hand-picked month (the April crash) is shown. Normal-month return, max drawdown and the "% of what" base (margin?) are not given. Backtest all months from 2019 onward.

---

### Video 2: Equirus Founding Day - Panel Discussion with Mr Rakesh Jhunjhunwala and Mr Mohandas Pai | Equirus | FSH2aopBxlo
Useful: PARTLY

A. Key points
1. Context: July 2021 (Zomato IPO week). Mohandas Pai and Rakesh Jhunjhunwala (RJ) debate new-age tech versus cash-flow businesses.
2. Pai: the world is at its biggest inflection point in 250 years (since the industrial revolution). Example: rooftop solar plus home battery plus EV gives 300 miles a day of driving at almost no cost.
3. RJ: the world overrates how fast change comes. He will not buy Tesla at its valuation. He values businesses on cash flow and asks when Zomato (about ₹1 lakh crore valuation) will produce matching cash flow.
4. RJ: what matters is ROE and cash flow, not price-to-book.
5. Pai: Infosys listed in June 1993 at about ₹40 crore valuation and was up about 16,500x at the time of the talk (claim). It is a "cash machine" earning about US$2.5 bn a year.
6. Pai: among new-age companies, maybe 10 will do extremely well, maybe 20 will give decent money, and many will fail. This is creative destruction (railroads, telecom, IBM).
7. Pai: FMCG margins (HUL operating margin before advertising about 30%) may be disrupted. Jio aggregating 10–30 lakh kirana stores could demand discounts from manufacturers, like Walmart did to P&G.
8. RJ: HUL is hard to dislodge (loyalty, governance). Maruti earns about 17% operating margin versus 5–6% for global automakers, which he puts down to size and near-monopoly (transcript may be wrong on exact numbers).
9. India macro: lowest corporate debt-to-GDP in years. A growth figure of "nine percent" is mentioned but the context is unclear (transcript may be wrong).
10. LIC (about ₹50 lakh crore balance sheet) puts almost nothing into tech, while foreign pension funds (e.g. Canadian) invest billions in India. Claim only.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | Rank stocks by ROE and free cash flow, not by low price-to-book | investing | India equities | long term | Buy high ROE plus sustained FCF | number not given | number not given | number not given (no ROE cutoff) | ROE, FCF, P/B history | partly | RJ's core filter | medium |
| 2.2 | Avoid "change" stories priced far ahead of cash flow (e.g. valuation ÷ realistic cash flow very high) | investing | global/India | long term | Avoid | n/a | n/a | No cutoff multiple given | Market cap, FCF forecasts | partly | Change comes slower than expected | low |
| 2.3 | Risk to FMCG margins from retail aggregation (Jio/kirana): watch HUL operating margin | investing/macro | India FMCG | multi-year | n/a | n/a | n/a | Margin compression if aggregation succeeds | HUL margins 2021–2026 | yes (ex-post) | Pai thesis | medium |
| 2.4 | Expect a power-law outcome in new-age IPO baskets: few big winners, most fail | investing | India new-age IPOs | 5+ yrs | n/a | n/a | n/a | n/a | IPO cohort returns since 2021 | yes | "maybe 10 extremely well, 20 decent, many fail" | medium |

C. Forecasts to track
- (July 2021, Pai) FMCG margins (HUL) will be disrupted by Jio-type aggregation. Check HUL operating margin 2021 to now.
- (July 2021, Pai) Of new-age listed tech companies, about 10 very successful, about 20 decent, many fail. Check the 2021 IPO cohort.
- (July 2021, RJ) Zomato's valuation is not justified by cash flow. Check Zomato/Eternal FCF versus market cap.

D. Comment: Old (2021) and mostly opinion. The useful, checkable parts are Pai's FMCG-disruption call and the IPO power-law call. RJ's "ROE + cash flow > P/B" is a classic quality factor and can be backtested on Indian data.

---

### Video 3: Nifty 50 Option Hedging Kaise Kre? | Always follow Risk management | Trade With Vikas | Trade With Vikas | H1pP8cdEgWw
Useful: PARTLY

A. Key points
1. Nifty expiry day. The index stayed in a range of about 50–100 points all day, and call and put premiums went to zero.
2. Setup: on the 15-min chart, the market dropped into a demand zone and stopped. Entry about 9:25–9:30 with spot about 24,470.
3. Position (hedged short strangle): SELL 24,550 CE (delta about 0.3; heard "3", transcript may be wrong) plus a hedge buy, and SELL 24,450 PE plus a hedge buy. Hedge strike: number not given (only "the right strike"). The speaker first said 24,400 PE and corrected it to 24,450.
4. Premium received: about ₹45 on each side, about ₹90 total (heard "545", transcript may be wrong).
5. Adjustment rule: when spot fell 10 points below the short put strike (24,440, i.e. the put going ITM), he exited the 24,450 PE (₹30 of decay already captured on the call side) and sold the 24,400 PE (about ₹30).
6. No further adjustment. Both sides expired at zero. The ATM straddle was ₹139 at the open and decayed to 0 by the close.
7. OI filter: change in OI for calls and puts near spot was roughly equal (about 15–16 lakh each), which he read as "market will stay in this range".
8. Claimed P&L: about ₹3,200 for 1 lot (₹19,000 total in the headline). Claimed capital for a directional hedge: ₹600 (transcript may be wrong).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Expiry-day hedged short strangle: sell OTM CE (delta about 0.3) and OTM PE near spot, buy hedges | options | Nifty | intraday (expiry day) | 9:25–9:30 after price stops at a 15-min demand zone | Roll rule (3.2); hard stop number not given | Hold to expiry (premiums to 0) | Call/put change-in-OI roughly equal (about 15–16 lakh each) | 1-min option prices, OI by strike | partly | ₹3,200 per lot on example day | medium |
| 3.2 | Roll the tested side: when spot moves 10 points beyond a short strike (ITM), buy it back and sell the next strike 50 points further OTM | options | Nifty | intraday | Trigger: spot ≤ short PE strike − 10 (or ≥ short CE strike + 10) | n/a | n/a | Only after a large part of the other side's premium has decayed | Intraday chain | yes | Avoided loss on example day | high |
| 3.3 | Expiry-day range filter: if call and put change-in-OI are about equal at strikes around spot, expect range-bound day | options | Nifty | intraday | Use as a filter for 3.1 | n/a | n/a | "about equal" not quantified | Strike-wise OI | partly | Market stayed in range | low |

C. Forecasts to track: none.

D. Comment: The 10-point ITM roll trigger is concrete and testable. The demand-zone entry, the hedge strike and the OI "equal" threshold are vague. Only one winning range day is shown, so the roll rule needs a test on trending expiry days.

---

### Video 4: Chart's of the Week 200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis | SHARE MARKET GURUKUL | HyZVjXBF4Qs
Useful: YES

A. Key points
1. Nifty closed below its 200-day MA (date context: February 2026, the second test within the month). The earlier break was on Budget day, 1 Feb, and was reclaimed the next day on US tariff-deal news.
2. Levels: closes above 25,250–25,300 (the 200-DMA zone) are OK. A close below 25,150 means "chart very bad for coming days".
3. Regime rule: when Nifty trades below the 200 DMA, downside chance is higher, so trade less.
4. The Nifty Microcap index is about 19.69% below its top. Portfolios in small/micro caps may be down 25–35%. Prefer mid and large caps now.
5. Sector filter: AVOID consumption, services and IT services (200 DMA broken long ago). FAVOUR Nifty Energy and Oil & Gas (first breakout in a long time) and capital goods/engineering (Siemens, Cummins, Siemens Energy, Timken, Schaeffler showing breakouts).
6. Pick 1 (a media stock; name not given in transcript): rounding bottom, resistance 680–690. Above it, target about 767–800 (heard "767800", transcript may be wrong). RSI heading above 60, ADX rising, above several MAs.
7. Pick 2 (infrastructure stock; name not given): channel breakout in the last 2–3 weeks, weekly higher highs and higher lows. Target about 430–450. Weekly RSI not yet above 60.
8. Pick 3 (oil & gas, IOC per the title): inverse head-and-shoulders breakout on the daily chart, "ranking score" 5 daily and 4 on another frame. If the breakout confirms, about 30% upside in 3 months.
9. Last week's picks: Bank of Maharashtra +8.68% (breakout), Privi Speciality, Mangalam Cement (+about 1%, doji, so doubtful). Basket about +4.89% open-to-close for the week (claim).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Nifty 200-DMA regime filter: if Nifty closes below its 200 DMA, cut trading/long exposure. If it closes back above, resume | swing/positional | Nifty | daily | Close above 200 DMA, so normal exposure | n/a | Close below 200 DMA, so reduce | Use 2 consecutive closes (Mon–Tue) for confirmation | Nifty daily close, 200 SMA | yes | Downside more likely below 200 DMA | high |
| 4.2 | Nifty level trigger (Feb 2026): close < 25,150 is bearish; close > 25,250–25,300 is OK | positional | Nifty | daily | n/a | n/a | n/a | One-time levels | Nifty daily | yes (one-off) | Bearish below 25,150 | high |
| 4.3 | Sector rotation: avoid sectors with a long-broken 200 DMA (IT services, consumption, services); favour sectors with new breakouts (Energy, Oil & Gas, capital goods) | swing/positional | NSE sectors | weekly | Buy stocks in sectors whose index broke out | number not given | number not given | Sector index vs 200 DMA | Sector index data | yes | Favour Energy/Oil & Gas | medium |
| 4.4 | Breakout buy: weekly/daily breakout (rounding bottom, channel, inverse H&S) plus RSI(14) > 60 plus ADX rising plus price above major MAs | swing | NSE stocks | daily/weekly, 2–3 month hold | Close above pattern resistance (e.g. 680–690) | number not given | Pattern target (e.g. 767–800; 430–450; +30% for IOC) | RSI > 60 confirmation | OHLC, RSI, ADX | partly (pattern detection subjective) | IOC +30% in 3 months | medium |
| 4.5 | Prefer mid/large caps when the microcap index is about 20% below its high | positional | India | weeks–months | Shift allocation | n/a | n/a | Microcap drawdown ≥ about 20% | Nifty Microcap 250 | yes | Small portfolios can be down 25–35% | medium |

C. Forecasts to track (video date about Feb 2026)
- Nifty: close below 25,150 means weakness "for coming days". Above 25,250–25,300 means OK.
- IOC: about +30% within about 3 months if the inverse H&S breakout confirms.
- Media stock (name not given): above 680–690, target about 767–800 (2–3 months).
- Infra stock (name not given): target about 430–450 (2–3 months).
- Energy / Oil & Gas expected to outperform. IT services expected to underperform.

D. Comment: The 200-DMA regime filter and the RSI > 60 breakout confirmation are standard but testable. The "ranking system" score is proprietary and undefined. Two of the three picks have no name in the transcript, so they cannot be tracked without the video.

---

### Video 5: Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers | Theta Gainers | IbBVdsqIcOc
Useful: YES

A. Key points
1. Four trader levels map to four strategies: first-time seller → Iron Condor; 1–2 years' experience → Iron Fly; advanced → Strangle; full-time → Straddle.
2. Iron Condor (beginner): defined risk, lowest premium, lowest capital. Entry 45 DTE, exit 15 DTE. Sell 30-delta CE and PE, buy 17-delta CE and PE. Target 50% of total credit (e.g. ₹7,000 of ₹14,000) at any time. Adjustment trigger: number not given (refers to an earlier video). Capital ₹3 lakh (possible with ₹1.5 lakh). Check the trade 2–3 times a week. No adjustments for beginners: trade the system first.
3. Claim: 80–85% of Iron Condor trades exit simply on time.
4. Claim: from years of data, Nifty stays within a 4.5% range in a month 82% of the time.
5. Iron Fly (1–2 years): sell the ATM straddle, buy hedges at the breakeven strikes. Entry 45 DTE, exit 10 DTE (5 days later than the condor, because the fly decays slowly). Target 30% of max profit (about equal to the condor's 50% of credit). Stop: close the whole trade at 50% of max loss. Adjustment: when losing, sell small premiums on the opposite side to try to cover 60% of the loss. Capital ₹3 lakh (actual margin about ₹1.2 lakh). Screen time medium.
6. Strangle (advanced): unlimited loss, every move is a judgement call. Capital ₹5 lakh. Value-at-risk at any time should be 10–15% of capital, so deploy only about 25–30% of capital (about ₹1.5 lakh of ₹5 lakh). Example: 3 lots on ₹5 lakh turns a ₹20,000 loss into ₹60,000.
7. Straddle (full-time): highest premium, highest drawdown, highest margin. Start with ₹5 lakh and 1 lot. Add 1 lot only after 3–4 profitable months.
8. Margin rises closer to expiry.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | Iron Condor: sell 30Δ CE and PE, buy 17Δ CE and PE (monthly) | options | Nifty | 45 DTE → 15 DTE | 45 DTE | number not given (adjust per earlier video) | 50% of credit, or time exit at 15 DTE | No adjustments for beginners; capital ₹3 lakh | Daily option chain with greeks | yes | 80–85% of trades exit on time | high |
| 5.2 | Iron Fly: sell ATM CE and PE, buy wings at the breakeven strikes | options | Nifty | 45 DTE → 10 DTE | 45 DTE | Close at 50% of max loss | 30% of max profit, or time exit at 10 DTE | Adjust: sell small opposite-side premiums to cover 60% of loss | Daily chain | yes | 30% of fly ≈ 50% of condor | high |
| 5.3 | Strangle sizing: keep VaR at 10–15% of capital; deploy about 25–30% of capital | options | Nifty | monthly | n/a | VaR cap | n/a | Capital ≥ ₹5 lakh | Margin, VaR | partly | n/a | medium |
| 5.4 | Straddle scaling: start with 1 lot on ₹5 lakh; add 1 lot only after 3–4 profitable months | options | Nifty | monthly | n/a | n/a | n/a | n/a | Own P&L | partly | n/a | high |
| 5.5 | Statistic: Nifty monthly range stays within 4.5% about 82% of the time | other | Nifty | monthly | n/a | n/a | n/a | Define range as high–low or close-to-close vs start | Nifty daily since 2000 | yes | 82% | medium |

C. Forecasts to track: none.

D. Comment: The most mechanical option-selling rules in the packet (tastytrade-style 45/15 DTE, 50% credit). Weak point: a 30Δ short / 17Δ long condor is aggressive. Shorting 30Δ strikes is not consistent with the "4.5% range 82%" claim, which would sit closer to 15–20Δ strikes. The condor's loss/adjust rule is missing, so a backtest must add a stop (e.g. 2x credit).

---

### Video 6: "I Got Rich When I Understood This" - Warren Buffett | Coinvo Trading | M-QFGiwUCPA
Useful: NO — only generic Buffett quotes (≥80% of his money always in US businesses, "90% of people don't think of stocks as businesses"), with no rule or number usable for testing.

---

### Video 7: (no title given) | (no channel given) | M-dbT8LywBI
Useful: YES

A. Key points
1. Nifty monthly expiry 28 April (fits 2026, when monthly expiry is on Tuesday). Spot about 22,9xx (heard "29 टू 9", transcript may be wrong). Shown on a simulator with 1 lot.
2. Structure (call ratio spread, 1x4): BUY 1 monthly 24,000 CE (about 1,000 points OTM) at ₹215. SELL 4 monthly 24,800 CE (800 points above the long) at ₹70 each. With 2 short it is still a net debit, with 3 the debit is about ₹214 less (heard), with 4 it becomes a credit.
3. Margin about ₹2.53 lakh. Max profit about ₹56,000 (about 22% of margin) if Nifty expires at 24,800. Upper breakeven about 25,100, which needs about +2,100 points by expiry.
4. If Nifty does nothing: profit about ₹4,374, about 1.7% of margin. The speaker targets 2–4% a month on used margin.
5. Adjustment point: near the 24,800 short strike (the payoff peak), or if Nifty threatens 25,100, roll to push the upper breakeven to 25,200–25,300.
6. Alternative cheaper hedge: buy weekly far-OTM calls (7 April weekly expiry, 25,000 CE) — 3 of them — to cap upside risk and margin.
7. Test: a 1,000-point gap-up (22,887 → 23,878) did not hurt the trade. On 6 April it showed about +1.3%.
8. Adjustment sequence: when spot ≈ 24,000, book the long 24,000 CE at ₹434 (bought ₹215, about ₹14,000 profit) and re-buy 24,200 CE (keeps a 1,000-point gap). Profit then about 2.1%. Later (23 April, 5 days before expiry) BUY 3 monthly calls at about 25,050–25,100 to cover the 3 net-short calls, so upside loss becomes zero and margin falls. Then roll 24,200 CE (sold back at ₹109) higher (bought at ₹52). Then, as premiums melted, roll the 3 protective calls lower to 24,950 (breakeven about 25,010). Minimum locked profit ₹12,000 (started at ₹4,000).
9. Final: ₹12,000 profit. The platform shows 9.1% return but he counts it on about ₹4 lakh total capital (margin plus about ₹1.5 lakh buffer), which gives about 3%. Advice: with 2 sets, book at least 1 lot when the long call profits.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | 1x4 call ratio: buy 1 monthly CE about 1,000 pts OTM, sell 4 monthly CE 800 pts above the long, for net credit | options | Nifty | monthly (about 4 weeks) | About 4 weeks before monthly expiry | Adjust when spot nears the short strike / upper breakeven (about 25,100) | Expiry; target 2–4% of margin per month | Net credit required | Monthly chain, margin calculator | yes | 1.7% if flat, 22% max | high |
| 7.2 | Upside cap: buy 3 cheap weekly far-OTM calls (e.g. 25,000 CE) instead of carrying unlimited risk | options | Nifty | weekly inside monthly | With 7.1 | n/a | Weekly expiry | Lowers margin | Weekly chain | yes | n/a | medium |
| 7.3 | Roll the long call up: when spot reaches the long strike, sell it and buy a call 200 pts higher (keep a 1,000-pt gap to shorts) | options | Nifty | monthly | Spot ≈ long strike | n/a | n/a | Long call in good profit (e.g. 215 → 434) | Chain | yes | Raises profit to about 2.1% | high |
| 7.4 | Close the net-short tail near expiry: buy (shorts − longs) calls just above breakeven about 5 days before expiry, so there is no upside loss | options | Nifty | last week | About 5 days before expiry | n/a | Expiry | Premiums already melted | Chain | yes | Locked ₹12,000 minimum | medium |
| 7.5 | Measure return on total capital (margin plus about ₹1.5 lakh buffer), not on margin shown by the broker | other | any | n/a | n/a | n/a | n/a | n/a | n/a | no | 9.1% shown, so about 3% real | high |

C. Forecasts to track: none.

D. Comment: A useful, fully specified ratio-spread playbook with real adjustment triggers. Weakness: a single favourable month (rally that stalled below the short strike). Unlimited upside risk before the hedges are added. Many discretionary rolls. Backtest 7.1 + 7.4 over many months, including sharp rallies.

---

### Video 8: Warren Buffett's Billionaire Investing Secrets (His timeless investment principles) | SGT | MH6IgKBojs4
Useful: NO — the content is Robert Kiyosaki's US real-estate/tax/debt philosophy (not Buffett), with no testable trading or Indian-market rule.

---

### Video 9: Option Selling For Beginners | Low Capital Option Selling Strategies | With Live Trading Demo | Neeraj joshi | NEIdghSvHOc
Useful: PARTLY

A. Key points
1. Claim: 67% of option sellers make money versus 33% of option buyers. Unsourced. SEBI studies show most F&O traders lose overall; treat this as doubtful.
2. Margin to sell 1 Nifty call naked: about ₹1,13,000–1,14,955. Buying 1 lot of the call costs about ₹7,625 (premium ₹153 at the old lot size).
3. Claim: under NSE's new framework from 1 June 2020, margin for hedged positions fell by about 70%.
4. Example shown: sell the 19,800 CE and buy the 19,700 CE, so margin is about ₹24,000. ERROR: buying a LOWER-strike call while selling a higher one is a debit bull call spread, not a hedge for a short call. The hedge for a short call must be a HIGHER strike. Also "sell 20,200 CE, buy 19,700 CE as far call" is wrong for the same reason (transcript may be wrong).
5. Margins are higher on Friday and lower on Tuesday/Wednesday (claim, tied to the old weekly expiry days).
6. Live demo on FinNifty: naked short put needs ₹1,04,000 (account has ₹30,000, order rejected). Buy 20,300 PE (about ₹3 premium; heard "Rs 300"/"Rs 396", transcript may be wrong), then sell 20,500 PE with margin about ₹22,977. This is a bull put spread 200 points wide.
7. FinNifty weekly options are discontinued now, so redo the test on Nifty.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 | Low-capital option selling: always buy the far-OTM hedge FIRST, then sell the nearer strike (bull put spread for bullish, bear call spread for bearish) | options | Nifty (originally FinNifty) | weekly | Bull put: buy PE 200 pts below the short PE; then sell | number not given | number not given | Capital ₹25–30k per lot | Margin calculator, chain | yes | Margin falls by about 70% (₹1.04 lakh → ₹23k) | medium |
| 9.2 | Margin timing: place hedged sells mid-week (Tue/Wed) rather than Friday for lower margin | options | NSE index | weekly | n/a | n/a | n/a | Based on the old expiry calendar | Daily SPAN margin history | partly | Lower margin mid-week | low |

C. Forecasts to track: none.

D. Comment: Only the margin mechanics are useful, and they are basic. The 67%/33% win statistic is unsupported. The call-side example is logically wrong (hedge strike on the wrong side). No entry signal, stop or target is given.

---

### Video 10: Warren Buffett: Never Invest In Airline Stocks | The Long-Term Investor | OHvzyLEzVBY
Useful: PARTLY

A. Key points
1. Avoid businesses with enormous fixed costs and a perishable product. The temptation to sell "the last seat" at marginal cost drags down the price of all seats.
2. Even strong brands fight on price: Coke and Pepsi (about 50% of soft drinks are colas) are discounted heavily in supermarkets on weekends.
3. Airline consolidation (many bankruptcies, few carriers holding a high share of seat-miles) does not yet prove it is a good business. He remains skeptical.
4. Berkshire's US Air investment was a preferred stock with a conversion privilege (about a 10-year period). He calls it a mistake, and they "got bailed out". They never bought American, United or Delta common stock at the time.
5. Lending to a weak industry with a conversion option was more attractive than owning its equity.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | Avoid equity in high-fixed-cost, perishable-capacity, price-war industries (airlines) | investing | any | long term | Avoid | n/a | n/a | Fixed cost share high; product perishable | Sector ROCE history (e.g. Indian aviation) | partly | Airlines destroy capital | medium |
| 10.2 | If exposure to a weak industry is wanted, prefer senior/convertible instruments over common equity | investing | any | long term | n/a | n/a | n/a | n/a | n/a | no | US Air preferred worked out | low |

C. Forecasts to track: none (dated clip).

D. Comment: A sound qualitative filter, and it can be checked on Indian aviation (Jet, Kingfisher, SpiceJet versus IndiGo). Weakness: Berkshire itself bought US airline stocks in 2016 and sold them in 2020, so the "never" rule was broken by its own author. IndiGo shows a low-cost leader can still compound.

---

### Video 11: Daily Income Options Selling Strategy | Simple Intraday Options Selling Strategy | Nifty Learning with Brijesh | OaE5Mn7Go9I
Useful: YES

A. Key points
1. Chart: Nifty 15-min. Indicator: RSI(14) with the 50 line only.
2. Signal on a closed 15-min candle: RSI > 50 means SELL a PUT. RSI < 50 means SELL a CALL. Intraday only.
3. First possible signal is the 9:15–9:30 candle close (9:30). Trading window 9:30 to 15:15. Check the screen every 15 minutes.
4. Strike: ATM or 1 strike OTM (e.g. spot near 24,200 means sell 24,200 CE or 24,300 CE; another example sells 23,200/23,300 CE).
5. Exit (stop): a 15-min candle CLOSES with RSI on the other side of 50, so book the (small) loss. Then on the next opposite signal, sell the other side.
6. Time exit: 15:15 the same day. Never carry to expiry day / overnight.
7. Optional profit target: 1–2% (of capital) then exit. Realistic expectation: 0.5–1% a day is "a lot".
8. The video calls this "limited-loss / loss pre-defined" — but the shown trade is a naked short with no hedge. Risk: a rare 300–400-point 15-min candle (acknowledged).
9. Context: rising VIX. Claim: anyone only selling calls in the current market was making money.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1 | RSI-50 intraday option selling: 15-min RSI(14) closes > 50 → sell ATM/1-OTM PE; closes < 50 → sell ATM/1-OTM CE | options/intraday | Nifty | 15-min | On candle close from 9:30 onward | Candle close with RSI back across 50 | 15:15 time exit, or optional 1–2% target | No overnight; no carry into expiry | 15-min Nifty OHLC, intraday option prices | yes | 0.5–1% per day realistic | high |
| 11.2 | Stop-and-reverse: after an RSI-50 stop, take the opposite side on the same signal | options/intraday | Nifty | 15-min | Same as 11.1 | Same | Same | Same | Same | yes | n/a | high |

C. Forecasts to track: none.

D. Comment: Fully mechanical and easy to backtest (it is effectively a trend-follow short-premium system). Weakness: "limited loss" is false for naked sells. Without a hedge the gap/news risk is open. RSI-50 flips cause many whipsaws in ranges, so test whipsaw count and add a hedge leg.

---

### Video 12: Daily Option Selling Trading Strategy | Low Risk!! High Win Rate!! | Pushkar Raj Thakur: Stock Market Educator | QRFCRf2PPSA
Useful: PARTLY

A. Key points
1. Market: Bitcoin (and ETH) daily-expiry options on Delta Exchange. Indian index daily expiries are gone; only Nifty (and Sensex) have weekly expiries.
2. Timing: look at the chain between 7:00 and 9:00 AM IST, after Asian markets open. Avoid the period after 7 PM IST, when the US market opening causes big crypto moves.
3. Expiry: choose the expiry after tomorrow's (e.g. today the 4th, trade the 6th expiry), because premium is higher there.
4. Strike: sell the call and the put whose premium is about $100 each (said "₹100", meaning $100; transcript may be wrong). Example: 107 and 105.
5. Size: 0.25 BTC each side ("250 lots"), about 200x leverage shown. Capital: about ₹10,000 per side (numbers unclear, transcript may be wrong).
6. Stop-loss: 2x premium received, on each leg separately (e.g. $105 premium → SL $210).
7. Take-profit: 95% of premium decayed (100% only adds a few dollars).
8. Claims: return about 25% on allocated capital per day if both legs decay. Risk about 25% if both SLs hit (whipsaw). Double-SL days about 1–5 per month. Win probability > 60% for strangles.
9. Copy-trading/website promotion: excluded.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.1 | BTC daily short strangle: sell CE and PE with about $100 premium each on the expiry 2 days out | options | BTC/ETH options (Delta Exchange) | 1–2 days | 7:00–9:00 AM IST | Per leg: buy back at 2x premium | 95% of premium decayed, or expiry | Equal premium on both sides | BTC option chain history (Deribit/Delta) | yes | Win > 60%; double-SL 1–5 days/month | high |

C. Forecasts to track: none.

D. Comment: Clear, mechanical, testable on Deribit history. Weakness: the "25% return" counts on a tiny allocated margin at 200x leverage, so real risk per capital is much larger. Crypto weekend/US-session gaps can jump past the stop orders. Check whether Indian residents can legally use the platform before acting.

---

### Video 13: Scalping Strategy || 9 and 15 EMA strategy || The Trade Room || ENGLISH SUBTITLE || #banknifty | The Trade Room | RMwUsnJB40c
Useful: YES

A. Key points
1. Indicators: EMA 9 and EMA 15 on price. Chart: 5-min for beginners (go lower with experience).
2. Trend filter: long only when EMA 9 > EMA 15 and both slope up at more than 30° (visual angle). Short only when EMA 9 < EMA 15 sloping down more than 30°. Do NOT trade when the EMAs are flat.
3. Three entry candles (long): (a) pin bar touching the EMAs; (b) full-body bullish (engulfing) candle with a small lower wick at a pullback to the EMAs; (c) big bullish candle that crosses both EMAs from below. Shorts are the mirror image.
4. Entry at the close of the signal candle (or above its high). Stop at the signal candle's low (high for shorts). Target 1:2.
5. Scalping exit: if a large candle reverses colour (e.g. a big red candle turns green), exit without waiting. Re-enter on a new signal.
6. Instrument: BankNifty options, ITM or ATM only. For a call, pick a strike about 100 points ITM (spot 40,000 means the 39,900 CE). ATM delta 0.5; ITM is higher (moves more).
7. Avoid trades near key levels / in sideways markets.
8. Claims: the market is sideways 80–90% of the time. 7–8 wins out of 10. "Up to 90% accuracy" when used only in trends.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13.1 | 9/15 EMA pullback scalp: EMA9 > EMA15, both sloping > 30°; buy on pin bar / engulfing / big bar at or through the EMAs | intraday | BankNifty (ITM/ATM options) | 5-min | Close (or high break) of the signal candle | Signal-candle low | 1:2 target; early exit if a big opposite candle forms | No trade when EMAs flat; avoid near levels | 5-min OHLC, option prices | partly (30° slope and candle types need coding, e.g. slope as % per bar) | 7–8 of 10 wins; up to 90% | medium |
| 13.2 | Strike choice for scalps: buy about 100 points ITM (or ATM); never OTM | options | BankNifty | intraday | With 13.1 | n/a | n/a | Higher delta | Chain | yes | Better money than OTM | high |

C. Forecasts to track: none.

D. Comment: A standard EMA-pullback system. The "30° slope" is chart-scale dependent, so define it numerically (e.g. EMA9 change ≥ x% over 3 bars) before testing. The 90% accuracy and "80–90% sideways" claims are unproven. BankNifty now has no weekly options, so the strike/expiry economics have changed.

---

### Video 14: Warren Buffett's First Television Interview - Discussing Timeless Investment Principles | Sanket Sigdel | T6HHwOoq9M4
Useful: PARTLY

A. Key points
1. Ben Graham: you are not right or wrong because 1,000 people agree or disagree with you, only because your facts and reasoning are right.
2. Unlike Wall Street, Berkshire has no 50 people whispering what to do each afternoon (an isolated decision process).
3. There are no "called strikes" in investing. You can wait as long as you like for the right pitch. Most professional managers cannot sit out, because clients demand action.
4. He dismisses time/calendar anomaly hunting: buying Tuesday and selling Friday, buying in election years, the small-cap effect.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14.1 | Only act on high-conviction "fat pitches"; holding cash/inaction is allowed indefinitely | investing | any | long term | Only when valuation clearly attractive (no number given) | n/a | n/a | number not given | Valuation metrics | no | n/a | low |
| 14.2 | Do not base decisions on calendar anomalies (weekday, election-year, size effect) — note: this is testable on Nifty data as a counter-check | other | any | n/a | n/a | n/a | n/a | n/a | Nifty daily returns by weekday / election year | yes (as a test of the claim) | Such patterns are not useful | medium |

C. Forecasts to track: none.

D. Comment: Philosophy, not a system. One useful test comes out of it: check whether Nifty weekday or election-year effects actually exist. Several other channels sell these patterns.

---

### Video 15: Warren Buffett's Billionaire Investing Secrets (His timeless investment principles) | SGT | UVte0aYcjiY
Useful: NO — exact duplicate of Video 8 (Kiyosaki content mislabeled as Buffett); no testable rule.

---

### Video 16: Option Selling Strategy for Beginners - Option Selling Strategies Hindi | Apna Trader | W8tzLRyb2Qk
Useful: PARTLY

A. Key points
1. Naked intraday sellers sell the strike just below spot (spot about 48,580 means sell the 48,500 PE) with a stop-loss. Not advised for beginners (fast moves, hard to keep stops).
2. Hedging benefits: (a) margin falls to about 1/3; (b) unlimited loss becomes a defined max loss.
3. Bullish: bull put spread. Sell the 48,500 PE, buy a PE 400 points lower (heard "48,900", must be 48,100; transcript may be wrong). Another example: sell 48,600 PE with a 400-point-wide hedge.
4. Bearish: bear call spread (sell CE, buy a higher CE).
5. Use NEXT month's expiry (video recorded in January, so use the February expiry).
6. Margin falls from about ₹1 lakh to about ₹26,000. That is about 1/4, which does not match the "1/3" claim.
7. Lot sizes changed from February (numbers scale accordingly). Instrument: Bank Nifty (spot about 48,500 points, early 2024).
8. Stop, target and adjustment: number not given.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16.1 | Beginner directional credit spread: bullish → sell near-ATM PE, buy PE 400 pts lower; bearish → sell near-ATM CE, buy CE 400 pts higher; next-month expiry | options | BankNifty | monthly | Direction from own bias (no signal given) | Max loss = width − credit (defined) | number not given | Next-month expiry | Monthly chain | partly (no entry signal) | Margin about ₹1 lakh → about ₹26k | medium |

C. Forecasts to track: none.

D. Comment: Textbook vertical spreads with no signal, stop or target, so there is little to test. There is a strike typo (48,900 vs 48,100) and the 1/3-margin claim does not match the ₹26k figure.

---

### Video 17: Trade for Just 15 Minutes! A Unique Intraday Options Strategy | Strategy in minutes | Whb5Nr1iukY
Useful: PARTLY

A. Key points
1. Trade only 9:15–9:30 and then stop ("good night at 9:30"). Universe: about 200 F&O stocks. Pick the first stock that qualifies right after 9:15.
2. Setup (bearish example): the stock opens, makes a high in the first seconds, then breaks BELOW its open price. This confirms it will not go up. Example: open 35,435, high 35,500, low 34,635, close of the first 15 min about 34,885 (heard "Power India"; stock identity uncertain, transcript may be wrong).
3. Candle: he uses a 30-sec candle. If unavailable, use the 1-min candle and enter at about 40–50 seconds (near candle completion), or right after the first 1-min candle closes (9:16).
4. Claim: if the first candle is red, most of the time the 15-min candle stays red.
5. Instrument: buy ATM options only, never OTM ("if no money, don't buy"). For the example, buy the 35,000 or 35,500 PE.
6. Example: put bought about ₹825–845, high ₹1,190–1,194 within 15 min, ₹992 at 9:30 (lot size 25, transcript may be wrong). Second example: high 18,990–19,000, then 15-min close 18,630 (red).
7. No-entry filter: if the stock opens inside the first candle's range (unclear wording), no trade.
8. Capital: ₹40,000–70,000 suggested. ₹10,000 is enough for one Nifty lot (lot size 65).
9. Claims: in 20 days, stop-loss days are only about 3 (versus 10 if you assume 50%). "Nothing in the market happens suddenly" (no evidence). 26 years' experience (excluded).
10. Stop-loss level: number not given (implied: the first candle's high / back above open).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17.1 | Opening-minute open-break: F&O stock makes a high after 9:15, then trades below its open price within the first 30–60 sec → buy ATM PE (mirror for CE: low then break above open) | intraday/options | NSE F&O stocks | 30-sec / 1-min, 15-min hold | About 9:15:40–9:16 (after the first 1-min candle closes below open) | number not given (implied first-candle high) | Exit at 9:30 | First qualifying stock; ATM only | 1-min (ideally 30-sec) stock data plus option prices | yes | First red candle stays red for 15 min most of the time; only about 3 SL days in 20 | medium |
| 17.2 | Statistic: if the first 1-min candle is red, the first 15-min candle closes red most of the time | other | NSE F&O stocks | 1-min/15-min | n/a | n/a | n/a | n/a | 1-min data | yes | "most of the time" (no %) | medium |

C. Forecasts to track: none.

D. Comment: A simple, very testable opening-momentum rule (opening-range plus open-price break). Weakness: buying ATM options in the first minute faces the widest bid-ask spreads and IV spikes. The stop is undefined. "3 SL days in 20" is an anecdote. Test 17.2 on 1-min data first.

---

## 1. Top 10 most promising rules

1. **5.1 Iron Condor 45→15 DTE, short 30Δ / long 17Δ, 50% credit target** — fully mechanical, defined risk, easy to backtest on Nifty monthlies.
2. **11.1 RSI(14)-50 15-min intraday option selling with 15:15 time exit** — every entry and exit is objective. Add a hedge leg and test whipsaw cost.
3. **5.2 Iron Fly 45→10 DTE, 30% profit target, 50%-of-max-loss stop** — complete entry/stop/exit set with numbers.
4. **1.1/1.2 PSM monthly: short ATM±300, long next-month hedges, entry day after expiry at 11:00** — the long-vega hedge structure is designed to survive crashes. Test all months.
5. **7.1 + 7.4 Nifty 1x4 call ratio with near-expiry tail cover** — clear strike-distance rules, plus a concrete way to remove upside risk late in the month.
6. **5.5 "Nifty stays within 4.5% monthly range 82% of the time"** — a single statistic that directly sets strike distance for every monthly seller. Verify first.
7. **12.1 BTC daily strangle, $100 premium, SL 2x per leg, TP 95%** — mechanical with clear stops. Testable on public crypto option history.
8. **17.1/17.2 Opening-minute open-price break on F&O stocks, exit 9:30** — short holding period, simple trigger. The underlying statistic (17.2) is cheap to verify.
9. **4.1 Nifty 200-DMA regime filter** — simple overlay that can switch any of the above systems (especially short puts / long trades) on or off.
10. **3.2 Expiry-day roll when spot is 10 points beyond a short strike** — precise adjustment trigger for expiry-day hedged strangles. Worth testing on trending expiry days.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_03,8dNxQ_p0E-s,"Monthly Option Selling | Zero adjustment strategy for working people | nifty strategy |PSM1 gap down","PSM base: sell current-month CE and PE at ATM±300; buy next-month CE and PE at ATM±600",options,Nifty,"monthly (about 4 weeks)","Day after previous monthly expiry, about 11:00 (10-12 ok); round strikes",number not given,"Hold to current-month expiry; target number not given",Same entry time every month,"Nifty monthly + next-month option chain intraday history",yes,Zero-adjustment strategy for working people,medium
Packet_2026-12-03_03,8dNxQ_p0E-s,"Monthly Option Selling | Zero adjustment strategy for working people | nifty strategy |PSM1 gap down","PSM advanced: next-month hedges 200 pts beyond short strikes + buy current-month ₹10 CE/PE + buy current-week ₹2-3 CE/PE",options,Nifty,monthly,Same as base,number not given,Same as base,Tail hedges for gap events,"Monthly, next-month and weekly chains",yes,"Profits on both sides in a 5% gap-down (IV/vega rise)",medium
Packet_2026-12-03_03,8dNxQ_p0E-s,"Monthly Option Selling | Zero adjustment strategy for working people | nifty strategy |PSM1 gap down","After a black-swan gap (about 5%), book whole position once profit >4% (3-4% acceptable); do not wait",options,Nifty,event,n/a,n/a,Book at >4%,Gap about 5% or more,Position P&L vs margin,partly,"Test month reached about 7%",medium
Packet_2026-12-03_03,FSH2aopBxlo,"Equirus Founding Day - Panel Discussion with Mr Rakesh Jhunjhunwala and Mr Mohandas Pai","Rank stocks by ROE and cash flow, not by low price-to-book",investing,India equities,long term,Buy high ROE + sustained FCF,number not given,number not given,No ROE cutoff given,"ROE, FCF, P/B history",partly,RJ core filter,medium
Packet_2026-12-03_03,FSH2aopBxlo,"Equirus Founding Day - Panel Discussion with Mr Rakesh Jhunjhunwala and Mr Mohandas Pai","Avoid change stories priced far ahead of cash flow",investing,global/India,long term,Avoid,n/a,n/a,No multiple cutoff given,"Market cap, FCF",partly,Change comes slower than expected,low
Packet_2026-12-03_03,FSH2aopBxlo,"Equirus Founding Day - Panel Discussion with Mr Rakesh Jhunjhunwala and Mr Mohandas Pai","FMCG margin disruption risk from retail aggregation (Jio/kirana); track HUL operating margin (about 30% pre-ad)",macro,India FMCG,multi-year,n/a,n/a,n/a,Aggregation success,HUL margins 2021-2026,yes,Pai forecast (July 2021),medium
Packet_2026-12-03_03,FSH2aopBxlo,"Equirus Founding Day - Panel Discussion with Mr Rakesh Jhunjhunwala and Mr Mohandas Pai","New-age IPO basket follows power law: about 10 big winners, about 20 decent, many fail",investing,India new-age IPOs,5+ years,n/a,n/a,n/a,n/a,2021 IPO cohort returns,yes,Pai claim,medium
Packet_2026-12-03_03,H1pP8cdEgWw,"Nifty 50 Option Hedging Kaise Kre? | Always follow Risk management | Trade With Vikas","Expiry-day hedged short strangle: sell OTM CE (about 0.3 delta) and OTM PE near spot, buy hedges",options,Nifty,intraday expiry day,"9:25-9:30 after price stops at 15-min demand zone",Roll rule; hard stop number not given,Hold to expiry,Call and put change-in-OI about equal (about 15-16 lakh),"1-min option prices, strike OI",partly,"About ₹3,200 per lot on example day",medium
Packet_2026-12-03_03,H1pP8cdEgWw,"Nifty 50 Option Hedging Kaise Kre? | Always follow Risk management | Trade With Vikas","Roll tested side when spot is 10 pts beyond short strike: buy back, sell next strike 50 pts further OTM",options,Nifty,intraday,"Spot <= short PE - 10 or >= short CE + 10",n/a,n/a,Other side premium largely decayed,Intraday chain,yes,Avoided loss on example day,high
Packet_2026-12-03_03,H1pP8cdEgWw,"Nifty 50 Option Hedging Kaise Kre? | Always follow Risk management | Trade With Vikas","Range-day filter: call and put change-in-OI about equal near spot means expect range",options,Nifty,intraday,Filter for strangle,n/a,n/a,Equality not quantified,Strike-wise OI,partly,Market stayed in range,low
Packet_2026-12-03_03,HyZVjXBF4Qs,"Chart's of the Week  200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis |#viral","Nifty 200-DMA regime filter: close below means cut trading/longs; close above means normal",swing,Nifty,daily,Close above 200 DMA,n/a,Close below 200 DMA,Confirm with 2 daily closes,"Nifty daily close, 200 SMA",yes,Downside more likely below 200 DMA,high
Packet_2026-12-03_03,HyZVjXBF4Qs,"Chart's of the Week  200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis |#viral","Feb 2026 Nifty levels: close <25,150 bearish; close >25,250-25,300 ok",positional,Nifty,daily,n/a,n/a,n/a,One-off levels,Nifty daily,yes,Bearish below 25150,high
Packet_2026-12-03_03,HyZVjXBF4Qs,"Chart's of the Week  200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis |#viral","Sector rotation: avoid sectors with long-broken 200 DMA (IT services, consumption, services); favour new breakouts (Energy, Oil & Gas, capital goods)",positional,NSE sectors,weekly,Buy stocks in breakout sectors,number not given,number not given,Sector index vs 200 DMA,Sector index data,yes,Energy/Oil & Gas best,medium
Packet_2026-12-03_03,HyZVjXBF4Qs,"Chart's of the Week  200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis |#viral","Breakout buy: pattern breakout (rounding bottom/channel/inverse H&S) + RSI(14) >60 + ADX rising + above major MAs",swing,NSE stocks,"daily/weekly, 2-3 month hold","Close above pattern resistance (e.g. 680-690)",number not given,"Pattern target (767-800; 430-450; IOC +30%)",RSI >60 confirmation,"OHLC, RSI, ADX",partly,IOC +30% in 3 months,medium
Packet_2026-12-03_03,HyZVjXBF4Qs,"Chart's of the Week  200 DMA Crack + IOC 30% Setup | Weekly Stock Analysis |#viral","Prefer mid/large caps when microcap index is about 20% below its high",positional,India,weeks-months,Shift allocation,n/a,n/a,Microcap drawdown >= about 20% (19.69% noted),Nifty Microcap 250 index,yes,Small portfolios may be down 25-35%,medium
Packet_2026-12-03_03,IbBVdsqIcOc,"Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers","Iron Condor: sell 30-delta CE and PE, buy 17-delta CE and PE",options,Nifty,45 DTE to 15 DTE,45 DTE,number not given (adjust per earlier video),"50% of credit or time exit at 15 DTE","No adjustments for beginners; capital ₹3 lakh; check 2-3 times a week",Daily option chain with greeks,yes,80-85% of trades exit on time,high
Packet_2026-12-03_03,IbBVdsqIcOc,"Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers","Iron Fly: sell ATM CE and PE, buy wings at breakeven strikes",options,Nifty,45 DTE to 10 DTE,45 DTE,Close at 50% of max loss,"30% of max profit or time exit at 10 DTE","Adjust: sell small opposite-side premiums to cover 60% of loss; capital ₹3 lakh (margin about ₹1.2 lakh)",Daily option chain,yes,30% of fly about equals 50% of condor,high
Packet_2026-12-03_03,IbBVdsqIcOc,"Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers","Strangle sizing: VaR 10-15% of capital; deploy only 25-30% of capital",options,Nifty,monthly,n/a,VaR cap,n/a,Capital >= ₹5 lakh,"Margin, VaR",partly,n/a,medium
Packet_2026-12-03_03,IbBVdsqIcOc,"Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers","Straddle scaling: start 1 lot on ₹5 lakh; add 1 lot only after 3-4 profitable months",options,Nifty,monthly,n/a,n/a,n/a,n/a,Own P&L,partly,n/a,high
Packet_2026-12-03_03,IbBVdsqIcOc,"Best Option Selling Strategy in Hindi | Which Strategy for Which Trader? | Nifty | Theta Gainers","Statistic: Nifty stays within a 4.5% monthly range 82% of the time",other,Nifty,monthly,n/a,n/a,n/a,Define range (high-low or vs start),Nifty daily since 2000,yes,82%,medium
Packet_2026-12-03_03,M-dbT8LywBI,(no title given),"1x4 call ratio: buy 1 monthly CE about 1000 pts OTM, sell 4 monthly CE 800 pts above the long, for net credit",options,Nifty,monthly,About 4 weeks before monthly expiry,Adjust near short strike / upper breakeven (about 25100),"Expiry; target 2-4% of margin per month",Net credit required,"Monthly chain, margin calculator",yes,"1.7% if flat; max 22% of margin (₹56,000)",high
Packet_2026-12-03_03,M-dbT8LywBI,(no title given),"Upside cap: buy 3 cheap weekly far-OTM calls (e.g. 25000 CE) against the ratio spread",options,Nifty,weekly inside monthly,With ratio spread,n/a,Weekly expiry,Lowers margin and unlimited risk,Weekly chain,yes,n/a,medium
Packet_2026-12-03_03,M-dbT8LywBI,(no title given),"Roll long call up: when spot reaches long strike, sell it and buy call 200 pts higher (keep about 1000-pt gap to shorts)",options,Nifty,monthly,Spot about equal to long strike,n/a,n/a,"Long call in profit (215 to 434)",Option chain,yes,Profit raised to about 2.1%,high
Packet_2026-12-03_03,M-dbT8LywBI,(no title given),"About 5 days before expiry buy (shorts - longs) calls just above breakeven so there is no upside loss",options,Nifty,last week of month,About 5 days before expiry,n/a,Expiry,Premiums melted,Option chain,yes,"Locked minimum ₹12,000",medium
Packet_2026-12-03_03,M-dbT8LywBI,(no title given),"Measure return on total capital (margin + about ₹1.5 lakh buffer), not broker margin",other,any,n/a,n/a,n/a,n/a,n/a,n/a,no,"9.1% shown vs about 3% real",high
Packet_2026-12-03_03,NEIdghSvHOc,"Option Selling For Beginners | Low Capital Option Selling Strategies | With Live Trading Demo","Low-capital selling: buy far-OTM hedge first, then sell nearer strike (bull put: hedge 200 pts below short PE)",options,Nifty (orig. FinNifty),weekly,Buy hedge then sell,number not given,number not given,Capital ₹25-30k per lot,"Margin calculator, chain",yes,"Margin falls about 70% (₹1.04 lakh to about ₹23k); 67% sellers win (doubtful)",medium
Packet_2026-12-03_03,NEIdghSvHOc,"Option Selling For Beginners | Low Capital Option Selling Strategies | With Live Trading Demo","Place hedged sells Tue/Wed rather than Friday for lower margin",options,NSE index,weekly,n/a,n/a,n/a,Old expiry calendar,Daily SPAN margin history,partly,Lower margin mid-week,low
Packet_2026-12-03_03,OHvzyLEzVBY,"Warren Buffett: Never Invest In Airline Stocks","Avoid equity in high-fixed-cost, perishable-capacity, price-war industries (airlines)",investing,any,long term,Avoid,n/a,n/a,High fixed cost; perishable product,Sector ROCE history,partly,Airlines destroy capital,medium
Packet_2026-12-03_03,OHvzyLEzVBY,"Warren Buffett: Never Invest In Airline Stocks","For a weak industry prefer senior/convertible instruments over common equity",investing,any,long term,n/a,n/a,n/a,n/a,n/a,no,US Air preferred worked out,low
Packet_2026-12-03_03,OaE5Mn7Go9I,"Daily Income Options Selling Strategy | Simple Intraday Options Selling Strategy","15-min RSI(14) closes >50: sell ATM/1-OTM PE; closes <50: sell ATM/1-OTM CE",options,Nifty,15-min intraday,Candle close from 9:30 onward,Candle close with RSI back across 50,"15:15 time exit or optional 1-2% target","No overnight, no expiry carry",15-min Nifty OHLC + intraday option prices,yes,0.5-1% per day realistic,high
Packet_2026-12-03_03,OaE5Mn7Go9I,"Daily Income Options Selling Strategy | Simple Intraday Options Selling Strategy","Stop-and-reverse: after RSI-50 stop take the opposite side",options,Nifty,15-min intraday,Same as RSI rule,Same,Same,Same,Same,yes,n/a,high
Packet_2026-12-03_03,QRFCRf2PPSA,"Daily Option Selling Trading Strategy | Low Risk!! High Win Rate!!","BTC daily short strangle: sell CE and PE with about $100 premium each on expiry 2 days out",options,BTC/ETH options (Delta Exchange),1-2 days,7:00-9:00 AM IST,Per leg buy back at 2x premium,"95% premium decayed or expiry",Equal premium both sides; avoid post-7 PM US session entry,BTC option chain history,yes,"Win >60%; double-SL days 1-5 per month; about 25% return/risk on allocated margin",high
Packet_2026-12-03_03,RMwUsnJB40c,"Scalping Strategy || 9 and 15 EMA strategy || The Trade Room || ENGLISH SUBTITLE || #banknifty","9/15 EMA pullback scalp: EMA9 > EMA15 both sloping >30 deg; enter on pin bar / engulfing / big bar at or through EMAs",intraday,BankNifty options,5-min,Close or high break of signal candle,Signal candle low (high for shorts),"1:2 target; early exit on big opposite candle",No trade when EMAs flat; avoid near levels,5-min OHLC + option prices,partly,"7-8 of 10 wins; up to 90%",medium
Packet_2026-12-03_03,RMwUsnJB40c,"Scalping Strategy || 9 and 15 EMA strategy || The Trade Room || ENGLISH SUBTITLE || #banknifty","Scalp strike: buy about 100 pts ITM (or ATM), never OTM",options,BankNifty,intraday,With EMA signal,n/a,n/a,Higher delta,Option chain,yes,ITM makes more money,high
Packet_2026-12-03_03,T6HHwOoq9M4,"Warren Buffett’s First Television Interview - Discussing Timeless Investment Principles","Act only on fat pitches; inaction allowed indefinitely",investing,any,long term,Only when clearly attractive (no number),n/a,n/a,number not given,Valuation metrics,no,n/a,low
Packet_2026-12-03_03,T6HHwOoq9M4,"Warren Buffett’s First Television Interview - Discussing Timeless Investment Principles","Do not trade calendar anomalies (Tue buy/Fri sell, election years, small-cap effect); verify on Nifty",other,any,n/a,n/a,n/a,n/a,n/a,Nifty daily returns by weekday / election year,yes,Such patterns are not useful,medium
Packet_2026-12-03_03,W8tzLRyb2Qk,"Option Selling Strategy for Beginners - Option Selling Strategies Hindi","Beginner credit spread: bullish sell near-ATM PE + buy PE 400 pts lower; bearish sell near-ATM CE + buy CE 400 pts higher; next-month expiry",options,BankNifty,monthly,Own directional bias (no signal),Defined max loss (width - credit),number not given,Next-month expiry,Monthly option chain,partly,Margin about ₹1 lakh to about ₹26k,medium
Packet_2026-12-03_03,Whb5Nr1iukY,"Trade for Just 15 Minutes! A Unique Intraday Options Strategy","Opening open-break: F&O stock makes high after 9:15 then trades below open in first 30-60 sec: buy ATM PE (mirror for CE)",intraday,NSE F&O stocks,"30-sec/1-min signal, 15-min hold","About 9:15:40-9:16 after first 1-min candle closes below open",number not given (implied first-candle high),Exit at 9:30,First qualifying stock; ATM options only,1-min/30-sec stock data + option prices,yes,"Only about 3 SL days in 20",medium
Packet_2026-12-03_03,Whb5Nr1iukY,"Trade for Just 15 Minutes! A Unique Intraday Options Strategy","Statistic: if first 1-min candle is red the first 15-min candle closes red most of the time",other,NSE F&O stocks,1-min/15-min,n/a,n/a,n/a,n/a,1-min data,yes,most of the time (no %),medium
```

ALL VIDEOS DONE: 17
