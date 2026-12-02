# r128 DHAN-CAM (Dhan YouTube 2 Dec: Camarilla pivots + VWAP intraday watchlist): test Camarilla H3/L3 fade and H4/L4 breakout
# on 1-hour bars, top-300 liquid (class A) stocks, Nov 2023 - Nov 2026. Conservative: if a bar touches stop and target, stop first.
# Entry at the close of the signal bar; exit stop/target/day close. Cost intraday 0.06% round trip (net) — delivery 0.25% shown too.
# Placebo: same-direction entry at the same bar-of-day on all days of that stock, EOD exit (what the hour alone gives).
import glob, os, gzip, numpy as np, pandas as pd
H1 = os.environ.get('H1DIR', '/home/claude/h1')
rows = []; plc = []
for f in sorted(glob.glob(f'{H1}/*.gz')):
    s = os.path.basename(f)[:-3]
    d = pd.read_csv(f, parse_dates=['time']).dropna()
    d = d[d.close > 0]; d['day'] = d.time.dt.date
    g = d.groupby('day')
    daily = g.agg(H=('high', 'max'), L=('low', 'min'), C=('close', 'last'), O=('open', 'first'))
    prev = daily.shift(1)
    rng_ = prev.H - prev.L
    lv = pd.DataFrame({'H3': prev.C + 1.1 * rng_ / 4, 'H4': prev.C + 1.1 * rng_ / 2,
                       'L3': prev.C - 1.1 * rng_ / 4, 'L4': prev.C - 1.1 * rng_ / 2})
    for day, b in g:
        if day not in lv.index or np.isnan(lv.loc[day, 'H3']) or len(b) < 5: continue
        H3, H4, L3, L4 = lv.loc[day, ['H3', 'H4', 'L3', 'L4']]
        o = b.open.iloc[0]
        if not (L3 < o < H3): continue
        hi, lo, cl = b.high.values, b.low.values, b.close.values
        eod = cl[-1]
        # placebo: return from each bar close to EOD
        for i in range(len(b) - 1):
            plc.append((s, day, i, (eod / cl[i] - 1) * 100))
        done = set()
        for i in range(len(b) - 1):
            sig = None
            if 'FS' not in done and hi[i] >= H3 and cl[i] < H3 and cl[i] < H4: sig = ('FADE_S', -1, H4, L3)
            elif 'FL' not in done and lo[i] <= L3 and cl[i] > L3: sig = ('FADE_L', 1, L4, H3)
            elif 'BL' not in done and cl[i] > H4: sig = ('BRK_L', 1, H3, None)
            elif 'BS' not in done and cl[i] < L4: sig = ('BRK_S', -1, L3, None)
            if not sig: continue
            name, dr, stop, tgt = sig
            done.add({'FADE_S': 'FS', 'FADE_L': 'FL', 'BRK_L': 'BL', 'BRK_S': 'BS'}[name])
            e = cl[i]; risk = abs(e - stop)
            if risk <= 0: continue
            if tgt is None: tgt = e + dr * 2 * risk
            out, hit = eod, 'eod'
            for j in range(i + 1, len(b)):
                if (dr == 1 and lo[j] <= stop) or (dr == -1 and hi[j] >= stop): out, hit = stop, 'stop'; break
                if (dr == 1 and hi[j] >= tgt) or (dr == -1 and lo[j] <= tgt): out, hit = tgt, 'tgt'; break
            ret = dr * (out / e - 1) * 100
            rows.append((s, pd.Timestamp(day), i, name, ret, hit, risk / e * 100))
T = pd.DataFrame(rows, columns=['sym', 'day', 'bar', 'setup', 'ret', 'hit', 'risk_pct'])
Pl = pd.DataFrame(plc, columns=['sym', 'day', 'bar', 'r']); Pl['day'] = pd.to_datetime(Pl.day)
T.to_csv(os.path.join(os.path.dirname(__file__), 'r128_trades.csv.gz'), index=False)
pb = Pl.groupby('bar').r.mean()
print(f'trades {len(T)}  stocks {T.sym.nunique()}  days {T.day.min():%Y-%m-%d}..{T.day.max():%Y-%m-%d}')
end = T.day.max()
periods = [('all', T.day.min()), ('2024', None), ('2025', None), ('last6m', end - pd.DateOffset(months=6)), ('last4m', end - pd.DateOffset(months=4)), ('last2m', end - pd.DateOffset(months=2))]
for st in ['FADE_S', 'FADE_L', 'BRK_L', 'BRK_S']:
    x = T[T.setup == st]
    dr = -1 if st.endswith('_S') else 1
    print(f'\n== {st}  n{len(x)}  median risk {x.risk_pct.median():.2f}%')
    for lab, a in periods:
        y = x[x.day.dt.year == int(lab)] if lab.isdigit() else x[x.day >= a]
        if len(y) == 0: continue
        plac = dr * pb.reindex(y.bar).mean()
        w = y.ret[y.ret > 0]; lo_ = y.ret[y.ret <= 0]
        print(f' {lab:7s} n{len(y):6d} tgt {100*(y.hit=="tgt").mean():4.1f}% stop {100*(y.hit=="stop").mean():4.1f}% win {100*(y.ret>0).mean():4.1f}% '
              f'avgW {w.mean():+.2f} avgL {lo_.mean():+.2f} gross {y.ret.mean():+.3f} net(0.06) {y.ret.mean()-0.06:+.3f} placebo {plac:+.3f}')
