# r135: BF-01b episode-level: Sensex (1997+) and Nifty (2007+) — first day each drawdown episode reaches X% below ATH (10/15/20/30/40%) -> forward 60/120/250/500d
# episode = from an ATH until next new ATH; each threshold counted once per episode. Compare vs all-days forward (unconditional) and vs 'ATH day' entries.
import pandas as pd, numpy as np
out = []
for name, f in [('SENSEX', 'data/global/IN_SENSEX.csv'), ('NIFTY', 'data/NIFTY.csv')]:
    d = pd.read_csv('/home/claude/market-data/' + f, parse_dates=['date']).set_index('date').sort_index()
    c = d['close'].dropna(); c = c[c > 0]
    ath = c.cummax(); dd = c / ath - 1
    fw = {h: c.shift(-h) / c * 100 - 100 for h in (60, 120, 250, 500)}
    base = {h: fw[h].mean() for h in fw}
    ep = (c >= ath).cumsum()  # new episode id at each ATH
    print(f'\n=== {name} {c.index[0].date()}..{c.index[-1].date()} base fwd', {h: round(v, 1) for h, v in base.items()})
    for X in (0.10, 0.15, 0.20, 0.30, 0.40):
        hit = dd <= -X
        first = hit & ~(hit.groupby(ep).cummax().shift(1, fill_value=False) & (ep == ep.shift(1)))
        days = c.index[first]
        rows = []
        for t in days:
            r = {h: fw[h].get(t, np.nan) for h in fw}; r['date'] = t.date(); rows.append(r)
        E = pd.DataFrame(rows)
        s = {h: (round(E[h].mean(), 1), round(E[h].median(), 1), int(E[h].notna().sum()), round((E[h] > base[h]).mean()*100) if E[h].notna().any() else None) for h in fw}
        print(f'-{int(X*100)}%: episodes {len(E)}', s)
        print('   dates:', [str(x) for x in E.date.tolist()])
        out.append(dict(index=name, thr=X, n=len(E), **{f'f{h}_mean': s[h][0] for h in fw}, **{f'f{h}_med': s[h][1] for h in fw}, **{f'f{h}_beat%': s[h][3] for h in fw}, **{f'base{h}': round(base[h], 1) for h in fw}, dates=';'.join(map(str, E.date))))
    print('today dd', round(dd.iloc[-1]*100, 1), '% (', c.index[-1].date(), ')')
pd.DataFrame(out).to_csv('/home/claude/market-data/study/research/r135_ath_episodes/r135_results.csv', index=False)
