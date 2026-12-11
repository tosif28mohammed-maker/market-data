"""r260 (11 Dec 2026): auto_test PASS/WEAK short-term mean-reversion rules (international videos, Connors-style) on India.
RULES WRITTEN BEFORE RESULTS (stocks = top-500/1000 panel, liquidity D removed, adj prices, buy at signal-day close, cost 0.25%):
 A  RSI2<10 & close>SMA200            exit: first close > SMA5 (Connors), max 10 days       [AI-8EECAF/14EC85/6AD283]
 A5 RSI2<5  & close>SMA200            same exit                                             [AI-7C920F]
 B  Monday close < Fri close < Thu close (2 down days ending Monday)  exit: close > prev-day high, max 10  [AI-FD5ABF]
 C  close < lowest low of prior 5 days                           exit: close > prev-day high, max 10       [AI-45889F]
 D  close <= hh20 - 0.618*(hh20-ll20) (61.8% retrace of 20d range), hold 15 days fixed         [FC-EC14C9]
 Each also on NIFTY index (data/NIFTY.csv; no cost-free claim: cost 0.05% futures-ish noted separately).
Controls: placebo = same exit/holding from random entry days with same trend filter (A: close>SMA200; others: any day),
 1 entry per stock per 10 days (non-overlap within stock). Eras 2003-12/2013-20/2021-26 + last 2/4/6 months.
Bar: win% (net>0) >= 40%, avg net > placebo with t>2 in every era, avg win vs loss reported.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
import ni_common as nc
P = nc.load()
A = P['a']; H = P['h']; L = P['l']; C = P['c']
COST = 0.25
rng = np.random.default_rng(260)

def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    au = up.ewm(alpha=1/n, adjust=False).mean(); ad = dn.ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100/(1 + au/ad)

def trades_for(a, h, l, sig, mode, maxd=10):
    """a,h,l numpy 1d; sig bool array. returns list of (i_entry, net%)"""
    out = []; n = len(a); nxt = -1
    sma5 = pd.Series(a).rolling(5).mean().values
    for i in np.flatnonzero(sig):
        if i <= nxt or i + 1 >= n: continue
        j_end = min(i + maxd, n - 1); ex = j_end
        if mode == 'fixed15':
            ex = min(i + 15, n - 1)
        else:
            for j in range(i + 1, j_end + 1):
                if mode == 'sma5' and a[j] > sma5[j]: ex = j; break
                if mode == 'phigh' and a[j] > h[j - 1]: ex = j; break
        if np.isnan(a[ex]) or np.isnan(a[i]): continue
        out.append((i, (a[ex]/a[i] - 1)*100 - COST, ex - i))
        nxt = max(ex, i + 9) if mode != 'fixed15' else i + 9
    return out

rules = {}
dates = A.index
dow = dates.dayofweek
rows = []
def run(name, mode, sigfun, placfun):
    T = []; Pl = []
    for s in A.columns:
        a = A[s]; ok = a.notna()
        if ok.sum() < 260: continue
        a_ = a.values; h_ = H[s].values; l_ = L[s].values
        sig = sigfun(a, H[s], L[s]).fillna(False).values & ok.values
        pl = placfun(a, H[s], L[s]).fillna(False).values & ok.values
        # placebo: sample same count of random days from pl-eligible days
        for i, r, d in trades_for(a_, h_, l_, sig, mode): T.append((dates[i], s, r, d))
        cand = np.flatnonzero(pl)
        k = int(sig.sum())
        if k and len(cand):
            pick = np.zeros(len(a_), bool); pick[rng.choice(cand, min(k, len(cand)), replace=False)] = True
            for i, r, d in trades_for(a_, h_, l_, pick, mode): Pl.append((dates[i], s, r, d))
    T = pd.DataFrame(T, columns=['date', 'sym', 'net', 'days']); Pl = pd.DataFrame(Pl, columns=['date', 'sym', 'net', 'days'])
    last = dates.max()
    eras = [('2003-12', '2003', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2026-12-31'),
            ('last6m', str((last - pd.DateOffset(months=6)).date()), '2026-12-31'),
            ('last4m', str((last - pd.DateOffset(months=4)).date()), '2026-12-31'),
            ('last2m', str((last - pd.DateOffset(months=2)).date()), '2026-12-31'), ('ALL', '2003', '2026-12-31')]
    for e, a0, b0 in eras:
        t = T[(T.date >= a0) & (T.date <= b0)]; p = Pl[(Pl.date >= a0) & (Pl.date <= b0)]
        if len(t) < 20: rows.append(dict(rule=name, era=e, n=len(t))); continue
        bd = t.groupby('date').net.mean(); pb = p.net.mean()
        diff = bd - pb
        tt = diff.mean()/(diff.std(ddof=1)/np.sqrt(len(diff))) if len(diff) > 2 else np.nan
        w = t.net[t.net > 0]; lo = t.net[t.net <= 0]
        rows.append(dict(rule=name, era=e, n=len(t), avg_net=round(t.net.mean(), 2), win=round((t.net > 0).mean()*100, 1),
                         avg_win=round(w.mean(), 2), avg_loss=round(lo.mean(), 2), days=round(t.days.mean(), 1),
                         placebo=round(pb, 2), vs_pl=round(t.net.mean()-pb, 2), t_dates=round(tt, 2),
                         pl_win=round((p.net > 0).mean()*100, 1)))
    T.to_csv(f'/home/claude/market-data/study/research/r260_short_mr/{name}_trades.csv.gz', index=False)

up200 = lambda a, h, l: a > a.rolling(200).mean()
anyd = lambda a, h, l: a.notna()
run('A_rsi2_10', 'sma5', lambda a, h, l: (rsi(a, 2) < 10) & up200(a, h, l), up200)
run('A5_rsi2_5', 'sma5', lambda a, h, l: (rsi(a, 2) < 5) & up200(a, h, l), up200)
run('A_below200_rsi2_10', 'sma5', lambda a, h, l: (rsi(a, 2) < 10) & ~up200(a, h, l), lambda a, h, l: ~up200(a, h, l))
mon = pd.Series(dow == 0, index=dates)
run('B_turnTue', 'phigh', lambda a, h, l: mon & (a < a.shift(1)) & (a.shift(1) < a.shift(2)), anyd)
run('C_below_ll5', 'phigh', lambda a, h, l: a < l.shift(1).rolling(5).min(), anyd)
run('D_fib618_20', 'fixed15', lambda a, h, l: a <= h.rolling(20).max() - 0.618*(h.rolling(20).max() - l.rolling(20).min()), anyd)

R = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 200)
print(R.to_string(index=False))
R.to_csv('/home/claude/market-data/study/research/r260_short_mr/r260_out.csv', index=False)

# NIFTY index version (cost 0.05%)
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').sort_index()
nf = nf[~nf.index.duplicated()]
a = nf.close; h = nf.get('high', a); l = nf.get('low', a)
print('\nNIFTY index (cost 0.05), from', a.index.min().date())
for name, mode, sg in [('A_rsi2_10', 'sma5', (rsi(a, 2) < 10) & (a > a.rolling(200).mean())),
                       ('B_turnTue', 'phigh', pd.Series(a.index.dayofweek == 0, index=a.index) & (a < a.shift(1)) & (a.shift(1) < a.shift(2))),
                       ('C_below_ll5', 'phigh', a < l.shift(1).rolling(5).min())]:
    tr = trades_for(a.values, h.values, l.values, sg.fillna(False).values, mode)
    tr = pd.DataFrame(tr, columns=['i', 'net', 'd']); tr['net'] += COST - 0.05; tr['date'] = a.index[tr.i]
    allr = []
    for _ in range(300):
        pk = np.zeros(len(a), bool); pk[rng.choice(np.arange(200, len(a)-11), len(tr), replace=False)] = True
        if name == 'A_rsi2_10':
            pk &= (a > a.rolling(200).mean()).values
        pt = trades_for(a.values, h.values, l.values, pk, mode); allr.append(np.mean([x[1] for x in pt]) + COST - 0.05 if pt else np.nan)
    for e, a0, b0 in [('<2013', '1990', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2026-12-31')]:
        t = tr[(tr.date >= a0) & (tr.date <= b0)]
        if len(t) < 5: continue
        print(f'  {name:12s} {e:8s} n={len(t):4d} avg={t.net.mean():6.2f} win={100*(t.net>0).mean():5.1f} '
              f'win_avg={t.net[t.net>0].mean():5.2f} loss_avg={t.net[t.net<=0].mean():6.2f}')
    print(f'  {name:12s} placebo avg (300 sims) = {np.nanmean(allr):.2f}  95pct={np.nanpercentile(allr,95):.2f}  rule all={tr.net.mean():.2f}')
