# r154: Gemini test_queue metals/macro rules on data/global (2000-2026, monthly):
# AI-11A5A5: underweight silver vs gold in industrial slowdown (proxy: copper 6m return < 0 / < -10%) -> next 3/6m silver minus gold
# AI-6CF6E6: gold long when dollar index weakens (DXY 3m change < 0 / < -3%) -> next 3/6m gold vs all months
# AI-FD3E10: accumulate gold at 15/20/30% drawdowns from peak -> next 12/24m vs all months
import pandas as pd, numpy as np
def ld(n): return pd.read_csv(f'/home/claude/market-data/data/global/{n}.csv', parse_dates=['date']).set_index('date').close.resample('ME').last()
G, S, Cu, D = ld('CMD_GOLD'), ld('CMD_SILVER'), ld('CMD_COPPER'), ld('FX_DOLLAR_INDEX')
X = pd.DataFrame({'g': G, 's': S, 'cu': Cu, 'dxy': D}).dropna()
for h in (3, 6, 12, 24):
    X[f'g{h}'] = (X.g.shift(-h) / X.g - 1) * 100; X[f's{h}'] = (X.s.shift(-h) / X.s - 1) * 100
X['cu6'] = (X.cu / X.cu.shift(6) - 1) * 100; X['dxy3'] = (X.dxy / X.dxy.shift(3) - 1) * 100; X['gdd'] = (X.g / X.g.cummax() - 1) * 100
X['era'] = np.select([X.index < '2010', X.index < '2018'], ['2000-09', '2010-17'], '2018-26')
print('range', X.index[0].date(), X.index[-1].date(), len(X))
print('\n== AI-11A5A5 silver-gold next 3/6m by copper 6m')
for lab, m in [('cu6<-10', X.cu6 < -10), ('cu6<0', X.cu6 < 0), ('cu6>=0', X.cu6 >= 0), ('all', X.cu6.notna())]:
    x = X[m]; d3 = (x.s3 - x.g3).dropna(); d6 = (x.s6 - x.g6).dropna()
    print(f"{lab:8s} n{len(d6)} s-g 3m {d3.mean():+.2f} 6m {d6.mean():+.2f} (silver ahead {((d6>0).mean()*100):.0f}%) | " + ' '.join(f"{e}:{(g.s6-g.g6).mean():+.1f}" for e, g in x.groupby('era')))
print('\n== AI-6CF6E6 gold next 3/6m by DXY 3m')
for lab, m in [('dxy3<-3', X.dxy3 < -3), ('dxy3<0', X.dxy3 < 0), ('dxy3>=0', X.dxy3 >= 0), ('all', X.dxy3.notna())]:
    x = X[m].dropna(subset=['g6'])
    print(f"{lab:8s} n{len(x)} gold 3m {x.g3.mean():+.2f} 6m {x.g6.mean():+.2f} (up {((x.g6>0).mean()*100):.0f}%) | " + ' '.join(f"{e}:{g.g6.mean():+.1f}" for e, g in x.groupby('era')))
print('\n== AI-FD3E10 gold drawdown buckets -> next 12/24m')
for lo, hi in [(-100, -30), (-30, -20), (-20, -15), (-15, -5), (-5, 0.1)]:
    x = X[(X.gdd > lo) & (X.gdd <= hi)]
    print(f"gold dd {lo}..{hi}: months {len(x)} next12 {x.g12.mean():+.1f} (up {((x.g12>0).mean()*100):.0f}%) next24 {x.g24.mean():+.1f} | years: {sorted(set(x.index.year))[:12]}")
print('today: copper6m %.1f dxy3m %.1f gold dd %.1f' % (X.cu6.iloc[-1], X.dxy3.iloc[-1], X.gdd.iloc[-1]))
