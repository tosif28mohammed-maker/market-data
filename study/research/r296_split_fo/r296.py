"""r296: LEF-22 (bonus/split -> underperform) survivorship-free on every stock ever in F&O (nse_hist fo/ near futures close 2010-26).
Split/bonus day detected from futures price: 1-day ratio p_t/p_{t-1} within 4% of 1/k for k in (1.5,2,3,4,5,10) or 2/3 (1:2 bonus).
Return series: those days set to 0 (and any other |r|>25% day set 0). Event at close before split day.
Excess vs EW of all F&O stocks. Delisted/removed -> last price carried. Compare survivors vs non-survivors; eras; placebo = random stock-days.
Also check against yfinance list (study/results/events_bonus_split.csv) for detection accuracy."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
q = PX / PX.shift(1)
split = pd.DataFrame(False, index=PX.index, columns=PX.columns)
for k in (1.5, 2, 3, 4, 5, 10):
    split |= ((q * k - 1).abs() <= 0.04)
r = PX.pct_change(fill_method=None)
r = r.where(~split & ((r.abs() <= 0.25) | r.isna()), 0.0)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = idx.ffill()
mkt = r.where(PX.notna()).mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum()
out = []
def P(s): print(s); out.append(s)
P(f'F&O symbols {PX.shape[1]}, days {len(PX)} {PX.index[0].date()}..{PX.index[-1].date()}, detected split/bonus days {int(split.sum().sum())}')
yf = pd.read_csv('/home/claude/market-data/study/results/events_bonus_split.csv', parse_dates=['ex_date'])
yf = yf[(yf.ex_date >= PX.index[0]) & yf.symbol.isin(PX.columns)]
hit = 0
for _, rw in yf.iterrows():
    i = PX.index.searchsorted(rw.ex_date)
    if split[rw.symbol].iloc[max(0, i - 2):i + 3].any(): hit += 1
P(f'yfinance events in F&O window {len(yf)}, detected by futures within +-2d: {hit}')
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
ev = split.shift(-1, fill_value=False)  # close before split day
ev &= PX.notna()
res = {}
for h in (5, 20, 60, 120):
    end = ffi.shift(-h); fr = (end / idx - 1) * 100
    fm = np.expm1(cm.shift(-h) - cm) * 100
    ex = fr.sub(fm, axis=0); ex = ex.where(idx.notna() & pd.Series(np.arange(len(PX)) < len(PX) - h, index=PX.index).values[:, None])
    res[h] = ex
    e = ex.where(ev).stack().dropna()
    pl = ex.stack().dropna()
    s_ = e[[s in surv for s in e.index.get_level_values(1)]]; ns = e[[s not in surv for s in e.index.get_level_values(1)]]
    bydate = ex.where(ev).mean(axis=1).dropna(); t = bydate.mean() / bydate.std() * np.sqrt(len(bydate))
    eras = ' '.join(f"{a}-{b}:{e[(e.index.get_level_values(0)>=a)&(e.index.get_level_values(0)<=b+'-12-31')].mean():+.2f}" for a, b in [('2010','2014'),('2015','2019'),('2020','2022'),('2023','2026')])
    P(f'h{h}: n{len(e)} excess {e.mean():+.2f} med {e.median():+.2f} t {t:.2f} win {(e>0).mean()*100:.0f}% | placebo all stock-days {pl.mean():+.2f} | survivors {s_.mean():+.2f} (n{len(s_)}) non-survivors {ns.mean():+.2f} (n{len(ns)}) | {eras}')
# run-up split
r40 = (idx / idx.shift(40) - 1) * 100 - (np.expm1(cm - cm.shift(40)) * 100).values[:, None]
for lo, hi in [(-999, 0), (0, 25), (25, 999)]:
    m = ev & (r40 > lo) & (r40 <= hi); pm = (r40 > lo) & (r40 <= hi)
    e = res[20].where(m).stack().dropna(); p = res[20].where(pm).stack().dropna()
    e60 = res[60].where(m).stack().dropna(); p60 = res[60].where(pm).stack().dropna()
    P(f' prior40 excess ({lo},{hi}]: 20d {e.mean():+.2f} (n{len(e)}) vs placebo {p.mean():+.2f}; 60d {e60.mean():+.2f} vs {p60.mean():+.2f}')
# short-futures paper idea: sell near future at close before ex, cover after 20d; cost 0.1
e = res[20].where(ev).stack().dropna()
P(f' Short-fut idea 20d (excess terms, cost 0.1): avg {(-e).mean()-0.1:+.2f}%, win {((-e)>0.1).mean()*100:.0f}%, avgW {(-e)[(-e)>0.1].mean():+.2f} avgL {(-e)[(-e)<=0.1].mean():+.2f}')
open('/home/claude/market-data/study/research/r296_split_fo/r296_out.txt', 'w').write('\n'.join(out))
