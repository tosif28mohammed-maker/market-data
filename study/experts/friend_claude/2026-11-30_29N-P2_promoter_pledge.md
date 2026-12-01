# 29N-P2: Promoter pledging and promoter selling in Indian stocks

Evidence, 31 case studies, data sources, a check of 7 holdings, and 8 codeable risk rules

**As of:** 30 Nov 2026. Shareholding data runs to the quarter ended 30 Sep 2026; events and prices run to late Nov 2026.

**Not investment advice.** I am not a licensed financial adviser. The rules in Section 6 are mechanical risk screens built from published evidence and past cases. Their outputs for your holdings are flags for review, not buy or sell recommendations.

---

## 0. How to read this file

### Labels (on every fact)

| Label | Meaning |
|---|---|
| **CONFIRMED** | A primary document (SEBI, RBI, exchange or company filing), or two independent sources that agree, or a price move I computed and spot-checked against a dated news price |
| **REPORTED** | One secondary source (newspaper, broker note, data aggregator such as Trendlyne or Screener, paper abstract) that I could not cross-check |
| **UNSURE** | Sources conflict, the number is approximate or derived, the definition is unclear, or it is background knowledge I did not re-verify |
| **not found** | I searched and could not find it. Nothing was filled in by guesswork |

A table row carries the weakest label among its facts.

### How the price moves in Section 2 were measured

| Method code | What it means |
|---|---|
| **W** | Yahoo Finance weekly closes (split-adjusted). Base = last weekly close before the week of the event. 1m / 3m / 12m = close 4 / 13 / 52 weeks after the base week. "12m vs Nifty" = stock move minus Nifty 50 move over the same weeks |
| **D** | Yahoo Finance daily closes from an earlier pull. Base = close on the last trading day before the event. 1m / 3m / 12m = close 1, 3 or 12 calendar months after the event. No index adjustment |
| **N** | Dated prices quoted in news reports; approximate |
| **-** | No usable price series (delisted or blocked); cells say "not found" |

Spot checks used to confirm the computed moves: Zee first week -27.7% vs the reported 26-27% fall on 25-Jan-2019; IndusInd first week -28.2% vs a 27.2% fall on 11-Mar-2025; Jain Irrigation first week -32.8% vs a 28% fall on 19-Jun-2019; Ola Electric base Rs 37.08 matches the 1-Oct-2026 close quoted by Kotak Neo. (CONFIRMED)

### Read these caveats before using any number

1. **The case list is selected on outcomes.** These are famous blow-ups plus a few counterexamples. Section 2 shows how bad things get once a pledge-linked crisis starts, not the average effect of pledging. The full-market studies in Section 1 find a real but much smaller average effect.
2. **Survivorship cuts the other way too.** Several of the worst cases (Reliance Capital, Cox & Kings, DHFL) have no clean price series, so the case medians are probably too kind, not too harsh.
3. **Market regimes overlap.** The 2018-2020 NBFC/IL&FS stress and the March 2020 COVID crash sit inside many windows. Nifty-relative numbers (method W) help, but do not remove this.
4. **Weekly closes miss intraday lows and lower-circuit days.**
5. **Small sample.** 31 events. Treat every pattern as a hypothesis for a full-universe backtest, not a law.

---

## Executive summary

1. **Full-market research agrees on direction.** Indian studies link promoter pledging to higher volatility, higher crash risk, lower firm value and weaker later performance (Chauhan, Mishra and Spahr 2021, 1,452 firms; Kalia 2024, BSE 500, 2011-2020; ISB 2021, 1,492 NSE firms, 2009-2019). An IIT Kharagpur study of 61,560 firm-years (2009-2023) finds that moving from no pledge to a fully pledged promoter stake goes with about 9.3 percentage points deeper maximum drawdown. Average effects are moderate. (REPORTED)
2. **The day a pledge is announced is not the danger.** An ISB event study of 2,567 pledge announcements finds an average reaction of only -0.53% (3 days) to -2.35% (21 days), and only 56% of individual reactions were negative. With controls, the average reaction turns positive. Pledges are a slow-burn risk. (REPORTED)
3. **The danger is a falling price meeting a margin call.** RBI requires NBFC lenders against shares to keep a 50% loan-to-value ratio at all times and to make good any shortfall within 7 working days. CRISIL found about 90% of rated pledge-backed debt gave lenders under 30 days to sell. When promoters cannot top up, lenders sell, which pushes prices lower. (CONFIRMED for RBI rules; REPORTED for CRISIL)
4. **Once lenders start selling, the first drop is rarely the bottom.** In the 13 pledge-led crises with weekly data, the median move was -22.6% in the event week, -28.2% at 1 month, -50.8% at 3 months and **-76.4% at 12 months** (-68.6 points vs Nifty). 12 of 13 were lower after a year, and a buyer at the end of the event week lost money over the next year in 12 of 13 (median -68%). (CONFIRMED, computed)
5. **Invocations and credit stress are the sharpest signals in the cases.** Events where lenders actually invoked or sold: 11 of 12 lower at 12 months, median about -76%. Pledge plus a credit downgrade or default: 7 of 7 lower, median -92%. (computed; rows mostly REPORTED)
6. **Pledge level alone sorts outcomes only loosely.** Events with pledge at or above 50% of promoter holding had a median 12-month move of about -43% (11 of 14 lower), vs about -22% (6 of 8 lower) below 50%. But the high-pledge group also holds the three biggest winners (Dish TV +274%, Wockhardt +220%, Vedanta +112%). (computed from mixed methods; underlying rows mostly REPORTED)
7. **In a group-wide shock, pledge level did not rank the damage.** After the Jan-2023 Hindenburg report, Adani Total Gas (0% pledged) fell 75% in a month while Adani Ports (17.3% pledged) fell 25% and was up 49% a year later. (CONFIRMED, computed)
8. **Regulators use 50% and 20% as alarm lines.** Since 1-Oct-2019, promoters must disclose detailed reasons when encumbrance reaches 50% of their holding or 20% of total share capital. (CONFIRMED)
9. **Promoter selling is a mild negative on average; buying is a mild positive.** In 2008-2014 NSE data, stocks underperformed the market by 7.32% in the 12 months after insider sells vs 0.90% after buys. Among BSE 500 stocks since 2014, firms where promoters raised stakes returned about 40% in a year vs about 18% where they cut stakes. But most of the 10 biggest promoter sell-downs of 2021-2025 still rose. Selling to repay a pledge, or forced selling, is the version that matters. (REPORTED)
10. **Your seven holdings (Sep-2026 data):** only **Ajanta Pharma** carries a material pledge: 20.65% of promoter holding (about 13.1% of total equity), up from 11.17% in Dec-2024, a 2.76% promoter sale in Jun-2026, and an Oct-2026 pledge filed as a "top-up call" after a price fall. Karur Vysya has a pledge on a tiny 1.95% promoter stake. Bank of Maharashtra, Navin Fluorine, Sansera, Shyam Metalics and Welspun Corp show 0% pledge. Promoter selling in 2025-26: Bank of Maharashtra (government OFS), Navin Fluorine (2025, small), Ajanta Pharma, Welspun Corp, plus small amounts at Karur Vysya and Sansera. (Section 5)

---

## 1. Research evidence

### 1A. Academic and institutional studies on India

| # | Study | Sample / period | Rule or hypothesis tested | Result | Size of effect | Label | Link |
|---|---|---|---|---|---|---|---|
| A1 | Bang, Sonti and Thirumalai (ISB), "Market reaction to share pledges: Evidence from India" | 2,567 pledge announcements and 2,171 revocations on NSE, after SEBI's 2009 disclosure rule | Event study around pledge and revocation dates | Simple average reaction to a pledge is negative but small, larger on the pledge date than the exchange announcement date (suggesting leakage). With controls the average is positive; the negative part comes from promoter traits and the stated reason. Weak evidence of a negative reaction to revocations | CAR -0.53% [-1,+1] to -2.35% [-10,+10] around pledge date; -0.05% to -0.58% around exchange announcement; 56% of individual CARs negative | REPORTED | https://www.isb.edu/faculty-and-research/research-directory/market-reaction-to-share-pledges-evidence-from-india ; summary: https://npbang.blogspot.com/2016/08/share-pledges-and-market-reactions.html |
| A2 | Chauhan, Mishra and Spahr (2021), Financial Management 50(1):261-280 | 1,452 Indian firms; period not found in abstract | Pledge level vs stock volatility, investment risk, firm value | Pledging large shares of equity or of promoter holdings raises volatility, pushes firms to lower-risk investment and lowers firm value | not found (paywalled) | REPORTED | https://econpapers.repec.org/RePEc:bla:finmgt:v:50:y:2021:i:1:p:261-280 |
| A3 | Kalia (2024), Journal of Advances in Management Research 21(2):290-310 | 257 BSE 500 firms, 2011-2020, fixed-effects panel | Pledging vs future crash risk and future performance | Significant positive link with future crash risk; significant negative link with future financial performance; robust to alternative proxies and endogeneity checks | not found | REPORTED | https://ideas.repec.org/a/eme/jamrpp/jamr-01-2023-0003.html |
| A4 | Behera, Dora and Mishra (IIT Kharagpur), IEOM conference, Bangkok, Mar-2026 | CMIE Prowess 2009-2023; 61,560 firm-years, pledging in 14.1% (8,690) | Pledgers vs non-pledgers on CVaR, VaR, maximum drawdown, crash skewness | Fatter left tails for pledgers, worse with more pledge intensity; authors say association, not causation. No threshold found (linear model) | Univariate max drawdown -37.6% vs -35.0%; crash incidence 22.0% vs 17.6%. Regression: pledge dummy max drawdown -0.017; intensity coefficient -0.093 (0 to 100% pledge = about 9.3 pts deeper drawdown); some results only significant at 10% | REPORTED | https://ieomsociety.org/proceedings/bangkok2026/451.pdf |
| A5 | Bang, Ray, Bhatia and Ramachandran, ISB white paper (Sep-2021) | 1,492 NSE firms, 2009-2019 | Consequences of pledging, focus on family firms | Decline in firm value, higher crash risk and underinvestment in innovation where family promoters pledge; but "all pledges are bad" is an over-generalisation, and some firms created value with pledge funding | not found on page | REPORTED | https://www.isb.edu/faculty-and-research/research-directory/share-pledging-and-its-consequences-a-study-of-indian-firms-white-paper ; https://indiaeducationdiary.in/?p=187598 |
| A6 | Asija, Marisetty and Rangan, NSE-NYU White Paper 3 | NSE firms, CMIE, about 2009-2015 | Pledging vs earnings management | About 40% of NSE firms had pledging promoters; pledged share of promoter holdings rose from 32% (Dec-2010) to 42% (Mar-2014). Accruals are higher in the first pledge year (incentive to flatter earnings), lower later (lender monitoring). No return tests | First-year discretionary accruals +1.03% vs -0.62% later | REPORTED | https://nsearchives.nseindia.com/research/content/nse_nyu/NSE_White_Paper_3.pdf |
| A7 | Ganguly, Mishra and Parikh (2026), American Business Review 29(1) | NSE firms 2009-2019 | Pledging, margin-call pressure, political connections | Higher pledging reduces corporate investment; politically connected firms show lower return volatility | not found | REPORTED | https://econpapers.repec.org/RePEc:ris:ambsrv:022666 |
| A8 | Radhakrishnan et al. (2026), Investment Management and Financial Innovations 23(2) | 1,933 non-financial firms, 2015-2022 | Pledging vs accounting conservatism; effect of the 2019 SEBI rule | Pledging positively associated with the accrual-based conservatism proxy | Coefficients 0.072 (t=5.72) firm-level and 0.044 (t=6.43) promoter-level | REPORTED | https://businessperspectives.org/images/pdf/applications/publishing/templates/article/assets/24575/MFI_2026_02_Radhakrishnan.pdf |

### 1B. Regulators and rating agencies (the plumbing that creates forced selling)

