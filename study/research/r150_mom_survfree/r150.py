# r150: survivorship check for r089 MOM12-1 using the F&O universe from nse_hist fo/ (2010-26): includes stocks later removed/delisted.
# Price = futures close (near), daily returns with |r|>25% set to 0 (split/bonus/rollover glitch; F&O stocks have 10-20% bands), no dividends.
# Monthly: rank all F&O stocks present at month-end by 12-1 momentum, top-20, hold 1m; a stock that disappears is exited at its last available price.
# Compare: same procedure restricted to symbols that still exist in today's universe500 (survivor list) -> survivorship gap.
import glob, os, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(['NIFTY', 'BANKNIFTY', 'FINNIFTY', 'MIDCPNIFTY', 'NIFTYNXT50', 'NIFTYIT', 'NIFTYINFRA', 'NIFTYPSE', 'NIFTYMID50', 'NIFTYCPSE', 'CNXIT', 'CNXINFRA', 'CNXPSE', 'BANKEX', 'SENSEX'])]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None)
r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)  # keep NaN for absent symbols (fix 2 Dec 23:40)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna())
present = PX.notna()
surv = set(os.path.basename(f)[:-7] for d in ('u1000', 'u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
me = pd.DatetimeIndex(PX.index.to_series().groupby(PX.index.to_period('M')).last().values)
print('F&O symbols ever', PX.shape[1], 'in today universe', len(set(PX.columns) & surv), 'months', len(me))
def run(n=20, only_surv=False, mode='mom'):
    out = []; prev = set()
    for i in range(12, len(me) - 1):
        d, d2 = me[i], me[i+1]
        live = present.loc[d]; cols = live[live].index
        if only_surv: cols = [c for c in cols if c in surv]
        m = (idx.loc[me[i-1], cols] / idx.loc[me[i-12], cols] - 1).dropna()
        if len(m) < 60: continue
        # forward: last available price up to d2 (delisted -> last price)
        seg = idx.loc[d:d2, cols]
        endp = seg.ffill().iloc[-1]
        fr = (endp / idx.loc[d, cols] - 1).dropna()
        bench = fr.mean()
        pick = list(m.nlargest(n).index) if mode == 'mom' else list(np.random.default_rng(i).choice(m.index, n, replace=False))
        turn = len(set(pick) - prev) / n
        out.append((d, fr.reindex(pick).fillna(0).mean() - turn * 0.0025, bench, len(cols))); prev = set(pick)
    return pd.DataFrame(out, columns=['d', 'p', 'b', 'nuni']).set_index('d')
def st(x):
    cg = (1 + x.p).prod() ** (12 / len(x)) - 1; cb = (1 + x.b).prod() ** (12 / len(x)) - 1; eq = (1 + x.p).cumprod()
    return f"CAGR {cg*100:5.1f} bench {cb*100:5.1f} beat {(x.p > x.b).mean()*100:3.0f}% dd {(eq/eq.cummax()-1).min()*100:6.1f}"
for name, kw in [('MOM12-1 all F&O (surv-free)', {}), ('MOM12-1 survivors only', {'only_surv': True}), ('RANDOM all F&O', {'mode': 'rand'}), ('RANDOM survivors', {'only_surv': True, 'mode': 'rand'})]:
    x = run(**kw)
    print(name.ljust(30), st(x), '|', ' | '.join(f"{a}-{b}: {st(x.loc[a:b])}" for a, b in [('2011', '2015'), ('2016', '2020'), ('2021', '2026')]), '| uni', int(x.nuni.mean()))
