# r136: MO-21 + MO-25 defensive filter: in bear months (Nifty / EW market below 200DMA at month start), do Porter-hi and WCS27 'Consistent' sector groups protect? next-month EW return vs all and vs 'Volatile'.
# Also switching portfolio: bull -> EW all (top-500 liquid), bear -> EW consistent group. Classification = today's yfinance industry (bias), groups from claims/consistents_wcs27.py and sector_avoid_porter.py
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, REPO
P = load(); a = P['a'].ffill(limit=5)
info = pd.read_csv(f'{REPO}/data/fund/info.csv').set_index('symbol')
src = open(f'{REPO}/study/research/claims/consistents_wcs27.py').read()
exec(src.split('def grp(s):')[0].split('info = pd.read_csv')[1].split('\n', 1)[1])  # PSUB, TYRE, CONS, VOL
src2 = open(f'{REPO}/study/research/claims/sector_avoid_porter.py').read()
exec('HI_IND' + src2.split('HI_IND', 1)[1].split('def grp')[0])
def grp(s):
    if s in PSUB or s in TYRE: return 'vol'
    if s not in info.index: return None
    ind = info.loc[s, 'industry']
    if ind == 'Banks - Regional': return 'cons'
    return 'cons' if ind in CONS else ('vol' if ind in VOL else 'other')
G = pd.Series({s: grp(s) for s in a.columns})
PH = pd.Series({s: (s in info.index and (info.loc[s, 'industry'] in HI_IND)) or s in PAINT for s in a.columns})
tov = (P['c'] * P['v']).rolling(126, min_periods=100).median()
ret = a.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5)
ew = (1 + ret.mean(axis=1).fillna(0)).cumprod()
nf = pd.read_csv(f'{REPO}/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
me = a.index.to_series().groupby(a.index.to_period('M')).last().values
me = pd.DatetimeIndex(me)
rows = []
for i in range(12, len(me) - 1):
    d, d2 = me[i], me[i+1]
    t = tov.loc[d].dropna(); u = t[t > 0].nlargest(500).index
    r = (a.loc[d2, u] / a.loc[d, u] - 1).dropna(); r = r[r.abs() < 3]
    ewdn = ew.loc[d] < ew.loc[:d].iloc[-200:].mean()
    nfs = nf.loc[:d]; nfdn = (nfs.iloc[-1] < nfs.iloc[-200:].mean()) if len(nfs) >= 200 else np.nan
    g = G.reindex(r.index)
    rows.append(dict(d=d, all=r.mean(), cons=r[g == 'cons'].mean(), vol=r[g == 'vol'].mean(), other=r[g == 'other'].mean(),
                     porter=r[PH.reindex(r.index).fillna(False).astype(bool)].mean(), n_cons=(g == 'cons').sum(), n_por=PH.reindex(r.index).fillna(False).sum(),
                     ewdn=ewdn, nfdn=nfdn))
M = pd.DataFrame(rows).set_index('d')
M['era'] = np.select([M.index < '2013', M.index < '2021'], ['2003-12', '2013-20'], '2021-26')
pd.set_option('display.width', 200)
for reg in ['ewdn', 'nfdn']:
    X = M.dropna(subset=[reg])
    print(f'\n== regime {reg}: monthly next-month EW % (cons-all, vol-all, porter-all; beat%)')
    for (dn, era), x in X.groupby([X[reg].astype(bool), 'era']):
        f = lambda c: f"{(x[c]-x['all']).mean()*100:+.2f} ({((x[c]-x['all'])>0).mean()*100:.0f}%)"
        print(f"{'BEAR' if dn else 'bull'} {era} n{len(x)} all {x['all'].mean()*100:+.2f} | cons {f('cons')} | vol {f('vol')} | porter {f('porter')}")
    for dn in (True, False):
        x = X[X[reg].astype(bool) == dn]
        f = lambda c: (x[c]-x['all'])
        print(f"{'BEAR' if dn else 'bull'} ALL n{len(x)}: cons {f('cons').mean()*100:+.2f} t{f('cons').mean()/f('cons').std()*np.sqrt(len(x)):.2f} | porter {f('porter').mean()*100:+.2f} t{f('porter').mean()/f('porter').std()*np.sqrt(len(x)):.2f} | vol {f('vol').mean()*100:+.2f}")
# switching portfolio (EW regime, cost 0.25% x 2 on switch)
def port(col_bear, reg='ewdn'):
    X = M.copy(); p = np.where(X[reg].astype(bool), X[col_bear], X['all'])
    sw = (X[reg].astype(bool) != X[reg].astype(bool).shift()).fillna(False).values
    p = p - sw * 0.005
    eq = (1 + pd.Series(p, index=X.index)).cumprod(); b = (1 + X['all']).cumprod()
    yrs = len(X) / 12
    def dd(e): return (e / e.cummax() - 1).min() * 100
    return round((eq.iloc[-1] ** (1/yrs) - 1) * 100, 1), round(dd(eq), 1), round((b.iloc[-1] ** (1/yrs) - 1) * 100, 1), round(dd(b), 1), int(sw.sum())
for c in ['cons', 'porter']:
    print('switch bear->', c, '(CAGR, maxDD, all CAGR, all DD, switches)', port(c))
    for a0, a1 in [('2003', '2012'), ('2013', '2020'), ('2021', '2026')]:
        Ms = M.loc[a0:a1]; p = np.where(Ms.ewdn.astype(bool), Ms[c], Ms['all']); 
        print('   ', a0, a1, 'switch', round(((1+pd.Series(p)).prod() ** (12/len(Ms)) - 1)*100, 1), 'all', round(((1+Ms['all']).prod() ** (12/len(Ms)) - 1)*100, 1))
print('\nlast 12 months:'); print((M.tail(12)[['all', 'cons', 'vol', 'porter', 'ewdn', 'nfdn']]*[100, 100, 100, 100, 1, 1]).round(2).to_string())
M.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r136_monthly.csv'))
