# ROBOT
# GSR-01 (Mint 30 Nov: gold-silver ratio crosses 80 -> time to bet on silver?): silver minus gold return after GSR>=80 vs all days
import pandas as pd, numpy as np, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
g = pd.read_csv(f'{R}/data/global/CMD_GOLD.csv', parse_dates=['date']).set_index('date').close
s = pd.read_csv(f'{R}/data/global/CMD_SILVER.csv', parse_dates=['date']).set_index('date').close
d = pd.concat([g, s], axis=1, keys=['g', 's']).dropna(); d = d[(d.g > 0) & (d.s > 0)]
d['gsr'] = d.g / d.s
print('data', d.index[0].date(), d.index[-1].date(), 'GSR now %.1f' % d.gsr.iloc[-1])
for h in [63, 126, 252]:
    rel = (d.s.shift(-h) / d.s - d.g.shift(-h) / d.g) * 100
    sabs = (d.s.shift(-h) / d.s - 1) * 100
    for lab, m in [('all', d.gsr > 0), ('GSR>=80', d.gsr >= 80), ('GSR>=90', d.gsr >= 90), ('GSR<60', d.gsr < 60),
                   ('cross80 up (first day, 60d gap)', (d.gsr >= 80) & (d.gsr.shift(1) < 80))]:
        x = rel[m].dropna(); y = sabs[m].dropna()
        if lab.startswith('cross'):
            idx = []; last = None
            for t in x.index:
                if last is None or (t - last).days > 90: idx.append(t); last = t
            x = x.loc[idx]; y = y.loc[idx]
        if len(x) < 3: print(h, lab, 'n', len(x)); continue
        print(f'h={h:3d} {lab:32s} n={len(x):5d} silver-gold {x.mean():+6.1f} (silver beat {100*(x>0).mean():4.0f}%)  silver abs {y.mean():+6.1f}')
    for a, b in [('2000', '2012'), ('2013', '2019'), ('2020', '2026')]:
        m = (d.gsr >= 80) & (d.index >= a) & (d.index <= b + '-12-31')
        x = rel[m].dropna()
        print(f'     era {a}-{b} GSR>=80 n={len(x)} silver-gold {x.mean() if len(x) else np.nan:+.1f}')
