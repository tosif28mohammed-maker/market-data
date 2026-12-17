"""r317: auto_test PASS family (RSI2<10 & >200SMA etc., found on survivor panel) re-tested on F&O list 2010-26
(near-futures close, delisted INCLUDED = survivorship-free). Dev = 2010..2024-06; holdout 2024-07+ looked at ONLY for rules
that pass dev (t>=3 after BH-style bar). Event level: excess vs EW F&O, placebo = all stock-days. Portfolio level: 10 slots
equal weight, enter at signal close, exit after h days, cost 0.25% round trip; CAGR/maxDD/worst year vs NIFTY futures."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
NIF = F[F.symbol == 'NIFTY'].groupby('date').fut_close.last().sort_index()
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
NIF = NIF.reindex(PX.index).ffill()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
c = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = c.ffill()
mkt = r.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum()
def rsi(x, n):
    d = x.diff(); up = d.clip(lower=0).ewm(alpha=1/n, adjust=False, min_periods=n).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/n, adjust=False, min_periods=n).mean()
    return 100 - 100 / (1 + up / dn)
R2, R3, R5 = rsi(c, 2), rsi(c, 3), rsi(c, 5)
s200 = c.rolling(200).mean(); e100 = c.ewm(span=100, adjust=False, min_periods=100).mean()
RULES = {
 'A rsi2<10 & >sma200 h5': ((R2 < 10) & (c > s200), 5, R2),
 'A rsi2<10 & >sma200 h10': ((R2 < 10) & (c > s200), 10, R2),
 'A5 rsi2<5 & >sma200 h10': ((R2 < 5) & (c > s200), 10, R2),
 'B rsi3<22 & ema100 up h10': ((R3 < 22) & (e100 > e100.shift(5)), 10, R3),
 'C rsi5<30 falling & >sma200 h10': ((R5 < 30) & (R5 < R5.shift(1)) & (c > s200), 10, R5),
 'D close<ll5 h10': ((c < c.shift(1).rolling(5).min()), 10, R2),
}
DEV_END, HO = '2024-06-30', '2024-07-01'
out = []
def P(s): print(s); out.append(s)
valid = c.notna() & c.shift(200).notna()
for name, (m, h, score) in RULES.items():
    m = m & valid
    fr = (ffi.shift(-h) / c - 1) * 100; fm = np.expm1(cm.shift(-h) - cm) * 100
    ok = pd.Series(np.arange(len(c)) + h < len(c), index=c.index)
    ex = fr.where(ok, axis=0).sub(fm, axis=0)
    plc = ex.where(valid)
    P(f'== {name}')
    for era, a0, a1 in [('DEV 2010-24H1', '2010', DEV_END), ('2010-15', '2010', '2015'), ('2016-20', '2016', '2020'), ('2021-24H1', '2021', DEV_END)]:
        e = ex.where(m).loc[a0:a1]; bd = e.mean(axis=1).dropna(); pl = plc.loc[a0:a1].stack().mean()
        t = bd.mean() / (bd.std() / np.sqrt(len(bd))) * np.sqrt(1 / h)
        raw = fr.where(m & ok.values[:, None]).loc[a0:a1].stack().dropna()
        P(f'  {era}: n{int(e.notna().sum().sum())} excess {e.stack().mean():+.2f} (placebo {pl:+.2f}) t~{t:.1f} | raw win {(raw>0.25).mean()*100:.0f}% avgW {raw[raw>0.25].mean():+.2f} avgL {raw[raw<=0.25].mean():+.2f}')
    # portfolio (dev only), 10 slots
    dates = c.loc[:DEV_END].index; pos = {}; eq = [1.0]; cash_slots = 10
    rr = r.loc[:DEV_END]
    daily = []
    for i, d in enumerate(dates):
        # daily return of held positions
        if pos:
            rets = [rr.at[d, s] if not np.isnan(rr.at[d, s]) else 0.0 for s in pos]
            dr = sum(rets) / 10.0
        else: dr = 0.0
        # exits
        cost = 0.0
        for s in list(pos):
            pos[s] -= 1
            if pos[s] <= 0: del pos[s]; cost += 0.0025 / 2 / 10
        free = 10 - len(pos)
        if free > 0:
            row = m.loc[d]; cands = row[row].index.difference(list(pos))
            if len(cands):
                pick = score.loc[d, cands].sort_values().index[:free]
                for s in pick: pos[s] = h; cost += 0.0025 / 2 / 10
        daily.append(dr - cost)
    eqs = pd.Series(np.cumprod(1 + np.array(daily)), index=dates)
    yrs = len(dates) / 250
    nf = NIF.loc[:DEV_END]; nf = nf / nf.iloc[0]
    dd = (eqs / eqs.cummax() - 1).min() * 100; ddn = (nf / nf.cummax() - 1).min() * 100
    yr = eqs.resample('YE').last().pct_change().fillna(eqs.resample('YE').last().iloc[0] - 1) * 100
    yn = nf.resample('YE').last().pct_change().fillna(nf.resample('YE').last().iloc[0] - 1) * 100
    ew = (1 + mkt.loc[:DEV_END].fillna(0)).cumprod()
    P(f'  EW F&O hold CAGR {(ew.iloc[-1]**(1/yrs)-1)*100:.1f}% DD {(ew/ew.cummax()-1).min()*100:.0f}%')
    P(f'  PORT dev: CAGR {(eqs.iloc[-1]**(1/yrs)-1)*100:.1f}% maxDD {dd:.0f}% worst yr {yr.min():.0f}% | NIFTY fut CAGR {(nf.iloc[-1]**(1/yrs)-1)*100:.1f}% DD {ddn:.0f}% worst {yn.min():.0f}% | yrs beat NIFTY {(yr.values>yn.values).sum()}/{len(yr)}')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r317_out.txt'), 'w').write('\n'.join(out))
