# ROBOT
"""FPI-01 (29 Nov 2026 news: record Rs1.54L cr FPI inflow in Nov after >1L cr outflows):
does a very large / reversal FPI month predict Nifty next 1/3/6 months? Monthly, 2014-2026."""
import pandas as pd, numpy as np
f = pd.read_csv('data/fii/fii_monthly_tapetide.csv')
f['m'] = pd.PeriodIndex(f.month, freq='M'); f = f.set_index('m').fii_net_cr
n = pd.read_csv('data/NIFTY.csv', parse_dates=['date']).set_index('date').close
nm = n.resample('ME').last(); nm.index = nm.index.to_period('M')
r = nm.pct_change() * 100
df = pd.DataFrame({'flow': f}).join(r.rename('ret'))
for h in (1, 3, 6):
    df[f'f{h}'] = (nm.shift(-h) / nm - 1).reindex(df.index) * 100
df = df.dropna(subset=['flow'])
print('months', len(df), df.index.min(), df.index.max())
def show(mask, name):
    s = df[mask]
    out = [name, f'n={len(s)}']
    for h in (1, 3, 6):
        x = s[f'f{h}'].dropna(); a = df[f'f{h}'].dropna()
        out.append(f'f{h}: {x.mean():+.2f}% up {100*(x>0).mean():.0f}% (all {a.mean():+.2f}/{100*(a>0).mean():.0f}%)')
    print(' | '.join(out))
q90 = df.flow.quantile(.9); q75 = df.flow.quantile(.75)
show(df.flow >= q90, f'top10% flow (>={q90:.0f}cr)')
show(df.flow >= q75, 'top25% flow')
show(df.flow <= df.flow.quantile(.1), 'bottom10% flow')
show(df.flow > 0, 'flow>0'); show(df.flow < 0, 'flow<0')
p3 = df.flow.shift(1).rolling(3).sum()
rev = (p3 < 0) & (df.flow >= q75)
show(rev, 'REVERSAL: prior 3m sum<0 & this month top25%')
show(rev & (p3 < p3.quantile(.25)), 'BIG REVERSAL: prior3m bottom25% & now top25%')
print('reversal months:', [str(x) for x in df.index[rev]])
# control: same months but conditioned only on Nifty month ret top25% (is flow info beyond price?)
show(df.ret >= df.ret.quantile(.75), 'CONTROL: Nifty month ret top25%')
show(rev & (df.ret >= df.ret.quantile(.75)), 'reversal & strong month')
# placebo
rng = np.random.default_rng(0); k = rev.sum(); pl = []
for _ in range(2000):
    idx = rng.choice(len(df) - 3, k, replace=False); pl.append(df.f3.iloc[idx].mean())
print(f'placebo f3 mean {np.mean(pl):+.2f}, rev f3 pct-rank {100*(np.array(pl) < df.f3[rev].mean()).mean():.0f}')
for a, b in (('2014', '2019'), ('2020', '2026')):
    s = df.loc[a:b]; m = rev.loc[a:b]
    print(a, b, 'rev n', m.sum(), 'f3', round(s.f3[m].mean(), 2), 'all', round(s.f3.mean(), 2))
print('last 6 months flows:', df.flow.tail(6).round(0).to_dict())
