# r162: AS-03 (Allocate Smartly) "equity-curve on/off": switch a strategy OFF (cash 6%/yr) when its own equity curve is below its N-month SMA.
# RULES WRITTEN BEFORE RESULTS. Base strategies (survivorship-free F&O, nse_hist fo/, 2011-26, monthly):
#  S1 = MOM12-1 top-20 (r150 procedure, 0.25% cost x turnover); S2 = EW all F&O (market); S3 = random-20 (control).
#  Filter A: strategy equity < its own SMA(N) at month-end -> next month cash (6%/yr), N in 6/10/12. Paper equity still tracked while OFF.
#  Filter B (relative): momentum vs EW relative curve < SMA(N) -> hold EW instead of momentum.
#  Competitor C: classic market filter: EW market equity < SMA(10) -> cash (same as Filter A on S2).
#  Switch cost 0.25% each OFF->ON or ON->OFF. Eras 2011-15/2016-20/2021-26. Verdict by CAGR AND max DD vs unfiltered, all eras.
import sys; sys.path.insert(0, '/home/claude/market-data/study/research/r150_mom_survfree')
import glob, os, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
IDXS = ['NIFTY', 'BANKNIFTY', 'FINNIFTY', 'MIDCPNIFTY', 'NIFTYNXT50', 'NIFTYIT', 'NIFTYINFRA', 'NIFTYPSE', 'NIFTYMID50', 'NIFTYCPSE', 'CNXIT', 'CNXINFRA', 'CNXPSE', 'BANKEX', 'SENSEX']
F = F[~F.symbol.isin(IDXS)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna()); present = PX.notna()
me = pd.DatetimeIndex(PX.index.to_series().groupby(PX.index.to_period('M')).last().values)
rows = []; prev = set(); prevr = set()
for i in range(12, len(me) - 1):
    d, d2 = me[i], me[i+1]; live = present.loc[d]; cols = live[live].index
    m = (idx.loc[me[i-1], cols] / idx.loc[me[i-12], cols] - 1).dropna()
    if len(m) < 60: continue
    endp = idx.loc[d:d2, cols].ffill().iloc[-1]; fr = (endp / idx.loc[d, cols] - 1).dropna()
    pick = list(m.nlargest(20).index); turn = len(set(pick) - prev) / 20; prev = set(pick)
    rp = list(np.random.default_rng(i).choice(m.index, 20, replace=False)); tr = len(set(rp) - prevr) / 20; prevr = set(rp)
    rows.append((d2, fr.reindex(pick).fillna(0).mean() - turn * .0025, fr.mean(), fr.reindex(rp).fillna(0).mean() - tr * .0025))
R = pd.DataFrame(rows, columns=['d', 'MOM', 'EW', 'RND']).set_index('d')
CASH = 0.06 / 12; SW = 0.0025
def filt(x, N, sig=None, alt=None):
    eq = (1 + x).cumprod(); s = eq if sig is None else sig
    on = (s >= s.rolling(N).mean()).shift(1).fillna(True).astype(bool)  # decided at prior month-end
    altr = pd.Series(CASH, index=x.index) if alt is None else alt
    out = x.where(on, altr); flips = on.astype(int).diff().abs().fillna(0)
    return out - flips * SW, on.mean()
def st(x):
    eq = (1 + x).cumprod(); cg = eq.iloc[-1] ** (12 / len(x)) - 1
    return cg * 100, (eq / eq.cummax() - 1).min() * 100
ERAS = [('2011', '2015'), ('2016', '2020'), ('2021', '2026')]
def line(name, x, onfrac=1.0):
    c, dd = st(x); s = f"{name:34s} CAGR {c:5.1f} DD {dd:6.1f} on {onfrac*100:3.0f}% |"
    for a, b in ERAS:
        cc, dd2 = st(x.loc[a:b]); s += f" {a}-{b[2:]}: {cc:5.1f}/{dd2:6.1f}"
    print(s)
print('months', len(R), R.index[0].date(), R.index[-1].date())
for col in ['MOM', 'EW', 'RND']:
    line(col + ' unfiltered', R[col])
    for N in (6, 10, 12):
        y, f = filt(R[col], N); line(f'{col} own-curve<SMA{N} -> cash', y, f)
    y, f = filt(R[col], 10, sig=(1 + R.EW).cumprod()); line(f'{col} EW-market<SMA10 -> cash', y, f)
for N in (6, 10, 12):
    rel = (1 + R.MOM - R.EW).cumprod()
    y, f = filt(R.MOM, N, sig=rel, alt=R.EW); line(f'MOM rel-curve<SMA{N} -> EW', y, f)
