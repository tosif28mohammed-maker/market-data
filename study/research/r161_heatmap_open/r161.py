# r161: AI-697A9F / AI-1F4804 — 9:15-9:20 sector heatmap: if Nifty first 5-min candle positive, buy top gainer stock of top gainer sector at 9:20 close, T +1% / SL -1%, else EOD;
# if Nifty negative, short top loser of top loser sector (T 1% / SL 1%). m5 Aug-Nov 2026 (~3 months), liquid (>= Rs 20cr/day), cost 0.06%. Placebo: random liquid stock same direction.
import glob, os, numpy as np, pandas as pd
IH = '/home/claude/ih/intra/m5'
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
D = {}
for f in glob.glob(f'{IH}/*.csv.gz'):
    s = os.path.basename(f)[:-7]
    if s not in info.index and s != 'NIFTY': continue
    d = pd.read_csv(f, parse_dates=['time'])
    if len(d) < 500: continue
    d['day'] = d.time.dt.normalize()
    if s != 'NIFTY':
        tv = (d.close * d.volume).groupby(d.day).sum().median()
        if tv < 2e8: continue
    D[s] = d
nif = D.pop('NIFTY'); print('liquid stocks', len(D))
days = sorted(set(nif.day))
def first_bar(d, day):
    x = d[d.day == day]
    if len(x) < 10: return None
    return x
rng = np.random.default_rng(4); rows = []
prevc = {s: d.groupby('day').close.last().shift(1) for s, d in D.items()}
for day in days:
    nx = nif[nif.day == day]
    if len(nx) < 10: continue
    nret = nx.close.iloc[0] / nx.open.iloc[0] - 1   # first 5-min candle direction
    rec = {}
    for s, d in D.items():
        x = d[d.day == day]
        if len(x) < 70 or x.time.iloc[0].strftime('%H:%M') != '09:15': continue
        pc = prevc[s].get(day, np.nan)
        if not pc > 0: continue
        rec[s] = (x.close.iloc[0] / pc - 1, x)
    if len(rec) < 100: continue
    df = pd.DataFrame({'r': {s: v[0] for s, v in rec.items()}}); df['sec'] = info.reindex(df.index).sector
    sec = df.groupby('sec').r.mean()
    side = 1 if nret > 0 else -1
    tsec = sec.idxmax() if side == 1 else sec.idxmin()
    cand = df[df.sec == tsec].r
    pick = cand.idxmax() if side == 1 else cand.idxmin()
    for lab, s in [('RULE', pick), ('PLACEBO', rng.choice(df.index))]:
        x = rec[s][1]; ent = x.close.iloc[0]; out = None
        for _, b in x.iloc[1:].iterrows():
            if side == 1:
                if b.low <= ent * 0.99: out = -1.0; break
                if b.high >= ent * 1.01: out = 1.0; break
            else:
                if b.high >= ent * 1.01: out = -1.0; break
                if b.low <= ent * 0.99: out = 1.0; break
        if out is None: out = (x.close.iloc[-1] / ent - 1) * 100 * side
        rows.append(dict(day=day, lab=lab, side=side, s=s, sec=tsec, gap=rec[s][0] * 100, ret=out - 0.06))
R = pd.DataFrame(rows)
print(R.groupby(['lab', 'side']).ret.agg(['size', 'mean', lambda v: (v > 0).mean() * 100]).round(3).to_string())
R['m'] = R.day.dt.to_period('M'); print(R[R.lab == 'RULE'].groupby('m').ret.mean().round(3).to_string())
R.to_csv('/home/claude/market-data/study/research/r161_heatmap_open/r161_trades.csv', index=False)