| # | Date | Source | What it says | Why it matters for rules | Label | Link |
|---|---|---|---|---|---|---|
| R1 | 21-Aug-2014 | RBI circular DNBS(PD).CC.No.408, NBFCs with assets of Rs 100 crore and above | Lenders against shares must keep a 50% loan-to-value ratio, accept only Group 1 securities for loans above Rs 5 lakh, and report pledged shares to exchanges | Gives lenders 2x cover; any meaningful fall eats into it | CONFIRMED | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=9180&Mode=0 |
| R2 | 10-Apr-2015 | RBI clarification DNBR(PD).CC.No.028 | The 50% LTV must be kept at all times; any shortfall caused by share price moves must be made good within 7 working days; quarterly reporting to exchanges | Converts a price fall into a top-up or a sale within days | CONFIRMED | https://www.rbi.org.in/scripts/BS_NBFCNotificationView.aspx?Id=9658 |
| R3 | Dec-2013 | RBI Financial Stability Report | Shares of companies whose promoters pledged significant portions were relatively more volatile than the market during corrections | Earliest official link between pledges and downside volatility | CONFIRMED | https://website.rbi.org.in/documents/87730/39711208/04_OVWFSR301213.pdf |
| R4 | 29-Dec-2014 | RBI Financial Stability Report | Called for closer examination; widespread promoter pledging could be a concern for shareholders and for the financial system | Systemic angle | CONFIRMED (RBI release + PTI) | https://www.business-standard.com/article/pti-stories/rbi-for-closer-examination-of-promoters-share-pledging-114122900877_1.html ; https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=809 |
| R5 | 27-Jun-2019 | RBI Financial Stability Report, Box 2.1 "Pledging of shares by promoters of listed companies" | Box on pledging; quoted as saying promoters tend to pledge when managing existing debt becomes tough | Pledging as a distress signal | CONFIRMED (box exists) / REPORTED (wording) | https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=927 |
| R6 | Dec-2022 | RBI Financial Stability Report (quoted by Kotak Securities) | Pledging could be a concern in both falling and rising markets when large-scale pledging threatens retail investors | Not only a bear-market issue | REPORTED | https://www.kotaksecurities.com/investing-guide/share-market/pledging-of-shares-by-promoters-how-it-matters |
| R7 | 23-Oct-2011 onward | SEBI SAST Regulation 31(1)-(3) | Promoters must disclose creation, invocation and release of encumbrance within 7 working days, to every exchange and the company | Event feed for daily monitoring | CONFIRMED (regulation text) | https://ca2013.com/toc-regulation-31/ ; https://indiacorplaw.in/2015/11/29/sebi-adjudication-order-disclosure-of/ |
| R8 | 7-Aug-2019, effective 1-Oct-2019 | SEBI circular SEBI/HO/CFD/DCR1/CIR/P/2019/90 | Detailed reasons for encumbrance must be disclosed within 2 working days when combined encumbrance with PACs reaches 50% of promoter holding or 20% of total share capital | The only official thresholds; natural lines for code | CONFIRMED | https://www.sebi.gov.in/legal/circulars/aug-2019/disclosure-of-reasons-for-encumbrance-by-promoter-of-listed-companies_43837.html ; https://nsearchives.nseindia.com/content/equities/SEBI_Circular_07082019.pdf |
| R9 | Sep-2019 | SEBI board memo "Disclosure of Encumbrances" | Widened "encumbrance" to cover pledges, liens, non-disposal undertakings and similar structures | Data now captures NDU-type arrangements as well as pledges | REPORTED | https://www.sebi.gov.in/sebi_data/meetingfiles/sep-2019/1568030483196_1.pdf |
| R10 | Jun-2019 | Business Standard analysis of Mar-2019 data | 300 listed companies had promoter pledges above both 50% of promoter holding and 20% of total shares | Size of the alarm universe in 2019 | REPORTED | https://business-standard.com/article/companies/sebi-s-share-pledge-disclosure-norms-to-impact-300-listed-companies-119062801079_1.html |
| R11 | 25-Mar-2019 | CRISIL Ratings, "Covering the pledge" (via Business Standard) | Pledge-backed promoter debt is serviced from share values, not cash flows, and is usually refinanced | Only about 10% of ~Rs 38,000 crore rated pledge debt met RBI's 2x cover; about 90% gave lenders under 30 days to sell, about 30% under 10 days | REPORTED | https://business-standard.com/article/markets/only-10-of-rs-38k-cr-debt-raised-via-share-pledges-meet-rbi-norms-crisil-119032600100_1.html |
| R12 | Mar-2020 | India Ratings (via Business Standard), after the COVID sell-off | Stress screen of BSE 500 pledgers | Of 58 companies likely to have over 50% of promoter holding pledged, 19 were already in default and 19 more at elevated refinancing risk (38 of 58, about 66%) | REPORTED | https://www.business-standard.com/article/markets/promoter-pledging-jumps-to-six-month-high-after-sharp-sell-off-in-markets-120033001314_1.html |

### 1C. Broker, media and market-wide data

| # | Source | Screen or measure | Period | Result | Label | Link |
|---|---|---|---|---|---|---|
| B1 | Ventura Securities study | BSE 500 pledgers vs valuation and price | Mar-2012 to Dec-2018 (ACE Equity) | 71 "chronic pledgers"; median pledge level 4.95% (Dec-16), 4.38% (Dec-17), 6.69% (Dec-18). Pledges up to about 5% of share capital were absorbed; above that, de-rating was material and lasted quarters. Infra/power/EPC names fell up to 68% (Dec-17 to Dec-18); EV/EBITDA multiples contracted as pledge rose | REPORTED | https://www.venturasecurities.com/?p=15083 ; https://www.venturasecurities.com/blog/3-states-of-share-pledging-fame-flame-and-shame |
| B2 | Business Standard, Nov-2014 | BSE 500 firms with over 60% of promoter holding pledged (Sep-2014) | Calendar 2014 | About three-quarters underperformed in a strong market; the 30 such firms averaged under 8% return | REPORTED | https://www.business-standard.com/article/companies/companies-with-high-promoter-pledge-shares-miss-out-on-rally-114112700878_1.html |
| B3 | Business Standard / Kotak, Aug-2019 | Quarterly pledge changes | Q1 FY20 | Eveready's pledge jumped from 49.8% to 88.5% of promoter holding and the stock fell nearly 60% in the quarter | REPORTED | https://www.business-standard.com/amp/article/companies/companies-with-high-promoter-share-pledging-punished-by-the-bourses-119081401850_1.html |
| B4 | Business Standard / Kotak, Feb-2019 | Who pledged over 95% | Dec-2018 quarter | Five BSE 500 firms: CG Power, Kwality and Reliance Naval at 100%, plus IL&FS Transportation and Sterlite Technologies | CONFIRMED (two outlets) | https://business-standard.com/article/markets/cg-power-kwality-promoters-pledge-100-holding-in-december-quarter-119022100400_1.html |
| B5 | Business Standard, Mar-2020 and May-2020 | Pledging during the COVID crash | Mar-2020 | New pledges of Rs 15,316 crore in March (6-month high); affected stocks 34-79% below recent peaks. Debt-laden groups saw pledges jump 10-20 points in the quarter while the market-wide value of pledged shares fell 25% | REPORTED | https://www.business-standard.com/article/markets/promoter-pledging-jumps-to-six-month-high-after-sharp-sell-off-in-markets-120033001314_1.html ; https://www.business-standard.com/article/markets/promoter-pledging-spikes-in-firms-belonging-to-debt-laden-groups-120052101298_1.html |
| B6 | Business Standard, Nov-2020 | Biggest pledge cuts vs biggest increases | Sep-2020 quarter | 11 of the 12 firms with the largest pledge cuts rallied; Suzlon's pledge rose 33.5 points and the stock fell 43% | REPORTED | https://www.business-standard.com/article/markets/street-rewards-all-but-one-of-12-companies-that-pruned-share-pledges-120111600791_1.html |
| B7 | Prime Database (via Business Standard, IANS), Aug-2016 | All NSE firms | Jun/Aug-2016 | Pledging at a 7-year high: 522 of 1,517 NSE firms; 16.21% of promoter holdings pledged across all NSE firms; Rs 2.08 lakh crore; 79 firms over 90% pledged and 212 over 50% | CONFIRMED (several outlets) | https://www.business-standard.com/article/news-ians/pledging-of-shares-by-nse-listed-companies-promoters-at-7-year-high-116082200970_1.html ; https://www.business-standard.com/article/markets/share-pledging-by-india-inc-at-7-yr-high-116082200679_1.html |
| B8 | Prime Database (via NiftyTrader), Mint (via Univest), Nov-2026 | Market-wide pledges now | Mar-2025 to Sep-2026 | Value of pledged promoter shares up 65% to Rs 7.89 lakh crore; 211 firms pledging (181 in Mar-25); 13 firms over 99% pledged, several sponsor-backed (Vedanta group, Afcons, Affle, Hexaware, Mphasis, Sagility). Mint: BSE firms over 90% pledged rose from 30 (Mar-26) to 34 (Jun-26) to 42 (Sep-26) | REPORTED | https://www.niftytrader.in/markets/?p=33235 ; https://univest.in/blogs/promoter-pledging-climbs-42-companies-cross-90-percent-mark-september-quarter-2026-what-it-means-for-investors |

**Kotak Institutional Equities: BSE 500 aggregate pledge over time (via media)**

| Quarter | Pledged promoter holdings | Source | Label |
|---|---|---|---|
| Dec-2017 | 7.8% of promoter shares (from 8.3% in Sep-17) | https://www.business-standard.com/article/pf/don-t-sell-off-in-a-hurry-find-out-why-the-promoter-has-pledged-shares-118022700550_1.html | REPORTED |
| Mar-2019 / Jun-2019 | 2.83% / 2.47% by value; 112 BSE 500 firms pledging | https://www.bloombergquint.com/economy-finance/pledged-promoter-holdings-fall-in-april-june-quarter | REPORTED |
| Mar-2020 / Jun-2020 | 2.34% / 1.95% by value | https://business-standard.com/article/markets/promoters-turned-cautious-with-share-pledging-in-june-quarter-shows-data-120080600061_1.html | REPORTED |
| Dec-2020 / Mar-2021 | 2.09% / 1.64% | https://www.business-standard.com/article/markets/promoter-pledging-drops-in-q1-even-as-stocks-in-broader-market-extend-gains-121051100803_1.html | REPORTED |
| Jun-2023 / Sep-2023 | 1.36% / 1.22% | https://www.business-standard.com/amp/markets/news/promoter-pledging-rises-marginally-to-1-36-in-june-quarter-shows-data-123080800445_1.html | REPORTED |
| Dec-2024 / Mar-2025 | 0.84% / 0.86%; 69 firms pledging. Nifty 50 largest: IndusInd 50.9%, Apollo Hospitals 13.5%, JSW Steel 13.4%, Asian Paints 9.3% | https://www.business-standard.com/markets/news/promoter-pledging-in-bse-500-stocks-slips-to-0-84-in-dec-quarter-125022400701_1.html ; https://www.business-standard.com/markets/news/raise-fold-and-repeat-promoters-play-a-tense-q4-hand-shows-data-125051800399_1.html | CONFIRMED (two outlets for Dec-24) |

The jump from 7.8% (Dec-17) to 2.83% (Mar-19) is too large to be all real deleveraging; the definition likely changed (count-weighted vs value-weighted). Trust the direction (a long decline after 2019), not the level. (UNSURE on comparability) Kotak itself notes that a pledge does not necessarily mean stress, since lenders sometimes ask for extra security. (REPORTED)

### 1D. Mechanics in one paragraph

A promoter (or a holdco) borrows against shares. The lender, often an NBFC, must keep loan-to-value at 50% (R1, R2). When the price falls, the promoter must add cash or shares within 7 working days. If they cannot, the lender invokes the pledge and sells in the market, which lowers the price and breaches cover on other lenders' loans. When several lenders hold pledges on the same stock, this becomes a cascade (ADAG in Feb-2019, Williamson Magor in 2019). Early warnings appear in filings before the crash: pledge reasons like "top-up", "margin shortfall" or "for meeting margin requirement"; NCDs of promoter holdcos secured by the shares; rating cuts on those NCDs or on the group. (CONFIRMED for rules; REPORTED for patterns)

### 1E. What the evidence adds up to (all sides)

- **For "pledges are dangerous":** consistent direction across academic panels (A2-A5), regulators (R3-R6), the margin mechanics (R1, R2, R11) and the 2019-2020 stress data (R12, B5).
- **Against "pledges are always bad":** event studies show only small average announcement effects (A1); ISB finds heterogeneous uses, some value-creating (A5); lender monitoring can reduce earnings management (A6); many pledges are lender comfort or sponsor financing (Kotak; B8); counterexamples exist (Vedanta, Wockhardt, Dish TV, Adani Ports and Power in Section 2).
- **Thresholds:** the only official lines are SEBI's 50% of promoter holding and 20% of total equity (R8). Ventura's 5%-of-equity line is a broker observation. The IIT Kharagpur model is linear, so any threshold is a practical cut-off, not a proven break point.
- **What predicts the worst cases better than level:** a rising pledge, an invocation, a top-up or margin disclosure, group-level debt stress, and a credit downgrade or default.

---

## 2. Case list (31 events, 2018-2026, plus 1 control)

### 2A. Case table

Pledge is shown as % of promoter holding unless stated. "12m vs Nifty" exists only for method W.

