# r127 NFTY-STRONG: after a very strong index month (Nov 2026 Nifty +13.4% "best since 2020", record FII inflow)
# -> next 1/3/6/12 month returns vs all months. Split: near-ATH at month start vs deep below ATH (post-crash).
# Nifty 2007+ (data/NIFTY.csv) and equal-weight universe (u1000+u2000, liq D dropped) 2003+.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load
rng = np.random.default_rng(1)
def study(m, name, ths=(6, 8, 10)):
    # m: monthly level series
    r = m.pct_change() * 100
    ath = m.cummax().shift(1)
    dd_start = (m.shift(1) / ath - 1) * 100   # drawdown at month start
    F = {h: (m.shift(-h) / m - 1) * 100 for h in (1, 3, 6, 12)}
    print(f'\n=== {name} {m.index[0]:%Y-%m}..{m.index[-1]:%Y-%m}  months={len(m)}')
    print('all months: ' + '  '.join(f'{h}m {F[h].mean():+.2f} (up {100*(F[h]>0).mean():.0f}%)' for h in F))
    for th in ths:
        for lab, mask in [('any', r >= th), ('nearATH(dd>-5%)', (r >= th) & (dd_start > -5)), ('postcrash(dd<-20%)', (r >= th) & (dd_start < -20))]:
            ev = r.index[mask.fillna(False)]
            if len(ev) == 0: continue
            out = []
            for h in F:
                x = F[h].loc[ev].dropna()
                if len(x) == 0: out.append(f'{h}m  n0'); continue
                pool = F[h].dropna().values
                bs = np.array([rng.choice(pool, len(x)).mean() for _ in range(2000)])
                p = (bs >= x.mean()).mean()
                out.append(f'{h}m {x.mean():+.2f} up{100*(x>0).mean():.0f}% p{p:.2f}')
            print(f' r>={th}% {lab:20s} n{len(ev):3d} | ' + ' | '.join(out))
            if th == ths[-1] or lab != 'any':
                pass
        ev = r.index[(r >= ths[1]).fillna(False)]
    print(' events (r>=8%):', ', '.join(f'{d:%Y-%m}({r[d]:+.1f},dd{dd_start[d]:+.0f})' for d in ev))

n = pd.read_csv('data/NIFTY.csv', parse_dates=['date']).set_index('date')['close']
study(n.resample('ME').last(), 'NIFTY')
P = load()
A = P['a']
dr = A.pct_change(fill_method=None).clip(-0.5, 1.0)
dr = dr.where(A.notna().rolling(60).count() >= 60)  # seasoned stocks only
ew = (1 + dr.mean(axis=1).fillna(0)).cumprod()
ew = ew.loc['2003-01-01':]
study(ew.resample('ME').last(), 'EW universe', ths=(8, 10, 12))

# era split for EW r>=10% (survivorship: universe = today's list, so compare to all-months same era)
m = ew.resample('ME').last(); r = m.pct_change()*100
F3 = (m.shift(-3)/m-1)*100; F6 = (m.shift(-6)/m-1)*100
for a, b in [('2003', '2012'), ('2013', '2020'), ('2021', '2026')]:
    s = slice(a, b); ev = r.loc[s][r.loc[s] >= 10].index
    print(f'EW era {a}-{b}: r>=10 n{len(ev)} 3m {F3.loc[ev].mean():+.2f} vs all {F3.loc[s].mean():+.2f} | 6m {F6.loc[ev].mean():+.2f} vs all {F6.loc[s].mean():+.2f}')
