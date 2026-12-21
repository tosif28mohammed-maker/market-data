"""r369c — CHAMPION-3 (1/3 Nifty, 1/3 COMBO20, 1/3 gold) ki girawat 12 rebalance-mahino par. Sirf DEV (<2024-07); niyam nahi badalna, sirf jokhim ka ank sahi karna."""
import sys,os;RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path.insert(0,RT+'/study/champion')
import numpy as np,pandas as pd,champion_v2_survfree as V
P=V.prep();NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0)
R=pd.DataFrame({'N':NB,'C':c,'G':P['g']}).dropna().pct_change().dropna();R=R[R.index<V.HO];ix=R.index;me=np.r_[ix.month[1:]!=ix.month[:-1],False]
def sim(w,m):
    W=np.array([w.get(k,0) for k in 'NCG'],float);v=W.copy();o=[]
    for i,r in enumerate(R.values):
        v=v*(1+r)
        if me[i] and ix[i].month==m: s=v.sum();v=W*(s-np.abs(W*s-v).sum()*.0015)
        o.append(v.sum())
    return pd.Series(o,index=ix)
print(ix[0].date(),ix[-1].date())
for nm,w in {'CHAMPION-3':{'N':1/3,'C':1/3,'G':1/3},'2/3 Nifty+1/3 gold':{'N':2/3,'G':1/3}}.items():
    M=[V.met(sim(w,m)) for m in range(1,13)];K=list(M[0]);print(nm,{k:[round(float(x[k]),3) for x in M] for k in K})
