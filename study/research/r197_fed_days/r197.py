"""r197 (9 Dec 2026 night): Fed rate badlaav ke baad Nifty, gold (USD), silver, USDINR - 1/5/20 din. ROBOT
Fed tareekh: data/macro/fed_changes_approx.csv (DFF se, lagu hone ka din = FOMC ke agle din; 2000+). Din 0 = lagu din ka close vs pichhla close
(India ke liye FOMC raat US me -> agla India din pehla asar). Baseline = sab din ka ausat (same horizon). Hike / cut alag; 2008-09, 2020 crisis alag."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
def ser(p, col='close'):
    d = pd.read_csv(os.path.join(ROOT, p), parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    return d[col if col in d else d.columns[-1]].astype(float)
S = {'NIFTY': ser('data/NIFTY.csv'), 'GOLD': ser('data/global/CMD_GOLD.csv'), 'SILVER': ser('data/global/CMD_SILVER.csv')}
u = pd.read_csv(os.path.join(ROOT, 'data/macro/usdinr_daily.csv')); u.columns = ['date', 'v']; u['date'] = pd.to_datetime(u.date)
S['USDINR'] = pd.to_numeric(u.set_index('date')['v'], errors='coerce').dropna()
ev = pd.read_csv(os.path.join(ROOT, 'data/macro/fed_changes_approx.csv'), parse_dates=['date']); ev = ev[ev.date >= '2000-01-01']
crisis = lambda t: ('2008-09-01' <= str(t.date()) <= '2009-06-30') or ('2020-02-15' <= str(t.date()) <= '2020-06-30')
out = []
for name, s in S.items():
    r = {h: (s.shift(-h) / s.shift(1) - 1) * 100 for h in (0, 4, 19)}   # din 0, din 0-4 (5 din), din 0-19 (20 din)
    for kind, g in (('hike', ev[ev.chg > 0]), ('cut', ev[ev.chg < 0]), ('cut_nocrisis', ev[(ev.chg < 0) & ~ev.date.map(crisis)])):
        for h, lab in ((0, 'd0'), (4, 'd0_5'), (19, 'd0_20')):
            idx = [s.index[s.index.searchsorted(t)] for t in g.date if s.index.searchsorted(t) < len(s) - 21]
            x = r[h].reindex(idx).dropna() - r[h].mean()
            if len(x) < 5: continue
            out.append(dict(asset=name, kind=kind, h=lab, n=len(x), excess_mean=round(x.mean(), 2), median=round(x.median(), 2),
                            pos=round((x > 0).mean() * 100), t=round(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))), 2)))
o = pd.DataFrame(out); o.to_csv(os.path.join(HERE, 'r197_summary.csv'), index=False); print(o.to_string(index=False))
