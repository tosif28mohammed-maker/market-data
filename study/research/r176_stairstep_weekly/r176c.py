# ROBOT
# AI-8C5362: silver seasonal long late Sep -> mid Oct (India festive demand). Silver USD (CMD_SILVER) + INR via USDINR if present.
import pandas as pd, numpy as np, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
s = pd.read_csv(f'{R}/data/global/CMD_SILVER.csv', parse_dates=['date']).set_index('date').close.sort_index()
s = s[s > 0]
res = []
for y in range(2001, 2026):
    def px(md):
        t = pd.Timestamp(f'{y}-{md}'); i = s.index.searchsorted(t); return s.iloc[min(i, len(s) - 1)]
    win = (px('10-15') / px('09-20') - 1) * 100
    # placebo: same-length windows elsewhere in the year
    pl = [(px(b) / px(a) - 1) * 100 for a, b in [('01-20', '02-15'), ('03-20', '04-15'), ('05-20', '06-15'), ('07-20', '08-15'), ('11-20', '12-15')]]
    res.append((y, win, np.mean(pl)))
d = pd.DataFrame(res, columns=['y', 'sep20_oct15', 'other_windows_avg'])
print(d.round(1).to_string(index=False))
print('mean %+.2f (up %d/%d) vs other windows %+.2f' % (d.sep20_oct15.mean(), (d.sep20_oct15 > 0).sum(), len(d), d.other_windows_avg.mean()))
for a, b in [(2001, 2012), (2013, 2020), (2021, 2025)]:
    x = d[(d.y >= a) & (d.y <= b)]; print(f'{a}-{b}: {x.sep20_oct15.mean():+.2f} up {(x.sep20_oct15>0).mean()*100:.0f}% | other {x.other_windows_avg.mean():+.2f}')
