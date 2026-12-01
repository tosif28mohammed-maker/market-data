# ROBOT
"""AI-EF2D14.. (TradBuilder 5g3nGHlhpv0): Nifty 15-min two opposite-colour candles -> range;
next candle closes below range low -> short at close; SL range high; TP 3R; exit after 2 candles
(variant X2) or at day end (variant EOD). Data: intraday_hist m5_all NIFTY/BANKNIFTY (Aug-Nov 2026 only).
Cost: 0.03% of price per round trip (futures STT+charges+slip). Controls: mirror long; random short
(any candle close, SL = high of previous 2 candles).
"""
import sys, numpy as np, pandas as pd
rows = []
rng = np.random.default_rng(3)
for name, f in [('NIFTY', '/tmp/ih/m5_all_NIFTY.csv.gz'), ('BANKNIFTY', sys.argv[1] if len(sys.argv) > 1 else None)]:
    if f is None: continue
    d = pd.read_csv(f, parse_dates=['time']).set_index('time')
    m = d.resample('15min', origin='start_day', offset='15min').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
    m = m[(m.index.time >= pd.Timestamp('09:15').time()) & (m.index.time <= pd.Timestamp('15:15').time())]
    for day, g in m.groupby(m.index.date):
        o, h, l, c = (g[k].values for k in ['open', 'high', 'low', 'close'])
        n = len(g)
        def sim(i, side, sl, kind, mode):
            ent = c[i]; risk = (sl - ent) * side * -1 if False else abs(sl - ent)
            if risk <= 0: return
            tp = ent - 3 * risk if side < 0 else ent + 3 * risk
            last = n - 1 if mode == 'EOD' else min(i + 2, n - 1)
            ex = c[last]; hit = 0
            for k in range(i + 1, last + 1):
                if side < 0:
                    if h[k] >= sl: ex = max(sl, o[k]); hit = -1; break
                    if l[k] <= tp: ex = tp; hit = 1; break
                else:
                    if l[k] <= sl: ex = min(sl, o[k]); hit = -1; break
                    if h[k] >= tp: ex = tp; hit = 1; break
            pts = (ent - ex) if side < 0 else (ex - ent)
            rows.append(dict(idx=name, day=day, kind=kind, mode=mode, pts=pts, R=pts / risk,
                             net_pct=pts / ent * 100 - 0.03, tp=hit == 1))
        for i in range(2, n - 1):
            a, b = i - 2, i - 1
            opp = (c[a] > o[a]) != (c[b] > o[b])
            for mode in ['X2', 'EOD']:
                if opp and c[i] < min(l[a], l[b]):
                    sim(i, -1, max(h[a], h[b]), 'sig_short', mode)
                if opp and c[i] > max(h[a], h[b]):
                    sim(i, 1, min(l[a], l[b]), 'mirror_long', mode)
                if rng.random() < 0.15:
                    sim(i, -1, max(h[a], h[b], h[i]), 'rand_short', mode)
R = pd.DataFrame(rows)
T = R.groupby(['idx', 'mode', 'kind']).agg(n=('pts', 'size'), win=('pts', lambda x: round((x > 0).mean() * 100, 1)),
                                           tp_hit=('tp', lambda x: round(x.mean() * 100, 1)),
                                           avg_pts=('pts', 'mean'), avg_R=('R', 'mean'), net_pct=('net_pct', 'mean')).round(3)
R['month'] = pd.to_datetime(R.day).dt.to_period('M')
M = R[R.kind == 'sig_short'].groupby(['idx', 'mode', 'month']).net_pct.agg(['size', 'mean']).round(3)
print(T.to_string()); print(M.to_string())
T.to_csv('/'.join(__file__.split('/')[:-1] + ['nifty15_colour_short_summary.csv']))
