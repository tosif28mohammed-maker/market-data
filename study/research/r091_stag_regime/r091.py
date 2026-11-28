# r091 (28 Nov): i137 next step — stagnation exit (day 8, max high < +3%/+5%) ONLY when market weak on day 8.
# RULE fixed before results: weak = Nifty close < its 50DMA on day 8 (alt: EW-universe < 50DMA). Entries as r087.
import sys; sys.path.insert(0,'/home/claude/market-data/study')
import numpy as np, pandas as pd, ni_common as nc
P=nc.load(); C=P['a']; H=P['h']; L=P['l']
syms=C.columns; idx=C.index
nf=pd.read_csv('data/NIFTY.csv',parse_dates=['date']).set_index('date'); nf=nf['adj'].where(nf['adj']>0,nf['close']); nf=nf[~nf.index.duplicated()].reindex(idx).ffill()
weakN=(nf<nf.rolling(50).mean()).values
ew=(1+C.pct_change().clip(-0.4,0.4).mean(axis=1).fillna(0)).cumprod(); weakE=(ew<ew.rolling(50).mean()).values
hi20=C.rolling(20).max().shift(1); ma50=C.rolling(50).mean()
sigs={'breakout20':(C>hi20)&(C>ma50)&(ma50>ma50.shift(20)),'dip_uptrend':(C>ma50)&(C/C.shift(5)-1<-0.03)&(ma50>ma50.shift(20))}
COST=0.25
def run(sig,SL=0.07,TG=0.15,MAX=30,day=8,need=0.03):
    S=sig.values; c=C.values; h=H.values; l=L.values; out=[]
    for j in range(len(syms)):
        nxt=-1
        for i in np.where(S[:,j])[0]:
            if i<=nxt or i+MAX+1>=len(idx) or np.isnan(c[i,j]): continue
            e=c[i,j]; resA=None; resB=None; stag=False; wN=wE=False
            for k in range(i+1,i+MAX+1):
                if np.isnan(c[k,j]): break
                if resA is None:
                    if l[k,j]<=e*(1-SL): resA=(-SL,k-i)
                    elif h[k,j]>=e*(1+TG): resA=(TG,k-i)
                if k-i==day and resA is None:
                    if np.nanmax(h[i+1:k+1,j])<e*(1+need): stag=True; resB=(c[k,j]/e-1,day); wN=weakN[k]; wE=weakE[k]
                if resA is not None: break
            if resA is None: resA=(c[min(i+MAX,len(idx)-1),j]/e-1,MAX)
            if resB is None: resB=resA
            out.append((idx[i],resA[0]*100-COST,resA[1],resB[0]*100-COST,resB[1],stag,wN,wE))
            nxt=i+resA[1]
    T=pd.DataFrame(out,columns=['d','retA','daysA','retB','daysB','stag','wN','wE'])
    for w in ['wN','wE']:
        use=T.stag&T[w]; T['ret_'+w]=np.where(use,T.retB,T.retA); T['days_'+w]=np.where(use,T.daysB,T.daysA)
    return T
for name,sig in sigs.items():
  for need in (0.03,0.05):
    T=run(sig,need=need)
    print(f'=== {name} day8 need +{need*100:.0f}% | N {len(T)} stag {T.stag.mean()*100:.0f}% (of stag: weakNifty {T[T.stag].wN.mean()*100:.0f}%)')
    for era,a,b in nc.ERAS+[('last6m','2026-05-01','2026-12-31'),('last4m','2026-07-01','2026-12-31'),('last2m','2026-09-01','2026-12-31')]:
        t=T[(T.d>=a)&(T.d<=b)]
        if len(t)<10: continue
        s=t[t.stag]; sw=s[s.wN]; ss=s[~s.wN]
        pdy=lambda r,dd: r.sum()/dd.sum()
        print(f' {era:9s} N{len(t):6d} avg A {t.retA.mean():+.2f} B {t.retB.mean():+.2f} BweakN {t.ret_wN.mean():+.2f} BweakE {t.ret_wE.mean():+.2f} | per-day A {pdy(t.retA,t.daysA):+.3f} B {pdy(t.retB,t.daysB):+.3f} wN {pdy(t.ret_wN,t.days_wN):+.3f} | stag&weak N{len(sw)} keep {sw.retA.mean():+.2f} exit {sw.retB.mean():+.2f} ; stag&strong N{len(ss)} keep {ss.retA.mean():+.2f} exit {ss.retB.mean():+.2f}')