| # | Company (symbol) | Event date | Method | Pledge before (% of promoter holding) | Trigger | 1m | 3m | 12m | 12m vs Nifty | Back at/above base at 12m? | Label |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Zee Entertainment (ZEEL) | 2019-01-25 | W | 59.4 (of a 41.6% promoter stake) | Essel group debt stress and a media report; lenders sold pledged shares; stock fell 26-27% on the day | -2.0 | -8.6 | -36.0 | -49.3 pts | No | REPORTED |
| 2 | Zee Entertainment (2nd event) (ZEEL) | 2019-10-07 | D | 64.0 (Jun-19); over 90% of a ~22% stake disclosed Oct-19 | Disclosure that over 90% of promoter stake was encumbered; intraday -14%, closed +6% on a repayment plan | +20.6 | +13.0 | -13.0 | n/a | No at 12m (above base at 1m and 3m) | REPORTED |
| 3 | Reliance Capital (RELCAPITAL) | 2019-02-04 | - | 74.55 (Dec-18) | L&T Finance and Edelweiss sold pledged ADAG shares after RCom insolvency filing; 4-day fall reported as -25.3% (Business Today) and -38.6% (Reuters) | not found | not found | not found | n/a | not found | UNSURE |
| 4 | Reliance Power (RPOWER) | 2019-02-04 | W | 82.84 (Dec-18) | ADAG pledge invocations; lenders sold about 21 crore shares | -53.2 | -75.6 | -93.6 | -103.4 pts | No | REPORTED |
| 5 | Reliance Infrastructure (RELINFRA) | 2019-02-04 | W | 83.59 (Dec-18) | ADAG pledge invocations; lenders sold about 75 lakh shares | -53.1 | -58.9 | -92.2 | -102.0 pts | No | REPORTED |
| 6 | Reliance Communications (RCOM) | 2019-02-04 | D | not found | Insolvency filing (1-Feb) plus lender sales of pledged shares; promoter stake 53.08% to 22% by Mar-19 | -43.1 | -83.2 | -94.0 | n/a | No | REPORTED |
| 7 | Coffee Day Enterprises (COFFEEDAY) | 2019-07-30 | W | 75.7 (of a 53.93% stake, Jun-19) | Founder reported missing; promoter debt and pledge stress; 20% lower circuits | -59.0 | -85.0 | -89.3 | -88.5 pts | No | REPORTED |
| 8 | Yes Bank (YESBANK) | 2019-10-01 | W | ~100 of Kapoor-entity holdings (pledged Jul-19) | Trustee for lenders sold 10 crore pledged promoter shares (3.92%); stock fell about 23% on the day | +12.3 | -1.5 | -72.6 | -68.6 pts | No | REPORTED |
| 9 | CG Power (CGPOWER) | 2019-05-07 | W | 100 (Dec-18 and Mar-19) | YES Bank invoked 8.005 crore pledged shares (12.79%) after an Avantha group borrower default; stock rose 6% next day; accounting irregularities disclosed Aug-19 | -3.9 | -50.8 | -78.5 | -62.6 pts | No | CONFIRMED |
| 10 | Future Retail (FRETAIL) | 2020-03-24 | W | 57.77 (Dec-19); Mar-20 figure conflicts (57 vs 80.29) | Debenture trustee invoked about 8% of equity pledged by a promoter holdco; COVID crash in the same weeks | -28.2 | -0.3 | -50.1 | -118.7 pts | No | UNSURE |
| 11 | Jet Airways (JETAIRWAYS) | 2019-04-17 | W | not clear: 51% stake under non-disposal undertakings plus 26.01% of equity pledged to PNB (Apr-19); reports conflict | Operations suspended | -41.8 | -81.5 | -93.4 | -71.6 pts | No | UNSURE |
| 12 | Eveready Industries (EVEREADY) | 2019-04-22 | W | 49.8 (Mar-19); 88.5 by Jun-19 | Disclosure that lenders sold invoked Williamson Magor shares (-12% in 3 days); rating downgrade on 30-Apr (-20% that day) | -57.7 | -60.5 | -64.1 | -43.0 pts | No | REPORTED |
| 13 | McLeod Russel (MCLEODRUSS) | 2019-05-09 | W | 37.96 (Mar-19 shareholding); ~98.5 of a 38.4% stake by May-19 disclosures | Aditya Birla Finance sold 21.4 lakh pledged shares (about 2%) between 30-Apr and 3-May; rating downgrades; trustee invoked 3.64% in Jun-19 | -27.9 | -78.3 | -90.8 | -75.0 pts | No | REPORTED |
| 14 | Fortis Healthcare (FORTIS) | 2018-02-15 | W | ~98 (33.8% of total shares pledged vs 34.43% promoter stake; computed) | Supreme Court allowed lenders to sell; banks invoked; promoter stake 34.43% to 0.77% by Mar-18 | -2.2 | -0.2 | -9.1 | -13.8 pts | No | REPORTED |
| 15 | Dish TV (DISHTV) | 2020-05-29 | W | 93.46 (Mar-20) | YES Bank invoked 44.53 crore pledged shares (24.19%), disclosed late on a Friday | +101.2 | +174.1 | +274.1 | +213.0 pts | Yes (rebound from COVID low; Nifty +61% in same 12m) | REPORTED |
| 16 | Gensol Engineering (GENSOL) | 2025-03-03 | D | 81.7 (Dec-24); 95.1 by Mar-25 | Ratings cut to default; creditors invoked pledges; promoter stake 62.65% to 26.68% by Apr-25; later SEBI order and insolvency | -70.5 | -89.2 | -95.5 | n/a | No | REPORTED |
| 17 | DHFL (low-pledge control) (DHFL) | 2019-06-04 | N | 17.25 (of a 39.21% stake, Jun-19) | Missed NCD interest due 4-Jun; CP rated D on 5-Jun; stock -16% on 6-Jun and -11% on 7-Jun | ~-35 (approx) | ~-72 (approx; ~4 months) | not found | n/a | No | UNSURE |
| 18 | Jain Irrigation (JISLJALEQS) | 2019-06-19 | W | 48.41 (of a 28.65% stake, Jun-19); 14.47 in Dec-17 | Rating downgrade; pledge worries; exit from F&O segment; -28% on the day | -32.9 | -41.1 | -76.4 | -60.8 pts | No | CONFIRMED |
| 19 | Cox & Kings (COX&KINGS) | 2019-07-26 | - | 69 (Jun-19); 63 in Mar-19 | YES Bank invoked 18.55% after a group-firm loan default; commercial paper default and downgrades earlier in July | not found | not found | not found | n/a | not found | CONFIRMED |
| 20 | Emami (EMAMILTD) | 2019-06-24 | D | 47.68 (Mar-19; basis unclear); ~89-90 by Mar-20 | Large block deals amid rising pledge; 4.5-year low | +10.4 | +14.5 | -24.3 | n/a | No at 12m (above base at 1m and 3m) | UNSURE |
| 21 | Adani Ports & SEZ (ADANIPORTS) | 2023-01-24 | W | 17.31 (Dec-22) | Hindenburg short-seller report; group then prepaid share-backed loans (pledge 4.66% by Mar-23) | -25.3 | -14.6 | +48.8 | +28.9 pts | Yes | REPORTED |
| 22 | Adani Power (ADANIPOWER) | 2023-01-24 | W | 25.01 (Dec-22) | Hindenburg short-seller report | -43.6 | -27.6 | +87.9 | +67.9 pts | Yes | REPORTED |
| 23 | Adani Enterprises (ADANIENT) | 2023-01-24 | W | 2.66 (Dec-22) | Hindenburg short-seller report; FPO withdrawn | -50.2 | -47.8 | -15.6 | -35.6 pts | No | REPORTED |
| 24 | Adani Green Energy (ADANIGREEN) | 2023-01-24 | W | 4.36 (Dec-22) | Hindenburg short-seller report | -68.2 | -53.6 | -20.5 | -40.4 pts | No | REPORTED |
| 25 | Adani Transmission (now Adani Energy Solutions) (ADANIENSOL) | 2023-01-24 | W | 6.62 (Dec-22) | Hindenburg short-seller report | -66.4 | -63.7 | -61.6 | -81.6 pts | No | REPORTED |
| 26 | IndusInd Bank (INDUSINDBK) | 2025-03-10 | W | 50.9 (Dec-24 and Mar-25) | Derivative-accounting discrepancy (~2.35% of net worth) disclosed after close; -27% next day; not a pledge event (control with high pledge) | -27.2 | -12.2 | -2.0 | -10.4 pts | No (near: -2%) | REPORTED |
| 27 | Vedanta (counterexample) (VEDL) | 2020-12-29 | W | ~99.9 of a ~55% promoter stake encumbered through bond covenants; company said no pledge | Promoter raised $1.4 bn with covenants barring sale or security on its Vedanta shares; disclosed as encumbrance | +1.7 | +39.3 | +112.3 | +88.7 pts | Yes | REPORTED |
| 28 | Wockhardt (counterexample) (WOCKPHARMA) | 2023-05-08 | D | 65.46 (Mar-23); 69.08 (Jun-23) | Among the biggest promoter pledge increases in Q4 FY23 (Kotak via Business Standard) | +0.9 | +51.0 | +219.7 | n/a | Yes | REPORTED |
| 29 | Ola Electric (Dec-2025) (OLAELEC) | 2025-12-16 | D | 3.93% of equity (17.3 crore shares); roughly 13-14% of founder holding (UNSURE) | Founder sold about 2.6 crore shares to repay a Rs 260 crore share-backed loan and release all pledges; -7.7% that day | -0.4 | -35.0 | n/a (-14.3 at 27-Nov-2026) | n/a | No (as of 27-Nov-2026) | REPORTED |
| 30 | Ola Electric (Oct-2026) (OLAELEC) | 2026-10-04 | W | 0 (no encumbrance before) | Founder pledged 20 crore shares (4.32% of equity; 16.3% of his holding) against NCDs of a promoter entity to fund his part of a Rs 1,000 crore rights issue | -10.5 | n/a (too recent) | n/a (too recent) | -13.3 pts (1m) | n/a (too recent) | CONFIRMED |
| 31 | Vishnu Prakash R Punglia (VPRPL) | 2026-06-03 | - | not found (repeated margin-shortfall pledges Jan-Apr 2026) | Lender invoked 34.09 lakh pledged shares (2.73% of equity) | not found | not found | not found | n/a | not found | REPORTED |
| ctrl | Adani Total Gas (control, 0% pledge) (ATGL) | 2023-01-24 | W | 0 (Dec-22) | Same Hindenburg shock | -75.2 | -76.6 | -74.7 | -94.7 pts | No | REPORTED |

Notes on specific rows:

- **McLeod Russel (13):** the lender began selling on 30-Apr-2019, so the weekly base (Rs 46.1, week ending 3-May) already includes part of the crash. The stock was Rs 76.50 on 26-Apr (Telegraph); from that level the 12-month fall would be about -94%. (REPORTED)
- **CG Power (9):** the stock rose 6% the day after YES Bank invoked, then fell 51% over 3 months and 79% over 12 months; accounting irregularities were disclosed in Aug-2019. An invocation that removes an overhang can look bullish for days. (CONFIRMED)
- **Jain Irrigation (18):** after the -28% day, the stock bounced 72% in two sessions on management clarifications, then ended the year 76% lower. (REPORTED, Business Standard)
- **Yes Bank (8):** +12% at 1 month, then -73% at 12 months; the window includes the March-2020 reconstruction. (computed; reconstruction detail UNSURE, background)
- **Dish TV (15):** the base is a COVID-crash low and the Nifty rose 61% in the same year. Do not read this as "invocation is bullish". (CONFIRMED, computed)
- **Vedanta (27):** filings show about 99.9% of the promoter stake as "encumbered", but the company said no pledge was created; the bond terms bar the promoter from selling or creating security on the shares. Encumbrance data mixes very different risks. (REPORTED; conflict noted)
- **IndusInd (26):** not a pledge-triggered event; it is included as a high-pledge (50.9%) stock hit by an unrelated shock. The promoter's pledge did not turn into forced selling in this window (no invocation found). (REPORTED)
- **Ola Electric (29, 30):** the founder cleared all pledges in Dec-2025 by selling shares, then pledged a larger block (20 crore vs 17.3 crore shares) in Sep/Oct-2026. The second event is too recent for 3m/12m. (CONFIRMED)

### 2B. Summary statistics (method W only, computed)

| Group | n | Median event week | Median 1m | Median 3m | Median 12m | Median 12m vs Nifty | Lower than base at 12m | Bought at end of event week, lost money by 12m | Median worst level within 52 weeks |
|---|---|---|---|---|---|---|---|---|---|
| Pledge-led crises (cases 1, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18) | 13 | -22.6% | -28.2% | -50.8% | **-76.4%** | -68.6 pts | 12 of 13 | 12 of 13 (median -68%) | -86.2% |
| All crises with weekly data (adds Adani 21-25 and IndusInd 26) | 19 | -22.9% | -32.9% | -47.8% | -61.6% | -60.8 pts | 16 of 19 | 13 of 19 (median -48%) | -75.4% |

### 2C. Cuts across all 31 events (mixed methods, descriptive only)

| Cut | Events | With 12m data | Median 12m | Lower at 12m | At or below -50% at 12m |
|---|---|---|---|---|---|
| Pledge at or above 50% of promoter holding before the event (cases 1-5, 7-10, 14-16, 19, 26-28) | 16 | 14 | about -43% | 11 of 14 | 7 of 14 |
| Pledge below 50% (cases 12, 17, 18, 20-25, 29, 30) | 11 | 8 | about -22% | 6 of 8 | 3 of 8 |
| Lenders invoked or sold at the event (cases 1, 3-6, 8-10, 12-16, 19, 31) | 15 | 12 | about -76% | 11 of 12 | 10 of 12 |
| Pledge plus credit downgrade, default or insolvency (cases 4-6, 12, 13, 16, 18) | 7 | 7 | about -92% | 7 of 7 | 7 of 7 |

