# r155: AI-BC359C — BankNifty sharp rally driven by short covering (5d futures +>=3% with futures OI 5d change <= -10%) -> avoid index longs: next 5/20d Nifty & BankNifty vs rallies with OI rising
import pandas as pd, numpy as np
d = pd.read_csv('/home/claude/market-data/study/research/r146_fut_autocorr_pcr/BANKNIFTY_fo_daily.csv', parse_dates=['date']).set_index('date')
F = pd.concat([pd.read_csv(f) for f in sorted(__import__('glob').glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
oi = F[F.symbol == 'BANKNIFTY'].set_index('date').fut_oi.reindex(d.index)
n = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close.reindex(d.index)
X = pd.DataFrame({'bn': d.spot, 'oi': oi, 'n': n}).dropna()
X['r5'] = (X.bn / X.bn.shift(5) - 1) * 100; X['oi5'] = (X.oi / X.oi.shift(5) - 1) * 100
for h in (5, 20): X[f'bn{h}'] = (X.bn.shift(-h) / X.bn - 1) * 100; X[f'n{h}'] = (X.n.shift(-h) / X.n - 1) * 100
X = X.dropna()
rally = X.r5 >= 3
sc = rally & (X.oi5 <= -10); lb = rally & (X.oi5 >= 5); mid = rally & ~sc & ~lb
# de-cluster: first day of each 10-day window
def first(m): 
    idx = X.index[m]; keep = []; last = None
    for t in idx:
        if last is None or (t - last).days > 14: keep.append(t); last = t
    return keep
for lab, m in [('short-covering rally', sc), ('long build-up rally', lb), ('other rally', mid), ('all days', X.r5.notna())]:
    k = first(m) if lab != 'all days' else X.index
    x = X.loc[k]
    print(f"{lab:22s} n{len(x):4d} BN f5 {x.bn5.mean():+.2f} f20 {x.bn20.mean():+.2f} (up {((x.bn20>0).mean()*100):.0f}%) | Nifty f5 {x.n5.mean():+.2f} f20 {x.n20.mean():+.2f} | eras f20 BN " + ' '.join(f"{e}:{g.bn20.mean():+.1f}" for e, g in x.groupby(np.select([x.index < '2015', x.index < '2021'], ['10-14', '15-20'], '21-26'))))
