# r167: AI-5D8178 / AI-BE2690 (Mahatmaji ORB, -ecnlfaneCQ): F&O stocks, daily 3-point trend (H>H1,L>L1,C>C1)
# + discount open (L1 < O < C1) -> buy break of first 5-min candle high (stop order, no close wait), SL = first candle low, exit 15:20.
# Mirror short: bearish trend + premium open (C1 < O < H1), break of first-candle low, SL first-candle high.
# Data: intraday_hist m5_all (6 Aug - 27 Nov 2026, ~77 days). Cost 0.06% round trip. Worst case: SL hit inside entry bar = loss.
# Controls: plain ORB all F&O stock-days; trend-only; open-only. Skip 'abnormally big' first candle variant (> 2x stock's median first-candle range).
import glob, os, numpy as np, pandas as pd
IH = os.environ.get('IH', '/home/claude/ih/intra/m5_all')
REPO = '/home/claude/market-data'
fo = set(pd.read_csv(f'{REPO}/data/fo_lots.csv').symbol) - {'NIFTY', 'BANKNIFTY', 'FINNIFTY', 'MIDCPNIFTY', 'NIFTYNXT50'}
COST = 0.06
rows = []
for f in sorted(glob.glob(f'{IH}/*.csv.gz')):
    s = os.path.basename(f)[:-7]
    if s not in fo: continue
    d = pd.read_csv(f, parse_dates=['time'])
    d['day'] = d.time.dt.normalize(); d['hm'] = d.time.dt.strftime('%H:%M')
    g = d.groupby('day')
    D = pd.DataFrame({'o': g.open.first(), 'h': g.high.max(), 'l': g.low.min(), 'c': g.close.last(), 'n': g.size(), 'first': g.hm.first()})
    D = D[(D.n >= 70) & (D['first'] == '09:15')]
    D['h1'], D['l1'], D['c1'] = D.h.shift(1), D.l.shift(1), D.c.shift(1)
    D['h2'], D['l2'], D['c2'] = D.h.shift(2), D.l.shift(2), D.c.shift(2)
    fb = d[d.hm == '09:15'].set_index('day')
    D['fbh'], D['fbl'] = fb.high, fb.low
    D['fbr'] = (D.fbh - D.fbl) / D.o * 100
    med = D.fbr.rolling(20, min_periods=10).median().shift(1)
    for day, r in D.dropna().iterrows():
        x = d[(d.day == day) & (d.hm >= '09:20') & (d.hm <= '15:15')]
        if len(x) < 60: continue
        bull = r.h1 > r.h2 and r.l1 > r.l2 and r.c1 > r.c2
        bear = r.h1 < r.h2 and r.l1 < r.l2 and r.c1 < r.c2
        disc = r.l1 < r.o < r.c1; prem = r.c1 < r.o < r.h1
        big = r.fbr > 2 * med.get(day, np.nan) if med.get(day, np.nan) == med.get(day, np.nan) else False
        exitp = x.close.iloc[-1]
        for side in (1, -1):
            lvl, sl = (r.fbh, r.fbl) if side == 1 else (r.fbl, r.fbh)
            hit = x.high.values > lvl if side == 1 else x.low.values < lvl
            if not hit.any(): continue
            i = int(np.argmax(hit)); bar = x.iloc[i]
            ent = max(lvl, bar.open) if side == 1 else min(lvl, bar.open)
            rest = x.iloc[i:]
            stop = rest.low.values <= sl if side == 1 else rest.high.values >= sl
            if stop.any():
                j = int(np.argmax(stop)); px = sl if j > 0 or True else sl
                px = min(sl, rest.open.values[j]) if (side == 1 and j > 0) else (max(sl, rest.open.values[j]) if (side == -1 and j > 0) else sl)
                out = 'SL'
            else:
                px = exitp; out = 'EOD'
            ret = side * (px / ent - 1) * 100 - COST
            risk = abs(ent - sl) / ent * 100
            rows.append(dict(sym=s, day=day, side=side, trend=(bull if side == 1 else bear), open_ok=(disc if side == 1 else prem),
                             big=bool(big), ret=ret, risk=risk, R=ret / risk if risk > 0 else np.nan, out=out))
T = pd.DataFrame(rows); T.to_csv('r167_trades.csv.gz', index=False)
def st(t, name):
    if len(t) < 10: return f'{name:38s} n={len(t)}'
    w = t[t.ret > 0]; l = t[t.ret <= 0]
    mon = t.groupby(t.day.dt.to_period('M')).ret.mean().round(2).to_dict()
    return (f'{name:38s} n={len(t):5d} win={len(w)/len(t)*100:5.1f}% avg={t.ret.mean():+.3f}% med={t.ret.median():+.3f} '
            f'avgW={w.ret.mean():+.2f} avgL={l.ret.mean():+.2f} R={t.R.mean():+.3f} SL%={(t.out=="SL").mean()*100:.0f} days={t.day.nunique()} | ' +
            ' '.join(f'{str(k)[-2:]}:{v:+.2f}' for k, v in mon.items()))
print('F&O stocks', T.sym.nunique(), 'days', T.day.nunique(), T.day.min().date(), T.day.max().date())
for side, nm in ((1, 'LONG'), (-1, 'SHORT')):
    t = T[T.side == side]
    print(f'--- {nm}')
    print(st(t, 'plain ORB (all F&O stock-days)'))
    print(st(t[t.trend], 'trend only'))
    print(st(t[t.open_ok], 'open filter only'))
    print(st(t[t.trend & t.open_ok], 'CLAIM: trend + discount/premium open'))
    print(st(t[t.trend & t.open_ok & ~t.big], 'CLAIM + skip big first candle'))
c = T[T.trend & T.open_ok]
print('--- CLAIM both sides'); print(st(c, 'both'))
# placebo: random same-count sample from plain ORB, same side mix, 500 draws
rng = np.random.default_rng(7); base = T
pl = [base.sample(len(c), random_state=int(rng.integers(1e9))).ret.mean() for _ in range(500)]
print(f'placebo mean {np.mean(pl):+.3f}, claim pct-rank {(np.array(pl) < c.ret.mean()).mean()*100:.0f}%')
