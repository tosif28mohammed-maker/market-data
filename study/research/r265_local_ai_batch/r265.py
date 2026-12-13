"""r265 (13 Dec 2026): office-PC local-AI claims (12-13 Dec reads), rules written BEFORE results.
 A Minervini trend template [KzEJsqbAmB0]: c>SMA150 & c>SMA200, SMA150>SMA200, SMA200 > SMA200 21d ago,
   SMA50>SMA150, c>SMA50, c>=1.3*52wLow, c>=0.75*52wHigh. Event = first day template turns on (thin 20d).
   Placebo = stock simply above SMA200 (random-ish comparable days, thin 20d). Does the full template add anything?
 B 'avoid stock after +8-10% day' [nVg_J9_hl7Q]: day return >= +8% (adj) -> fwd 5/20/60 excess. Placebo = all other days same stocks.
 C Triple RSI (Quantified Strategies) [3DZZfYCSVqI] on NIFTY/BANKNIFTY: RSI5<30, RSI5 down 3 days in a row, RSI5 3 days ago <60,
   close>SMA200; exit RSI5>50 (max 15d). Placebo 500 random entries with same >SMA200 filter, same exit.
Costs: 0.25% delivery for A/B; 0.05/0.25 for C. Liquidity D excluded (ni_common).
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin, mfe_mae
P = load(); c = P['a']
F, mkt = fwd(P)
s50, s150, s200 = c.rolling(50).mean(), c.rolling(150).mean(), c.rolling(200).mean()
lo52, hi52 = c.rolling(250).min(), c.rolling(250).max()
tt = (c > s150) & (c > s200) & (s150 > s200) & (s200 > s200.shift(21)) & (s50 > s150) & (c > s50) & (c >= 1.3*lo52) & (c >= 0.75*hi52)
tt = tt & s200.notna() & lo52.notna()
evA = thin(tt & ~tt.shift(1, fill_value=False), 20)
plA = thin((c > s200) & s200.notna() & ~tt, 20)
rows = evaluate(evA, F, 'A_trend_template_on', placebo=plA)
rows += evaluate(thin(tt, 20), F, 'A2_in_template_any', placebo=plA)
r1 = c.pct_change(fill_method=None)
evB = thin((r1 >= 0.08) & (r1 < 0.5), 20)
plB = thin((r1 < 0.08) & (r1 > -0.08) & r1.notna(), 60)
rows += evaluate(evB, F, 'B_plus8_day', placebo=plB)
evB2 = thin((r1 >= 0.08) & (r1 < 0.5) & (c >= 0.98*hi52), 20)
rows += evaluate(evB2, F, 'B2_plus8_at_52wH', placebo=plB)
R = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
cols = ['study', 'h', 'era', 'n', 'dates', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
print(R[[x for x in cols if x in R]].to_string(index=False))
R.to_csv('r265_AB.csv', index=False)

def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    return 100 - 100/(1 + up.ewm(alpha=1/n, adjust=False).mean()/dn.ewm(alpha=1/n, adjust=False).mean())
rng = np.random.default_rng(265)
def trades(C, sig, r5, maxd=15):
    out = []; nxt = -1; n = len(C)
    for i in np.flatnonzero(sig):
        if i <= nxt or i + 1 >= n: continue
        ex = min(i + maxd, n - 1)
        for j in range(i + 1, ex + 1):
            if r5[j] > 50: ex = j; break
        out.append((i, (C[ex]/C[i]-1)*100, ex - i)); nxt = ex
    return out
for IDX in ['NIFTY', 'BANKNIFTY']:
    df = pd.read_csv(f'/home/claude/market-data/data/{IDX}.csv', parse_dates=['date']).set_index('date').sort_index()
    df = df[~df.index.duplicated()]; cc = df.close; C = cc.values
    r5 = rsi(cc, 5); up = (cc > cc.rolling(200).mean()).values
    dn3 = (r5 < r5.shift(1)) & (r5.shift(1) < r5.shift(2)) & (r5.shift(2) < r5.shift(3))
    sig = ((r5 < 30) & dn3 & (r5.shift(3) < 60)).values & up
    sig[:200] = False; R5 = r5.values
    tr = pd.DataFrame(trades(C, sig, R5), columns=['i', 'g', 'd']); tr['date'] = cc.index[tr.i]
    elig = np.flatnonzero(up & (np.arange(len(C)) >= 200)); sims = []
    for _ in range(500):
        pk = np.zeros(len(C), bool); pk[rng.choice(elig, min(len(tr)*3, len(elig)), replace=False)] = True
        pt = trades(C, pk, R5); sims.append(np.mean([x[1] for x in pt[:len(tr)]]))
    sims = np.array(sims)
    print(f'\nC Triple RSI {IDX} {cc.index[200].date()}->{cc.index[-1].date()}: n={len(tr)} avg={tr.g.mean():.2f}% days={tr.d.mean():.1f} '
          f'win={(tr.g>0.05).mean()*100:.0f}% | placebo {sims.mean():.2f} 95p {np.percentile(sims,95):.2f} pctile {100*(sims<tr.g.mean()).mean():.0f}')
    last = cc.index[-1]
    for e, a0, b0 in [('<2013', '1990', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2027'),
                      ('last12m', str((last-pd.DateOffset(months=12)).date()), '2027')]:
        t = tr[(tr.date >= a0) & (tr.date <= b0)]
        print(f'   {e:8s} n={len(t):3d} net05={t.g.mean()-0.05 if len(t) else np.nan:.2f} net25={t.g.mean()-0.25 if len(t) else np.nan:.2f} '
              f'win={(t.g>0.05).mean()*100 if len(t) else np.nan:.0f}% avgW={t.g[t.g>0].mean() if len(t) else np.nan:.2f} avgL={t.g[t.g<=0].mean() if len(t) else np.nan:.2f}')
    tr.to_csv(f'{IDX}_tripleRSI_trades.csv', index=False)
