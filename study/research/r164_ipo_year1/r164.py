# r164: IPO-01 / AI-541783 / AI-50376A  "बड़े IPO पहले साल 30-60% गिरते; day-1/week-1 pop पर मत ख़रीदो".
# RULES WRITTEN BEFORE RESULTS. Listing proxy = first date in u1000/u2000 daily file, only if first date >= 2006-01-01 (data starts 2002-07)
# and first-day close exists. (Issue price not available -> listing-day close used; survivorship: delisted IPOs absent -> results flattered.)
# 'Big IPO' = top 30% of first-20-day median turnover among IPOs of that year (+ all IPOs).
# Measures from buy at day-5 close (week-1 buy): max drawdown within next 252d, % with DD <= -30 / -50, 252d return and excess vs EW market.
# Alternative entries: day-60 close, day-120 close, day-250 close -> next 252d excess (claim: waiting is better).
# Control: random non-IPO stocks (listed >3y) on the same dates, same measures.
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A, C0, V = P['a'], P['c'], P['v']
ret = A.pct_change(fill_method=None); ret = ret.where(ret.abs() < 0.5); mkt = ret.mean(axis=1)
mi = (1 + mkt.fillna(0)).cumprod()
first = A.apply(lambda s: s.first_valid_index())
ipos = first[(first >= '2006-01-01')].index
dates = A.index; pos = {d: i for i, d in enumerate(dates)}
TV = (C0 * V)
rows = []; rng = np.random.default_rng(7)
old = A.notna().rolling(750).sum() >= 740
for s in ipos:
    i0 = pos[first[s]]
    tv = TV[s].iloc[i0:i0 + 20].median()
    for k in (5, 60, 120, 250):
        i = i0 + k
        if i + 252 >= len(dates): continue
        p0 = A[s].iloc[i]
        seg = A[s].iloc[i:i + 253]
        if pd.isna(p0) or seg.notna().sum() < 200: continue
        dd = (seg / p0).min() - 1
        r = seg.ffill().iloc[-1] / p0 - 1
        mr = mi.iloc[i + 252] / mi.iloc[i] - 1
        cands = old.columns[old.iloc[i].values]
        c = rng.choice(cands, 5, replace=False) if len(cands) > 5 else []
        cdd = []; cr = []
        for x in c:
            sg = A[x].iloc[i:i + 253]; q0 = sg.iloc[0]
            if pd.isna(q0): continue
            cdd.append((sg / q0).min() - 1); cr.append(sg.ffill().iloc[-1] / q0 - 1)
        rows.append(dict(sym=s, list=first[s], year=first[s].year, k=k, tv=tv, dd=dd * 100, ret=r * 100, ex=(r - mr) * 100,
                         cdd=np.mean(cdd) * 100 if cdd else np.nan, cex=(np.mean(cr) - mr) * 100 if cr else np.nan,
                         cdd30=np.mean(np.array(cdd) <= -.3) * 100 if cdd else np.nan))
R = pd.DataFrame(rows)
R['big'] = R.groupby('year').tv.transform(lambda x: x >= x.quantile(0.7))
R['era'] = np.select([R.list < '2013', R.list < '2021'], ['2006-12', '2013-20'], '2021-25')
R.to_csv('r164_rows.csv', index=False)
def s(x):
    return pd.Series(dict(n=len(x), dd_avg=x.dd.mean(), dd30=(x.dd <= -30).mean() * 100, dd50=(x.dd <= -50).mean() * 100,
                          ret_med=x.ret.median(), ex_avg=x.ex.mean(), ex_med=x.ex.median(), beat=(x.ex > 0).mean() * 100,
                          ctl_dd=x.cdd.mean(), ctl_dd30=x.cdd30.mean(), ctl_ex=x.cex.mean())).round(1)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print('IPOs (first date >= 2006):', len(ipos))
print('\n== entry day k after listing, all IPOs / big IPOs ==')
print(R.groupby(['k']).apply(s, include_groups=False))
print(R[R.big].groupby(['k']).apply(s, include_groups=False))
print('\n== week-1 buy (k=5) by era: all / big ==')
print(R[R.k == 5].groupby('era').apply(s, include_groups=False))
print(R[(R.k == 5) & R.big].groupby('era').apply(s, include_groups=False))
