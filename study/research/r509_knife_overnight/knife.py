# ROBOT
"""r509 T1 (AI-A7496E, CNBC Awaaz): 10 lagaatar laal/lower-low + ATH se 50%+ neeche -> bounce par long mat lo.
Event: streak of N down closes (or N lower lows) ending today AND close <= 50% of 3y high. Next 5/20/60d excess vs EW mkt.
Placebo: same deep-drawdown stocks without streak. Dev <2024-07, holdout >=2024-07."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; lo = P['l']
F, mkt = fwd(P)
hi3 = a.rolling(750, min_periods=250).max()
deep = a <= 0.5 * hi3
dn = (a < a.shift(1)).astype(int); ll = (lo < lo.shift(1)).astype(int)
def streak(x):
    g = (x == 0).cumsum(); return x.groupby(g).cumsum()
sd = dn.apply(streak); sl = ll.apply(streak)
rows = []
for nm, st in [('down', sd), ('lowerlow', sl)]:
    for N in (6, 8, 10):
        ev = thin((st == N) & deep, 20)
        plc = deep & (st == 0)
        for part, m in [('DEV', ev.index < '2024-07-01'), ('HOLD', ev.index >= '2024-07-01')]:
            e2 = ev & pd.DataFrame(np.repeat(m[:, None], ev.shape[1], 1), index=ev.index, columns=ev.columns)
            p2 = plc & e2.any(axis=1).values[:, None] | False
            p2 = plc.where(pd.DataFrame(np.repeat(m[:, None], ev.shape[1], 1), index=ev.index, columns=ev.columns), False)
            for r in evaluate(e2, F, f'{nm}{N}_{part}', placebo=p2):
                if r['era'] == 'ALL': rows.append(r)
        # era detail for N=10 / 8
        if N in (8, 10):
            for r in evaluate(ev, F, f'{nm}{N}_eras', placebo=plc):
                if r['h'] == 20: rows.append(r)
out = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(out[[c for c in ['study','h','era','n','dates','excess','excess_med','win_vs_mkt','raw_net','t_dates','placebo_excess','vs_placebo'] if c in out]].to_string())
out.to_csv(os.path.join(os.path.dirname(__file__), 'knife.csv'), index=False)
