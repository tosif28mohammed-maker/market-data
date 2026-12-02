# r158: survivorship-free re-check (F&O panel, delisted incl., 2010-26) of r127 (EW universe >=10% month -> next 3m) and r041/i28 (breadth thrust: share of stocks +7% in 10d >= T95 -> next 20/60d)
import glob, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c], errors='ignore')
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)  # keep NaN for absent symbols (fix 2 Dec 23:40)
ew = r.mean(axis=1); EWI = (1 + ew.fillna(0)).cumprod()
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close.reindex(EWI.index).ffill()
M = EWI.resample('ME').last(); mr = M.pct_change() * 100; f3 = (M.shift(-3) / M - 1) * 100
X = pd.DataFrame({'mr': mr, 'f3': f3}).dropna()
print('== r127 check: EW F&O month return buckets -> next 3m (EW F&O)')
for lo in (-100, 0, 5, 8, 10):
    hi = {-100: 0, 0: 5, 5: 8, 8: 10, 10: 100}[lo]
    x = X[(X.mr >= lo) & (X.mr < hi)]
    print(f" month {lo:>4}..{hi:<4}: n{len(x):3d} next3m {x.f3.mean():+.2f} (up {((x.f3>0).mean()*100):.0f}%) months: {[d.strftime('%Y-%m') for d in x.index][:12] if lo>=8 else ''}")
print('all months next3m %+.2f' % X.f3.mean())
# breadth thrust
c10 = (PX / PX.shift(10) - 1).where(r.notna())
share = (c10 >= 0.07).sum(axis=1) / c10.notna().sum(axis=1) * 100
f20 = (nf.shift(-20) / nf - 1) * 100; f60 = (nf.shift(-60) / nf - 1) * 100
q95 = share.quantile(0.95); q90 = share.quantile(0.90)
print(f'\n== r041 check: breadth (share +7% in 10d) T95={q95:.1f}% T90={q90:.1f}%')
for lab, thr in [('T95', q95), ('T90', q90)]:
    ev = share[(share >= thr) & (share.shift() < thr)]
    keep = []; last = None
    for t in ev.index:
        if last is None or (t - last).days > 30: keep.append(t); last = t
    a20 = f20.reindex(keep).dropna(); a60 = f60.reindex(keep).dropna()
    print(f" {lab}: events {len(keep)} Nifty f20 {a20.mean():+.2f} (up {((a20>0).mean()*100):.0f}%) f60 {a60.mean():+.2f} | base f20 {f20.mean():+.2f} f60 {f60.mean():+.2f} | dates {[t.strftime('%Y-%m') for t in keep]}")
print('latest share', round(share.iloc[-1], 1), share.index[-1].date())
