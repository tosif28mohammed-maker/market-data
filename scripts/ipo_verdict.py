"""IPO + chhote nivesh ke mauke — roz ka faisla-patra (r518, 29 Dec 2026; Tosif: 'roz aaj kya hai me IPO bhi do, kyon apply/skip').
Padhta: data/ipo/subscription_log.csv (ipo.py, NSE category-wise boli), data/corp/actions_all.csv (corp_actions.py, buyback).
Likhta: data/ipo/today.md — har khule IPO ki taaza boli + r518 niyam se ishara; aane wale buyback (record date aage).
Niyam (r518, 717 mainboard IPO 2010-26, DEV 2010-22 / HOLD 2023-26 dono me ek jaisa):
  aakhri din QIB >=50x -> listing-din open munafa 87-100% baar (median +15..+59%)  => APPLY 1 lot (listing)
  QIB 20-50x -> 68-87% baar munafa (median +6..+15%)                                => APPLY 1 lot ho sakta (business theek ho to)
  QIB 5-20x  -> 56-67%                                                              => sirf jab business/valuation achha
  QIB <5x    -> sikka uchhal (42-45%, 11-13% baar 10%+ ghaata)                       => SKIP
  QIB din-2 tak kam rehta hai (aakhri din 0.2x -> 226x tak chadha) -> faisla sirf AAKHRI din ~2:30 PM IST ke data par; UPI cut-off ~5 PM.
SME: is study me nahi; kam se kam ~Rs1.2-1.5 lakh, illiquid -> sirf jaankari. Sirf sujhav; apply Tosif khud karte hain."""
import os, datetime as dt, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); now = dt.datetime.now(IST); today = now.date()
L = []
f = os.path.join(R, 'data/ipo/subscription_log.csv')
def verdict(q, final):
    if q is None or pd.isna(q): return 'data nahi'
    if not final: return f'RUKO — aakhri din 2:30 PM ka QIB dekho (abhi {q:.1f}x; QIB aksar aakhri din aata hai)'
    if q >= 50: return 'APPLY 1 lot (listing ke liye) — itihaas: 87-100% baar listing munafa'
    if q >= 20: return 'APPLY 1 lot ho sakta — 68-87% baar munafa; business/valuation bhi dekho'
    if q >= 5: return 'SIRF agar business+valuation achha — 56-67% baar munafa'
    return 'SKIP — QIB kamzor; itihaas me sikka uchhal, 11-13% baar 10%+ ghaata'
if os.path.exists(f):
    d = pd.read_csv(f); d['rt'] = pd.to_datetime(d.run, format='%Y-%m-%d_%H%M', errors='coerce')
    d['end'] = pd.to_datetime(d.issue_end, format='%d-%b-%Y', errors='coerce')
    live = d[d.end.dt.date >= today - dt.timedelta(days=1)]
    L.append(f'# IPO faisla-patra — {now:%d %b %Y %H:%M} IST\n')
    if live.empty: L.append('Koi khula IPO nahi.\n')
    for s, g in live.groupby('symbol'):
        g = g[g.rt == g.rt.max()]; r0 = g.iloc[0]
        def t(key):
            x = g[g.category.astype(str).str.startswith(key)].times
            return float(x.iloc[0]) if len(x) and pd.notna(x.iloc[0]) else None
        q, n, rt, tot = t('Qualified'), t('Non Institutional Investors'), t('Retail'), t('Total')
        if not tot: tot = float(r0.total_times) if pd.notna(r0.total_times) else None
        final = r0.rt.date() >= r0.end.date() and r0.rt.hour >= 14
        sme = str(r0.series) != 'EQ'
        fmt = lambda x: '-' if x is None else f'{x:.2f}x'
        L.append(f"## {r0.company} ({s}) {'SME' if sme else 'Mainboard'} | {r0.price_band} | band {r0.issue_end}")
        L.append(f"- Boli ({r0.run}): QIB {fmt(q)}, NII {fmt(n)}, Retail {fmt(rt)}, Kul {fmt(tot)}")
        L.append('- Ishara: ' + ('SME — r518 niyam lagu nahi; bada lot, kam liquidity, sirf jaankari' if sme else verdict(q, final)) + '\n')
L.append('Note: ishara sirf boli (QIB) par; Claude business, valuation, OFS, karz alag se jaanche. GMP sirf kamzor hint.\n')
c = os.path.join(R, 'data/corp/actions_all.csv')
if os.path.exists(c):
    a = pd.read_csv(c); a = a[a.subject.astype(str).str.contains('buy', case=False) & a.subject.astype(str).str.contains('back', case=False)]
    a['rd'] = pd.to_datetime(a.record_date, format='%d-%b-%Y', errors='coerce'); a = a[a.rd.dt.date > today].drop_duplicates('symbol')
    L.append('# Aane wale buyback (record date aage)')
    if a.empty: L.append('- Koi nahi mila.')
    for _, r in a.sort_values('rd').iterrows():
        L.append(f"- {r.symbol} ({r.company}): record date {r.record_date}. Share record date se 1 kaarobaari din pehle tak khareedna (T+1). Chhota shareholder = <=Rs2 lakh. Buyback rakam ab dividend ki tarah slab par tax.")
open(os.path.join(R, 'data/ipo/today.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
