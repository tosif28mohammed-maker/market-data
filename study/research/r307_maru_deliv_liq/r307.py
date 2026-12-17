"""r307: r282 C (marubozu near 100d low + delivery qty > 20d avg) deeper — rules fixed before run:
1) split by liquidity class A / B / C (study/results/liq_all.csv);
2) delivery PERCENT version (deliv_pct > its 20d avg) vs delivery QTY version (qty also moves with volume);
3) is it the marubozu? any up day >=2% near 100d low with high delivery qty vs low;
4) volume-only control: marubozu near low with total qty > 20d avg (no delivery info).
Survivor panel 2008-26, buy close, 20/60d excess vs EW, thin 20."""
import sys, glob, numpy as np, pandas as pd, os
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); c = P['a']; O, H, L, V = P['o'], P['h'], P['l'], P['v']
F, mkt = fwd(P, hs=(20, 60))
rng_ = H - L; r1 = c.pct_change(fill_method=None)
maru = (c > O) & ((c - O).abs() >= 0.85 * rng_) & (r1 >= 0.02) & (rng_ > 0)
sup = c <= 1.05 * c.rolling(100).min().shift(1)
D = pd.concat([pd.read_csv(f, usecols=['date', 'symbol', 'series', 'qty', 'deliv_qty', 'deliv_pct']) for f in sorted(glob.glob('/home/claude/nse_hist/deliv/*.csv.gz'))])
D = D[D.series == 'EQ']; D['date'] = pd.to_datetime(D.date)
piv = lambda col: D.pivot_table(index='date', columns='symbol', values=col, aggfunc='last').reindex(index=c.index, columns=c.columns)
DQ, DP, QT = piv('deliv_qty'), piv('deliv_pct'), piv('qty')
hdq = DQ > DQ.rolling(20, min_periods=15).mean(); hdp = DP > DP.rolling(20, min_periods=15).mean(); hq = QT > QT.rolling(20, min_periods=15).mean()
has = DQ.notna()
liq = pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.astype(str).str[0].reindex(c.columns)
out = []
def Pp(s): print(s); out.append(s)
def show(ev, pl, label, cols_mask=None):
    if cols_mask is not None:
        ev = ev & cols_mask.values[None, :]; pl = pl & cols_mask.values[None, :]
    T = pd.DataFrame(evaluate(thin(ev, 20), F, label, hs=(20, 60), placebo=thin(pl, 20)))
    T = T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26'])]
    k = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    Pp(f'\n### {label}\n' + T[k].to_string(index=False))
base = maru & sup
show(base & hdq, base & ~hdq & has, 'C base (r282 repeat, 2008+): maru+support, deliv QTY high vs low')
for cl in 'ABC':
    show(base & hdq, base & ~hdq & has, f'liquidity {cl}', cols_mask=(liq == cl))
show(base & hdp, base & ~hdp & has, 'deliv PERCENT high vs low (maru+support)')
show(base & hq & ~hdp, base & ~hq & has, 'high total volume but deliv% NOT high vs low volume (maru+support)')
up2 = (r1 >= 0.02) & sup & ~maru
show(up2 & hdq, up2 & ~hdq & has, 'non-marubozu up>=2% near low: deliv QTY high vs low')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r307_out.txt'), 'w').write('\n'.join(out))
