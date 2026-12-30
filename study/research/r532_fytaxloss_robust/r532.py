"""r532 (30 Dec 2026 raat, Budhvaar deep) — i437 + r503 (FY tax-loss, UNCLEAR+) ki mazbooti-jaanch, paper robot (Mar 2027) se pehle. Niyam r503 jaisa (T0 15 Mar, bottom 10%, 31 Mar close -> April 10va din, 0.35% kharch).
NIYAM PEHLE LIKHA (har jaanch DEV 2004-24, phir HOLD 2025-26 dekho):
 J1 liquidity: universe turnover >=5 cr aur >=10 cr (asli kharid layak).
 J2 bahar-chhanni: har saal top-2 sabse bade jeetne wale share hatao (ek-do share par tika to nahi?).
 J3 lower-circuit/jam: 31 Mar ko close = din ka low aur <=-4.8% wale share hatao (wahan kharid hi nahi milti) — surv_ohlc se.
 J4 noise (i437, Better System Trader): har share ke entry/exit bhaav par ±1% random noise (200 baar) -> B10 ausat ka 5th pct >0?
 J5 kharch dugna 0.70%.
 Mazboot = J1(5cr), J2, J3, J5 sab me DEV B10 >0 aur t>=2; J4 5th pct >0. Warna 'nazuk' -> paper me chhota hissa hi."""
import sys,os,numpy as np,pandas as pd
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as sp,surv_ohlc as O
R,TV,ON=sp.load();R=R.astype('float64');D=R.index
Q=O.load();c,l=[Q[k].reindex(index=D,columns=R.columns) for k in ('c','l')]
def last_le(d): return D[D.searchsorted(d,side='right')-1]
def nth_after(d,n):
    i=D.searchsorted(d,side='right')+n-1;return D[i] if i<len(D) else None
def cumv(a,b,cols): x=R.loc[(D>a)&(D<=b),cols].fillna(0);return (1+x).prod()-1
rng=np.random.default_rng(3);rows=[]
for y in range(2004,2027):
    t0=last_le(pd.Timestamp(f'{y}-03-15'));ea=last_le(pd.Timestamp(f'{y}-03-31'));st=last_le(pd.Timestamp(f'{y-1}-03-31'));b=nth_after(ea,10)
    if b is None: continue
    i0=D.get_loc(t0);on=ON.iloc[max(0,i0-250):i0+1].sum();tv=TV.iloc[max(0,i0-60):i0+1].median()
    base=[s for s in R.columns if on.get(s,0)>=200 and tv.get(s,0)>=2]
    ie=D.get_loc(ea);rr=c.iloc[ie]/c.iloc[ie-1]-1;jam=set(rr.index[(rr<=-.048)&(c.iloc[ie]<=l.iloc[ie]*1.002)])
    for lab,minT in (('BASE 2cr',2),('J1 5cr',5),('J1 10cr',10)):
        el=[s for s in base if tv[s]>=minT];sc=cumv(st,t0,el);L=sc[sc<=sc.quantile(.1)].index;fw=cumv(ea,b,el);bench=fw.mean();fl=fw[L]
        rows.append(dict(y=y,lab=lab,B10=fl.mean()-bench-.0035,nL=len(L)))
        if lab=='BASE 2cr':
            rows.append(dict(y=y,lab='J2 top-2 hata',B10=fl.drop(fl.nlargest(2).index).mean()-bench-.0035,nL=len(L)-2))
            L3=[s for s in L if s not in jam];rows.append(dict(y=y,lab='J3 jam hata',B10=fw[L3].mean()-bench-.0035,nL=len(L3)))
            rows.append(dict(y=y,lab='J5 kharch 0.70',B10=fl.mean()-bench-.007,nL=len(L)))
            nz=[((1+fl.values)*(1+rng.uniform(-.01,.01,len(fl)))/(1+rng.uniform(-.01,.01,len(fl)))-1).mean()-bench-.0035 for _ in range(200)]
            rows.append(dict(y=y,lab='J4 noise',B10=np.mean(nz),nL=len(L),nz=np.array(nz)))
X=pd.DataFrame(rows)
def t(s): s=s.dropna();return s.mean()/(s.std(ddof=1)/np.sqrt(len(s)))
for lab,g in X.groupby('lab',sort=False):
    dv=g[g.y<=2024];hv=g[g.y>=2025]
    print(f"{lab:16s} DEV B10 {100*dv.B10.mean():+.2f}% t {t(dv.B10):.2f} saal+ {100*(dv.B10>0).mean():.0f}% nL~{dv.nL.mean():.0f} | HOLD {[round(100*x,2) for x in hv.B10]}",flush=True)
g=X[(X.lab=='J4 noise')&(X.y<=2024)];M=np.stack(g.nz.values).mean(axis=0)*100;print('J4 noise: DEV ausat ke 200 roop 5/50/95 pct',np.percentile(M,[5,50,95]).round(2))
