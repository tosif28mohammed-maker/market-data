# ROBOT
"""r509 T2 (AI-E60D46 dthry 'overnight drift' -> India): Nifty close(15:29)->agle din open(9:15) vs open->close.
Strategy: long Nifty future sirf raat (close kharid, subah open bech), cost 0.035%/round trip. Portfolio vs buy-hold.
Dev 2015-01..2024-06, holdout 2024-07+. 1-min NIFTY50 2015-2026."""
import os, numpy as np, pandas as pd
R = os.path.join(os.path.dirname(__file__), '..', '..', '..')
m = pd.read_csv(os.path.join(R, 'data/intraday_long/NIFTY50_1min_2015_2026.csv.gz'), parse_dates=['date'])
m = m[(m.date.dt.time >= pd.Timestamp('09:15').time()) & (m.date.dt.time <= pd.Timestamp('15:29').time())]
g = m.groupby(m.date.dt.date)
e = m[m.date.dt.time <= pd.Timestamp('09:20').time()].groupby(m.date.dt.date).close.last()
d = pd.DataFrame({'o': g.open.first(), 'c': g.close.last(), 'n': g.size(), 'o920': e})
d.index = pd.to_datetime(d.index); d = d[d.n > 200]
d['on'] = d.o / d.c.shift(1) - 1; d['on920'] = d.o920 / d.c.shift(1) - 1; d['id'] = d.c / d.o - 1; d['cc'] = d.c / d.c.shift(1) - 1
d = d.dropna()
C = 0.00035
def stats(r, yrs):
    eq = (1 + r).cumprod(); cagr = eq.iloc[-1] ** (1 / yrs) - 1; dd = (eq / eq.cummax() - 1).min()
    t = r.mean() / r.std() * np.sqrt(len(r))
    return f'CAGR {cagr*100:6.2f}%  DD {dd*100:6.1f}%  mean {r.mean()*1e4:5.2f}bp/din  t {t:5.2f}  win {(r>0).mean()*100:4.1f}%'
for nm, s, e in [('DEV 2015-24H1', '2015', '2024-06-30'), ('2015-19', '2015', '2019-12-31'), ('2020-24H1', '2020', '2024-06-30'), ('HOLD 2024H2+', '2024-07-01', '2027')]:
    x = d.loc[s:e]; yrs = len(x) / 248
    print(f'== {nm} days {len(x)}')
    print(' buy-hold  cc        ', stats(x.cc, yrs))
    print(' overnight gross     ', stats(x.on, yrs))
    print(' overnight net(9:15) ', stats(x.on - C, yrs))
    print(' overnight net(9:20) ', stats(x.on920 - C, yrs))
    print(' intraday gross      ', stats(x.id, yrs))
# year table
y = d.groupby(d.index.year).agg(on=('on', lambda r: ((1 + r - C).prod() - 1) * 100), id=('id', lambda r: ((1 + r).prod() - 1) * 100), cc=('cc', lambda r: ((1 + r).prod() - 1) * 100)).round(1)
print(y.to_string())
# condition: Monday overnight (weekend) vs weekday
d['wd'] = d.index.dayofweek
print((d.groupby('wd').on.mean() * 1e4).round(2).to_string())
