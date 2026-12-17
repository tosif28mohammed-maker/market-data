"""r311 (17 Dec raat): r304 dobara, ab P31 (dost-Claude) se 139 F&O-exit naamon ka sector. Group = yfinance SECTOR (NSE sector map kiya),
non-survivors bhi shamil. 6 index symbols hataye.
Purana r304 docstring:
r304: LEF-12 (laggard in strong group) + LEF-13 (strong stock + strong group) on survivorship-light F&O panel
(nse_hist fo/ 2010-26 near-futures close, delisted/removed included). Industry from data/fund/info.csv (yfinance;
only for symbols it knows -> report coverage of non-survivors). Groups need >=4 F&O names with industry.
Monthly (month-end) events, forward 20/60d excess vs EW F&O market, exit = last price if stock leaves.
LEF-12: group median 3m >= +15%, stock 3m <= 0 -> event; placebo = other names of same strong groups (catch-up claim vs peers).
LEF-13: stock >200DMA & within 10% of 250d high; peers >50DMA share >=60% vs <40%."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
c = (1 + r.fillna(0)).cumprod().where(PX.notna())
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
MAP = {'Financial Services':'Financial Services','Information Technology':'Technology','Capital Goods':'Industrials','Oil, Gas & Consumable Fuels':'Energy',
 'Metals & Mining':'Basic Materials','Consumer Services':'Consumer Cyclical','Fast Moving Consumer Goods':'Consumer Defensive','Automobile & Auto Components':'Consumer Cyclical',
 'Healthcare':'Healthcare','Services':'Industrials','Construction':'Industrials','Chemicals':'Basic Materials','Construction Materials':'Basic Materials','Power':'Utilities',
 'Realty':'Real Estate','Telecommunication':'Communication Services','Media, Entertainment & Publication':'Communication Services','Textiles':'Consumer Cyclical',
 'Consumer Durables':'Consumer Cyclical','Diversified':'Industrials','Forest Materials':'Basic Materials'}
P31 = pd.read_csv('/home/claude/market-data/data/fund/fo_exits_sector_fate.csv')
P31 = P31[P31.sector != 'Index (not a stock)']
F = F[~F.symbol.isin(set(pd.read_csv('/home/claude/market-data/data/fund/fo_exits_sector_fate.csv').query("sector=='Index (not a stock)'").symbol))]
xs = P31.set_index('symbol').sector.map(MAP)
unm = sorted(set(P31.sector) - set(MAP)); print('unmapped NSE sectors:', unm)
ind = info.sector.reindex(c.columns).fillna(xs.reindex(c.columns))
scol = pd.Series([s in surv for s in c.columns], index=c.columns)
out = []
def P(s): print(s); out.append(s)
P(f'F&O symbols {c.shape[1]}, survivors {scol.sum()}, with industry: survivors {ind[scol].notna().sum()}, non-survivors {ind[~scol].notna().sum()}/{(~scol).sum()}')
mkt = r.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum(); ffi = c.ffill()
def fwd(h):
    fr = (ffi.shift(-h) / c - 1) * 100; fm = np.expm1(cm.shift(-h) - cm) * 100
    ok = pd.Series(np.arange(len(c)) + h < len(c), index=c.index)
    return fr.where(ok, axis=0).sub(fm, axis=0)
FW = {h: fwd(h) for h in (20, 60)}
me = pd.Series(c.index.to_period('M'), index=c.index); me = (me != me.shift(-1)).values[:, None]
r63 = c / c.shift(63) - 1
ab50 = (c > c.rolling(50).mean()).astype(float).where(c.notna())
gmed = pd.DataFrame(np.nan, index=c.index, columns=c.columns); peer = gmed.copy()
groups = {g: list(v) for g, v in ind.dropna().groupby(ind.dropna()).groups.items() if len(v) >= 4}
P(f'groups with >=4 F&O names: {len(groups)}')
for g, cols in groups.items():
    m = r63[cols].median(axis=1); nn = r63[cols].notna().sum(axis=1)
    for x in cols: gmed[x] = m.where(nn >= 4)
    s = ab50[cols].sum(axis=1); n = ab50[cols].notna().sum(axis=1)
    for x in cols: peer[x] = ((s - ab50[x].fillna(0)) / (n - ab50[x].notna().astype(int)).replace(0, np.nan)).where(n >= 4)
def ev_table(ev, pl, name):
    rows = []
    for h in (20, 60):
        for era, a0, a1 in [('ALL','2010','2026'),('2010-15','2010','2015'),('2016-20','2016','2020'),('2021-26','2021','2026')]:
            for lab, mask in [('all', None), ('surv', scol), ('nonsurv', ~scol)]:
                def vals(e):
                    x = FW[h].where(e).loc[a0:a1]
                    if mask is not None: x = x.loc[:, mask.values]
                    return x.stack().dropna()
                e, p = vals(ev), vals(pl)
                if len(e) < 5: continue
                dm = FW[h].where(ev).loc[a0:a1].mean(axis=1).dropna()
                t = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 3 else np.nan
                rows.append(dict(h=h, era=era, grp=lab, n=len(e), ev=round(e.mean(), 2), med=round(e.median(), 2), placebo=round(p.mean(), 2), diff=round(e.mean() - p.mean(), 2), t_dates=round(t, 2)))
    T = pd.DataFrame(rows); P(f'\n### {name}\n' + T.to_string(index=False)); return T
strongg = gmed >= 0.15
ev12 = strongg & (r63 <= 0) & me; pl12 = strongg & (r63 > 0) & me
T12 = ev_table(ev12, pl12, 'LEF-12 laggard (3m<=0) in strong group (median 3m>=15%) vs other names same groups')
strong = (c > c.rolling(200).mean()) & (c >= c.rolling(250, min_periods=200).max() * 0.9)
T13 = ev_table(strong & (peer >= 0.6) & me, strong & (peer < 0.4) & me, 'LEF-13 strong stock, peers>=60% >50DMA vs peers<40%')
pd.concat([T12.assign(rule='LEF-12'), T13.assign(rule='LEF-13')]).to_csv(os.path.join(os.path.dirname(__file__), 'r311_table.csv'), index=False)
open(os.path.join(os.path.dirname(__file__), 'r311_out.txt'), 'w').write('\n'.join(out))
