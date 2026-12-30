"""r525 (30 Dec 2026 raat, Budhvaar deep) — HISSA 4: test_queue ke fundamentals-blocked ~1650 niyam me sabse zyada dohraaye jaane wale parivaar,
results_financials (2015-26 timahi, BROADCAST ke AGLE din se maana, mare share shamil) + survfree bhaav par. NIYAM NATEEJE SE PEHLE LIKHA:
 Har mahine-ant: universe = turnover rank 1-200 (BADA) aur 201-500 (MID); sirf jinke fundamentals pata (TTM = 4 lagataar timahi, consolidated warna standalone, timahi <=200 din purani).
 S1 GROWTH (AI-C27F35/ADBD21/FC-2BAA7A/A56525 'sales >15%, profit >20%'): TTM revenue YoY >15% AUR TTM munafa YoY >20%, dono saal munafa >0.
 S2 GARP (PEG<1, P/E<30): S1 + PE<30 + PE/(munafa growth %)<1.
 S3 TURNAROUND (AI-642646 'loss se profit'): TTM munafa ab >0, pichhli timahi tak TTM <=0.
 S4 DILUTION AVOID (AI-D9BAD3): asli share ginti (split/bonus-theek: SHARES*RAW/ADJ) saal me >+10%.
 S5 HIGH-PE AVOID (FC-8779BB P/E 100+): PE>100; S5b LOSS AVOID: TTM munafa <=0.
 Basket = sab qualify share barabar vazan, agle din se agle mahine-ant tak. Excess = basket − usi bucket ke sab fundamentals-pata share ka EW.
 PASS (long S1-S3): dev (2017-01..2024-06) excess >= +3%/saal, t>=2.5, DONO bucket same disha, random basket (same size) placebo pct>=95; holdout disha same.
 PASS (avoid S4-S5): excess <= −3%/saal, t<=−2.5, dono bucket. Kharch alag se: 0.4%/taraf x turnover (net bhi dikhaya)."""
import sys,os,glob,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;R,TV,ON=SP.load();R=R[R.index>='2015-01-01'];D=R.index;TV=TV.reindex(D);ON=ON.reindex(D)
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX'))];R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
RR=R.clip(-.95,1).fillna(0);I=(1+RR).cumprod().where(ON);If=I.ffill()
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_RAW','CLOSE_ADJ']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE);b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
RAW,ADJ=[b.pivot(index='DATE',columns='SYMBOL',values=c).ffill(limit=10) for c in ('CLOSE_RAW','CLOSE_ADJ')]
f=pd.read_csv(SP.S+'/adj/results_financials.csv.gz',low_memory=False,parse_dates=['QUARTER_END','BROADCAST_DT']);f=f[f.SYMBOL.isin(RAW.columns)]
f['np']=f.NET_PROFIT_OWNERS.where(f.NET_PROFIT_OWNERS.notna()&(f.NET_PROFIT_OWNERS!=0),f.NET_PROFIT);e=f.EPS_BASIC*f.SHARES;bad=(e.abs()>0)&((f.np/e>3)|(f.np/e<1/3));f.loc[bad,'np']=np.nan
f=f.dropna(subset=['BROADCAST_DT','QUARTER_END']);f['av']=f.BROADCAST_DT.dt.normalize()+pd.Timedelta(days=1);f['q']=f.QUARTER_END.dt.year*4+f.QUARTER_END.dt.quarter
f=f.sort_values('BROADCAST_DT').drop_duplicates(['SYMBOL','BASIS','q'],keep='last')
# raw/adj at quarter end
def at(P,s,d):
    j=P.index.searchsorted(d,side='right')-1
    return P[s].values[j] if j>=0 else np.nan
rows=[]
for (s,bs),g in f.groupby(['SYMBOL','BASIS']):
    g=g.set_index('q').sort_index();q=g.index
    for q0 in q:
        L=[q0-k for k in range(9)]
        if not all(x in g.index for x in L[:8]): 
            if not all(x in g.index for x in L[:5]): continue
        nps=[g.np.get(x,np.nan) for x in L];rv=[g.REVENUE.get(x,np.nan) for x in L]
        ttm=np.sum(nps[:4]) if not np.isnan(nps[:4]).any() else np.nan
        ttm1=np.sum(nps[1:5]) if not np.isnan(nps[1:5]).any() else np.nan
        ttm4=np.sum(nps[4:8]) if len(nps)>=8 and not np.isnan(nps[4:8]).any() else np.nan
        rt=np.sum(rv[:4]) if not np.isnan(rv[:4]).any() else np.nan;rt4=np.sum(rv[4:8]) if not np.isnan(rv[4:8]).any() else np.nan
        qe=g.QUARTER_END[q0];r0=at(RAW,s,qe);a0=at(ADJ,s,qe);sh=g.SHARES[q0]
        sh4=np.nan
        if q0-4 in g.index:
            qe4=g.QUARTER_END[q0-4];r4=at(RAW,s,qe4);a4=at(ADJ,s,qe4);s4=g.SHARES[q0-4]
            if r4>0 and a4>0 and s4>0 and sh>0 and r0>0 and a0>0: sh4=(sh*r0/a0)/(s4*r4/a4)-1
        rows.append((s,bs,q0,g.av[q0],qe,ttm,ttm1,ttm4,rt,rt4,sh,r0,a0,sh4))
F=pd.DataFrame(rows,columns=['s','bs','q','av','qe','ttm','ttm1','ttm4','rt','rt4','sh','r0','a0','dil'])
F['pri']=(F.bs=='consolidated').astype(int);F=F.sort_values(['s','av','pri'])
print('feature rows',len(F),flush=True)
T60=TV.rolling(125,min_periods=80).median();cnt=ON.rolling(251).sum()
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month and D[i]>=pd.Timestamp('2016-12-01')]
Fg={s:g for s,g in F.groupby('s')}
out=[]
for n_,i in enumerate(me[:-1]):
    d=D[i];j=me[n_+1]
    ok=ON.iloc[i]&(cnt.iloc[i]>=235);k=T60.iloc[i][ok].rank(ascending=False)
    fr=(If.iloc[min(j+1,len(D)-1)]/If.iloc[i+1]-1)
    for lab,lo,hi in (('BADA',0,200),('MID',200,500)):
        c=k.index[(k>lo)&(k<=hi)]
        for s in c:
            g=Fg.get(s)
            if g is None: continue
            g=g[(g.av<=d)&((d-g.qe).dt.days<=200)]
            if not len(g): continue
            lq=g.q.max();x=g[g.q==lq].sort_values('pri').iloc[-1]
            if not(x.ttm==x.ttm and x.sh>0 and x.r0>0 and x.a0>0): continue
            a1=at(ADJ,s,d);mc=x.sh*x.r0*a1/x.a0;pe=mc/x.ttm if x.ttm>0 else np.nan
            npg=(x.ttm/x.ttm4-1) if (x.ttm4==x.ttm4 and x.ttm4>0) else np.nan;rvg=(x.rt/x.rt4-1) if (x.rt4==x.rt4 and x.rt4>0) else np.nan
            out.append((d,lab,s,fr[s],x.ttm,x.ttm1,x.ttm4,npg,rvg,pe,x.dil))
X=pd.DataFrame(out,columns=['d','u','s','fr','ttm','ttm1','ttm4','npg','rvg','pe','dil']);X.to_pickle('/tmp/r525_X.pkl');print('rows',len(X),flush=True)