Left out of the two level cuts: Jet Airways (11, pledge figures conflict), McLeod Russel (13, 37.96% at the Mar-19 filing but about 98% by the event), RCom (6) and VPRPL (31), which have no pledge figure. They still count in the invoked and credit-stress cuts where they qualify. (computed)

### 2D. The Adani natural experiment (same shock, different pledge levels)

| Company | Pledge (Dec-22) | 1m | 12m |
|---|---|---|---|
| Adani Total Gas | 0% | -75.2% | -74.7% |
| Adani Enterprises | 2.66% | -50.2% | -15.6% |
| Adani Green | 4.36% | -68.2% | -20.5% |
| Adani Transmission | 6.62% | -66.4% | -61.6% |
| Adani Ports | 17.31% | -25.3% | +48.8% |
| Adani Power | 25.01% | -43.6% | +87.9% |

Higher-pledge names fell less here (correlation between pledge and 1m move +0.74; +0.92 at 12m). Six stocks is far too few for anything causal. The narrower point holds: in a group-wide credibility shock, pledge level does not rank the damage; valuation, free float and cash flow did more work. The group also prepaid share-backed loans quickly (Adani Ports' pledge fell to 4.66% by Mar-2023), which removed the forced-selling channel. (CONFIRMED, computed; interpretation mine)

### 2E. Patterns worth coding (and their limits)

What tended to precede the disasters:
1. **A rising pledge, not just a high one.** Eveready 49.8% to 88.5% in a quarter; Zee 59% to over 90% in a year; Gensol 81.7% to 95.1%; Jain 14.5% to 48.4% in 18 months; Cox & Kings 63% to 69%; Emami toward 90% before its 2020 low.
2. **An invocation or lender sale.** 11 of 12 invoked cases were lower a year later.
3. **Credit stress at company or group level.** ADAG, Essel, Future, Williamson Magor, Cox & Kings, Gensol, DHFL, Jain.
4. **Group contagion.** Lender sales hit every listed group company in the same week (ADAG: RCap, RPower, RInfra, RCom; Williamson Magor: Eveready, McLeod; Essel: Zee, Dish TV).
5. **Thin floats and lower circuits** stretched the fall over weeks (Cox & Kings, Gensol, Coffee Day).
6. **The first bounce was unreliable** (Yes Bank +12% at 1m; Jain +72% in two days; CG Power +6% on the invocation day; Emami and Zee's second event above base at 3m). All were sharply lower at 12m.

What tended to precede recovery or a mild outcome:
- A strong new holder took the stake (YES Bank in Dish TV; the Burman family in Eveready after 2019, REPORTED).
- Valuable assets attracted a buyer (Fortis).
- Cash-generating businesses whose promoters could prepay (Adani Ports and Power) or long-tenor sponsor structures (Vedanta).

Limits: hand-picked cases, overlapping macro shocks, and several of the worst outcomes lack price data.

---

## 3. Promoter selling vs promoter buying

### 3A. Evidence

| # | Source | Sample / period | Measure | Result | Numbers | Label | Link |
|---|---|---|---|---|---|---|---|
| S1 | Krishnan and Rangan, NSE-IGIDR working paper (2014-15) | 1,398 NSE firms, Mar-2008 to Mar-2014; 22,035 insider buy-days and about 9,926 sell-days; "insider" includes promoters | Market-adjusted returns after trades | Prices drift down after insider sells, more so with time; buys roughly flat. Insiders trade against the trend (buy after falls, sell after rises). Promoters not split out | After sells: -0.48% (1m), -1.39% (3m), -4.22% (6m), -7.32% (12m). After buys: -0.20%, -0.48%, -0.82%, -0.90%. Buy-minus-sell spread at 12m 8.22 pts (t=10.16, likely overstated by clustering) | REPORTED | https://nsearchives.nseindia.com/research/content/NSE-IGIDR-WP4-14-15.pdf |
| S2 | Brochet, Lee and Srinivasan, NSE working paper (Dec-2016, preliminary) | 2006-2014, about 19,000 firm-years | Net insider buying vs next-year return | Net insider buying predicts next-year returns but not next-year earnings; authors read it as trading on "fads". Strongest in mid caps, not significant in large caps | Coefficient 0.073 on next-year return | REPORTED | https://nsearchives.nseindia.com/research/content/1516_BS3.pdf |
| S3 | M. Anil Kumar, NITK PhD thesis (2018) | All BSE insider disclosures, Apr-2007 to Mar-2015 | Four-factor abnormal returns | Insider purchase portfolios earn positive and sale portfolios negative abnormal returns; outsiders copying them do not earn abnormal returns | not found in accessible text | REPORTED | https://idr.nitk.ac.in/handle/123456789/14150 |
| S4 | Ranganathan and Singh, NSE-IGIDR (2015-16) | Block trades in Indian family firms, 2005-2015 | Short-window CAR by type of blockholder | Insider (promoter) block purchases linked to positive short-term returns; a promoter block sale in Infosys (Mar-2016) cut the price 3% | not found | REPORTED | https://nsearchives.nseindia.com/research/content/NSE-IGIDR_CG_RPaper_2015-16_WP4.pdf |
| S5 | Business Standard with Ambit Capital (Dec-2015) | BSE 500 since 2014; Ambit back-test over 9 quarters | Change in promoter stake | Stake raisers did much better; Ambit says selling has little information and buying works less well in bear markets | 136 raisers about +40% (1 yr); 243 cutters about +18%; Sensex about +23%; Ambit buying strategy 67% success rate | REPORTED | https://www.business-standard.com/article/markets/stocks-with-hiked-promoter-stakes-beat-market-115120301090_1.html |
| S6 | Trendlyne (Jan-2023) | 13 Nifty 500 stocks with the largest 2-year promoter stake increases | Return vs Nifty 50 | 7 rose and 6 beat the index: close to a coin flip | as stated | REPORTED | https://trendlyne.com/posts/3917327/chart-of-the-week-stocks-that-saw-promoters-raise-their-stake-did-they-beat-the-index |
| S7 | Upstox (Jul-2024) | 29 open-market promoter buys over Rs 1 crore and 41 sells, Mar to Jun-2024 | Return vs Nifty 500 | About 55% of buys outperformed; about 66% of sells underperformed (short window) | 16 of 29; 27 of 41 | REPORTED | https://upstox.com/news/upstox-originals/investing/analysing-the-impact-of-promoter-activity-on-stock-prices/article-95521 |
| S8 | Kotak Institutional Equities (via Angel One, Jul-2025) | 10 largest promoter stake cuts, Mar-2021 to Mar-2025 | Return since 2021 | Mostly up: IRB Infra about 4x (promoter 58.6% to 30.4%), PG Electroplast +2,190%, Kalpataru +158%, Home First +126%, ZF CV +97%, Indus Towers +36%, Syngene +33%; Sterling & Wilson flat; Aavas -14%; Whirlpool -56% | as stated | REPORTED | https://www.angelone.in/news/share-market/promoter-stake-sale-pg-electroplast-indus-towers-among-10-biggest-stake-sales-since-2021 |
| S9 | Carnelian Asset Management (via Financial Express, Jul-2025) | Promoter sales over 10 years | Later returns | 70% of firms with promoter sales had positive returns; 15% compounded above 30% a year | as stated | REPORTED | https://www.magzter.com/nb/stories/newspaper/Financial-Express-Pune/PROMOTER-SALES-IMPACT-ON-SHARE-PRICE-MOSTLY-POSITIVE |
| S10 | Business Standard (Jan-2015) | 12 government OFS deals, 2012-2014 | Return since OFS vs Sensex | 10 of 12 underperformed | as stated | REPORTED | https://www.business-standard.com/article/markets/10-out-of-12-ofs-stocks-underperform-the-markets-115012900344_1.html |
| S11 | JM Financial (via Business Standard, Dec-2025); Prime (Nov-2026) | Market-wide promoter activity | Holdings trend | Heavy promoter selling in 2024-25 (private promoter holding at an 8-year low of 40.58% in Jun-2025), then buying of about $4 bn in the Jan-Apr 2026 correction; private promoter holding 41.93% by Sep-2026 | as stated | REPORTED | https://www.business-standard.com/markets/news/jm-financial-flags-broad-based-promoter-selling-thin-buying-in-q2fy26-125121200100_1.html ; https://www.newkerala.com/news/a/private-promoters-raise-stake-listed-firms-3-year-high-954.htm |

### 3B. Recent promoter sales and the reaction

| Date | Company | Seller and size | Reaction | Label | Link |
|---|---|---|---|---|---|
| 19-Feb-2019 | Emami | Promoters sold 10% to cut pledge-backed debt | +13% to Rs 407.5 | REPORTED | https://www.business-standard.com/amp/article/markets/emami-stock-rises-15-after-promoters-sell-10-stake-to-pare-debt-119022000003_1.html |
| 21-May-2025 | KPR Mill | Promoters, up to 3.2% by block | about -6% | REPORTED | https://www.angelone.in/news/share-market/kpr-mill-share-price-fell-6-amid-reports-stating-stake-sale-by-promoters-via-block-deal |
| 27-May-2025 | Sagility India | PE promoter OFS of up to about 15% | -5% lower circuit | REPORTED | https://www.angelone.in/news/sagility-india-ofs-promoter-to-divest-over-15-percent-stake-to-non-retail-investors |
| 17-Jun-2025 | Vishal Mega Mart | PE-backed promoter, about 20% | -8% in early trade | REPORTED | https://groww.in/blog/vishal-mega-mart-shares-tumbles-8-percent-after-10488-crore-block-deal |
| 25-Sep-2025 | Polycab India | Promoter family, about Rs 1,740 crore | -1.96% close | REPORTED | https://www.business-standard.com/amp/companies/news/polycab-promoters-others-sell-shares-worth-1-740-cr-via-block-deals-125092501436_1.html |
| 27-Nov-2025 | Whirlpool of India | Promoter Whirlpool Mauritius sold 11.23% (BSE bulk data; about Rs 1,489 crore); floor reportedly about 14% below market | -11.5% close on NSE (Rs 1,062.30) | CONFIRMED | https://upstox.com/news/market-news/stocks/whirlpool-india-bulk-deal-promoter-entity-whirlpool-mauritius-sells-11-23-stake-for-1-489-crore-shares-in-focus/article-185365 ; https://www.businesstoday.in/markets/stocks/story/block-deal-whirlpool-shares-tumble-13-amid-high-turnover-key-details-503902-2025-11-27 |
| 2/3-Dec-2025 | Bank of Maharashtra | Government OFS of 6% at floor Rs 54 (minimum public shareholding) | -0.1% close on day 1 | CONFIRMED | https://www.business-standard.com/amp/markets/news/bank-of-maharashtra-ofs-subscribed-3x-bajaj-finance-sells-2-stake-in-bhfl-125120201370_1.html |
| 16-Dec-2025 | Ola Electric | Founder, to repay a pledge-backed loan | -7.7% close | REPORTED | https://www.businesstoday.in/markets/stocks/story/bhavish-aggarwal-sells-262-crore-equity-shares-in-ola-electric-details-here-506925-2025-12-16 |
| 9-Jun-2026 | Ajanta Pharma | Ravi Agrawal Trust, 2.76% (about Rs 1,024 crore); mutual funds bought | about +2% next day | REPORTED | https://www.angelone.in/news/stocks/ajanta-pharma-and-emcure-pharmaceuticals-share-price-gain-after-kotak-mahindra-mutual-fund-buys-stakes |
| 23-Jun-2026 | Vedanta | Promoter Twin Star Holdings, 6.5 crore shares (about 1.7-1.8%), floor Rs 291 (about 4.9% below prior close); MSCI exclusion the day before | -7.5% to -9% intraday | CONFIRMED | https://www.businesstoday.in/markets/stocks/story/block-deals-bulk-deals-vedanta-delhivery-among-key-transactions-affected-the-stocks-538827-2026-06-24 ; https://upstox.com/news/market-news/stocks/vedanta-shares-slump-7-after-block-deal-here-s-what-is-known-so-far/article-195799/ ; https://www.niftytrader.in/markets/?p=27967 |
| 26-Aug-2026 | Welspun Corp | Promoter-group entity 2.27% plus CEO, Rs 1,433 crore at Rs 2,275.30, after a 43% one-month rally | Day one reported as -6% by some outlets and +3.6% by another; next day +6% to a 52-week high as Capital Group and Aberdeen were revealed as buyers | Day one UNSURE (conflict); next day CONFIRMED | https://www.businesstoday.in/markets/stocks/story/welspun-corp-shares-fall-as-ceo-vipul-shah-among-likely-sellers-in-rs-1433-crore-block-deals-551360-2026-08-26 ; https://insights.dsij.in/dsijarticledetail/promoter-group-sells-60-lakh-shares-this-multibagger-pipe-stock-gains-358-check-details-59235 ; https://www.outlookbusiness.com/corporate/capital-group-aberdeen-others-buy-24-stake-in-welspun-corp-for-1433-cr-stock-hits-52-wk-high |

### 3C. Rules of thumb (with the numbers behind them)

1. **Average effect of selling is small and slow:** about -4% (6m) to -7% (12m) vs the market after insider sells in 2008-2014, vs about -1% after buys (S1). One sale is not a crash signal.
2. **Day one usually costs 2-12%** for large blocks and OFS, roughly tracking the discount and size (Polycab -2%, KPR -6%, Vedanta -8%, Whirlpool -11.5%). Government MPS sales barely moved Bank of Maharashtra.
3. **Buying is a better signal than selling** in several datasets (S2, S3, S5, S7), but weaker in bear markets and close to a coin flip in one small sample (S6).
4. **Why matters more than how much.** Mandated OFS, PE or sponsor exits, and placements to long-only funds carry little information. Selling to repay pledge-backed loans (Ola Dec-2025), selling while the pledge is rising, or repeated selling by the controlling family carry more. A sale that clears a pledge can even be read positively (Emami +13% in Feb-2019).
5. **Measure selling by promoter share count, not promoter %.** QIPs and ESOPs cut promoter % with no sale (Navin Fluorine Jul-2025, Sansera Oct-2024, Bank of Maharashtra Oct-2024).

---

## 4. Free data sources (exact page names)

| What you need | Site | Exact page name | URL | Update frequency | Notes | Label |
|---|---|---|---|---|---|---|
| Quarterly promoter % and pledged/encumbered shares | NSE | Companies Listing > Corporate Filings > **Shareholding Patterns** | https://www.nseindia.com/companies-listing/corporate-filings-shareholding-pattern | Quarterly (21 days after quarter-end per NSE compliance calendar; one NSE page shows 30 days) | Official source; shows encumbered shares by promoter entity | CONFIRMED (page) / UNSURE (deadline) |
| Same | BSE | Corporates > **Shareholding Patterns** | https://www.bseindia.com/corporates/Sharehold_Searchnew.aspx | Quarterly | | CONFIRMED |
| All-company pledge snapshot | NSE | Corporate Filings > **Pledged Data** | https://www.nseindia.com/companies-listing/corporate-filings-pledged-data | Column 7 daily from NSDL/CDSL; other columns quarterly or on promoter disclosure | Promoter holding, encumbered shares, depository pledges, % pledged | CONFIRMED |
| All-company pledge snapshot | BSE | **Promoter Pledge Holding** (Corporates > Pledge), with CSV download | https://www.bseindia.com/corporates/Pledge_new.aspx | Columns 2-5 quarterly (LODR Reg 31); column 6 on promoter disclosure (SAST Reg 31); column 7 daily from NSDL/CDSL (includes non-promoters) | Best single page for a daily screen | CONFIRMED |
| Pledge creation, release, invocation events | NSE | **Regulations 31(1) and 31(2): SEBI (SAST) Regulations, 2011 - Disclosure of encumbered shares** (plus the event-based view) | https://www.nseindia.com/companies-listing/corporate-filings-regulation-31 ; https://www.nseindia.com/companies-listing/corporate-filings-regulation-31-event | Event-based (within 7 working days) | Shows type of event, date, shares, reason, lender | CONFIRMED |
| Pledge events | BSE | **Disclosures - SAST (Pledge)** | https://www.bseindia.com/corporates/sastpledge.aspx | Event-based | | CONFIRMED |
| Depository-driven pledge events | BSE | **Pledge- System Driven Disclosure** | https://www.bseindia.com/corporates/Regulation_31.aspx | Event-based | System-driven disclosures under SEBI's Mar-2022 automation circular (REPORTED) | CONFIRMED (page) |
| Reasons for encumbrance (50%/20% cases) | BSE | Corporate Filings menu > **Reasons for Encumbrance** | via BSE Corporates menu | Event-based | Filed only when SEBI thresholds are crossed | CONFIRMED (menu item) |
| Substantial acquisitions / disposals | NSE | **Regulation 29(1) and 29(2) & Regulation 31(1) and 31(2) - SEBI (SAST)**; **Regulation 29 (Promoter)** | https://www.nseindia.com/companies-listing/corporate-filings-regulation-29 ; https://www.nseindia.com/companies-listing/corporate-filings-regulation-29-promoters | Event-based | Crossings of 5% and 2% steps | CONFIRMED |
| Depository-driven SAST | BSE | **SAST - System Driven Disclosure** | https://www.bseindia.com/corporates/Regulation_29.aspx | Event-based | | CONFIRMED |
| Promoter / insider trades | NSE | Corporate Filings > **Insider Trading** (SEBI PIT Regulations 2015, Reg 7(2)) | https://www.nseindia.com/companies-listing/corporate-filings-insider-trading | Event-based (within 2 trading days) | Buys, sells, pledges by promoters and directors with dates and prices | CONFIRMED |
| Promoter / insider trades | BSE | **Insider Trading 2015** | https://www.bseindia.com/corporates/xbrldetails.aspx | Event-based | | CONFIRMED |
| Bulk and block deals | NSE | **Bulk and Block Deals** report; **Block Deals** | https://www.nseindia.com/report-detail/display-bulk-and-block-deals ; https://www.nseindia.com/market-data/block-deals | Daily | Who sold, who bought, price | CONFIRMED |
| Bulk deals | BSE | **Bulk Deals** | https://www.bseindia.com/markets/EGR/EGRbulk_deals.aspx | Daily | | REPORTED |
| Page map | SEBI | **Corporate Filings** curation page | https://www.sebi.gov.in/curation/corporate_filings.html | Static | Lists the exchange paths | CONFIRMED |
| Free aggregator | Trendlyne | Stock > **Shareholding** (pledge row by quarter); **Insider Trading & SAST** tab; screens **High promoter stock pledges** and **Highest increase in pledges by promoters** | https://trendlyne.com/fundamentals/screen/15321/high-promoter-stock-pledges ; https://trendlyne.com/fundamentals/screen/15322/highest-increase-in-pledges-by-promoters | Quarterly plus events | Convenient; check against the exchange | REPORTED |
| Free aggregator | Screener.in | Company page > **Shareholding Pattern** | e.g. https://www.screener.in/company/AJANTPHARM/consolidated/ | Quarterly | Promoter % per quarter; pledge not shown by default | REPORTED |
| Market-wide context | Prime Database / media | Quarterly pledge round-ups | e.g. https://www.niftytrader.in/markets/?p=33235 | Quarterly | | REPORTED |

Data traps:
- **Encumbrance is wider than pledge.** It includes liens and non-disposal undertakings (R9). Vedanta (99.9% "encumbered", company says no pledge) and Jet Airways (NDU plus pledge) show why sources disagree. (CONFIRMED)
- **Always note the denominator.** % of promoter holding (P) vs % of total equity (E = P x promoter stake). SEBI uses both. (CONFIRMED)
- **Holdco pledges** (shares of the promoter's holding company pledged, rather than the listed shares) may not appear as a pledge on the listed company. (UNSURE)
- **Aggregators lag** the exchange by days to weeks and may misclassify NDUs. (REPORTED)

Tip for coding: pull BSE "Promoter Pledge Holding" CSV or NSE "Pledged Data" daily for levels; poll the NSE Reg 31 feed for events; use quarterly shareholding for trend rules; use the PIT and bulk/block feeds for selling and buying.

---

## 5. Your holdings (shareholding to 30-Sep-2026; events to late Nov-2026)

P = pledge as % of promoter holding. E = pledged shares as % of total equity (computed as P x promoter %).

| Symbol | P (Sep-26) | E | Promoter %, last 8 quarters (Dec-24 to Sep-26) | Change | Promoter selling 2025-26 | Label |
|---|---|---|---|---|---|---|
| **AJANTPHARM** | **20.65%** (22.53% in Jun-26; 11.17% in Dec-24) | ~13.1% | 66.26, 66.26, 66.26, 66.25, 66.25, 66.25, 63.49, 63.47 | -2.79 pts | **Yes.** Ravi Agrawal Trust sold 34.5 lakh shares (2.76%) on 9-Jun-2026 (about Rs 1,024 crore), trust stake 13.00% to 10.24% | Trend CONFIRMED (Screener + Trendlyne); pledge REPORTED; sale CONFIRMED (two outlets) |
| KARURVYSYA | 4.65% (3.85% in Jun-26) | ~0.09% | 2.13, 2.11, 2.10, 2.10, 2.07, 2.07, 2.07, 1.95 | -0.18 pts | Small market sales by promoter-group individuals in Jul-Sep 2026 (e.g. R Nageswari on 29-Jul and 26-Aug-2026) | REPORTED |
| MAHABANK | 0% (promoter is the Government of India) | 0% | 79.60 (x4), then 73.60 (x4); was 86.46 in Sep-24 before a Rs 3,500 crore QIP | -6.00 pts | **Yes.** Government OFS of 6% (5% + 1% green shoe) on 2-3 Dec 2025 at floor Rs 54, about Rs 2,492 crore, to meet minimum public shareholding | CONFIRMED |
| NAVINFLUOR | 0% (1.06-1.08% through Dec-25; 3.15% in Jun-24) | 0% | 28.43, 28.43, 28.01, 27.11, 27.11, 27.10, 27.08, 27.07 | -1.36 pts | **2025 only, small.** Chairman Vishad Mafatlal sold 2.1 lakh shares on 14-May-2025 (about Rs 90 crore, "personal reasons"; about 0.42% of equity, matching the Jun-25 drop). The Sep-25 drop is QIP dilution (16,02,564 new shares at Rs 4,680, allotted 11-Jul-2025). None found in 2026 | CONFIRMED |
| SANSERA | 0% | 0% | 30.33, 30.35, 30.34, 30.24, 30.17, 30.10, 29.21, 29.03 | -1.30 pts | **Small.** Promoter share count fell from 18.78m (Dec-25) to 18.12m (Sep-26), about 1% of equity, via individual promoter disposals and gifts (e.g. Devappa Devaraj, Apr and Aug-2026); no block deal found. The Dec-24 level reflects the Oct-2024 Rs 1,200 crore QIP (34.7% to about 30.3%) | REPORTED |
| SHYAMMETL | 0% | 0% | 74.59 in all 8 quarters | 0.00 | None found (last promoter sales Sep-2023) | REPORTED |
| WELCORP | 0% | 0% | 50.00, 50.00, 49.84, 49.77, 49.73, 49.73, 49.73, 47.46 | -2.54 pts | **Yes.** Welspun Investments & Commercials sold 60 lakh shares (2.27%) by block on 26-Aug-2026 at Rs 2,275.30 (about Rs 1,365 crore), cutting its own stake to 0.29%; CEO sold 3 lakh shares in the same deal | CONFIRMED |

### Ajanta Pharma in detail (the one material pledge)

- **Path of P:** 11.17% (Dec-24), 12.61% (Mar-25), 14.12% (Jun-25), 15.28% (Sep-25), 17.29% (Dec-25), 17.94% (Mar-26), 22.53% (Jun-26), 20.65% (Sep-26). Six straight quarterly rises, then one fall. (REPORTED, Trendlyne)
- **Who pledged (Sep-26):** Aayush Agrawal Trust 1,21,02,386 shares (85.75% of that trust's holding); Ravi Agrawal Trust 14,73,390 (11.52%); Gabs Investments 27,70,000 (22.00%); Aayush M Agrawal 30,000 (100%). Total 1,63,75,776 shares, about 13.1% of equity. (REPORTED, Trendlyne; total consistent with E computed)
- **Stated reasons in 2026 Reg 31 filings:** mostly "new loan" or "loan increase" (lenders named include Motilal Oswal Financial Services, RBL Bank, Aditya Birla Capital), several create-and-release pairs, and releases for "excess pledge". A 30,000-share pledge filed on 16-Oct-2026 was attributed to a **"top-up call" resulting from a fall in the share price**, and a Nov-2026 filing again cited a new loan and a top-up call. (REPORTED: Investywise, Whalesbook, HDFC Securities, ScanX)
- **Jun-2026 cluster:** the Aayush Agrawal Trust pledged 28.55 lakh shares (2.29% of equity) on 2-Jun and 11.11 lakh shares to RBL Bank on 10-Jun, while the Ravi Agrawal Trust sold 2.76% on 9-Jun. (REPORTED)
- **Thresholds:** Ajanta is below SEBI's reason-disclosure lines (P under 50%, E under 20%). (computed)
- **Purpose of the underlying loans** (what the money funds): not found.

---

## 6. Codeable risk rules (8)

### Definitions (per stock, recomputed daily)

- `P` = promoter encumbered shares / promoter shares (%). `S` = promoter holding as % of total shares. `E = P * S / 100`.
- `dP_q` = change in P vs the previous quarter (points). `dP_4q` = P now minus P four quarters ago.
- `INV90` = any Reg 31 "invocation" disclosure, or lender sale of pledged promoter shares, in the last 90 days.
- `TOPUP90` = any pledge creation in the last 90 days whose reason mentions top-up, margin, shortfall or MTM.
- `DD20` = % fall from the 20-trading-day high close. `DD52` = % fall from the 52-week high close.
- `CREDIT` = rating of the company, a promoter holdco, or NCDs secured by these shares cut below investment grade or to D, or any default, in the last 180 days.
- `GROUP_HIT` = any listed company of the same promoter group triggered R1 or R5 in the last 2 quarters.
- `SELL12` = promoter secondary sales in the last 12 months as % of equity, measured from promoter share count (excludes QIP/ESOP dilution and government MPS OFS).
- `BENIGN` = government promoter, or promoter stake under 5%, or encumbrance disclosed as a sponsor/NDU covenant with no top-up or invocation in 12 months.
- `BUYq` = promoter open-market buying this quarter as % of equity (excludes preferential issues and warrants).

Tiers: **RED** = exit review, no averaging down. **AMBER** = no new buys, cap position size, weekly monitoring. **WATCH** = information only, monthly monitoring.

| Rule | Condition (codeable) | Tier | Evidence | Known weakness |
|---|---|---|---|---|
| **R1 Invocation** | `INV90` | RED for 90 days | Invoked cases: 11 of 12 lower at 12m, median about -76% (Section 2C). Pledge-led weekly sample: buying after the event week lost money in 12 of 13 (median -68%). Mechanism: RBI 50% LTV and 7-day top-up (R1, R2); CRISIL: 90% of pledge debt lets lenders sell within 30 days | Dish TV rallied after YES Bank took 24% (from a crash low); CG Power rose 6% on the day; Fortis fell only 9% |
| **R2 High level** | `P >= 50 or E >= 20` | AMBER; RED if `dP_q > 0` for 2 straight quarters | SEBI's own alarm lines (R8); India Ratings: 38 of 58 BSE 500 firms over 50% pledged were in default or at elevated refinancing risk in Mar-2020 (R12); BS 2014: three-quarters of firms over 60% pledged underperformed (B2); cases at or above 50%: median about -43% at 12m, 11 of 14 lower | False positives: Vedanta, Wockhardt, sponsor-held firms; misses: the Adani group, DHFL, Jain (48%), Eveready (49.8%) |
| **R3 Rising fast** | `dP_q >= 10` or `dP_4q >= 8` or a new pledge of 10% or more from zero | AMBER (WATCH if `P < 15`) | Eveready +38.7 pts in a quarter then -60% (B3); Suzlon +33.5 pts and -43% (B6); Gensol 81.7% to 95.1%; Jain 14% to 48%; the reverse: 11 of 12 big pledge cutters rallied (B6) | Rights-issue or expansion funding can be benign (Ola Oct-2026, ISB A5); Wockhardt rose 220% while pledge rose |
| **R4 Margin pressure** | `TOPUP90` or (`E >= 5` and `DD20 >= 25`) or (`P >= 20` and `DD52 >= 30`) | AMBER; RED if a top-up filing and a price trigger occur together | Under RBI's rule an NBFC loan must stay at or below 50% LTV, with shortfalls made good in 7 working days (R1, R2). A loan started at 37.5% LTV hits the cap after a 25% fall; one at 35% after a 30% fall (computed). CRISIL: most pledge debt lets lenders sell within 30 days (R11). Ventura: material de-rating above about 5% of equity (B1); IIT Kharagpur: deeper drawdowns with pledge intensity (A4) | Broad crashes (Mar-2020) trigger many names at once; needs daily prices |
| **R5 Credit stress** | `P >= 20` and `CREDIT` | RED, for every listed group company | Pledge plus downgrade/default cases: 7 of 7 lower at 12m, median about -92% (Section 2C): ADAG, Eveready, McLeod, Gensol, Jain; DHFL and Cox & Kings collapsed too | Ratings lag; DHFL fell hard with only 17% pledged, so credit stress matters even without a pledge |
| **R6 Promoter selling** | `SELL12 >= 2` | WATCH; AMBER if `dP_q > 0` in 2 of the last 4 quarters, or the sale is stated as loan or pledge repayment, or `SELL12 >= 5` by the controlling family | Insider sells -7.3% vs market over 12m vs -0.9% for buys (S1); BS/Ambit 18% vs 40% (S5); Upstox 66% of sells underperformed (S7) | Most big 2021-25 sell-downs still rose (S8, S9); Ambit finds little information in selling alone |
| **R7 Group contagion** | `GROUP_HIT` | AMBER for all listed group companies for 2 quarters | ADAG (four stocks hit in the same days), Essel (Zee, Dish TV), Williamson Magor (Eveready, McLeod), Future group, Adani (all nine fell, including 0%-pledge Adani Total Gas) | Group mapping has to be maintained by hand |
| **R8 Softeners** | If `BENIGN`: cap R2, R3 and R6 at WATCH. If `BUYq >= 0.5` and no R1/R5: lower R2, R3, R6 by one tier | Modifier | Government promoters do not pledge (Bank of Maharashtra); tiny promoter stakes make pledges immaterial (Karur Vysya E about 0.09%); sponsor/NDU structures behaved differently (Vedanta; B8); promoter buying predicts better returns (S2, S5) | Sponsor structures can still turn into forced sales if the sponsor is stressed; never let buying cancel R1, R4-RED or R5 |

### Reference implementation (pseudo-code)

```python
ORDER = {"NONE": 0, "WATCH": 1, "AMBER": 2, "RED": 3}

def worst(a, b):
    return a if ORDER[a] >= ORDER[b] else b

def pledge_flags(s):
    """s: dict with P, P_prev, P_prev2, P_4q_ago, S, dd20, dd52, inv90, topup90, credit,
    group_hit, sell12, pledge_up_2of4, sale_for_loan, family_sell12, benign, buy_q"""
    E = s["P"] * s["S"] / 100.0
    dP, dP1 = s["P"] - s["P_prev"], s["P_prev"] - s["P_prev2"]
    dP4 = s["P"] - s["P_4q_ago"]
    flags = {}
    if s["inv90"]:
        flags["R1"] = "RED"
    if s["P"] >= 50 or E >= 20:
        flags["R2"] = "RED" if (dP > 0 and dP1 > 0) else "AMBER"
    if dP >= 10 or dP4 >= 8 or (s["P_prev"] == 0 and s["P"] >= 10):
        flags["R3"] = "WATCH" if s["P"] < 15 else "AMBER"
    price_trigger = (E >= 5 and s["dd20"] >= 25) or (s["P"] >= 20 and s["dd52"] >= 30)
    if s["topup90"] or price_trigger:
        flags["R4"] = "RED" if (s["topup90"] and price_trigger) else "AMBER"
    if s["P"] >= 20 and s["credit"]:
        flags["R5"] = "RED"
    if s["sell12"] >= 2:
        amber = s["pledge_up_2of4"] or s["sale_for_loan"] or s["family_sell12"] >= 5
        flags["R6"] = "AMBER" if amber else "WATCH"
    if s["group_hit"]:
        flags["R7"] = "AMBER"
    # R8 softeners (never touch R1, R4-RED, R5)
    soft = ("R2", "R3", "R6")
    if s["benign"]:
        for r in soft:
            if r in flags:
                flags[r] = "WATCH"
    if s["buy_q"] >= 0.5 and "R1" not in flags and "R5" not in flags:
        step = {"RED": "AMBER", "AMBER": "WATCH", "WATCH": "WATCH"}
        for r in soft:
            if r in flags:
                flags[r] = step[flags[r]]
    overall = "NONE"
    for v in flags.values():
        overall = worst(overall, v)
    return round(E, 2), flags, overall
```

### How the rules would have done on the 31 cases (in-sample, descriptive)

- R1 would have fired on 15 events at or right after the trigger; 11 of the 12 with 12-month data ended lower (median about -76%). The exception was Dish TV.
- R2 (level alone) would have flagged 16 events before the trigger; 11 of 14 with data ended lower, but the three biggest winners (Dish TV, Wockhardt, Vedanta) were also in this group. It missed the Adani group, DHFL, Jain and Eveready.
- R3 needs quarterly pledge history that I did not collect for most cases. Where known, the rise came partly before the trigger (Jain: 14.5% in Dec-17 to 48.4% in Jun-19) and partly after it (Eveready: 49.8% to 88.5% in the quarter of the crash, so quarterly data would have flagged it late). R3 does flag the Ola Oct-2026 pledge (16.3% of the founder's holding from zero), too early to judge.
- R5 caught the worst outcomes (7 of 7 lower, median about -92%).
- No rule would have flagged Adani Total Gas or Adani Enterprises (low pledge) before the Hindenburg report. Pledge rules are one risk channel, not a full risk model.
- These results are in-sample on hand-picked cases. Before real use, backtest on the full NSE 500 universe, 2015-2026, to measure false positives (for example Apollo Hospitals, JSW Steel and Asian Paints carried pledges in the Nifty 50 in 2024-25).

### Rule outputs for your seven holdings (mechanical, not advice)

| Symbol | P | E | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | Net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AJANTPHARM | 20.65 | ~13.1 | none found | no (below 50 / 20) | not at Sep-26 (dP_4q +5.4); was triggered at Jun-26 (dP_4q +8.4) | **AMBER** (top-up-call pledge filed 16-Oct-2026; price leg not computed here) | none found | **AMBER** (2.76% sale; P rose in 3 of the last 4 quarters) | none | n/a | **AMBER: closest to escalation.** An invocation, a credit event, or a 25% fall within 20 trading days would move it to RED |
| KARURVYSYA | 4.65 | ~0.09 | none | no | no | no | none | no (tiny) | none | BENIGN (promoter stake under 5%) | NONE |
| MAHABANK | 0 | 0 | none | no | no | no | none | excluded (government MPS OFS) | none | BENIGN (government) | NONE |
| NAVINFLUOR | 0 | 0 | none | no | no | no | none | no (0.42% sale in May-2025) | none | n/a | NONE |
| SANSERA | 0 | 0 | none | no | no | no | none | no (about 1% in 12 months, below 2) | none | n/a | NONE (watch share count) |
| SHYAMMETL | 0 | 0 | none | no | no | no | none | no | none | n/a | NONE |
| WELCORP | 0 | 0 | none | no | no | no | none | **WATCH** (2.27% block; zero pledge) | none | n/a | WATCH |

---

## 7. CSV blocks

### cases.csv

```csv
company,symbol,event_date,pledge_before_pct,trigger,move_1m_pct,move_3m_pct,move_12m_pct,recovered,label,source
Zee Entertainment,ZEEL,2019-01-25,59.4,Essel group debt stress and a media report; lenders sold pledged shares; stock fell 26-27% on the day,-2.0,-8.6,-36.0,No,REPORTED,https://www.business-standard.com/article/markets/zee-entertainment-surges-52-from-january-low-119021400512_1.html ; https://www.bloombergquint.com/amp/bq-blue-exclusive/how-zee-entertainments-37-plunge-played-out
Zee Entertainment (2nd event),ZEEL,2019-10-07,64.0,"Disclosure that over 90% of promoter stake was encumbered; intraday -14%, closed +6% on a repayment plan",20.6,13.0,-13.0,No at 12m (above base at 1m and 3m),REPORTED,https://www.bloombergquint.com/business/zee-entertainment-reveals-that-90-of-promoter-stake-is-pledged
Reliance Capital,RELCAPITAL,2019-02-04,74.55,L&T Finance and Edelweiss sold pledged ADAG shares after RCom insolvency filing; 4-day fall reported as -25.3% (Business Today) and -38.6% (Reuters),not found,not found,not found,not found,UNSURE,https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html ; https://www.deccanherald.com/business/reliance-says-pledged-share-717367.html
Reliance Power,RPOWER,2019-02-04,82.84,ADAG pledge invocations; lenders sold about 21 crore shares,-53.2,-75.6,-93.6,No,REPORTED,https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html
Reliance Infrastructure,RELINFRA,2019-02-04,83.59,ADAG pledge invocations; lenders sold about 75 lakh shares,-53.1,-58.9,-92.2,No,REPORTED,https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html
Reliance Communications,RCOM,2019-02-04,not found,Insolvency filing (1-Feb) plus lender sales of pledged shares; promoter stake 53.08% to 22% by Mar-19,-43.1,-83.2,-94.0,No,REPORTED,https://www.business-standard.com/article/markets/adag-shares-under-pressure-reliance-capital-plunges-14-in-two-days-119041800320_1.html
Coffee Day Enterprises,COFFEEDAY,2019-07-30,75.7,Founder reported missing; promoter debt and pledge stress; 20% lower circuits,-59.0,-85.0,-89.3,No,REPORTED,https://www.business-standard.com/article/markets/with-founder-siddhartha-missing-cafe-coffee-day-may-get-sold-to-pe-firms-119073000400_1.html ; https://businesstoday.in/markets/company-stock/cafe-coffee-day-shares-slump-20-to-hit-all-time-low-after-founder-vg-siddhartha-goes-missing/story/368982.html
Yes Bank,YESBANK,2019-10-01,100,Trustee for lenders sold 10 crore pledged promoter shares (3.92%); stock fell about 23% on the day,12.3,-1.5,-72.6,No,REPORTED,https://www.business-standard.com/amp/article/finance/rana-kapoor-s-family-stake-in-yes-bank-slumps-to-1-6-stock-falls-23-119100200056_1.html ; https://www.bloombergquint.com/business/yes-bank-says-stock-slump-triggered-by-pledge-share-sale
CG Power,CGPOWER,2019-05-07,100,YES Bank invoked 8.005 crore pledged shares (12.79%) after an Avantha group borrower default; stock rose 6% next day; accounting irregularities disclosed Aug-19,-3.9,-50.8,-78.5,No,CONFIRMED,https://nsearchives.nseindia.com/corporate/YESBANK_07052019132400_IntimationRegulation30Acquisitionofshares_038.pdf ; https://www.business-standard.com/amp/article/news-cm/cg-power-soars-after-yes-bank-acquires-shares-119050800640_1.html ; https://business-standard.com/article/markets/cg-power-kwality-promoters-pledge-100-holding-in-december-quarter-119022100400_1.html
Future Retail,FRETAIL,2020-03-24,57.77,Debenture trustee invoked about 8% of equity pledged by a promoter holdco; COVID crash in the same weeks,-28.2,-0.3,-50.1,No,UNSURE,https://www.bloombergquint.com/amp/business/how-kishore-biyanis-debt-profile-changed ; https://www.business-standard.com/amp/article/companies/future-group-shareholders-stare-at-possible-wipeout-of-investments-122042400555_1.html
Jet Airways,JETAIRWAYS,2019-04-17,not found (reports conflict),Operations suspended,-41.8,-81.5,-93.4,No,UNSURE,https://www.business-standard.com/article/pti-stories/in-one-year-of-suspending-operations-jet-airways-shares-plummet-88-pc-120041601710_1.html ; https://trendlyne.com/equity/insider-trading-sast/all/JETAIRWAYS/670/jet-airways-india-ltd
Eveready Industries,EVEREADY,2019-04-22,49.8,Disclosure that lenders sold invoked Williamson Magor shares (-12% in 3 days); rating downgrade on 30-Apr (-20% that day),-57.7,-60.5,-64.1,No,REPORTED,https://business-standard.com/amp/article/markets/eveready-industries-hits-four-year-low-down-12-in-three-days-119042400469_1.html ; https://www.business-standard.com/article/markets/eveready-industries-plunges-13-on-credit-ratings-downgrade-119043000155_1.html ; https://www.business-standard.com/amp/article/companies/companies-with-high-promoter-share-pledging-punished-by-the-bourses-119081401850_1.html
McLeod Russel,MCLEODRUSS,2019-05-09,37.96,Aditya Birla Finance sold 21.4 lakh pledged shares (about 2%) between 30-Apr and 3-May; rating downgrades; trustee invoked 3.64% in Jun-19,-27.9,-78.3,-90.8,No,REPORTED,https://www.business-standard.com/amp/article/companies/promoter-stake-in-mcleod-russel-dips-as-abfl-sells-pledged-shares-119050901204_1.html ; https://obeta.ttef.in/business/khaitan-grip-on-mcleod-slips/cid/1690251 ; https://trendlyne.com/equity/share-holding/852/MCLEODRUSS/31-03-2019/mcleod-russel-india-ltd
Fortis Healthcare,FORTIS,2018-02-15,98.2,Supreme Court allowed lenders to sell; banks invoked; promoter stake 34.43% to 0.77% by Mar-18,-2.2,-0.2,-9.1,No,REPORTED,https://www.business-standard.com/amp/article/companies/foreign-investors-own-over-45-in-fortis-healthcare-118041800045_1.html ; https://www.gulf-times.com/story/581945/top-indian-court-lets-lenders-sell-singhs-pledged-shares-in-fortis/amp
Dish TV,DISHTV,2020-05-29,93.46,"YES Bank invoked 44.53 crore pledged shares (24.19%), disclosed late on a Friday",101.2,174.1,274.1,Yes (rebound from COVID low; Nifty +61% in same 12m),REPORTED,https://www.business-standard.com/amp/article/companies/yes-bank-acquires-24-19-stake-in-dish-tv-through-pledged-shares-120053100023_1.html ; https://telecomtalk.info/?p=275081
Gensol Engineering,GENSOL,2025-03-03,81.7,Ratings cut to default; creditors invoked pledges; promoter stake 62.65% to 26.68% by Apr-25; later SEBI order and insolvency,-70.5,-89.2,-95.5,No,REPORTED,https://www.magzter.com/en/stories/newspaper/Mint-Mumbai/GENSOL-PROMOTERS-LOSE-MORE-THAN-HALF-OF-THEIR-OWNERSHIP ; https://www.outlookbusiness.com/news/gensol-promoters-hold-slips-as-57-stake-wiped-out-amid-financial-turmoil
DHFL (low-pledge control),DHFL,2019-06-04,17.25,Missed NCD interest due 4-Jun; CP rated D on 5-Jun; stock -16% on 6-Jun and -11% on 7-Jun,~-35 (approx),~-72 (approx; ~4 months),not found,No,UNSURE,https://www.business-standard.com/article/pti-stories/dhfl-shares-tank-nearly-16-as-icra-crisil-downgrade-ratings-119060600853_1.html ; https://www.business-standard.com/article/news-ians/dhfl-stocks-continue-to-fall-down-11-119060701055_1.html
Jain Irrigation,JISLJALEQS,2019-06-19,48.41,Rating downgrade; pledge worries; exit from F&O segment; -28% on the day,-32.9,-41.1,-76.4,No,CONFIRMED,https://www.businesstoday.in/markets/company-stock/story/jain-irrigation-systems-share-price-falls-on-debt-rating-downgrade-204991-2019-06-19 ; https://trendlyne.com/equity/share-holding/682/JISLJALEQS/30-06-2019/jain-irrigation-systems-ltd
Cox & Kings,COX&KINGS,2019-07-26,69,YES Bank invoked 18.55% after a group-firm loan default; commercial paper default and downgrades earlier in July,not found,not found,not found,not found,CONFIRMED,https://business-standard.com/article/companies/yes-bank-acquires-18-55-stake-in-cox-kings-now-2nd-largest-shareholder-119072601565_1.html ; https://www.business-standard.com/amp/article/companies/promoter-stake-in-cox-kings-down-to-39-over-payments-default-119072301599_1.html
Emami,EMAMILTD,2019-06-24,47.68,Large block deals amid rising pledge; 4.5-year low,10.4,14.5,-24.3,No at 12m (above base at 1m and 3m),UNSURE,https://www.business-standard.com/article/markets/emami-hits-lowest-level-since-august-2014-after-huge-block-deals-119062400191_1.html ; https://trendlyne.com/equity/share-holding/374/EMAMILTD/31-03-2020/emami-ltd/
Adani Ports & SEZ,ADANIPORTS,2023-01-24,17.31,Hindenburg short-seller report; group then prepaid share-backed loans (pledge 4.66% by Mar-23),-25.3,-14.6,48.8,Yes,REPORTED,https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27 ; https://www.businesstoday.in/markets/company-stock/story/adani-enterprises-adani-ports-adani-green-adani-transmission-4-adani-group-cos-saw-reduction-in-pledged-shares-in-q4-377052-2023-04-12
Adani Power,ADANIPOWER,2023-01-24,25.01,Hindenburg short-seller report,-43.6,-27.6,87.9,Yes,REPORTED,https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
Adani Enterprises,ADANIENT,2023-01-24,2.66,Hindenburg short-seller report; FPO withdrawn,-50.2,-47.8,-15.6,No,REPORTED,https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
Adani Green Energy,ADANIGREEN,2023-01-24,4.36,Hindenburg short-seller report,-68.2,-53.6,-20.5,No,REPORTED,https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
Adani Transmission (now Adani Energy Solutions),ADANIENSOL,2023-01-24,6.62,Hindenburg short-seller report,-66.4,-63.7,-61.6,No,REPORTED,https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
IndusInd Bank,INDUSINDBK,2025-03-10,50.9,Derivative-accounting discrepancy (~2.35% of net worth) disclosed after close; -27% next day; not a pledge event (control with high pledge),-27.2,-12.2,-2.0,No (near: -2%),REPORTED,https://www.business-standard.com/markets/news/raise-fold-and-repeat-promoters-play-a-tense-q4-hand-shows-data-125051800399_1.html ; https://www.outlookmoney.com/amp/story/invest/indusind-bank-share-price-crashes-25-per-cent-after-discrepancies-found-in-the-lenders-derivatives-portfolio
Vedanta (counterexample),VEDL,2020-12-29,99.9 (encumbered),Promoter raised $1.4 bn with covenants barring sale or security on its Vedanta shares; disclosed as encumbrance,1.7,39.3,112.3,Yes,REPORTED,https://www.bloombergquint.com/business/vedanta-promoters-pledge-their-entire-stake-to-raise-funds ; https://business-standard.com/article/companies/vedanta-says-no-pledge-on-shares-terms-bar-promoters-from-share-sale-120123000931_1.html
Wockhardt (counterexample),WOCKPHARMA,2023-05-08,65.46,Among the biggest promoter pledge increases in Q4 FY23 (Kotak via Business Standard),0.9,51.0,219.7,Yes,REPORTED,https://business-standard.com/markets/news/outstanding-promoter-pledging-dips-during-march-quarter-shows-report-123050800620_1.html
Ola Electric (Dec-2025),OLAELEC,2025-12-16,~13-14 (3.93% of equity),Founder sold about 2.6 crore shares to repay a Rs 260 crore share-backed loan and release all pledges; -7.7% that day,-0.4,-35.0,n/a (-14.3 at 27-Nov-2026),No (as of 27-Nov-2026),REPORTED,https://www.business-standard.com/amp/companies/news/bhavish-aggarwal-monetises-ola-electric-stake-releases-260-crore-pledges-125121601113_1.html ; https://www.businesstoday.in/markets/stocks/story/bhavish-aggarwal-sells-262-crore-equity-shares-in-ola-electric-details-here-506925-2025-12-16
Ola Electric (Oct-2026),OLAELEC,2026-10-04,0,"Founder pledged 20 crore shares (4.32% of equity; 16.3% of his holding) against NCDs of a promoter entity to fund his part of a Rs 1,000 crore rights issue",-10.5,n/a (too recent),n/a (too recent),n/a (too recent),CONFIRMED,https://choiceindia.com/news/ola-electric-promoter-bhavish-aggarwal-pledges-20-crore-shares ; https://yourstory.com/2026/10/bhavish-aggarwal-pledges-stake-back-ola-electrics-rs-1000-cr-rights-issue ; https://www.kotakneo.com/news/stocks/bhavish-aggarwal-pledges-4-32-stake-ola-electric-rs-1000-crore-rights-issue/
Vishnu Prakash R Punglia,VPRPL,2026-06-03,not found,Lender invoked 34.09 lakh pledged shares (2.73% of equity),not found,not found,not found,not found,REPORTED,https://www.whalesbook.com/corporate-news/English/bankingfinance/Vishnu-Prakash-R-Punglia-Promoter-Pledge-Invoked-Stake-Drops-to-583percent/6a2cf7c7b6609c8f9dcdedd9 ; https://scanx.trade/stock-market-news/companies/vishnu-prakash-r-punglia-limited-promoter-anil-punglia-creates-additional-share-encumbrance-in-march-2026/36190523
```

Price sources for all computed moves: Yahoo Finance history pages, e.g. https://finance.yahoo.com/quote/RPOWER.NS/history/ (method in Section 0). The Adani Total Gas control row (0% pledge; 1m -75.2, 3m -76.6, 12m -74.7) is kept out of the CSV because it is not a pledge case.

### holdings_check.csv

```csv
symbol,pledge_pct_latest,promoter_pct_8q_trend,promoter_selling_2025_26,label,source
AJANTPHARM,20.65,66.26>66.26>66.26>66.25>66.25>66.25>63.49>63.47 (Dec-24 to Sep-26; -2.79pp),"Yes: Ravi Agrawal Trust sold 34.5 lakh sh (2.76%) on 2026-06-09 (~Rs 1,024 cr). Pledge rose from 11.17 (Dec-24) to 22.53 (Jun-26) then 20.65 (Sep-26); 2026 pledge filings cite new loans and one top-up call after a price fall (Oct-26)",REPORTED,https://trendlyne.com/equity/share-holding/49/AJANTPHARM/latest/ajanta-pharma-ltd/ ; https://www.screener.in/company/AJANTPHARM/consolidated/ ; https://scanx.trade/stock-market-news/companies/ajanta-pharma-promoter-sells-2-76-stake-via-open-market/42546168 ; https://www.investywise.com/?p=121460
KARURVYSYA,4.65,2.13>2.11>2.10>2.10>2.07>2.07>2.07>1.95 (Dec-24 to Sep-26; -0.18pp),Small: market sales by promoter-group individuals in Jul-Sep 2026 (e.g. R Nageswari on 29-Jul and 26-Aug-2026); pledge is on a 1.95% promoter stake (~0.09% of equity),REPORTED,https://trendlyne.com/equity/share-holding/721/KARURVYSYA/latest/karur-vysya-bank-ltd ; https://nsearchives.nseindia.com/corporate/ixbrl/IT_539_20260827_195048801_WEB.html
MAHABANK,0.00,79.60>79.60>79.60>79.60>73.60>73.60>73.60>73.60 (Dec-24 to Sep-26; -6.00pp),"Yes: Government of India OFS of 6% on 2025-12-02/03 at floor Rs 54 (~Rs 2,492 cr) to meet minimum public shareholding",CONFIRMED,https://www.business-standard.com/finance/news/bank-of-maharashtra-ofs-oversubscribed-govt-mops-up-2-492-crore-125120301166_1.html ; https://www.screener.in/company/MAHABANK/
NAVINFLUOR,0.00,28.43>28.43>28.01>27.11>27.11>27.10>27.08>27.07 (Dec-24 to Sep-26; -1.36pp),"Yes in 2025 only: Vishad Mafatlal sold 2.1 lakh sh on 2025-05-14 (~Rs 90 cr). Sep-25 drop is QIP dilution (16,02,564 new shares at Rs 4,680, allotted 2025-07-11). None found in 2026",CONFIRMED,https://nsearchives.nseindia.com/corporate/NAVINFLUOR_16052025010847_IntimationunderReg30signed.pdf ; https://nsearchives.nseindia.com/corporate/NAVINFLUOR_11072025214707_Project_Emerald-Draft_Stock_Exchange_Intimations_signed.pdf ; https://trendlyne.com/equity/share-holding/914/NAVINFLUOR/latest/navin-fluorine-international-ltd/
SANSERA,0.00,30.33>30.35>30.34>30.24>30.17>30.10>29.21>29.03 (Dec-24 to Sep-26; -1.30pp),"Small: promoter share count fell from 18.78m (Dec-25) to 18.12m (Sep-26), about 1% of equity, via individual promoter disposals and gifts; no block deal found. Dec-24 drop was QIP dilution",REPORTED,https://trendlyne.com/equity/share-holding/658068/SANSERA/latest/sansera-engineering-ltd ; https://trendlyne.com/equity/insider-trading-sast/all/SANSERA/658068/sansera-engineering-ltd ; https://www.indiainfoline.com/news/companies/sansera-engineering-launches-qip-worth-1200-crore
SHYAMMETL,0.00,74.59 flat for all 8 quarters (0.00pp),None found,REPORTED,https://trendlyne.com/equity/share-holding/546490/SHYAMMETL/latest/shyam-metalics-and-energy-ltd/ ; https://www.screener.in/company/SHYAMMETL/consolidated/
WELCORP,0.00,50.00>50.00>49.84>49.77>49.73>49.73>49.73>47.46 (Dec-24 to Sep-26; -2.54pp),"Yes: Welspun Investments & Commercials sold 60 lakh sh (2.27%) by block on 2026-08-26 at Rs 2,275.30 (~Rs 1,365 cr); CEO sold 3 lakh sh in the same deal",CONFIRMED,https://www.outlookbusiness.com/corporate/capital-group-aberdeen-others-buy-24-stake-in-welspun-corp-for-1433-cr-stock-hits-52-wk-high ; https://scanx.trade/stock-market-news/companies/welspun-corp-promoter-group-sells-2-27-stake-block-deal/49348339 ; https://trendlyne.com/equity/share-holding/1514/WELCORP/latest/welspun-corp-ltd
```

---

## 8. Gaps, conflicts and things I could not verify

- **No price series** for Reliance Capital, Cox & Kings and VPRPL; DHFL moves are approximations from news prices.
- **Conflicts:** Reliance Capital's 4-day fall (-25.3% vs -38.6%); Jet Airways' pledge level; Future Retail's Mar-2020 pledge (57% vs 80.29%); Vedanta "pledge" vs covenant-type encumbrance; Welspun Corp's day-one reaction.
- **Effect sizes not found** for Chauhan et al. (2021), Kalia (2024), the ISB white paper and the Ranganathan-Singh block-trade paper (paywalled or not in accessible text).
- **2015-2017 cases** (Amtek Auto, IVRCL, Educomp era) were not built, so the case list starts in 2018.
- **Ajanta Pharma:** the end use of the pledge-backed loans was not found; Nov-2026 filings show further pledge creation and release, so the Dec-26 quarter figure may differ.
- **Karur Vysya and Sansera:** sales are small and come from individual promoter-group members; exact totals per quarter were not reconciled to share counts for Karur Vysya.
- **Shareholding deadline:** NSE pages show both 21 and 30 days after quarter-end for LODR Reg 31 filings.
- **No full-universe backtest** of R1-R8 was run.

---

## 9. Sources

Case sources (also in cases.csv):

- Case 1 Zee Entertainment: https://www.business-standard.com/article/markets/zee-entertainment-surges-52-from-january-low-119021400512_1.html ; https://www.bloombergquint.com/amp/bq-blue-exclusive/how-zee-entertainments-37-plunge-played-out
- Case 2 Zee Entertainment (2nd event): https://www.bloombergquint.com/business/zee-entertainment-reveals-that-90-of-promoter-stake-is-pledged
- Case 3 Reliance Capital: https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html ; https://www.deccanherald.com/business/reliance-says-pledged-share-717367.html
- Case 4 Reliance Power: https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html
- Case 5 Reliance Infrastructure: https://www.businesstoday.in/markets/company-stock/lenders-sell-anil-ambani-reliance-adag-group-stocks-worth-rs-552-17-crore-after-rcom-files-for-bankruptcy/story/318398.html
- Case 6 Reliance Communications: https://www.business-standard.com/article/markets/adag-shares-under-pressure-reliance-capital-plunges-14-in-two-days-119041800320_1.html
- Case 7 Coffee Day Enterprises: https://www.business-standard.com/article/markets/with-founder-siddhartha-missing-cafe-coffee-day-may-get-sold-to-pe-firms-119073000400_1.html ; https://businesstoday.in/markets/company-stock/cafe-coffee-day-shares-slump-20-to-hit-all-time-low-after-founder-vg-siddhartha-goes-missing/story/368982.html
- Case 8 Yes Bank: https://www.business-standard.com/amp/article/finance/rana-kapoor-s-family-stake-in-yes-bank-slumps-to-1-6-stock-falls-23-119100200056_1.html ; https://www.bloombergquint.com/business/yes-bank-says-stock-slump-triggered-by-pledge-share-sale
- Case 9 CG Power: https://nsearchives.nseindia.com/corporate/YESBANK_07052019132400_IntimationRegulation30Acquisitionofshares_038.pdf ; https://www.business-standard.com/amp/article/news-cm/cg-power-soars-after-yes-bank-acquires-shares-119050800640_1.html ; https://business-standard.com/article/markets/cg-power-kwality-promoters-pledge-100-holding-in-december-quarter-119022100400_1.html
- Case 10 Future Retail: https://www.bloombergquint.com/amp/business/how-kishore-biyanis-debt-profile-changed ; https://www.business-standard.com/amp/article/companies/future-group-shareholders-stare-at-possible-wipeout-of-investments-122042400555_1.html
- Case 11 Jet Airways: https://www.business-standard.com/article/pti-stories/in-one-year-of-suspending-operations-jet-airways-shares-plummet-88-pc-120041601710_1.html ; https://trendlyne.com/equity/insider-trading-sast/all/JETAIRWAYS/670/jet-airways-india-ltd
- Case 12 Eveready Industries: https://business-standard.com/amp/article/markets/eveready-industries-hits-four-year-low-down-12-in-three-days-119042400469_1.html ; https://www.business-standard.com/article/markets/eveready-industries-plunges-13-on-credit-ratings-downgrade-119043000155_1.html ; https://www.business-standard.com/amp/article/companies/companies-with-high-promoter-share-pledging-punished-by-the-bourses-119081401850_1.html
- Case 13 McLeod Russel: https://www.business-standard.com/amp/article/companies/promoter-stake-in-mcleod-russel-dips-as-abfl-sells-pledged-shares-119050901204_1.html ; https://obeta.ttef.in/business/khaitan-grip-on-mcleod-slips/cid/1690251 ; https://trendlyne.com/equity/share-holding/852/MCLEODRUSS/31-03-2019/mcleod-russel-india-ltd
- Case 14 Fortis Healthcare: https://www.business-standard.com/amp/article/companies/foreign-investors-own-over-45-in-fortis-healthcare-118041800045_1.html ; https://www.gulf-times.com/story/581945/top-indian-court-lets-lenders-sell-singhs-pledged-shares-in-fortis/amp
- Case 15 Dish TV: https://www.business-standard.com/amp/article/companies/yes-bank-acquires-24-19-stake-in-dish-tv-through-pledged-shares-120053100023_1.html ; https://telecomtalk.info/?p=275081
- Case 16 Gensol Engineering: https://www.magzter.com/en/stories/newspaper/Mint-Mumbai/GENSOL-PROMOTERS-LOSE-MORE-THAN-HALF-OF-THEIR-OWNERSHIP ; https://www.outlookbusiness.com/news/gensol-promoters-hold-slips-as-57-stake-wiped-out-amid-financial-turmoil
- Case 17 DHFL (low-pledge control): https://www.business-standard.com/article/pti-stories/dhfl-shares-tank-nearly-16-as-icra-crisil-downgrade-ratings-119060600853_1.html ; https://www.business-standard.com/article/news-ians/dhfl-stocks-continue-to-fall-down-11-119060701055_1.html
- Case 18 Jain Irrigation: https://www.businesstoday.in/markets/company-stock/story/jain-irrigation-systems-share-price-falls-on-debt-rating-downgrade-204991-2019-06-19 ; https://trendlyne.com/equity/share-holding/682/JISLJALEQS/30-06-2019/jain-irrigation-systems-ltd
- Case 19 Cox & Kings: https://business-standard.com/article/companies/yes-bank-acquires-18-55-stake-in-cox-kings-now-2nd-largest-shareholder-119072601565_1.html ; https://www.business-standard.com/amp/article/companies/promoter-stake-in-cox-kings-down-to-39-over-payments-default-119072301599_1.html
- Case 20 Emami: https://www.business-standard.com/article/markets/emami-hits-lowest-level-since-august-2014-after-huge-block-deals-119062400191_1.html ; https://trendlyne.com/equity/share-holding/374/EMAMILTD/31-03-2020/emami-ltd/
- Case 21 Adani Ports & SEZ: https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27 ; https://www.businesstoday.in/markets/company-stock/story/adani-enterprises-adani-ports-adani-green-adani-transmission-4-adani-group-cos-saw-reduction-in-pledged-shares-in-q4-377052-2023-04-12
- Case 22 Adani Power: https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
- Case 23 Adani Enterprises: https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
- Case 24 Adani Green Energy: https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
- Case 25 Adani Transmission (now Adani Energy Solutions): https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27
- Case 26 IndusInd Bank: https://www.business-standard.com/markets/news/raise-fold-and-repeat-promoters-play-a-tense-q4-hand-shows-data-125051800399_1.html ; https://www.outlookmoney.com/amp/story/invest/indusind-bank-share-price-crashes-25-per-cent-after-discrepancies-found-in-the-lenders-derivatives-portfolio
- Case 27 Vedanta (counterexample): https://www.bloombergquint.com/business/vedanta-promoters-pledge-their-entire-stake-to-raise-funds ; https://business-standard.com/article/companies/vedanta-says-no-pledge-on-shares-terms-bar-promoters-from-share-sale-120123000931_1.html
- Case 28 Wockhardt (counterexample): https://business-standard.com/markets/news/outstanding-promoter-pledging-dips-during-march-quarter-shows-report-123050800620_1.html
- Case 29 Ola Electric (Dec-2025): https://www.business-standard.com/amp/companies/news/bhavish-aggarwal-monetises-ola-electric-stake-releases-260-crore-pledges-125121601113_1.html ; https://www.businesstoday.in/markets/stocks/story/bhavish-aggarwal-sells-262-crore-equity-shares-in-ola-electric-details-here-506925-2025-12-16
- Case 30 Ola Electric (Oct-2026): https://choiceindia.com/news/ola-electric-promoter-bhavish-aggarwal-pledges-20-crore-shares ; https://yourstory.com/2026/10/bhavish-aggarwal-pledges-stake-back-ola-electrics-rs-1000-cr-rights-issue ; https://www.kotakneo.com/news/stocks/bhavish-aggarwal-pledges-4-32-stake-ola-electric-rs-1000-crore-rights-issue/
- Case 31 Vishnu Prakash R Punglia: https://www.whalesbook.com/corporate-news/English/bankingfinance/Vishnu-Prakash-R-Punglia-Promoter-Pledge-Invoked-Stake-Drops-to-583percent/6a2cf7c7b6609c8f9dcdedd9 ; https://scanx.trade/stock-market-news/companies/vishnu-prakash-r-punglia-limited-promoter-anil-punglia-creates-additional-share-encumbrance-in-march-2026/36190523
- Control Adani Total Gas: https://www.businesstoday.in/markets/company-stock/story/adani-group-pledged-shares-how-promoter-pledge-looks-like-in-9-adani-companies-367865-2023-01-27

Evidence, regulation and data sources are linked in the tables of Sections 1, 3, 4 and 5. Price data: Yahoo Finance history pages for each NSE ticker and the Nifty 50 (^NSEI), accessed Nov-2026.
