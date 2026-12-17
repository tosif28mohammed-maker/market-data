"""r312 (17 Dec raat): P26 dost-Claude insider data (Tickertape, 2007-2026, 428 Nifty100/Midcap150/Smallcap250 naam = AAJ ke index member -> survivor bias).
Event = transaction date + 2 trading din (disclosure lag ka bachav), buy at close. Excess vs EW market (ni_common), thin 20d.
Placebo = same stocks ke sab din (survivor bias ko kuch had tak hatata). + P26 smallcap bulk/block 2025-26."""
import sys, os; sys.path.insert(0, '/home/claude/market-data/study')
import numpy as np, pandas as pd
from ni_common import load, fwd, evaluate, thin
P = load(); F, mkt = fwd(P); A = P['a']; idx = A.index
d = pd.read_csv('/home/claude/market-data/study/experts/friend_claude/inbox_2026-12-17/28330da9-07Dec_P26_insider.csv', low_memory=False)
d['date'] = pd.to_datetime(d.date, errors='coerce'); d = d.dropna(subset=['date']); d = d[d.symbol.isin(A.columns)]
d['value_cr'] = pd.to_numeric(d.value_cr, errors='coerce'); d['pct_equity'] = pd.to_numeric(d.pct_equity, errors='coerce')
print('rows in panel', len(d), 'symbols', d.symbol.nunique())
pos = np.searchsorted(idx.values, d.date.values); d['pos'] = pos + 2; d = d[d.pos < len(idx)]
base = A.notna()
def mk(sub, agg_min_cr=0, agg_min_pct=0, min_people=1):
    g = sub.groupby(['symbol', 'pos']).agg(v=('value_cr', 'sum'), p=('pct_equity', 'sum'), n=('person', 'nunique')).reset_index()
    g = g[(g.v >= agg_min_cr) & (g.p.fillna(0) >= agg_min_pct) & (g.n >= min_people)]
    ev = pd.DataFrame(False, index=idx, columns=A.columns)
    for s, p in zip(g.symbol, g.pos): ev.iat[p, ev.columns.get_loc(s)] = True
    return thin(ev & base, 20)
syms = list(d.symbol.unique()); pl = pd.DataFrame(False, index=idx, columns=A.columns); pl[syms] = base[syms]
pl = pl & (idx >= '2007-06-01')[:, None]
PR = d.category.isin(['Promoter', 'Promoter Group']); DK = d.category.isin(['Director', 'KMP'])
B, S = d.buy_sell.eq('buy'), d.buy_sell.eq('sell')
tests = {
 'promoter_buy_any': mk(d[PR & B]), 'promoter_buy_>=1cr': mk(d[PR & B], 1), 'promoter_buy_>=10cr': mk(d[PR & B], 10),
 'promoter_buy_>=0.1pct': mk(d[PR & B], 0, 0.1), 'promoter_buy_>=0.5pct': mk(d[PR & B], 0, 0.5),
 'promoter_sell_>=10cr': mk(d[PR & S], 10), 'promoter_sell_>=0.5pct': mk(d[PR & S], 0, 0.5),
 'director_kmp_buy_>=0.5cr': mk(d[DK & B], 0.5), 'director_kmp_sell_>=5cr': mk(d[DK & S], 5),
}
rows = []
for k, ev in tests.items():
    print(k, int(ev.values.sum())); rows += evaluate(ev, F, k, placebo=pl)
T = pd.DataFrame(rows); T = T[T.era.isin(['ALL', '2013-20', '2021-26', 'ex-crisis'])]
pd.set_option('display.width', 250)
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 't_dates', 'placebo_excess', 'vs_placebo']
print(T[cols].to_string(index=False))
T.to_csv(os.path.join(os.path.dirname(__file__), 'r312_table.csv'), index=False)
# smallcap bulk/block 2025-26
b = pd.read_csv('/home/claude/market-data/data/deals/smallcap250_bulk_block_2025_26.csv'); b['date'] = pd.to_datetime(b.date)
b = b[b.symbol.isin(A.columns)]; b['pos'] = np.searchsorted(idx.values, b.date.values); b = b[b.pos < len(idx)]
b['person'] = b.client; b['pct_equity'] = pd.to_numeric(b.pct_equity, errors='coerce'); b['value_cr'] = pd.to_numeric(b.value_cr, errors='coerce')
pl2 = pl & (idx >= '2025-01-01')[:, None]
r2 = []
for k, sub in {'smallcap_bulk_buy_>=0.5pct': b[b.buy_sell.eq('buy')], 'smallcap_bulk_sell_>=0.5pct': b[b.buy_sell.eq('sell')]}.items():
    ev = mk(sub, 0, 0.5); print(k, int(ev.values.sum())); r2 += evaluate(ev, F, k, hs=(5, 20), placebo=pl2)
T2 = pd.DataFrame(r2); print(T2[T2.era == 'ALL'][[c for c in cols if c in T2]].to_string(index=False))
