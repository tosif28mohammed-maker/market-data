"""r359b: WEEKLY IC ki sandeh-jaanch (pehle likha): bech +-100/150/200, wing = bech + 100/150/200; kharch 2 / 4 / 6 pt (asli ~4 pt: brokerage+STT+slippage);
saal-war; PASS: >=2/3 roop me kharch 4 pt ke baad dev aur holdout dono +, aur koi saal -risk ke 1.5 guna se zyada nahi."""
import numpy as np,pandas as pd,glob
exec(open('r359.py').read().split('# --- B/C condor')[0])
rows=[]
for e in EXP:
    if e not in days: continue
    i=days.index(e)
    if i==0: continue
    d0=days[i-1]
    if d0 not in SPOT.index or e not in SPOT.index: continue
    sp=float(SPOT[d0]);atm=round(sp/50)*50;se=float(SPOT[e])
    def ex(k,ot):
        v=px(e,1515,ot,k);return v if v==v else max(0,(se-k) if ot=='C' else (k-se))
    for sh in (100,150,200):
        for w in (100,150,200):
            a=[px(d0,1515,'C',atm+sh),px(d0,1515,'P',atm-sh),px(d0,1515,'C',atm+sh+w),px(d0,1515,'P',atm-sh-w)]
            if np.isnan(a).any(): continue
            cr=a[0]+a[1]-a[2]-a[3];cl=ex(atm+sh,'C')+ex(atm-sh,'P')-ex(atm+sh+w,'C')-ex(atm-sh-w,'P')
            rows.append(dict(e=e,sh=sh,w=w,gross=cr-cl,risk=w-cr))
X=pd.DataFrame(rows);X['y']=X.e.dt.year
out=[]
for (sh,w),x in X.groupby(['sh','w']):
    for c in (2,4,6):
        n=x.gross-c;dv=x.e<'2024';out.append(dict(bech=sh,wing=w,kharch=c,n=len(x),dev=round(n[dv].mean(),1),hold=round(n[~dv].mean(),1),jeet=round((n>0).mean(),2),bura=round(n.min(),0),risk=round(x.risk.mean(),0),hafta_pct=round(n.mean()/x.risk.mean()*100,1),
            saal=' '.join(f"{y%100}:{v:+.0f}" for y,v in n.groupby(x.y).sum().items())))
T=pd.DataFrame(out);T.to_csv('r359b_grid.csv',index=False);pd.set_option('display.width',250);print(T[T.kharch==4].to_string(index=False))
c4=T[T.kharch==4];print('\nkharch 4 pt: roop jahan dev aur hold dono +:',((c4.dev>0)&(c4.hold>0)).sum(),'/',len(c4))
