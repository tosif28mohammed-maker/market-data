"""r505 (25 Dec 2026 21:11 source run). NIYAM PEHLE LIKHA (results se pehle).
T1 (NDTV Profit AI-683497/7AA253/3C2FD7/F6CBC1/989E0D + avoid-list AI-B08C1D..9AB787; vigyan: Heston-Sadka 2008 'same calendar month' seasonality):
  Har mahina-ant t: universe = pichhle 60 din median turnover>=2cr, 250 me >=200 din trade, ETF nahi (surv-free sab-NSE 2003-26).
  Score S5 = pichhle 5 saal me AGLE calendar mahine ka ausat return (5/5 saal maujood). S10 = pichhle 10 saal (>=7 maujood).
  Portfolio: top 10% S kharid, agle mahine hold (EW), har mahina badlo, kharch 0.25%/mahina (poora aana-jaana). Benchmark EW universe.
  Placebo (HS control): score = baaki 11 mahino ka ausat (wahi 5 saal) -> top 10%.
  NDTV roop: '5/5 saal us mahine me +' wale shares (koi bhi sankhya) EW.
  PASS: dev (2009-01..2024-06) mahina-excess kharch baad >0, t>=3, saal >=60% +, placebo se farq t>=2, CAGR > NIFTYBEES aur DD NIFTY se kam-zyada report; holdout 2024-07+ same disha.
  December-only (NDTV ka mool dawa): sirf December mahine, saal-wise excess (top10% S5) — jaankari.
T2 (BusinessLine AI-67AAF0: 'saal ke aakhri sessions me mid/small outperform'):
  Har saal: E0 = 24 Dec ya usse pehle ka aakhri kaam-din close -> E1 = Dec ka aakhri kaam-din close, aur E2 = January ka 3ra kaam-din close.
  SMALL = turnover rank 251-750 (60d median) EW, LARGE = rank 1-100 EW. Excess = SMALL - LARGE, kharch 0.25% (ek baar ka switch).
  Placebo: har doosre mahine me wahi khidki (24 -> mahina-ant, -> agle mahine ka 3ra din).
  PASS: dev 2003-2023 excess kharch baad >0, saal-t>=3, >=65% saal +, placebo se farq t>=2; holdout Dec 2024, Dec 2025 same disha."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
HO=pd.Timestamp('2024-07-01')
R,TV,ON=SP.load();R=R[R.index>='2003-01-01'].astype('float64');TV=TV.reindex(R.index);ON=ON.reindex(R.index);D=R.index
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX','IETF')) or c in ('GOLDSHARE','RELGOLD','KOTAKGOLD','AXISGOLD','HDFCMFGETF','SETFGOLD','QGOLDHALF','SILVER','GOLDCASE')]
R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
Rc=R.clip(-.95,1)
# monthly returns (only months where stock traded at both ends -> else NaN)
M=(1+Rc.fillna(0)).groupby(D.to_period('M')).prod()-1
onm=ON.groupby(D.to_period('M')).sum()
M=M.where(onm>=10)
me=D.to_series().groupby(D.to_period('M')).last()
tvm=TV.rolling(60,min_periods=30).median().reindex(me.values);tvm.index=me.index
onc=ON.rolling(250,min_periods=200).sum().reindex(me.values);onc.index=me.index
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
NFm=(nf.resample('ME').last().pct_change()+0.012/12);NFm.index=NFm.index.to_period('M')
per=list(M.index)
rows=[]
for i,p in enumerate(per[:-1]):
    nx=per[i+1]
    if p.year<2008: continue
    el=tvm.loc[p][(tvm.loc[p]>=2)&(onc.loc[p]>=200)].index
    if len(el)<100: continue
    past5=[pd.Period(year=nx.year-k,month=nx.month,freq='M') for k in range(1,6)]
    past10=[pd.Period(year=nx.year-k,month=nx.month,freq='M') for k in range(1,11)]
    if past10[-1] not in M.index: past10=[q for q in past10 if q in M.index]
    if any(q not in M.index for q in past5): continue
    A5=M.loc[past5,el];S5=A5.mean().where(A5.notna().sum()==5)
    A10=M.loc[past10,el];S10=A10.mean().where(A10.notna().sum()>=7)
    oth=[pd.Period(year=nx.year-k,month=mm,freq='M') for k in range(1,6) for mm in range(1,13) if mm!=nx.month]
    oth=[q for q in oth if q in M.index and q<nx]
    PL=M.loc[oth,el].mean().where(S5.notna())
    allpos=(A5>0).sum()==5
    fwd=M.loc[nx,el];bench=fwd.mean()
    def top(S,q=.1):
        S=S.dropna()
        if len(S)<50: return np.nan
        k=S[S>=S.quantile(1-q)].index;return fwd[k].fillna(-0.0).mean()  # gaayab share: 0 (aakhri bhaav)
    def bot(S,q=.1):
        S=S.dropna();k=S[S<=S.quantile(q)].index;return fwd[k].fillna(0).mean()
    rows.append(dict(p=nx,n=len(el),bench=bench,T5=top(S5),B5=bot(S5),T10=top(S10),PL=top(PL),NDTV=fwd[allpos[allpos].index].fillna(0).mean() if allpos.sum()>=5 else np.nan,nN=int(allpos.sum()),nifty=NFm.get(nx,np.nan)))
X=pd.DataFrame(rows).set_index('p');X.to_csv(H+'/r505_t1_monthly.csv')
c=0.0025
def st(s):
    s=s.dropna();return f"{s.mean()*1200:+.1f}%/saal t{s.mean()/s.std()*len(s)**.5:.2f} n{len(s)}"
def port(r,lab):
    r=r.dropna();n=(1+r).cumprod();y=len(r)/12;yy=(1+r).groupby(r.index.year).prod()-1
    return f"{lab}: CAGR {(n.iloc[-1]**(1/y)-1)*100:.1f}% DD {((n/n.cummax())-1).min()*100:.0f}% bura-saal {yy.min()*100:.0f}%"
dv=X[X.index<pd.Period('2024-07','M')];ho=X[X.index>=pd.Period('2024-07','M')]
print('T1 SAME-MONTH SEASONALITY (surv-free all-NSE)')
for nm,Z in (('DEV 2008-24/06',dv),('HOLDOUT 2024/07+',ho)):
    print('==',nm,'months',len(Z))
    for col in ('T5','T10','PL','NDTV','B5'):
        ex=Z[col]-Z.bench-(c if col!='B5' else 0)
        yrs=ex.groupby(ex.index.year).sum();print(f"  {col:5s} excess-after-cost {st(ex)} | saal+ {(yrs>0).mean()*100:.0f}%")
    d=(Z.T5-Z.PL);print('  T5 - placebo',st(d));d=(Z.T10-Z.PL);print('  T10 - placebo',st(d))
    print('  '+port(Z.T5-c,'T5 net')+' | '+port(Z.bench,'EW')+' | '+port(Z.nifty,'NIFTYBEES~'))
    print('  NDTV avg names',Z.nN.mean().round(1))
for e,(a,b) in {'2008-13':('2008','2013'),'2014-18':('2014','2018'),'2019-24/06':('2019','2024-06')}.items():
    Z=dv[(dv.index>=pd.Period(a,'M'))&(dv.index<=pd.Period(b if '-' in b else b+'-12','M'))];print('  era',e,'T5',st(Z.T5-Z.bench-c),'| T5-PL',st(Z.T5-Z.PL))
DZ=X[X.index.month==12];print('December-only T5 excess per year:',' '.join(f"{p.year}:{(r.T5-r.bench)*100:+.1f}" for p,r in DZ.iterrows()));print('  Dec mean',st(DZ.T5-DZ.bench-c),' NDTV',st(DZ.NDTV-DZ.bench-c))
# ---------------- T2
print('\nT2 YEAR-END SMALL vs LARGE')
def last_le(d):
    i=D.searchsorted(d,side='right')-1;return D[i]
def nth_after(d,n):
    i=D.searchsorted(d,side='right')+n-1;return D[i] if i<len(D) else None
def cum(a,b,cols):
    x=Rc.loc[(D>a)&(D<=b),cols].fillna(0);return (1+x).prod()-1
tv60=TV.rolling(60,min_periods=30).median()
def win(y,m):
    e0=last_le(pd.Timestamp(y,m,24));em=last_le(pd.Timestamp(y,m,1)+pd.offsets.MonthEnd(0))
    if em<=e0: return None
    e2=nth_after(em,3)
    t=tv60.loc[e0].dropna();t=t[ON.iloc[max(0,D.get_loc(e0)-250):D.get_loc(e0)+1].sum().reindex(t.index)>=200]
    rk=t.rank(ascending=False);S=rk[(rk>250)&(rk<=750)].index;L=rk[rk<=100].index
    if len(S)<300: return None
    o=dict(y=y,m=m,A=cum(e0,em,S).mean()-cum(e0,em,L).mean())
    o['B']=cum(e0,e2,S).mean()-cum(e0,e2,L).mean() if e2 is not None else np.nan
    o['Jan']=cum(em,e2,S).mean()-cum(em,e2,L).mean() if e2 is not None else np.nan
    return o
W=pd.DataFrame([w for y in range(2004,2027) for m in range(1,13) if (w:=win(y,m)) is not None]);W.to_csv(H+'/r505_t2_windows.csv',index=False)
dec=W[W.m==12];oth=W[W.m!=12]
for k,lab in (('A','24Dec->31Dec'),('B','24Dec->Jan 3rd din'),('Jan','31Dec->Jan 3rd din')):
    dd=dec[dec.y<=2023][k]-c;hh=dec[dec.y>=2024][k]-c;pp=oth[oth.y<=2023][k]-c
    print(f"{lab}: DEV {dd.mean()*100:+.2f}% t{dd.mean()/dd.std()*len(dd)**.5:.2f} +saal {(dd>0).mean()*100:.0f}% n{len(dd)} | placebo-mahine {pp.mean()*100:+.2f}% | farq t{(dd.mean()-pp.mean())/np.sqrt(dd.var()/len(dd)+pp.var()/len(pp)):.2f} | HOLD "+' '.join(f"{int(r.y)}:{(r[k]-c)*100:+.2f}" for _,r in dec[dec.y>=2024].iterrows()))
print('Dec yearwise A (gross):',' '.join(f"{int(r.y)}:{r.A*100:+.1f}" for _,r in dec.iterrows()))
