"""r302:
CLEWS-03 Clews: falling long rates lift stocks, leveraged sectors most: India 10y G-sec (monthly 2011-26) down >=100bp over trailing 12m -> next 12m Nifty, and Realty/Infra/Metal/PSU Bank minus FMCG/IT (NSE indices).
CHRON-08 Francis (Rothschild): dip before scheduled good news: Nifty 5d before Budget / RBI policy vs 5d after; does pre-event weakness reverse? vs random 5d windows.
SEFW-04a Van Antwerp harvest: Sensex Jun-Aug vs Sep-Nov returns (calendar only; monsoon data gap G-MONSOON).
"""
import pandas as pd, numpy as np
R = '/home/claude/market-data/'
out = []
def P(s): print(s); out.append(s)
N = pd.read_csv(R + 'data/NIFTY.csv', parse_dates=['date']).set_index('date').close
S = pd.read_csv(R + 'data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close; S = S[S > 0]
G = pd.read_csv(R + 'data/macro/india_10y_gsec_pct.csv', parse_dates=['observation_date']).set_index('observation_date').iloc[:, 0]
V = pd.read_csv(R + 'data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
def ser(nms):
    for nm in nms:
        s = V[V['index'] == nm].set_index('date').close.sort_index()
        if len(s): s = s[~s.index.duplicated()]; return s
    return None
NM = N.resample('ME').last(); g = G.resample('ME').last().reindex(NM.index).ffill()
d12 = g - g.shift(12); f12 = (NM.shift(-12) / NM - 1) * 100
m = d12 <= -1.0
P(f'CLEWS-03 10y G-sec down >=100bp/12m: months {int(m.sum())} ({sorted(set(m[m].index.year))}) Nifty next 12m {f12[m].mean():+.1f} vs other {f12[~m & d12.notna()].mean():+.1f}; up >=100bp months {int((d12>=1).sum())} next12m {f12[d12>=1].mean():+.1f}')
lev = {'Realty': ['Nifty Realty', 'CNX Realty'], 'Infra': ['Nifty Infrastructure', 'CNX Infrastructure'], 'Metal': ['Nifty Metal', 'CNX Metal'], 'PSUBank': ['Nifty PSU Bank', 'CNX PSU Bank']}
safe = {'FMCG': ['Nifty FMCG', 'CNX FMCG'], 'IT': ['Nifty IT', 'CNX IT']}
def mser(d):
    out_ = {}
    for k, v in d.items():
        s = pd.concat([ser([x]) for x in v if ser([x]) is not None]).sort_index(); s = s[~s.index.duplicated()]
        out_[k] = s.resample('ME').last()
    return pd.DataFrame(out_)
L = mser(lev); Sf = mser(safe)
idx = L.dropna().index.intersection(Sf.dropna().index)
lr = (L.loc[idx].shift(-12) / L.loc[idx] - 1).mean(axis=1) * 100; sr = (Sf.loc[idx].shift(-12) / Sf.loc[idx] - 1).mean(axis=1) * 100
spread = lr - sr; mm = m.reindex(idx).fillna(False)
P(f'  leveraged (Realty/Infra/Metal/PSUBank) minus FMCG/IT next 12m: G-sec fall {spread[mm].mean():+.1f} (n{int(mm.sum())}) vs other {spread[~mm & d12.reindex(idx).notna()].mean():+.1f}; data {idx[0].date()}..')
# CHRON-08
B = pd.read_csv(R + 'data/events_friend/budget.csv', parse_dates=['date']); Rb = pd.read_csv(R + 'data/events_friend/rbi_policy.csv', parse_dates=['date'])
def win(dates, lab):
    rows = []
    for d in dates:
        i = N.index.searchsorted(d)
        if i < 6 or i + 5 >= len(N): continue
        pre = (N.iloc[i - 1] / N.iloc[i - 6] - 1) * 100; post = (N.iloc[i + 5] / N.iloc[i - 1] - 1) * 100
        rows.append((pre, post))
    T = pd.DataFrame(rows, columns=['pre', 'post'])
    weak = T.pre < 0
    P(f'CHRON-08 {lab}: n{len(T)} pre5 {T.pre.mean():+.2f} post5 {T.post.mean():+.2f} | after weak pre (n{int(weak.sum())}) post {T.post[weak].mean():+.2f} vs after strong pre {T.post[~weak].mean():+.2f} | corr {T.pre.corr(T.post):+.2f}')
win(B[B.market_open.astype(str).str.lower().str.startswith('y')].date, 'Budget days (market open)')
win(Rb.date, 'RBI policy days')
r5 = (N / N.shift(5) - 1) * 100; f5 = (N.shift(-5) / N - 1) * 100
P(f'  random baseline: all days after weak 5d {f5[r5 < 0].mean():+.2f} vs after strong {f5[r5 >= 0].mean():+.2f}')
# SEFW-04a
yrs = range(1998, 2026); rows = []
for y in yrs:
    def w(a, b): x = S.loc[a:b]; p = S.loc[:pd.Timestamp(a) - pd.Timedelta(days=1)].iloc[-1]; return (x.iloc[-1] / p - 1) * 100
    rows.append((y, w(f'{y}-06-01', f'{y}-08-31'), w(f'{y}-09-01', f'{y}-11-30')))
T = pd.DataFrame(rows, columns=['y', 'JunAug', 'SepNov'])
P(f'SEFW-04a Sensex 1998-2025: Jun-Aug {T.JunAug.mean():+.2f} (+{(T.JunAug>0).mean()*100:.0f}%) vs Sep-Nov {T.SepNov.mean():+.2f} (+{(T.SepNov>0).mean()*100:.0f}%) ; 3-month avg all {((S.resample("QE").last().pct_change()*100).mean()):+.2f}')
open(R + 'study/research/r302_rates_events_season/r302_out.txt', 'w').write('\n'.join(out))
# r302b: CHRON-08 budget reversal on Sensex with all 34 budgets 1998-2026 (r275 list)
bd = ['1998-06-01', '1999-03-01', '2000-02-29', '2001-02-28', '2002-02-28', '2003-02-28', '2004-02-03', '2004-07-08', '2005-02-28', '2006-02-28', '2007-02-28', '2008-02-29', '2009-02-16', '2009-07-06', '2010-02-26', '2011-02-28', '2012-03-16', '2013-02-28', '2014-02-17', '2014-07-10', '2015-03-02', '2016-02-29', '2017-02-01', '2018-02-01', '2019-02-01', '2019-07-05', '2020-02-03', '2021-02-01', '2022-02-01', '2023-02-01', '2024-02-01', '2024-07-23', '2025-02-03', '2026-02-02']
rows = []
for d in pd.to_datetime(bd):
    i = S.index.searchsorted(d)
    pre = (S.iloc[i - 1] / S.iloc[i - 6] - 1) * 100; post = (S.iloc[i + 5] / S.iloc[i - 1] - 1) * 100
    rows.append((d.date(), pre, post))
T = pd.DataFrame(rows, columns=['d', 'pre', 'post']); weak = T.pre < 0
P(f'CHRON-08b Sensex 34 budgets: after weak pre5 (n{int(weak.sum())}) post5 {T.post[weak].mean():+.2f} (+{(T.post[weak]>0).mean()*100:.0f}%) vs strong pre (n{int((~weak).sum())}) {T.post[~weak].mean():+.2f}; corr {T.pre.corr(T.post):+.2f}; 1998-2012 corr {T[T.d.astype(str)<"2013"].pre.corr(T[T.d.astype(str)<"2013"].post):+.2f}, 2013-26 corr {T[T.d.astype(str)>="2013"].pre.corr(T[T.d.astype(str)>="2013"].post):+.2f}')
Sr5 = (S / S.shift(5) - 1) * 100; Sf5 = (S.shift(-5) / S - 1) * 100
P(f'  Sensex all days corr(pre5, post5) {Sr5.corr(Sf5):+.3f}')
open(R + 'study/research/r302_rates_events_season/r302_out.txt', 'w').write('\n'.join(out))
