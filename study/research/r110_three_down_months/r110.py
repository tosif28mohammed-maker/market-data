"""r110 (30 Nov 2026, daily gold/silver watch): Reuters says Nov 2026 = gold's THIRD straight monthly decline.
RULE WRITTEN BEFORE RESULTS:
 Event = month-end close where the metal fell 3 (or more) calendar months in a row (first month of such a streak counted once:
 the month the streak reaches 3). Forward return next 1 / 3 / 6 months (month-end to month-end).
 Chance = all month-ends in the same era. Eras 2000-14 / 2015-26. USD, INR (x USDINR), KWD (x USDKWD).
 Scenario split (USD, 3m): A further fall (<-3%), B flat (+-3%), C bounce (>+3%); context: dollar index 3m change at event
 (up vs down), and whether the 3-month fall was deep (<= -10%).
 Silver same. Latest (Nov 2026, close 27 Nov) shown as live check. Bar: hit >= 40% and avg win/avg loss >= 1.8 (Tosif 2:1).
"""
import numpy as np, pandas as pd
R = '/home/claude/market-data'
def g(f):
    s = pd.read_csv(f'{R}/data/global/{f}.csv', parse_dates=['date']).set_index('date').close
    s = s[~s.index.duplicated()].dropna(); return s[s > 0]
G, S, I, K, D = g('CMD_GOLD'), g('CMD_SILVER'), g('FX_USDINR'), g('FX_USDKWD'), g('FX_DOLLAR_INDEX')
def conv(s, fx): return (s * fx.reindex(s.index).ffill()).dropna()
Dm = D.resample('ME').last()
def study(s, lab):
    m = s.resample('ME').last().dropna(); r = m.pct_change()
    down = (r < 0).astype(int); streak = down.groupby((down == 0).cumsum()).cumsum()
    out = {}
    for h in (1, 3, 6):
        out[h] = (m.shift(-h) / m - 1) * 100
    ev = streak[streak == 3].index
    res = []
    for era, (a, b) in {'2000-14': ('2000', '2014'), '2015-26': ('2015', '2026')}.items():
        e = [d for d in ev if a <= str(d.year) <= b]
        line = f'{lab} {era}: n{len(e)}'
        for h in (1, 3, 6):
            x = out[h].loc[e].dropna(); c = out[h].loc[a:b].dropna()
            sims = [np.random.default_rng(h * 7 + i).choice(c.values, len(x)).mean() for i in range(2000)] if len(x) else [0]
            p = np.mean(np.array(sims) >= x.mean()) if len(x) else np.nan
            line += f' | {h}m {x.mean():+.1f}% (up {100*(x>0).mean():.0f}%, n{len(x)}) vs chance {c.mean():+.1f} p_hi {p:.2f}'
        res.append(line)
    print('\n'.join(res))
    return m, ev, out
for lab, s in [('GOLD_USD', G), ('GOLD_INR', conv(G, I)), ('GOLD_KWD', conv(G, K)),
               ('SILVER_USD', S), ('SILVER_INR', conv(S, I)), ('SILVER_KWD', conv(S, K))]:
    m, ev, out = study(s, lab)
    if lab.endswith('USD'):
        print(f'  {lab} events detail (3m fwd, scenario, DXY 3m chg, 3m fall):')
        A = B = C = 0; wins = []; losses = []
        for d in ev:
            f3 = out[3].get(d, np.nan); dx = (Dm.asof(d) / Dm.asof(d - pd.DateOffset(months=3)) - 1) * 100
            fall = (m.loc[d] / m.shift(3).loc[d] - 1) * 100
            sc = '' if np.isnan(f3) else ('A' if f3 < -3 else 'C' if f3 > 3 else 'B')
            A += sc == 'A'; B += sc == 'B'; C += sc == 'C'
            if not np.isnan(f3): (wins if f3 > 0 else losses).append(f3)
            print(f'   {d:%Y-%m} 3m {f3:+.1f} {sc} | DXY3m {dx:+.1f} | fall3m {fall:+.1f}')
        hit = len(wins) / max(1, len(wins) + len(losses))
        print(f'  {lab} A{A}/B{B}/C{C}; hit {hit*100:.0f}%, avg win {np.mean(wins) if wins else 0:+.1f} / avg loss {np.mean(losses) if losses else 0:+.1f}')
        last = m.index[-1]; r = m.pct_change()
        print(f'  LIVE {last:%Y-%m}: last 3 months {[round(v*100,1) for v in r.iloc[-3:]]}')
