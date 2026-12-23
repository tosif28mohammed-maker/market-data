"""r385 (23 Dec 2026) — LiveMint (AI-3FAA4F): jo small/penny share lagatar lower circuit maare (afwah/ghabrahat), us me nayi kharid ya averaging NA karo.
KARAN: lagatar lower circuit = bechne wale khareedne walon se bahut zyada (promoter pledge bikri, dhokha, SEBI/ED khabar) -> jaankari dheere-dheere
 bahar aati hai, girawat jaari rehti hai. Ulta: ghabrahat me zyada gira -> uchhal (overreaction). Dono sambhav, isliye jaanch.
NIYAM PEHLE LIKHA: survfree OHLC 2004-Jun24 (DEV). 'Circuit-jaisa din' = us din trade hua, din ka return <= -4.8% (5/10/20% band sab), aur close == din ka low (close <= low*1.002).
 Lagatar k = 2,3,4+ aise din (pehla din jab streak theek k hua). Entry = AGLE din ka close (kharidne wale ki jagah se; circuit din bhi kharid ho sakti hai, par sakht roop).
 Group: turnover-rank (125d median) 1-500, 501-1000, 1001-1500 (aakhri = class D jaisa, sirf jaankari). Naap = agle 20/60/120 din return minus usi group ka barabar ausat.
 Control: usi din, usi group, utna hi k-din gira (nazdeeki 10) par close low par nahi (circuit nahi) -> asli asar sirf 'circuit me band' ka.
 t = mahine-cluster. PASS(AVOID) = 501-1000 ya 1-500 me k=2 60d net <= -3% t<=-3, control ke khilaaf bhi t<=-2, teeno daur (2004-10, 2011-17, 2018-24) manfi, k=3 usi disha.
 9 mukhya jaanch (3 group x 3 k) -> BH. Phir hi holdout (--hold)."""
import sys,os,pandas as pd,numpy as np
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_ohlc as O
P=O.load();HO=pd.Timestamp('2024-07-01');HOLD='--hold' in sys.argv
c,h,l,on,v=[P[k] for k in ('c','h','l','on','v')];tv=(c*v/1e7).where(on);T=tv.rolling(125,min_periods=80).median()
r=c.pct_change(fill_method=None)
hit=(on&(r<=-0.048)&(c<=l*1.002))
if '--noflat' in sys.argv: hit=hit&(h>l*1.0001)   # robust: poora din jam (h==l) / data-kami wale din bahar
hit=hit.values
S=np.zeros(hit.shape,np.int16)
for i in range(1,len(S)): S[i]=np.where(hit[i],S[i-1]+1,0)
rk=T.where(on&(c>1)).rank(axis=1,ascending=False).values;C=c.values.astype('float64');D=c.index
def fut(k):
    o=np.full(C.shape,np.nan);o[1:-k]=C[1+k:]/C[1:-k]-1;return np.clip(o,-1,5)*100   # entry agle din close
F={q:fut(q) for q in (20,60,120)};GR={'1-500':(0,500),'501-1000':(500,1000),'1001-1500':(1000,1500)};R=[]
pr={k:np.full(C.shape,np.nan) for k in (2,3,4)}
for k in (2,3,4): pr[k][k:]=C[k:]/C[:-k]-1
for i in np.where((S>=2).any(axis=1))[0]:
    if D[i]<pd.Timestamp('2004-01-01'): continue
    for g,(a,b) in GR.items():
        U=(rk[i]>a)&(rk[i]<=b)&np.isfinite(F[20][i])
        u=np.where(U)[0]
        if len(u)<50: continue
        for k in (2,3,4):
            e=[j for j in u if (S[i,j]==k if k<4 else S[i,j]==4)]
            if not e: continue
            ct=np.array([j for j in u if S[i,j]==0 and S[i-1,j]==0])
            for j in e:
                d=dict(g=g,k=k,d=D[i],s=c.columns[j],pr=pr[k][i,j]*100)
                nb=ct[np.argsort(np.abs(pr[k][i,ct]-pr[k][i,j]))[:10]] if len(ct)>=10 else []
                for q in (20,60,120):
                    d[f'x{q}']=F[q][i,j]-np.nanmean(F[q][i,u]);d[f'c{q}']=F[q][i,j]-np.nanmean(F[q][i,nb]) if len(nb) else np.nan
                R.append(d)
E=pd.DataFrame(R);E.to_csv(os.path.dirname(os.path.abspath(__file__))+('/events_noflat.csv' if '--noflat' in sys.argv else '/events.csv'),index=False)
E=E[E.d>=HO] if HOLD else E[E.d<HO-pd.Timedelta(days=180)]
def ct(x,w):
    m=x.groupby(w.dt.to_period('M')).mean().dropna();return m.mean()/m.std()*len(m)**.5 if len(m)>4 else np.nan
print('HOLDOUT' if HOLD else 'DEV 2004-Dec23','NOFLAT' if '--noflat' in sys.argv else '')
for g in GR:
    print('\n==',g)
    for k in (2,3,4):
        e=E[(E.g==g)&(E.k==k)]
        if len(e)<15: print(' k',k,'n',len(e));continue
        er=[round(float(e[(e.d>=a)&(e.d<b)].x60.mean()),1) for a,b in (('2004','2011'),('2011','2018'),('2018','2030'))]
        print(f" k{k}{'+' if k==4 else ''} n{len(e):5d} mahine {e.d.dt.to_period('M').nunique()} pehle {e.pr.mean():+.0f}% | 20d {e.x20.mean():+.2f} t{ct(e.x20,e.d):.1f} | 60d {e.x60.mean():+.2f} med {e.x60.median():+.1f} t{ct(e.x60,e.d):.1f} ctl {e.c60.mean():+.2f} t{ct(e.c60,e.d):.1f} | 120d {e.x120.mean():+.2f} t{ct(e.x120,e.d):.1f} ctl {e.c120.mean():+.2f} | peeche {(e.x60<0).mean():.0%} | daur60 {er}")
