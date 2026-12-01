"""r121 (1 Dec 2026, gold daily study): FOMC HIKE WINDOW — does gold weaken INTO a Fed hike and bottom near it?
Context: Fed 8-9 Dec 2026 hike ~92-99% priced; gold ~$3,650, first tranche question = buy before or after the Fed?
RULES WRITTEN BEFORE RESULTS:
 Hike dates = study/research/r2026-11-21-eve/r040_hikes.csv (Indian next-day dates) -> US decision day = last gold bar before it.
 Windows (trading days, close-to-close): PRE = t-5 -> t (into the meeting), POST5 = t -> t+5, POST20 = t -> t+20, POST60.
 Bottom test: share of hikes where the t-5..t+5 window contains the lowest close of t-20..t+20 (chance = 11/41 = 27%).
 Chance = all same-length windows in the same era (bootstrap mean, 5000 draws, p one-sided).
 Eras: 2004-06 (discovery, n~17) vs 2015-18 + 2022-23 (holdout). Assets: GOLD/SILVER in USD, INR, KWD.
 Pass bar for a buy rule 'buy at hike close, hold 20d': both eras beat chance, p<0.1 holdout, INR/KWD agree, hit>=40% & win/loss>=1.8.
"""
import numpy as np, pandas as pd
R = '/home/claude/market-data'
def g(f):
    s = pd.read_csv(f'{R}/data/global/{f}.csv', parse_dates=['date']).set_index('date').close
    s = s[~s.index.duplicated()].dropna(); return s[s > 0]
G, S, I, K = g('CMD_GOLD'), g('CMD_SILVER'), g('FX_USDINR'), g('FX_USDKWD')
ser = {'GOLD_USD': G, 'SILVER_USD': S,
       'GOLD_INR': (G * I.reindex(G.index).ffill()).dropna(), 'SILVER_INR': (S * I.reindex(S.index).ffill()).dropna(),
       'GOLD_KWD': (G * K.reindex(G.index).ffill()).dropna(), 'SILVER_KWD': (S * K.reindex(S.index).ffill()).dropna()}
H = pd.to_datetime(pd.read_csv(f'{R}/study/research/r2026-11-21-eve/r040_hikes.csv').iloc[:, 0])
rng = np.random.default_rng(121)
def era(d): return 'A 2004-06' if d.year < 2010 else 'B 2015-23'
out = []
for nm, s in ser.items():
    idx = s.index; ev = []
    for h in H:
        p = idx[idx < h]
        if len(p) < 30: continue
        t = idx.get_loc(p[-1])
        if t + 60 >= len(s): continue
        ev.append((idx[t], t))
    print(f'\n=== {nm}  hikes n{len(ev)}')
    for e in ['A 2004-06', 'B 2015-23']:
        E = [(d, t) for d, t in ev if era(d) == e]
        lo, hi = (2003, 2010) if e.startswith('A') else (2014, 2024)
        sub = s[(s.index.year >= lo) & (s.index.year <= hi)]
        line = f'  {e} n{len(E):2d}:'
        for lab, a, b in [('PRE', -5, 0), ('POST5', 0, 5), ('POST20', 0, 20), ('POST60', 0, 60)]:
            x = np.array([(s.iloc[t + b] / s.iloc[t + a] - 1) * 100 for d, t in E])
            allr = ((sub.shift(-(b - a)) / sub - 1) * 100).dropna().values
            sims = np.array([rng.choice(allr, len(x)).mean() for _ in range(5000)])
            p_lo = (sims <= x.mean()).mean(); p_hi = (sims >= x.mean()).mean()
            line += f' | {lab} {x.mean():+.2f} (up {100*(x>0).mean():.0f}%) vs {allr.mean():+.2f} p{min(p_lo,p_hi):.2f}{"↓" if p_lo<p_hi else "↑"}'
            if lab == 'POST20':
                w = x[x > 0.15]; l = x[x <= 0.15]
                wl = (w.mean() - 0.15) / abs(l.mean() - 0.15) if len(l) and len(w) else np.nan
                out.append(dict(series=nm, era=e, n=len(E), post20=x.mean(), chance=allr.mean(), p=min(p_lo, p_hi), hit=(x > 0.15).mean(), wl=wl))
        bot = np.mean([s.iloc[t - 20:t + 21].values.argmin() in range(15, 26) for d, t in E])
        line += f' | bottom-in-±5d {bot*100:.0f}% (chance 27%)'
        print(line)
    if nm == 'GOLD_USD':
        print('  per hike:', ' '.join(f'{d:%y%m%d}:{(s.iloc[t]/s.iloc[t-5]-1)*100:+.1f}/{(s.iloc[t+20]/s.iloc[t]-1)*100:+.1f}' for d, t in ev))
print('\nPOST20 buy-rule table'); print(pd.DataFrame(out).round(2).to_string())
