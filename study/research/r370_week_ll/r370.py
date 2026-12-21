"""r370 (21 Dec 2026) — CNBC Awaaz (AI-F548A3): tez bazaar me jo share 7 hafte lagatar neeche ka high AUR neeche ka low banaye, us se door raho / short.
KARAN: lagatar bikri = bada bechne wala abhi khatam nahi (r350 jaisa); par itna gira hua share ulta uchhal bhi sakta hai.
NIYAM PEHLE LIKHA: survfree OHLC, har Shukravaar. Lagatar k hafte (LH aur LL dono) k=4,5,6,7,8 (>=k ka PEHLA din yani theek k). Group: 1-100, 101-500, 501-1000 (turnover 125d).
 Bazaar: tez = Nifty>200DMA, warna mandi. Naap = agle 4/12 hafte ka return minus usi group ka barabar ausat, median bhi.
 Control: usi hafte, usi group me, k-hafte ka return itna hi (nazdeeki 10 share) par lagatar nahi -> asli asar sirf 'lagatar' ka.
 t = hafte-star par ausat, 12 hafte ke liye timahi-cluster. PASS(AVOID): 101-500 ya 501-1000 me k=7 tez bazaar 12h net<=-1.5% t<=-3 cluster, aas-paas 6,8 usi disha, control ke khilaaf t<=-2, teeno daur. Phir holdout. 9 mukhya jaanch (BH)."""
import sys,os,pandas as pd,numpy as np
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_ohlc as O
P=O.load();HO=pd.Timestamp('2024-07-01');HOLD='--hold' in sys.argv
c,h,l,on,v=[P[k] for k in ('c','h','l','on','v')];tv=(c*v/1e7).where(on);T=tv.rolling(125,min_periods=80).median()
hh=h.where(on).resample('W-FRI').max();ll=l.where(on).resample('W-FRI').min();cw=c.resample('W-FRI').last();TW=T.resample('W-FRI').last();act=on.resample('W-FRI').sum()>=3
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;up=(nf>nf.rolling(200).mean()).resample('W-FRI').last().reindex(cw.index).ffill().fillna(True).astype(bool)
dn=((hh<hh.shift())&(ll<ll.shift())&act).values;S=np.zeros(dn.shape,int)
for i in range(1,len(S)): S[i]=np.where(dn[i],S[i-1]+1,0)
rk=TW.where(act&(cw>5)).rank(axis=1,ascending=False).values;C=cw.values;n=len(C);W=cw.index
def fut(k): o=np.full(C.shape,np.nan);o[:-k]=C[k:]/C[:-k]-1;return np.clip(o,-1,3)*100
F={4:fut(4),12:fut(12)};GR={'1-100':(0,100),'101-500':(100,500),'501-1000':(500,1000)};R=[]
for g,(a,b) in GR.items():
    U=(rk>a)&(rk<=b)
    for k in (4,5,6,7,8):
        pr=np.full(C.shape,np.nan);pr[k:]=C[k:]/C[:-k]-1
        for i in np.where((S==k).any(axis=1))[0]:
            u=np.where(U[i]&np.isfinite(pr[i])&np.isfinite(F[4][i]))[0]
            if len(u)<30: continue
            e=[j for j in u if S[i,j]==k]
            if not e: continue
            ct=np.array([j for j in u if S[i,j]<max(2,k//2)])
            for j in e:
                d=dict(g=g,k=k,w=W[i],up=bool(up.iloc[i]),s=cw.columns[j],pr=pr[i,j]*100);nb=ct[np.argsort(np.abs(pr[i,ct]-pr[i,j]))[:10]] if len(ct)>=10 else []
                for q in (4,12):
                    d[f'x{q}']=F[q][i,j]-np.nanmean(F[q][i,u]);d[f'c{q}']=F[q][i,j]-np.nanmean(F[q][i,nb]) if len(nb) else np.nan
                R.append(d)
E=pd.DataFrame(R);E=E[E.w>='2004-01-01'];E=E[E.w>=HO] if HOLD else E[E.w<HO-pd.Timedelta(weeks=12)]
def ct(x,w,f): m=x.groupby(w.dt.to_period(f)).mean().dropna();return m.mean()/m.std()*len(m)**.5 if len(m)>4 else np.nan
for g in GR:
    for mk in (True,False):
        print(f"\n{g} bazaar {'TEZ' if mk else 'MANDI'}")
        for k in (4,5,6,7,8):
            e=E[(E.g==g)&(E.k==k)&(E.up==mk)]
            if len(e)<20: print(' k',k,'n',len(e));continue
            er=[round(float(e[(e.w>=a)&(e.w<b)].x12.mean()),1) for a,b in (('2004','2011'),('2011','2018'),('2018','2030'))]
            print(f" k{k} n{len(e):5d} pehle {e.pr.mean():+.0f}% | 4h {e.x4.mean():+.2f} t{ct(e.x4,e.w,'M'):.1f} ctl {e.c4.mean():+.2f} t{ct(e.c4,e.w,'M'):.1f} | 12h {e.x12.mean():+.2f} med {e.x12.median():+.1f} t{ct(e.x12,e.w,'Q'):.1f} ctl {e.c12.mean():+.2f} t{ct(e.c12,e.w,'Q'):.1f} | peeche rahe {(e.x12<0).mean():.0%} | daur {er}")
