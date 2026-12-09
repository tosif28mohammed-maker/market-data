# r196 — RBI repo change days: small/PSU banks vs big banks (RH-02b), 9 Dec 2026 night
Data: data/macro/rbi_repo_changes.csv (BIS policy-rate series, RBI source; 2003 to Oct 2026, 66 changes), ni_common panel, Nifty.
Small = ~27-29 mid/small/PSU banks in the panel; big = HDFC Bank, ICICI, SBI, Kotak, Axis.

Result (code r196.py, numbers r196_summary.csv / r196_events.csv):
- **Repo CUT day → small/PSU banks do WORSE than Nifty**: day 0 -0.55% (worse 91% of the time, t -4.8, 23 cuts outside 2008-09/2020 crisis); next 5 days a further -1.55% (worse 87%, t -3.6). From 2013 only (21 cuts): -0.44% / -1.56%, t -2.8 / -3.1. "Sell the news"; big banks show no effect.
- **Repo HIKE → big banks beat Nifty over the next 20 days**: +1.73% (t 3.3, 35 hikes). From 2013 only: +0.79% (t 1.3), so weaker; UNCLEAR.
- Verdict: cut-day small-bank weakness = PASS(research), small sample (21-23 events, ~2-4 a year). Use: do not ADD small/PSU bank shares (e.g. KARURVYSYA) on or just before an RBI cut day; to be tracked forward. Not a stand-alone trade yet (needs futures, few events).
- Limits: the BIS date is the effective date (normally the announcement day); a few changes were announced after market hours. Today's bank list = survivors.
