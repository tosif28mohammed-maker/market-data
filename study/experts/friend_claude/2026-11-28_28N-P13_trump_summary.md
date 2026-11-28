# Trump's statements vs. what actually happened, and how markets moved (Jan 2025 – 27 Nov 2026)

File: `trump_statements_log_2025_2026.csv`, 102 rows (37 from 2025, 65 from 2026). Each row has a date and a link.

## How the numbers were built
- **Nifty**: NIFTYBEES ETF daily closes. Every row has this.
- **Gold (INR)**: GOLDBEES ETF. Every row has this. It is priced in rupees, so the rupee's moves are mixed in.
- **Gold (USD)**: GLD. Only from 12 Feb 2026, the only period the data source covered.
- **S&P 500**: SPY closes from 12 Feb 2026. For 16 big days in 2025 I used S&P closes recalled from memory, and these are labelled in the `sp500_source` column. **Check them before relying on them.** They also lean towards the big, well-known days.
- **Brent**: Only 24 rows. 16 use moves quoted in sources or recalled; 8 use USO (a WTI proxy) for Dec 2025 – Feb 2026. No daily Brent series was available for the full period.
- **Next trading day**: If the statement came before the US close, the US move is that day's close. If it came after the close or on a weekend, the US move is the next day. Nifty and GOLDBEES always use the next Indian session. The 5-day move is from the base close to 5 sessions later.
- **Quotes**: Rows marked `[paraphrase]` are not verbatim, because the source didn't give the exact words.

## 1) How many threats were carried out, and how fast
There were 48 threats or deadlines. 45 have a clear outcome (2 are pending, 1 is unclear).

| | Fully carried out | Partly | Not carried out |
|---|---|---|---|
| All | 11 (24%) | 11 (24%) | **23 (51%)** |
| 2025 | 5 (29%) | 7 (41%) | 5 (29%) |
| 2026 | 6 (21%) | 4 (14%) | **18 (64%)** |

- **Hormuz threats**: 10 of 12 were not carried out. Every dated ultimatum (21 Mar, 5 Apr, 7 Apr) was extended or cancelled.
- **Tariffs**: Most were carried out partly (7 of 14). They usually went ahead in a smaller form, after exemptions or deals.
- **Speed**: When a threat was carried out (fully or partly), the median gap was 3 days (2025: 8 days; 2026: 0 days). Most 2026 "Y" rows are actions announced as they happened, such as strikes or EOs.
- **What worked**: Threats issued through a legal instrument (an EO or USTR notice) were usually carried out. Threats made only on Truth Social mostly weren't.

## 2) Which statement types moved oil and gold most
- **Oil**: De-escalation statements (ceasefire, strait reopening, halting strikes) moved Brent the most. Brent fell in all 5 measured cases, by 9.6% on average: 23 Jun 2025 −6.1%, 7 Apr 2026 −15.9%, 17 Apr −10%, 14 Jun −4.5%, 26 Jul −11.3%.
- **Oil threats**: Threats moved oil by about ±4.2% on average, but the direction was mixed (net about −0.2%). Escalation pushed oil up only when an action came with it (7 Jul Kharg strike +5.6%; 5 Nov +3.9%).
- **Gold**: Reversals and deadlines had the largest average moves: about 1.8–1.9% in INR and 1.8% in USD (2026). Tariff threats gave gold a steady drift upward: GOLDBEES rose 1.8% on average over 5 days in 2025 and 2.2% in 2026.

## 3) Did markets learn to ignore him (2025 vs 2026)?
Each figure below is the average move on a statement day divided by the average move on any day that year.

| | 2025 | 2026 |
|---|---|---|
| Nifty, all statements | 1.03× | 1.39× |
| Nifty, threats and deadlines | 0.86× | 1.42× |
| GOLDBEES, threats and deadlines | 0.75× | 1.29× |

- **Tariffs: yes, they learned.** On tariff threat days in 2025, the S&P averaged −1.9% (recalled days, so likely overstated). In 2026 it averaged +0.1% (SPY, n=4). Nifty's average move fell from 0.50% to 0.41%.
- **Iran and oil: no.** On 2026 Iran/Hormuz threat days, Nifty averaged a 1.08% move, about 1.6 times a normal day. That makes sense for India, which imports most of its oil.
- **Within 2026, partly.** Nifty's average move on Iran threat days fell from 1.61% (Mar–Apr) to 0.70% (May–Jun) and 0.79% (Jul–Nov).

## 4) TACO: is there evidence, with numbers?
**Yes.**
- **How often**: Half of all threats (51%) were not carried out, and 64% in 2026.
- **How fast he backs down**: I identified 14 clear cases of a threat followed by a climbdown. The median gap was 2 days (range 0–28). Examples: Colombia (same day), Liberation Day (7 days), EU 50% (2 days), Greenland (4 days), the Hormuz 48-hour deadline (2 days), the Russian-oil tariff waiver (28 days).
- **Market pattern**: On climbdown days, the S&P rose 11 times out of 13 and Nifty 12 out of 16. Threat days were negative 21 of 36 times for the S&P and 29 of 48 for Nifty.
- **The payoff shrank over time**:
  - 2025: threat days averaged −2.1% for the S&P, and reversal days +4.4% (driven by the 9 Apr +9.5% day).
  - 2026: threat days averaged +0.2%, and reversal days +0.8%.

## 5) Five testable rules
1. **Hormuz ultimatums get extended.** *Condition*: Trump posts a dated deadline ("48 hours", "Tuesday 8 pm") for Iran to open Hormuz or face infrastructure strikes. *Expectation*: The deadline is extended or cancelled by the time it runs out, at least 75% of the time (2026: 10 of 12). *Horizon*: deadline + 1 day.
2. **De-escalation sends oil down.** *Condition*: Trump announces a ceasefire, a reopened strait or a halt to strikes. *Expected move*: Brent −4% or more next session (5 of 5, average −9.6%), and the S&P up (19 of 23 de-escalation statements, average +0.7%). *Horizon*: 1 session.
3. **Climbdowns lift stocks.** *Condition*: A reversal statement within 7 days of a tariff or military threat. *Expected move*: S&P above 0 next session (11 of 13) and Nifty above 0 (12 of 16). *Horizon*: 1 session.
4. **Tariff threats lift gold.** *Condition*: A new tariff threat on Truth Social or in a speech, not yet backed by an EO or USTR notice. *Expected move*: GOLDBEES up about +1.5% over 5 sessions (2025 average +1.8%, 2026 +2.2%), and the threat not carried out as stated by its start date. *Horizon*: 5 sessions.
5. **Fed personnel attacks lift gold.** *Condition*: Trump threatens to fire or removes a Fed or statistics official (17 Apr, 21 Apr, 1 Aug, 25 Aug 2025). *Expected move*: GOLDBEES +0.4% or more next session (4 of 4, average +1.5%). General "cut rates" posts don't work: in 2026, 0 of 2 moved gold up. *Horizon*: 1 session.

## Open item: 25 Nov 2026 Section 301 notice (14 economies)
USTR has proposed 15–35% rates. **For India: 25%, or 17% with a trade deal.** Comments are due 5 Jan 2027 and the hearing is around 25 Jan. Nothing is in force yet. Based on the record above, the most likely outcome is a deal-linked lower rate rather than the full 25%. Nifty rose 0.43% the next session.

**Caveats**: The samples are small (oil n=24, deadlines n=8). Many days had other news at the same time (for example, the November 2026 AI selloff), so these are associations, not proof that the statement caused the move. Not investment advice.
