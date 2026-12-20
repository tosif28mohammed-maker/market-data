"""r342 (20 Dec 2026) — MILA-JULA: COMBO + RESMOM + low-delivery guardrail (r341b) poore portfolio me, kharch+tax, 2017-24H1 (delivery data 2016+).
Pehle likha: CR_G (CR, par apne universe ke neeche 20% delivery% wale bahar) aur COMBO_G ko COMBO se tulna; PASS: mahina-farq t>=2 kisi ek universe me + dusre me +, Sharpe zyada; tabhi holdout.
(niche r339 ka docstring)
r339 (20 Dec 2026) — r337 ka RESMOM (residual momentum) poore portfolio me, kharch + TAX ke baad (champion_v2_survfree.sim), survfree sab-NSE panel.
NIYAM PEHLE LIKHA: Universe har mahine: turnover rank (a) 1-200 kharch 0.15%/taraf (b) 101-500 0.40% (c) 501-1000 0.80%; >=235/251 din trade.
 Signal: MOM (12-1), RESMOM (36 mah market-EW regression, 12-2 residual jod/std), MR = rank MOM + rank RESMOM, COMBO = rank MOM + rank -vol250 (champion),
 CR = COMBO + rank RESMOM. N=30 (aur 20), mahine ka ant, agle din sauda, buffer 2N, dividend +1.2%/saal, tax lot-war.
 DEV 2007-01..2024-06 (daur 07-12, 13-19, 20-24H1). Sawal: MR MOM se aur CR COMBO se behtar? (mahina-farq t>=2 kisi 2 universe me, Sharpe zyada, DD kam/barabar).
 Haan -> holdout (2024-07..2026-10) dekha jayega (--hold). Saaf baat: r337 me RESMOM ka factor-star holdout dekha ja chuka -> yeh holdout poora 'saaf' nahi."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP,glob
HO=V.HO;R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad);TV=TV[R.columns];ON=ON[R.columns];D=R.index;RR=R.clip(-.95,1).fillna(0).astype('float64');I=(1+RR).cumprod();If=I.where(ON).ffill()
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month];T125=TV.rolling(125,min_periods=80).median();vol=RR.where(ON).rolling(250,min_periods=230).std();cnt=ON.rolling(251).sum()
X=I.where(ON).ffill(limit=5);CM=X.iloc[me]/X.iloc[me].shift()-1;CMv=CM.values;cols=R.columns
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','DELIV_PER']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last');DL=b.pivot(index='DATE',columns='SYMBOL',values='DELIV_PER').reindex(index=D,columns=R.columns).astype('float64');DL=DL.where(ON&(DL>0)&(DL<=100));D63=DL.rolling(63,min_periods=40).mean()
LAST=HO if '--hold' not in sys.argv else pd.Timestamp('2027')
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D);NB=(1+nf.pct_change().fillna(0)+V.DIV).cumprod()
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)].dropna();y=(n.index[-1]-n.index[0]).days/365.25;x=n.resample('W').last().pct_change().dropna();yy=n.resample('YE').last().pct_change().dropna();return f"{((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100:.1f}%/DD{(n/n.cummax()-1).min()*100:.0f}/Sh{(x.mean()*52-.06)/(x.std()*52**.5):.2f}/bura{yy.min()*100:.0f}"
cg=lambda n,a,z:(lambda n:((n.iloc[-1]/n.iloc[0])**(365.25/(n.index[-1]-n.index[0]).days)-1)*100)(n[(n.index>=a)&(n.index<z)].dropna())
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a,z): x=(mo(n)-mo(b)).dropna();x=x[(x.index>=a)&(x.index<z)];return f"{x.mean()*1200:+.1f} t{x.mean()/x.std()*len(x)**.5:.1f}"
A0='2017-01-01';HS=str(HO.date());pr=lambda z:z.rank(pct=True)
for lab,lo,hi,cost in (('101-500',100,500,.004),('501-1000',500,1000,.008)):
    V.COST=cost;S={};UU=pd.DataFrame(False,index=D,columns=cols);mm=[]
    for k,i in enumerate(me):
        if D[i]<pd.Timestamp('2016-12-01') or D[i]>=LAST or k<36: continue
        ok=ON.iloc[i]&(cnt.iloc[i]>=235);rk=T125.iloc[i][ok].rank(ascending=False);c=rk.index[(rk>lo)&(rk<=hi)];ci=cols.get_indexer(c)
        UU.iloc[i+1:min(i+24,len(D)),ci]=True;m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c]
        Y=CMv[k-35:k+1][:,ci];mk=np.nanmean(CMv[k-35:k+1],axis=1);res=np.full(len(c),np.nan)
        for j in range(len(c)):
            y=Y[:,j];f=np.isfinite(y)&np.isfinite(mk)
            if f.sum()<24: continue
            b=np.polyfit(mk[f],y[f],1);e=y-(b[0]*mk+b[1]);z=e[-12:-1];z=z[np.isfinite(z)]
            if len(z)>=8 and z.std()>0: res[j]=z.sum()/z.std()
        rs=pd.Series(res,index=c);co=pr(m)+pr(-v);lv=D63.iloc[i][c];lowd=pr(lv.fillna(lv.median()))<=.2;g_=lambda z:z[~lowd.reindex(z.index).fillna(False)]
        S[i]={q:z.dropna().sort_values(ascending=False) for q,z in {'MOM':m,'MOM_G':g_(m),'COMBO':co,'COMBO_G':g_(co),'CR':co+pr(rs),'CR_G':g_(co+pr(rs))}.items()};mm.append(i)
    P=dict(R=RR[D<LAST],D=D[D<LAST],me=[i for i in mm if i+1<(D<LAST).sum()],S=S,g=pd.Series(1.,index=D),f2=pd.Series(True,index=D))
    ew=(1+RR.where(ON).where(UU).mean(axis=1).fillna(0)+V.DIV).cumprod();N={}
    print(f"\n{lab} (kharch {cost*100:.2f}%/taraf) | EW {met(ew,A0,HS)} | NIFTYBEES {met(NB,A0,HS)}"+(f" | HOLD EW {met(ew,HS,'2027')} NB {met(NB,HS,'2027')}" if '--hold' in sys.argv else ''),flush=True)
    for n_ in (30,):
        for s in ('MOM','MOM_G','COMBO','COMBO_G','CR','CR_G'):
            N[s],t=V.sim(P,s,n_,0,0);n=N[s];base={'MOM_G':'MOM','COMBO_G':'COMBO','CR':'COMBO','CR_G':'COMBO'}.get(s)
            print(f"  N{n_} {s:7s} {met(n,A0,HS)} daur {[round(float(cg(n,a,z)),1) for a,z in ((A0,'2020'),('2020','2022'),('2022',HS))]} turn {t:.1f} | vs EW {ex(n,ew,A0,HS)} | vs Nifty {ex(n,NB,A0,HS)} | vs {base or '-'} {ex(n,N[base],A0,HS) if base else '-'}"+(f" | HOLD {met(n,HS,'2027')} vs {base} {ex(n,N[base],HS,'2027') if base else '-'}" if '--hold' in sys.argv else ''),flush=True)
    q=np.array([cg(V.sim(P,'MOM',30,0,0,rng=np.random.default_rng(k))[0],A0,HS) for k in range(40)]);print('  random30 med/5/95',np.percentile(q,[50,5,95]).round(1),flush=True)
