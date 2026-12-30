"""r536 (30 Dec 2026 raat deep, AI-043445 IBBM 'wheel with futures'): mahina-expiry ke agle din 10:00 par mahine ka put becho, delta<=25 (data ATM±10 = ±500pt tak); hafte ka OTM put hedge (budget = mahine ke credit ka 5%).
Data HF vigneshvi NIFTY MONTH + WEEK 1-min (Dec2020-Dec2025). Delta = BS put delta data ke iv se (r=6.5%).
PEHLE LIKHA: roop A naked hold-to-expiry; B stop put >=3x credit; C = A + weekly hedge 5% (har hafte ke shuru me, budget 5%/hafte); D = A + hedge 5% kul (mahine me baanta).
 ITM-50 par futures badalna (claim) — data se nahi (futures nahi); us jagah B ka stop.
 Kharch 1pt/tang har taraf. DEV 2021..2024-06, HOLD 2024-07..2025-12. PASS: DEV ausat>0 t>=2, HOLD >0, jeet% aur ausat jeet/haar likhna, sabse bura mahina.
 Tulna: Nifty future 1 lot same mahina (spot change) — put sell sirf 'kam beta' ho to matlab."""
import glob,numpy as np,pandas as pd
from math import log,sqrt
from scipy.stats import norm
B='/home/claude/hf/opt/NIFTY/'
def load(kind):
    fs=[B+kind+f'/ATM{"" if k==0 else ("%+d"%k)}_PE.parquet' for k in range(-10,1)]
    P=pd.concat([pd.read_parquet(f,columns=['datetime','close','iv','strike_price','spot']) for f in fs])
    P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute
    return P[(P.hm>=915)&(P.hm<=1515)].drop_duplicates(['t','strike_price']).sort_values('t')
M=load('MONTH');Wk=load('WEEK')
days=sorted(M.d.unique());dset=set(days)
def last_wd(y,m,wd):
    e=(pd.Timestamp(y,m,1)+pd.offsets.MonthEnd(0));
    while e.weekday()!=wd: e-=pd.Timedelta(days=1)
    while e not in dset and e>pd.Timestamp(y,m,1): e-=pd.Timedelta(days=1)
    return e
MEXP=sorted({last_wd(d.year,d.month,1 if d>=pd.Timestamp('2025-09-01') else 3) for d in days})
MEXP=[e for e in MEXP if e in dset]
def wexp(d):
    wd=1 if d>=pd.Timestamp('2025-09-01') else 3
    e=d+pd.Timedelta(days=(wd-d.weekday())%7)
    while e not in dset and e>d: e-=pd.Timedelta(days=1)
    return e
GM={k:g for k,g in M.groupby('d')};GW={k:g for k,g in Wk.groupby('d')}
def pdelta(S,K,T,iv):
    if iv<=0 or T<=0: return np.nan
    s=iv/100;d1=(log(S/K)+(0.065+s*s/2)*T)/(s*sqrt(T));return norm.cdf(d1)-1
out=[]
for j in range(len(MEXP)-1):
    e0,e1=MEXP[j],MEXP[j+1];i=days.index(e0)
    if i+1>=len(days): continue
    d1=days[i+1];x=GM[d1];x0=x[x.hm<=1000]
    if not len(x0): continue
    t0=x0.t.iloc[-1];snap=x0[x0.t==t0];S=float(snap.spot.iloc[0]);T=((e1-d1).days+0.25)/365
    snap=snap.assign(delta=[pdelta(S,k,T,v) for k,v in zip(snap.strike_price,snap.iv)])
    c=snap[(snap.delta>=-0.25)&(snap.close>2)]
    if len(c): r=c.sort_values('delta').iloc[0]  # sabse paas jo <=25
    else: r=snap.sort_values('strike_price').iloc[0]
    K=float(r.strike_price);cr=float(r.close);dl=float(r.delta)
    wd=[d for d in days if d1<=d<=e1]
    path=pd.concat([GM[d] for d in wd]);path=path[(path.strike_price==K)&(path.t>=t0)].set_index('t').close
    sp=pd.concat([GM[d] for d in wd]).groupby('t').spot.last();sp=sp[sp.index>=t0]
    path=path.reindex(sp.index).ffill()
    intr=(K-sp).clip(lower=0);path=path.where(path.notna(),intr)  # data-bahar = intrinsic (kam aanka)
    endv=float(intr.iloc[-1]) if True else 0
    A=cr-endv-2
    h=np.where(path.values>=3*cr)[0];Bp=cr-(path.values[h[0]] if len(h) else endv)-2
    # weekly hedge
    hedges={}
    for bud,tag in ((0.05,'C'),(0.05/4,'D')):
        tot=0;wkd=d1
        while wkd<e1:
            we=wexp(wkd)
            if we>e1: we=e1
            g=GW.get(wkd)
            if g is None: break
            g0=g[g.hm<=1000]
            if len(g0):
                tt0=g0.t.iloc[-1];sn=g0[g0.t==tt0];tgt=bud*cr
                sn=sn[sn.close>=0.5]
                if len(sn):
                    hr=sn.iloc[(sn.close-tgt).abs().argsort().iloc[0]];hk=float(hr.strike_price);hp=float(hr.close)
                    spe=float(GW[we].spot.iloc[-1]) if we in GW else float(sp.iloc[-1])
                    tot+=max(hk-spe,0)-hp-2
            nxt=[d for d in days if d>we]
            if not nxt: break
            wkd=nxt[0]
        hedges[tag]=tot
    fut=float(sp.iloc[-1])-S
    out.append(dict(e=e1,d1=d1,S=S,K=K,dist=S-K,delta=dl,cr=cr,A=A,B=Bp,C=A+hedges['C'],D=A+hedges['D'],hC=hedges['C'],fut=fut,mv=float(sp.iloc[-1])/S-1))
R=pd.DataFrame(out);R.to_csv('r536_trades.csv',index=False)
print('mahine',len(R),'delta ausat',R.delta.mean().round(3),'delta>-0.25 nahi mila (ATM-10 liya)',(R.delta<-0.25).sum(),'doori ausat',R.dist.mean().round(0),'credit ausat',R.cr.mean().round(1))
tt=lambda x:x.mean()/x.std()*np.sqrt(len(x))
for nm,a,b in (('DEV','2020-12-01','2024-07-01'),('HOLD','2024-07-01','2026-01-01')):
    x=R[(R.e>=a)&(R.e<b)]
    for c in 'ABCD':
        y=x[c];print(f"{nm} {c}: n{len(y)} ausat {y.mean():+.1f}pt t {tt(y):+.2f} jeet {(y>0).mean():.0%} ausat-jeet {y[y>0].mean():+.1f} ausat-haar {y[y<=0].mean():+.1f} bura {y.min():+.0f} | margin%/mahina ~{(y/(x.S*0.12)).mean()*100:+.2f}")
    print(f"  {nm} hedge khud ausat {x.hC.mean():+.1f}; Nifty fut ausat {x.fut.mean():+.1f} (corr A~fut {np.corrcoef(x.A,x.fut)[0,1]:.2f})")
print('saal',R.groupby(R.e.dt.year)[['A','B','C','D']].sum().round(0).to_dict('index'))
print('sabse bure 5 (A)');print(R.nsmallest(5,'A')[['e','S','K','cr','A','B','C','mv']].round(1).to_string())
