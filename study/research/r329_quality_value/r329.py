"""r329 (19 Dec 2026) — CHAMPION todo 'quality + valuation': timahi nateeje (2015-26, ghoshna-samay sahit, delisted shamil) se. NIYAM NATEEJE SE PEHLE LIKHA:
 KARAN: log sasti+sthir kamai wali company ko kam aankte hain (value/quality premium); mahangi-ghaate wali kahani ko zyada.
 Data us samay ka: filing BROADCAST_DT ke AGLE din se hi maana. 4 lagataar timahi (TTM), consolidated ho to wahi, warna standalone. 200 din se purani timahi nahi.
 EY = TTM munafa / market cap; STAB = -(8 timahi ke margin ka std, min 5); GROW = (is timahi - pichhle saal wahi timahi ka munafa)/market cap.
 QV = teeno ke rank ka ausat. COMBO = champion (12-1 momentum + kam-vol). COMBO+QV = 2 hissa COMBO rank jod + 2 x QV rank. SCREEN = COMBO, par TTM ghaata aur QV ke neeche ke 30% bahar.
 Universe (a) turnover rank 1-200, 0.15%/taraf (b) 101-500, 0.40%/taraf; sab signal USI share-soochi par jiske fundamentals pata. N30, mahine ka ant, agle din sauda, buffer 2N, tax ke baad. 7 signal x 2 = 14 jaanch.
 DEV = 2017-01..2024-06. Sawal 1: kya COMBO+QV ya SCREEN, COMBO se behtar (mahine-farq t>=2 dono universe me + aur Sharpe zyada)? Sawal 2: koi signal EW se t>=3 ? Haan -> tabhi holdout (2024-07..). 7.5 saal chhota hai: sirf bada asar pakda ja sakta hai."""
