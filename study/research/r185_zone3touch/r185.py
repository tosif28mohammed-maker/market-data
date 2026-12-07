# r185 (7 Dec 2026): AI-385B00 + AI-4ECF4A + AI-FA0BAF + AI-73C4A5/17CB3A (one video, same set):
# resistance zone breakout valid only if zone touched >=3 times, breakout close with volume > 1-month avg; stop = recent swing low; target 2R.
# Daily u500 2003-26 (liq D dropped). R = max high of prev 60 days; zone = [0.98R, R]; touches = swing highs (max of +-3 days) inside zone in prev 120 days
# (swing must be >=5 days apart). Signal: close > R first time (prev close <= R). Entry close; stop = min low prev 10 days; target 2R; max 60 days; cost 0.25%.
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60))
H,L,C,V=P['h'],P['l'],P['a'],P['v']
R=H.shift(1).rolling(60,min_periods=60).max()
sw=(H==H.rolling(7,center=True).max())            # swing high (uses +3 future days -> only count swings ending >=4 days before signal)
sw=sw.shift(4).fillna(False).astype(bool)          # swing known by t-1 at latest
Hs=H.shift(4)
sig=(C>R)&(C.shift(1)<=R.shift(1))
volok=V>V.shift(1).rolling(21).mean()
rows=[]
Ca,La=C.values,L.values
for j,s in enumerate(C.columns):
    si=np.where(sig[s].values)[0]
    if len(si)==0: continue
    swv=sw[s].values; hs=Hs[s].values; Rv=R[s].values
    for t in si:
        if t<130 or t+1>=len(C): continue
        r=Rv[t]; w=np.where(swv[t-116:t+1])[0]+t-116   # swing positions (already shifted)
        z=w[(hs[w]>=0.98*r)&(hs[w]<=r*1.0001)]
        # de-dup touches closer than 5 days
        n=0;last=-99
        for q in z:
            if q-last>=5: n+=1; last=q
        e=Ca[t,j]; st=np.nanmin(La[t-10:t,j])
        if not(e>st>0): continue
        risk=(e-st)/e
        if risk>0.15: continue
        tg=e+2*(e-st); out=np.nan; hit=0
        for k in range(t+1,min(t+61,len(C))):
            lo,hi=La[k,j],P['h'].values[k,j]
            if np.isnan(lo): continue
            if lo<=st: out=-risk*100; break
            if hi>=tg: out=2*risk*100; hit=1; break
        else:
            out=(Ca[min(t+60,len(C)-1),j]/e-1)*100
        rows.append((C.index[t],s,n,bool(volok[s].values[t]),risk*100,hit,out-0.25,F[20][1][s].values[t],F[60][1][s].values[t]))
E=pd.DataFrame(rows,columns=['date','sym','touch','vol','risk','hit','net','x20','x60']); E.to_csv('events.csv.gz',index=False)
E['tg']=np.where(E.touch>=3,'3+',E.touch.clip(0,2).astype(str))
def show(d,lab):
    print(f"{lab:26s} n{len(d):6d} tgt {d.hit.mean()*100:4.1f}% net/trade {d.net.mean():+5.2f} x20 {d.x20.mean():+5.2f} x60 {d.x60.mean():+5.2f} risk {d.risk.mean():.1f}")
show(E,'ALL breakouts')
for g in ['0','1','2','3+']:
    for v in [True,False]:
        show(E[(E.tg==g)&(E.vol==v)],f"touch {g} vol>{'avg' if v else 'NOT'}")
print('\n3+ touch & vol, eras / recent:')
X=E[(E.tg=='3+')&E.vol]; Y=E[(E.tg.isin(['0','1']))&E.vol]
for nm,a,b in N.ERAS+[('last6m','2026-06-01','2026-12-31'),('last4m','2026-08-01','2026-12-31'),('last2m','2026-10-01','2026-12-31')]:
    show(X[(X.date>=a)&(X.date<=b)],'3+vol '+nm); show(Y[(Y.date>=a)&(Y.date<=b)],'  0-1 vol '+nm)
# placebo: random stock-days with same stop/target rule not computed; use x20/x60 excess vs all-days mean ~0
