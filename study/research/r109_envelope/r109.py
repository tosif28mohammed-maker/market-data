# ROBOT
# r109 ENV-01 (Hemant Jain 'Envelope strategy', twMfiIEok9o, laptop robot 30 Nov):
#  large caps; Envelope(200 SMA, 14%): buy when close <= SMA200*0.86 (lower band), sell at the UPPER band level
#  fixed at buy time (SMA200_at_buy*1.14, ~+30%); no stop, never short. Claim: 'buy low blue, sell high blue', ~28-30% target.
# Test: top100 by 250d traded value (proxy for large caps), signal on first close below band (prev close above),
#  buy next open, exits: target / max-hold 500d (time) ; variants: stop -20%, target +20%. Control: random top100 stock-days, same exits.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, COST
P = load(); O, H, L, C, A, V = (P[k] for k in 'ohlcav')
r = A / C; O = O; H = H; L = L; C = A
idx = C.index; end = idx[-1]
print('data till', end.date(), 'stocks', C.shape[1])
tv = (P['c'] * V).rolling(250, min_periods=200).median()
rank = tv.rank(axis=1, ascending=False)
top = rank <= 100
sma = C.rolling(200, min_periods=200).mean()
low = sma * 0.86
sig = top & (C <= low) & (C.shift(1) > low.shift(1))
ew = C.pct_change(fill_method=None).where(lambda x: x.abs() < .5).mean(axis=1).fillna(0).add(1).cumprod()
def era(d):
    return '2003-12' if d < pd.Timestamp('2013-01-01') else ('2013-20' if d < pd.Timestamp('2021-01-01') else '2021-26')
Ov, Hv, Lv, Cv = O.values, H.values, L.values, C.values
def run(events, tgt_mode, stop, maxh=500):
    out = []
    for i, j in events:
        if i + 1 >= len(idx): continue
        e = Ov[i + 1, j]
        if not np.isfinite(e) or e <= 0: continue
        T = sma.values[i, j] * 1.14 if tgt_mode == 'band' else e * (1 + tgt_mode)
        S = e * (1 + stop) if stop else -1
        why = 'X'; k_end = min(i + 1 + maxh, len(idx) - 1); px = Cv[k_end, j]; k = k_end
        for k in range(i + 1, k_end + 1):
            if not np.isfinite(Lv[k, j]): continue
            if stop and Lv[k, j] <= S: px = min(Ov[k, j], S) if k > i + 1 else S; why = 'S'; break
            if Hv[k, j] >= T: px = max(Ov[k, j], T) if k > i + 1 else T; why = 'T'; break
        else:
            k = k_end; px = Cv[k, j]
            if not np.isfinite(px): continue
            if k_end == len(idx) - 1: why = 'O'
        ret = (px / e - 1) * 100
        exm = ret - (ew.iloc[k] / ew.iloc[i + 1] - 1) * 100
        out.append(dict(d0=idx[i], ret=ret, why=why, days=k - i, exm=exm, era=era(idx[i]), tpct=(T / e - 1) * 100))
    t = pd.DataFrame(out); t['net'] = t.ret - COST; return t
def line(s, lab):
    if len(s) < 10: return f'  {lab:9s} n={len(s)}'
    w = s[s.net > 0]; l = s[s.net <= 0]
    return (f'  {lab:9s} n={len(s):5d} target={100*(s.why=="T").mean():5.1f}% stop={100*(s.why=="S").mean():5.1f}% time={100*(s.why=="X").mean():5.1f}% open={100*(s.why=="O").mean():4.1f}% '
            f'win={100*len(w)/len(s):5.1f}% avgW={w.net.mean():+.1f} avgL={l.net.mean():+.1f} avg={s.net.mean():+.2f} med={s.net.median():+.2f} days={s.days.mean():.0f} ex_mkt={s.exm.mean():+.2f} per100d={100*s.net.mean()/max(s.days.mean(),1):+.2f}')
ev = list(zip(*np.where(sig.values)))
rng = np.random.default_rng(7)
tv_ok = np.where(top.values & sma.notna().values)
pick = rng.choice(len(tv_ok[0]), size=min(4000, len(tv_ok[0])), replace=False)
ctrl = list(zip(tv_ok[0][pick], tv_ok[1][pick]))
print('signals', len(ev))
for tm, st, name in [('band', 0, 'ENV rule: band target, no stop, 500d'), ('band', -0.20, 'band target, stop -20%'), (0.20, 0, '+20% target, no stop'), (0.20, -0.15, '+20% target, stop -15%')]:
    t = run(ev, tm, st); c = run(ctrl, tm, st)
    print('\n==', name, f'(avg target {t.tpct.mean():.1f}%)')
    print(line(t, 'ALL'))
    for e in ['2003-12', '2013-20', '2021-26']: print(line(t[t.era == e], e))
    for m in (6, 4, 2): print(line(t[t.d0 >= end - pd.DateOffset(months=m)], f'last{m}m'))
    print(line(c, 'CONTROL'))
    for e in ['2003-12', '2013-20', '2021-26']: print(line(c[c.era == e], 'c' + e))
# crisis-excluded
t = run(ev, 'band', 0)
cr = ((t.d0 >= '2008-01-01') & (t.d0 <= '2009-06-30')) | ((t.d0 >= '2020-02-15') & (t.d0 <= '2020-06-30'))
print('\n== band/no-stop, crisis signals removed'); print(line(t[~cr], 'noCrisis')); print(line(t[cr], 'crisisOnly'))
cur = sig.iloc[-15:].stack(); cur = cur[cur]
below = (top.iloc[-1] & (C.iloc[-1] <= low.iloc[-1])); print('\nnow top100 below lower band:', list(below[below].index))
print('signals last 15 days:', list(cur.index))
