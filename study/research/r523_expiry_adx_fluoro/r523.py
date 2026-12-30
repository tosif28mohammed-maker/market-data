"""r523 (30 Dec 2026 source run) — 3 expert claims.
T1 AI-59C8C3 (Zee Business): expiry din, agar pichhla din day-high ke paas band hua (close top 10% range), to subah ke uchhal par sell.
   Nifty 1-min (Kaggle 2015-May26) + m5_all (Aug-Dec 26). Short at 09:45 if 09:15-09:45 up (bounce), cover 15:25. Cost 0.03% (futures).
   Controls: same setup non-expiry days; all expiry days; placebo random days. Dev <2024-07, holdout >=2024-07.
T2 AI-E90832/F7CA97/94AE17 (CodeTrading): ADX(14) regime switch: >20 trend mode (close>LR50 & slope>0 => long), <16 range mode
   (close crosses above lower BB20 & RSI14<40 => long, exit at middle band or 10 din), 16-20 no trade. Daily, NIFTY + BANKNIFTY 2008-26.
   vs plain trend (no ADX) vs B&H. Cost 0.1% per switch (ETF).
T3 AI-FAC02C (CNBC Awaaz): garmi (Mar-May) me refrigerant gas (NAVINFLUOR, SRF, GUJFLUORO/FLUOROCHEM) cooling appliance (VOLTAS, BLUESTARCO, WHIRLPOOL) se behtar.
"""
import sys, numpy as np, pandas as pd
R = '/home/claude/market-data'; sys.path.insert(0, f'{R}/scripts'); import fail_why_lib as fw
HO = pd.Timestamp('2024-07-01'); rng = np.random.default_rng(523)
def tstat(x): x = np.asarray(x, float); x = x[~np.isnan(x)]; return (x.mean(), x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan, len(x))
def show(name, x):
    m, se, n = tstat(x); print(f'  {name:42s} n={n:4d} mean={m:+.3f}% t={m/se if se else np.nan:+.2f} win={np.mean(np.asarray(x)>0)*100:.0f}%')
# ---------------- T1
print('=== T1 expiry-day prev-close-at-high -> sell morning bounce (Nifty) ===')
a = pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz', parse_dates=['date']).rename(columns={'date': 'time'})
b = pd.read_csv('/tmp/ih/NIFTY.csv.gz', parse_dates=['time']); b = b[b.time > a.time.max()]
m = pd.concat([a, b]).set_index('time').sort_index(); m['d'] = m.index.normalize()
g = m.groupby('d'); day = pd.DataFrame({'o': g.open.first(), 'h': g.high.max(), 'l': g.low.min(), 'c': g.close.last()})
def px(t):
    s = m.between_time(t, t); return s.groupby('d').close.first()
day['p945'] = px('09:45'); day['p1525'] = m.between_time('15:15', '15:29').groupby('d').close.last()
day['pc'] = day.c.shift(); day['prev_top'] = (day.c - day.l) / (day.h - day.l)
day['prev_top'] = day.prev_top.shift() >= 0.9
day['bounce'] = (day.p945 > day.pc) & (day.p945 > day.o)
cal = pd.Series(day.index)
def exp_days(cal):
    out = set(); c = cal.copy()
    # monthly (last Thu) till 2019-02-10; weekly Thu 2019-02-11..2025-08-31; weekly Tue from 2025-09-01
    for wk, g in c.groupby(c.dt.to_period('W-SUN')):
        g = list(g); d0 = g[0]
        if d0 < pd.Timestamp('2019-02-11'):
            continue
        tgt = 1 if d0 >= pd.Timestamp('2025-09-01') else 3
        cand = [x for x in g if x.dayofweek <= tgt]
        if cand: out.add(max(cand))
    for mo, g in c[c < pd.Timestamp('2019-02-11')].groupby(c.dt.to_period('M')):
        last = (mo.to_timestamp() + pd.offsets.MonthEnd(0)); 
        while last.dayofweek != 3: last -= pd.Timedelta(days=1)
        cand = g[g <= last]
        if len(cand): out.add(cand.iloc[-1])
    return out
E_ = exp_days(cal); day['exp'] = day.index.isin(E_)
day['short'] = (day.p945 / day.p1525 - 1) * 100 - 0.03   # short 9:45 -> cover 15:25
day = day.dropna(subset=['short'])
for era, sl in [('DEV 2015-Jun24', day.index < HO), ('HOLD Jul24-Dec26', day.index >= HO), ('weekly era 2019+ DEV', (day.index < HO) & (day.index >= '2019-02-11'))]:
    d = day[sl]; print(' ', era)
    show('SETUP exp & prev_top & bounce', d.short[d.exp & d.prev_top & d.bounce])
    show('ctrl: exp & prev_top (no bounce cond)', d.short[d.exp & d.prev_top])
    show('ctrl: non-exp & prev_top & bounce', d.short[~d.exp & d.prev_top & d.bounce])
    show('ctrl: all expiry days', d.short[d.exp])
    show('ctrl: all days', d.short)