import sys,os,glob,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;R,TV,ON=SP.load();R=R[R.index>='2015-01-01'];D=R.index;TV=TV.reindex(D);ON=ON.reindex(D)
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX')) or c in ('GOLDSHARE','RELGOLD','KOTAKGOLD','AXISGOLD','HDFCMFGETF','SETFGOLD','QGOLDHALF','SILVER','GOLDCASE')];R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
RR=R.clip(-.95,1).fillna(0);I=(1+RR).cumprod().where(ON);If=I.ffill()
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_RAW','CLOSE_ADJ']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE);b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
RAW,ADJ=[b.pivot(index='DATE',columns='SYMBOL',values=c).ffill(limit=10) for c in ('CLOSE_RAW','CLOSE_ADJ')]
f=pd.read_csv(SP.S+'/adj/results_financials.csv.gz',low_memory=False,parse_dates=['QUARTER_END','BROADCAST_DT']);f=f[f.SYMBOL.isin(RAW.columns)]
f['np']=f.NET_PROFIT_OWNERS.where(f.NET_PROFIT_OWNERS.notna()&(f.NET_PROFIT_OWNERS!=0),f.NET_PROFIT);e=f.EPS_BASIC*f.SHARES;bad=(e.abs()>0)&((f.np/e>3)|(f.np/e<1/3));print('ikai-galti sandeh',bad.mean().round(3));f.loc[bad,'np']=np.nan
f['av']=f.BROADCAST_DT.dt.normalize()+pd.Timedelta(days=1);f=f.sort_values(['SYMBOL','BASIS','QUARTER_END']);f['q']=f.QUARTER_END.dt.year*4+f.QUARTER_END.dt.quarter
G={k:g[['q','av','np','REVENUE','SHARES','QUARTER_END']].values for k,g in f.groupby(['SYMBOL','BASIS'])}
def feat(s,d):
    for bs in ('consolidated','standalone'):
        g=G.get((s,bs))
        if g is None: continue
        g=g[[x<=d for x in g[:,1]]]
        if len(g)<4: continue
        q0=g[-1,0]
        if (d-g[-1,5]).days>200: continue
        m={x[0]:x for x in g};L=[m.get(q0-k) for k in range(8)]
        if any(x is None or x[2]!=x[2] for x in L[:4]) or not g[-1,4]>0: continue
        qe=g[-1,5];iq=RAW.index.searchsorted(qe,side='right')-1
        if iq<0: continue
        r0,a0,a1=RAW[s].values[iq],ADJ[s].values[iq],ADJ[s].values[RAW.index.searchsorted(d,side='right')-1]
        if not(r0>0 and a0>0 and a1>0): continue
        mc=g[-1,4]*r0*a1/a0;mg=[x[2]/x[3] for x in L if x is not None and x[2]==x[2] and x[3]>0];y=m.get(q0-4)
        return sum(x[2] for x in L[:4])/mc,-np.std(np.clip(mg,-1,1)) if len(mg)>=5 else np.nan,(L[0][2]-y[2])/mc if y is not None and y[2]==y[2] else np.nan,mc/1e7
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)].dropna();y=(n.index[-1]-n.index[0]).days/365.25;x=n.resample('W').last().pct_change().dropna();yy=n.resample('YE').last().pct_change().dropna();return f"{((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100:.1f}%/DD{(n/n.cummax()-1).min()*100:.0f}/Sh{(x.mean()*52-.06)/(x.std()*52**.5):.2f}/bura{yy.min()*100:.0f}"
cg=lambda n,a,z:(lambda n:((n.iloc[-1]/n.iloc[0])**(365.25/(n.index[-1]-n.index[0]).days)-1)*100)(n[(n.index>=a)&(n.index<z)].dropna())
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a,z): x=(mo(n)-mo(b)).dropna();x=x[(x.index>=a)&(x.index<z)];return f"{x.mean()*1200:+.1f} t{x.mean()/x.std()*len(x)**.5:.1f}"
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D);NB=(1+nf.pct_change().fillna(0)+V.DIV).cumprod()
A0='2017-01-01';HS=str(HO.date())
T60=TV.rolling(125,min_periods=80).median();vol=RR.where(ON).rolling(250,min_periods=230).std();cnt=ON.rolling(251).sum();LAST=HO if '--hold' not in sys.argv else pd.Timestamp('2027')
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month and D[i]>=pd.Timestamp('2016-12-01') and D[i]<LAST]
SIG=['EW','EY','STAB','GROW','QV','COMBO','COMBO+QV','SCREEN'];res={};ic=[]
if __name__=='__main__':
  for lab,lo,hi,cost in (('1-200',0,200,.0015),('101-500',100,500,.004)):
    V.COST=cost;S={};UU=pd.DataFrame(False,index=D,columns=R.columns);cov=[]
    for i in me:
        ok=ON.iloc[i]&(cnt.iloc[i]>=235);k=T60.iloc[i][ok].rank(ascending=False);c=k.index[(k>lo)&(k<=hi)];x={s:feat(s,D[i]) for s in c};x=pd.DataFrame({s:v for s,v in x.items() if v},index=['EY','STAB','GROW','MC']).T;cov.append(len(x)/len(c));c=x.index
        UU.iloc[i+1:min(i+24,len(D)),UU.columns.get_indexer(c)]=True;m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c];pr=lambda z:z.rank(pct=True)
        qv=pd.concat([pr(x.EY),pr(x.STAB),pr(x.GROW)],axis=1).mean(axis=1,skipna=False);co=pr(m)+pr(-v);sc=co[(x.EY>0)&(pr(qv)>.3)]
        S[i]={q:z.dropna().sort_values(ascending=False) for q,z in {'EY':x.EY,'STAB':x.STAB,'GROW':x.GROW,'QV':qv,'COMBO':co,'COMBO+QV':co+2*pr(qv),'SCREEN':sc}.items()}
        if i+22<len(D) and D[i]<HO-pd.Timedelta(days=31): fr=If.iloc[min(i+22,len(D)-1)][c]/If.iloc[i+1][c]-1;ic.append(dict(u=lab,**{q:z.corr(fr,method='spearman') for q,z in S[i].items()}))
    g=pd.Series(1.,index=D);P=dict(R=RR[D<LAST],D=D[D<LAST],me=[i for i in me if i+1<(D<LAST).sum()],S=S,g=g,f2=pd.Series(True,index=D));ew=(1+RR.where(ON).where(UU).mean(axis=1).fillna(0)+V.DIV).cumprod()
    print(f"\n{lab}: fundamentals coverage ausat {np.mean(cov):.2f} | EW {met(ew,A0,HS)} | NIFTYBEES {met(NB,A0,HS)}",flush=True);N={}
    for s in SIG[1:]: N[s],t=V.sim(P,s,30,0,0);n=N[s];print(f"  {s:9s} {met(n,A0,HS)} daur {[round(float(cg(n,a,z)),1) for a,z in ((A0,'2020'),('2020','2022'),('2022',HS))]} turn {t:.1f} | vs EW {ex(n,ew,A0,HS)} | vs Nifty {ex(n,NB,A0,HS)} | vs COMBO {ex(n,N.get('COMBO',n),A0,HS) if s in ('COMBO+QV','SCREEN') else '-'}"+(f" | HOLD {met(n,HS,'2027')} EW {met(ew,HS,'2027')} NB {met(NB,HS,'2027')}" if '--hold' in sys.argv else ''),flush=True)
    q=np.array([cg(V.sim(P,'COMBO',30,0,0,rng=np.random.default_rng(k))[0],A0,HS) for k in range(60)]);print('  random30 med/5/95',np.percentile(q,[50,5,95]).round(1));res[lab]=(N,ew,NB,S)
  z=pd.DataFrame(ic);print('\nmahine ka rank-IC (t):');print(z.groupby('u').agg(lambda x:f"{x.mean():+.3f} ({x.mean()/x.std()*len(x)**.5:.1f})").to_string())
  pd.to_pickle(res,'/tmp/r329.pkl')
