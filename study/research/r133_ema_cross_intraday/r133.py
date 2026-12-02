# r133: test_queue AI-6C7775 (9/21 EMA cross, 15-min, long+short, gap filter) and AI-360CFA/AI-B9DF33 (7/21 cross; long = next candle high break, SL entry-candle low; short SL cross-candle high; exit reverse cross)
# Intraday only (square-off last bar). EMAs computed on continuous bars (carry across days) like a chart. Cost 0.06% per round trip (stocks MIS) / 0.03% index futures proxy.
# Data: m15 Aug-Nov 2026 (NIFTY? BANKNIFTY + liquid stocks); h1 Nov23-Nov26 as longer proxy (same rules on 1-hour bars)
import glob, os, numpy as np, pandas as pd
IH = '/home/claude/ih/intra'
def load(tf, names=None, min_tv=2e8):
    out = {}
    for f in glob.glob(f'{IH}/{tf}/*.csv.gz'):
        s = os.path.basename(f)[:-7]
        if names and s not in names: continue
        d = pd.read_csv(f, parse_dates=['time'])
        if len(d) < 200: continue
        tv = (d.close * d.volume).groupby(d.time.dt.date).sum().median()
        if s not in ('BANKNIFTY', 'NIFTY', 'NIFTY50') and tv < min_tv: continue
        out[s] = d
    return out
def run(d, fast, slow, mode, cost):
    t = d.time.values; o, h, l, c = (d[k].values for k in ['open', 'high', 'low', 'close'])
    day = d.time.dt.date.values
    ef = pd.Series(c).ewm(span=fast, adjust=False).mean().values; es = pd.Series(c).ewm(span=slow, adjust=False).mean().values
    last = np.r_[day[1:] != day[:-1], True]
    first = np.r_[True, day[1:] != day[:-1]]
    trades = []; pos = 0; ent = sl = 0.0; pending = None
    for i in range(slow * 3, len(c)):
        up = ef[i] > es[i] and ef[i-1] <= es[i-1]; dn = ef[i] < es[i] and ef[i-1] >= es[i-1]
        # manage
        if pos != 0:
            if first[i]:  # should not happen (closed at last bar)
                pos = 0
            elif pos == 1 and l[i] <= sl:
                trades.append((t[i], 1, (sl / ent - 1) * 100 - cost)); pos = 0
            elif pos == -1 and h[i] >= sl:
                trades.append((t[i], -1, (ent / sl - 1) * 100 - cost)); pos = 0
            elif (pos == 1 and dn) or (pos == -1 and up) or last[i]:
                trades.append((t[i], pos, (c[i] / ent - 1) * 100 * pos - cost)); pos = 0
        if pending is not None and pos == 0:
            side, lvl, stp, ttl = pending
            if day[i] != ttl: pending = None
            elif side == 1 and h[i] > lvl and not last[i]:
                ent = max(o[i], lvl); sl = stp; pos = 1; pending = None
                if l[i] <= sl: trades.append((t[i], 1, (sl / ent - 1) * 100 - cost)); pos = 0
        if pos == 0 and not last[i]:
            if mode == 'close':  # AI-6C7775: enter at cross close both sides, gap filter = skip if day gap > 1%
                g = abs(o[i - np.argmax(first[:i+1][::-1])] / c[i - np.argmax(first[:i+1][::-1]) - 1] - 1) if i > 0 else 0
                if g > 0.01: continue
                if up: pos, ent, sl = 1, c[i], -np.inf
                elif dn: pos, ent, sl = -1, c[i], np.inf
            else:  # AI-360CFA long: next candle high break, SL entry candle low; AI-B9DF33 short at cross close, SL cross candle high
                if up: pending = (1, h[i], l[i], day[i])
                elif dn: pos, ent, sl = -1, c[i], h[i]
    return trades
res = []
for tf, cost_s in [('m15', 0.06), ('h1', 0.06)]:
    D = load(tf)
    print(tf, 'instruments', len(D), flush=True)
    for s, d in D.items():
        cost = 0.03 if 'NIFTY' in s else cost_s
        for fast, slow, mode, name in [(9, 21, 'close', 'AI-6C7775 9/21'), (7, 21, 'break', 'AI-360CFA/B9DF33 7/21')]:
            for (tt, side, r) in run(d, fast, slow, mode, cost):
                res.append((tf, name, s, 'index' if 'NIFTY' in s else 'stock', pd.Timestamp(tt), side, r))
R = pd.DataFrame(res, columns=['tf', 'rule', 'sym', 'kind', 't', 'side', 'ret'])
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r133_trades.csv.gz'), index=False)
R['yr'] = R.t.dt.year
def summ(x):
    w = x.ret[x.ret > 0]; l = x.ret[x.ret <= 0]
    return pd.Series(dict(n=len(x), win=round((x.ret > 0).mean()*100, 1), avg=round(x.ret.mean(), 3), gross=round(x.ret.mean() + (0.03 if x.name and 'index' in str(x.name) else 0.06), 3), avgW=round(w.mean(), 3), avgL=round(l.mean(), 3)))
pd.set_option('display.width', 200)
print(R.groupby(['tf', 'rule', 'kind', 'side']).apply(summ, include_groups=False).to_string())
print(R[R.tf == 'h1'].groupby(['rule', 'side', 'yr']).ret.agg(['size', 'mean']).round(3).unstack('yr').to_string())
