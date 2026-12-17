"""r308b: S1 'Nifty shop' (5 most below 20DMA) survivorship-free on F&O list 2010-26 (near-futures close, delisted incl.).
Each day: among F&O stocks with price, 5 most below own 20DMA -> fwd 5/20 excess vs EW F&O; placebo all F&O stock-days.
Also bottom-5 vs bottom 6-20 and liquid big (first 100 by avg OI rank proxy not available -> all F&O). Overlapping daily events (dates are units)."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
c = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = c.ffill()
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
scol = np.array([s in surv for s in c.columns])
mkt = r.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum()
out = []
def Pp(s): print(s); out.append(s)
d20 = c / c.rolling(20).mean() - 1
rk = d20.rank(axis=1)
for h in (5, 20):
    fr = (ffi.shift(-h) / c - 1) * 100; fm = np.expm1(cm.shift(-h) - cm) * 100
    ok = pd.Series(np.arange(len(c)) + h < len(c), index=c.index)
    ex = fr.where(ok, axis=0).sub(fm, axis=0)
    for lab, m in [('bottom5', rk <= 5), ('bottom6-20', (rk > 5) & (rk <= 20)), ('top5 (most above)', rk >= rk.max(axis=1).values[:, None] - 4)]:
        for era, a0, a1 in [('ALL', '2010', '2026'), ('2010-15', '2010', '2015'), ('2016-20', '2016', '2020'), ('2021-26', '2021', '2026')]:
            e = ex.where(m).loc[a0:a1]; bd = e.mean(axis=1).dropna()
            t = bd.mean() / (bd.std() / np.sqrt(len(bd))) * np.sqrt(1 / h)  # overlap-adjusted (~h-day overlap)
            ns = e.loc[:, ~scol].stack().dropna(); sv = e.loc[:, scol].stack().dropna()
            Pp(f'h{h} {lab:18s} {era}: n{int(e.notna().sum().sum())} excess {e.stack().mean():+.2f} med {e.stack().median():+.2f} t~{t:.1f} | surv {sv.mean():+.2f} nonsurv {ns.mean():+.2f} (n{len(ns)})')
# simple portfolio: hold bottom-5 for 5 days, rebalanced every 5 days, cost 0.10% per side on futures
sel = np.arange(len(c)) % 5 == 0
fr5 = (ffi.shift(-5) / c - 1) * 100
port = fr5.where(rk <= 5)[sel].mean(axis=1).dropna() - 0.2; bm = (np.expm1(cm.shift(-5) - cm) * 100)[sel].reindex(port.index)
for era, a0, a1 in [('ALL', '2010', '2026'), ('2010-15', '2010', '2015'), ('2016-20', '2016', '2020'), ('2021-26', '2021', '2026')]:
    p = port.loc[a0:a1]; b = bm.loc[a0:a1]
    Pp(f'port bottom5 5d rebal {era}: per-5d {p.mean():+.2f}% vs EW {b.mean():+.2f}%, win {(p>0).mean()*100:.0f}%, worst {p.min():.1f}%, CAGR {((1+p/100).prod()**(250/5/len(p))-1)*100:.1f}% vs {((1+b/100).prod()**(250/5/len(b))-1)*100:.1f}%')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r308b_out.txt'), 'w').write('\n'.join(out))
