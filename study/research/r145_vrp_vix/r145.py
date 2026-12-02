# r145: "VIX ऊँचा हो तो hedged option selling" (todo 5 options ideas #1) — India VIX vs next-21-day realized Nifty vol (VRP) by VIX bucket; monthly ATM straddle-sell proxy:
# premium = 0.8*VIX*sqrt(21/252) (% of spot, Black-Scholes ATM approx), payoff = |S(t+21)/S(t)-1|; P&L = premium - payoff - 0.1 (cost). Also strangle-like tail: share of months loss > 2x premium.
import pandas as pd, numpy as np
N = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
V = pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv', parse_dates=['date']).set_index('date').close
df = pd.DataFrame({'n': N, 'v': V}).dropna()
r = np.log(df.n).diff()
df['rv21'] = r[::-1].rolling(21).std()[::-1].shift(-1) * np.sqrt(252) * 100   # next 21d realized
df['f21'] = (df.n.shift(-21) / df.n - 1) * 100
df['prem'] = 0.8 * df.v * np.sqrt(21 / 252)
df['pnl'] = df.prem - df.f21.abs() - 0.1
df['vrp'] = df.v - df.rv21
df = df.dropna()
df['vb'] = pd.cut(df.v, [0, 12, 15, 18, 22, 30, 100], labels=['<12', '12-15', '15-18', '18-22', '22-30', '>30'])
df['era'] = np.select([df.index < '2013', df.index < '2021'], ['2008-12', '2013-20'], '2021-26')
m = df.iloc[::21]  # non-overlapping monthly sample
pd.set_option('display.width', 200)
def s(x): return pd.Series(dict(n=len(x), vix=x.v.mean(), rv=x.rv21.mean(), vrp=x.vrp.mean(), vrp_pos=(x.vrp > 0).mean()*100, prem=x.prem.mean(), pnl=x.pnl.mean(), pnl_med=x.pnl.median(), win=(x.pnl > 0).mean()*100, tail2x=(x.pnl < -x.prem).mean()*100, worst=x.pnl.min()))
print('daily-start (overlapping) by VIX bucket'); print(df.groupby('vb', observed=True).apply(s, include_groups=False).round(2).to_string())
print('\nnon-overlap monthly by bucket'); print(m.groupby('vb', observed=True).apply(s, include_groups=False).round(2).to_string())
print('\nby era x (VIX>=20 vs <20), daily'); df['hi'] = df.v >= 20
print(df.groupby(['era', 'hi']).apply(s, include_groups=False).round(2).to_string())
print('\nVIX>=20 and VIX falling (5d change < 0) vs rising'); df['vch'] = df.v.diff(5)
h = df[df.hi]; print(h.groupby(h.vch < 0).apply(s, include_groups=False).round(2).to_string())
print('\nlatest VIX', df.v.iloc[-1] if len(df) else None, V.iloc[-1], V.index[-1].date())
df.to_csv('/home/claude/market-data/study/research/r145_vrp_vix/r145_daily.csv')