d = day[day.index < HO]; k = (d.exp & d.prev_top & d.bounce).sum(); real = d.short[d.exp & d.prev_top & d.bounce].mean()
pl = [d.short.sample(k, random_state=int(rng.integers(1e9))).mean() for _ in range(2000)]
print(f'  placebo (random {k} days DEV): real {real:+.3f} pct-rank {np.mean(np.array(pl) < real)*100:.0f}')
tr = day[day.exp & day.prev_top & day.bounce]
rep = fw.check(pd.DataFrame({'entry_date': tr.index, 'exit_date': tr.index, 'ret': tr.short.values}), 'T1 expiry sell'); print(rep['text'][:900])
# ---------------- T2
print('\n=== T2 ADX regime switch (daily) ===')
def ind(df):
    h, l, c = df.high, df.low, df.close; tr_ = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    up, dn = h.diff(), -l.diff(); pdm = np.where((up > dn) & (up > 0), up, 0); ndm = np.where((dn > up) & (dn > 0), dn, 0)
    w = lambda s: pd.Series(s, index=df.index).ewm(alpha=1/14, adjust=False).mean()
    atr = w(tr_); pdi = 100 * w(pdm) / atr; ndi = 100 * w(ndm) / atr; dx = 100 * (pdi - ndi).abs() / (pdi + ndi); adx = dx.ewm(alpha=1/14, adjust=False).mean()
    x = np.arange(50); lr = c.rolling(50).apply(lambda y: np.polyval(np.polyfit(x, y, 1), 49), raw=True)
    sl = c.rolling(50).apply(lambda y: np.polyfit(x, y, 1)[0], raw=True)
    mid = c.rolling(20).mean(); lo = mid - 2 * c.rolling(20).std()
    dd = c.diff(); rs = dd.clip(lower=0).ewm(alpha=1/14, adjust=False).mean() / (-dd.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean(); rsi = 100 - 100 / (1 + rs)
    return adx, lr, sl, mid, lo, rsi
def perf(pos, r, name):
    pos = pos.shift(1).fillna(0); sw = pos.diff().abs().fillna(0); net = pos * r - sw * 0.001
    for era, a_, b_ in [('DEV', '2008-01-01', '2024-06-30'), ('HOLD', '2024-07-01', '2026-12-31')]:
        n = net[a_:b_]; eq = (1 + n).cumprod(); yrs = len(n) / 248; cagr = eq.iloc[-1] ** (1 / yrs) - 1; dd = (eq / eq.cummax() - 1).min()
        yr = n.groupby(n.index.year).apply(lambda s: (1 + s).prod() - 1)
        print(f'  {name:22s} {era}: CAGR {cagr*100:5.1f}% maxDD {dd*100:6.1f}% worst-yr {yr.min()*100:6.1f}% in-mkt {pos[a_:b_].mean()*100:3.0f}% sw/yr {sw[a_:b_].sum()/yrs:4.1f}')
for sym in ['NIFTY', 'BANKNIFTY']:
    df = pd.read_csv(f'{R}/data/{sym}.csv', parse_dates=['date']).set_index('date').sort_index(); df = df[df.close > 0]
    adx, lr, sl, mid, lo, rsi = ind(df); c = df.close; r = c.pct_change().fillna(0)
    trend = ((c > lr) & (sl > 0)).astype(float)
    rng_ent = (c > lo) & (c.shift() <= lo.shift()) & (rsi < 40)
    pos = pd.Series(0.0, index=df.index); held = 0; cnt = 0
    for i in range(len(df)):
        a_ = adx.iloc[i]
        if held == 2:  # range trade open
            cnt += 1
            if c.iloc[i] >= mid.iloc[i] or cnt >= 10: held = 0
        if held != 2:
            if a_ > 20: held = 1 if trend.iloc[i] else 0
            elif a_ < 16 and rng_ent.iloc[i]: held = 2; cnt = 0
            elif a_ < 20: held = 0 if held == 1 else held
        pos.iloc[i] = 1.0 if held else 0.0
    print(sym)
    perf(pos, r, 'ADX switch'); perf(trend, r, 'plain trend LR50'); perf(pd.Series(1.0, index=df.index), r, 'buy&hold')
    # only range-mode piece
    rp = pos.where(adx.shift(0) < 20, 0)
# ---------------- T3
print('\n=== T3 refrigerant gas vs cooling appliance, Mar-May ===')
def ld(s):
    for u in ['u1000', 'u2000']:
        try:
            d = pd.read_csv(f'/home/claude/u500/{u}/daily/{s}.csv.gz', parse_dates=['date']).drop_duplicates('date').set_index('date').adj; return d[d > 0]
        except FileNotFoundError: pass
gas = pd.concat({s: ld(s) for s in ['NAVINFLUOR', 'SRF', 'FLUOROCHEM']}, axis=1).resample('ME').last().pct_change(fill_method=None)
coo = pd.concat({s: ld(s) for s in ['VOLTAS', 'BLUESTARCO', 'WHIRLPOOL']}, axis=1).resample('ME').last().pct_change(fill_method=None)
nif = pd.read_csv(f'{R}/data/NIFTY.csv', parse_dates=['date']).set_index('date').close.resample('ME').last().pct_change()
spr = (gas.mean(axis=1) - coo.mean(axis=1)) * 100; spr = spr.dropna(); spr = spr['2008':]
nav_ex = (gas.NAVINFLUOR - nif) * 100
summer = spr.index.month.isin([3, 4, 5])
for era, s_ in [('DEV <Jul24', spr.index < HO), ('HOLD', spr.index >= HO)]:
    print(' ', era); show('gas-cool spread Mar-May (monthly)', spr[s_ & summer]); show('gas-cool spread other months', spr[s_ & ~summer])
    nv = nav_ex.reindex(spr.index); show('NAVINFLUOR - Nifty Mar-May', nv[s_ & summer]); show('NAVINFLUOR - Nifty other', nv[s_ & ~summer])
yr = spr[summer].groupby(spr[summer].index.year).sum(); print('  per-year Mar-May spread sum:', ' '.join(f'{y}:{v:+.0f}' for y, v in yr.items()))
print('  years positive:', (yr > 0).sum(), '/', len(yr))
