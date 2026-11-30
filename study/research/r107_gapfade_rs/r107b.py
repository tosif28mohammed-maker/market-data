# r107b side check (written before looking): paper top5 with min gap 3% / 4% instead of 2% (fewer trades) — mean/trade, halves, per-day sum
import pandas as pd, numpy as np
T=pd.read_csv('trades.csv')
for mg in [2,3,4]:
    K=T[T.gap>=mg].copy(); K['rk2']=K.groupby('day').gap.rank(ascending=False,method='first'); K=K[K.rk2<=5]
    d=K.groupby('day').pnl.sum(); w=K.pnl[K.pnl>0]; l=K.pnl[K.pnl<=0]
    print(f'min gap {mg}%: trades {len(K)} days {K.day.nunique()} mean {K.pnl.mean():.3f} win {len(w)/len(K)*100:.1f}% avgW {w.mean():.2f} avgL {l.mean():.2f}',
          'H1', round(K[K.half=="Aug-Sep"].pnl.mean(),3),'H2',round(K[K.half=="Oct-Nov"].pnl.mean(),3),'sum/day',round(d.mean(),2),'worst',round(d.min(),2),
          'last20d', round(K[K.day>=sorted(T.day.unique())[-20]].pnl.mean(),3))
# the dropped 2-<mg trades inside current top5
for mg in [3,4]:
    D=T[T.top5&(T.gap<mg)]; print(f'top5 trades with gap<{mg}: n {len(D)} mean {D.pnl.mean():.3f}', 'H1',round(D[D.half=="Aug-Sep"].pnl.mean(),3),'H2',round(D[D.half=="Oct-Nov"].pnl.mean(),3))
