"""r327 (18 Dec 2026 raat) — ASLI survivorship-free sab-NSE panel (2003-26, ~4800 naam, mare hue shamil) par do sabse zaroori cheezein. NIYAM PEHLE LIKHA:
 T1) r318 paper niyam jaisa ka taisa: turnover rank 101-600 (26 hafte), 52 hafte ka naya high (+ apna sector 26w high ke 5% andar), K20, H13 / H26+SL15, 1 hafta deri, 0.5% aana-jaana.
     Sector u1000 list se; mare hue share ka sector nahi -> unke liye poore MID+SMALL ka index. Suspend/hata -> aakhri bhaav par bikri; sakht roop: -50% aur.
     PASS: 2005..2024-06 CAGR >= EW(wahi universe)+3pp, mahine-farq t>=3, random entry (100) ke 95 pct se upar; holdout (r318 me khul chuka) EW se kam nahi.
 T2) champion COMBO (12-1 momentum rank + kam-vol rank) TAX ke baad, universe turnover rank (a) 1-200 (b) 101-500; N 20/30, MOM12 aur LOWVOL bhi; kharch (a) 0.15% (b) 0.40% har taraf.
     PASS: dev CAGR NIFTYBEES +2pp, t>=3, EW se upar, random portfolio (60) 95 pct se upar, DD Nifty se zyada nahi -> tabhi holdout."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;R,TV,ON=SP.load();R=R[R.index>='2003-01-01'];TV=TV.reindex(R.index);ON=ON.reindex(R.index);D=R.index
# ETF/fund hatao (naam se)
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX')) or c in ('GOLDSHARE','RELGOLD','KOTAKGOLD','AXISGOLD','HDFCMFGETF','SETFGOLD','QGOLDHALF','SILVER','GOLDCASE')];R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
c10=R.clip(-.95,1).fillna(0);I=(1+c10).cumprod().where(ON)
F={k:float if 0 else v for k,v in {}.items()}
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)].dropna();y=(n.index[-1]-n.index[0]).days/365.25;x=n.resample('W').last().pct_change().dropna();yy=n.resample('YE').last().pct_change().dropna();return f"{((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100:.1f}%/DD{(n/n.cummax()-1).min()*100:.0f}/Sh{(x.mean()*52-.06)/(x.std()*52**.5):.2f}/bura{yy.min()*100:.0f}"
cg=lambda n,a,z:(lambda n:((n.iloc[-1]/n.iloc[0])**(365.25/(n.index[-1]-n.index[0]).days)-1)*100)(n[(n.index>=a)&(n.index<z)].dropna())
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a,z): x=(mo(n)-mo(b)).dropna();x=x[(x.index>=a)&(x.index<z)];return f"{x.mean()*1200:+.1f}/saal t{x.mean()/x.std()*len(x)**.5:.1f}"
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D);NB=(1+nf.pct_change().fillna(0)+V.DIV).cumprod()
A0='2005-01-01';HS=str(HO.date());E='2027'
mode=sys.argv[1]
if mode=='T1':
    Cw=I.resample('W-FRI').last();r=Cw.pct_change(fill_method=None);TW=TV.resample('W-FRI').sum().where(Cw.notna());tr=TW.rolling(26,min_periods=8).median();rk=tr.rank(axis=1,ascending=False);ok=Cw.notna();U=ok&(rk>100)&(rk<=600)
    ind=pd.read_csv(RT+'/universe/list1000.csv').set_index('symbol').industry.dropna() if os.path.exists(RT+'/universe/list1000.csv') else pd.read_csv('/home/claude/universe500/u1000/list1000.csv').set_index('symbol').industry.dropna()
    hh=Cw.shift(1).rolling(52,min_periods=42).max();b52=(Cw>hh)&(Cw.shift(1)<=hh.shift(1));nr=lambda x:((lambda ix:ix>=.95*ix.rolling(26).max())((x.mean(axis=1).fillna(0)+1).cumprod())).values
    ss=pd.DataFrame(np.repeat(nr(r.where(U.shift(1,fill_value=False)))[:,None],Cw.shape[1],1),index=Cw.index,columns=Cw.columns)
    for g,v in ind.groupby(ind):
        cs=[c for c in v.index if c in Cw]
        if len(cs)>=8: ss[cs]=np.repeat(nr(r[cs].where(ok[cs]))[:,None],len(cs),1)
    surv=ON.iloc[-30:].any();rv=r.fillna(0).values;av=ok.values;uv=U.values;rkv=rk.fillna(9999).values
    def sim(sig,K=20,HH=13,stop=None,cost=.5,rng=None,dead=0.):
        sv=sig.values;pos={};eq=[1.];nd=0
        for t in range(1,len(sv)):
            pr=sum(rv[t,s] for s in pos)/K
            for s in list(pos):
                pos[s][1]*=1+rv[t,s];gone=not av[t:t+4,s].any()
                if t-pos[s][0]>=HH or gone or (stop and pos[s][1]<1-stop/100):
                    if gone: pr-=dead/K;nd+=1
                    pos.pop(s);pr-=cost/200/K
            nw=[s for s in np.where(sv[t-1]&av[t])[0] if s not in pos]
            if rng is not None: c=np.setdiff1d(np.where(uv[t-1]&av[t])[0],list(pos));nw=list(rng.choice(c,min(len(nw),len(c)),replace=False))
            else: nw.sort(key=lambda s:rkv[t-1,s])
            for s in nw:
                if len(pos)>=K: break
                pos[s]=[t,1.];pr-=cost/200/K
            eq.append(eq[-1]*(1+pr))
        sim.nd=nd;return pd.Series(eq,index=Cw.index)
    Us=U&surv.reindex(U.columns).fillna(False)
    for lab,UN in (('SAB (mare hue shamil)',U),('sirf aaj zinda (purani galti)',Us)):
        ew=(r.where(UN.shift(1,fill_value=False)).mean(axis=1).fillna(0)+1).cumprod();print(lab,'| EW 2005-24H1',met(ew,A0,HS),'hold',met(ew,HS,E),flush=True)
        for nm,sg in (('B52',b52),('B52+SECTOR',b52&ss)):
            for HH,st in ((13,None),(26,15)):
                e=sim(sg&UN,HH=HH,stop=st);nd=sim.nd;o=f"  {nm} H{HH} SL{st}: dev {met(e,A0,HS)} daur {[round(float(cg(e,a,b)),1) for a,b in (('2005','2011'),('2011','2017'),('2017',HS))]} vs EW {ex(e,ew,A0,HS)} vs Nifty {ex(e,NB,A0,HS)} | hold {met(e,HS,E)} vs EW {ex(e,ew,HS,E)} | hate {nd}"
                if UN is U: e2=sim(sg&UN,HH=HH,stop=st,dead=.5);o+=f" | hatne par -50%: {cg(e2,A0,HS):.1f}%"
                if UN is U and nm!='B52': q=np.array([cg(sim(sg&UN,HH=HH,stop=st,rng=np.random.default_rng(k)),A0,HS) for k in range(100)]);o+=f" | random med/95 {np.percentile(q,[50,95]).round(1)} pct {(q<cg(e,A0,HS)).mean():.2f}"
                print(o,flush=True)
else:
    g=(lambda a,b:(a*b.reindex(a.index).ffill()).reindex(D,method='ffill'))(V.rd('data/global/CMD_GOLD.csv'),V.rd('data/global/FX_USDINR.csv')).bfill()
    T60=TV.rolling(125,min_periods=80).median();RR=c10;vol=RR.where(ON).rolling(250,min_periods=230).std();If=I.ffill();me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month and i>=270 and D[i]>=pd.Timestamp('2004-12-01')]
    cnt=ON.rolling(251).sum()
    for lab,lo,hi,cost in (('rank 1-200',0,200,.0015),('rank 101-500',100,500,.004)):
        V.COST=cost;S={};UU=pd.DataFrame(False,index=D,columns=R.columns)
        for i in me:
            ok=ON.iloc[i]&(cnt.iloc[i]>=235);k=T60.iloc[i][ok].rank(ascending=False);c=k.index[(k>lo)&(k<=hi)];UU.iloc[i+1:min(i+24,len(D)),UU.columns.get_indexer(c)]=True
            m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c];S[i]={q:x.dropna().sort_values(ascending=False) for q,x in {'MOM12':m,'LOWVOL':-v,'COMBO':m.rank(pct=True)+(-v).rank(pct=True)}.items()}
        P=dict(R=RR,D=D,me=me,S=S,g=g,f2=pd.Series(True,index=D));ew=(1+RR.where(ON).where(UU).mean(axis=1).fillna(0)+V.DIV).cumprod();print(lab,'EW bina-kharch',met(ew,A0,HS),'NIFTYBEES',met(NB,A0,HS),flush=True)
        for s in ('COMBO','MOM12','LOWVOL'):
            for N in (20,30):
                n,t=V.sim(P,s,N,0,0);o=f"  {s}{N}: dev {met(n,A0,HS)} daur {[round(float(cg(n,a,b)),1) for a,b in (('2005','2011'),('2011','2017'),('2017',HS))]} turn {t:.1f} vs Nifty {ex(n,NB,A0,HS)} vs EW {ex(n,ew,A0,HS)}"
                if s=='COMBO' and N==20: q=np.array([cg(V.sim(P,s,N,0,0,rng=np.random.default_rng(k))[0],A0,HS) for k in range(60)]);o+=f" | random med/95 {np.percentile(q,[50,95]).round(1)} pct {(q<cg(n,A0,HS)).mean():.2f}"
                print(o,flush=True);n.to_pickle(f'/tmp/r327_{lo}_{s}{N}.pkl')
        NB.to_pickle('/tmp/r327_NB.pkl');ew.to_pickle(f'/tmp/r327_{lo}_EW.pkl')
