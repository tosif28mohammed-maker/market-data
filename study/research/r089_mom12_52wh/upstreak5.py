# ET-02: stock up 5 days in a row ("concurrent gainers") -> keeps gaining? placebo = up-day stocks with 1-2 day streak
import sys, os, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; r = a.pct_change(fill_method=None); up = (r > 0).astype(int)
streak = up.groupby((up == 0).cumsum()).cumsum() if False else up.rolling(5).sum()
tot5 = a / a.shift(5) - 1
ev = thin((up.rolling(5).sum() == 5) & (up.shift(5) == 0) & (tot5 > 0.05), 20)  # exactly 5 day streak start, >5% total
pl = thin((up == 1) & (up.shift(1) == 0) & r.notna(), 20)
F, _ = fwd(P)
rows = evaluate(ev, F, 'upstreak5', placebo=pl)
df = pd.DataFrame(rows); df = df[df.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now', 'ex-crisis'])]
print(df[['h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'placebo_excess', 'vs_placebo', 't_dates']].to_string(index=False))
# recent months
for lab, s in [('last6m', '2026-05-28'), ('last4m', '2026-07-28'), ('last2m', '2026-09-28')]:
    e = F[20][1].where(ev).loc[s:].stack().dropna(); e5 = F[5][1].where(ev).loc[s:].stack().dropna()
    print(lab, 'n', len(e5), 'ex5', round(e5.mean(), 2), 'ex20', round(e.mean(), 2) if len(e) else None)
