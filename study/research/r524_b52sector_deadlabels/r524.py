"""r524 (30 Dec 2026 raat, Budhvaar deep) — HISSA 1: r318/r327 B52+SECTOR ko dead_sector robot ke label (data/fund/dead_sector_ai.csv, 1011 mare/hate share ka sector, AI andaza) ke saath dobara.
Kyon: r327c me 52w signal ke 60% share ka sector pata nahi tha (unhe sirf bazaar-gate) -> sector gate asal me 'zinda share' ki taraf jhukaav ho sakta tha.
NIYAM PEHLE LIKHA (dev 2005..HO, tuning nahi; K20, H13 / H26+SL15, 0.5% aana-jaana):
 L0 = purana (sirf list1000 industry), L1 = list1000 + dead_sector (high+medium), L2 = L1 + low confidence bhi.
 PASS: L1 sector gate dev CAGR >= bazaar-gate (sab share sirf MID+SMALL index gate) +1pp, AUR shuffle placebo (label sab labelled share me milao, 40x) ka pct >= 0.95, AUR L2 disha same.
 Holdout (r318 me khul chuka) sirf jaankari."""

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


mk=pd.DataFrame(np.repeat(nr(r.where(U.shift(1,fill_value=False)))[:,None],Cw.shape[1],1),index=Cw.index,columns=Cw.columns)
def gate(lab):
    z=mk.copy()
    for g0,v in lab.groupby(lab):
        cs=[c for c in v.index if c in Cw]
        if len(cs)>=8: z[cs]=np.repeat(nr(r[cs].where(ok[cs]))[:,None],len(cs),1)
    return z
ds=pd.read_csv(RT+'/data/fund/dead_sector_ai.csv').drop_duplicates('symbol').set_index('symbol');ds=ds[ds.sector!='UNKNOWN']
L0=ind[ind.index.isin(Cw.columns)]
L1=pd.concat([L0,ds[ds.confidence.isin(['high','medium'])].sector[lambda s:~s.index.isin(L0.index)]]);L1=L1[L1.index.isin(Cw.columns)]
L2=pd.concat([L0,ds.sector[lambda s:~s.index.isin(L0.index)]]);L2=L2[L2.index.isin(Cw.columns)]
sigU=(b52&U);tot=sigU.values.sum()
for nm,L in (('L0',L0),('L1',L1),('L2',L2)): print(nm,'label',len(L),'| 52w MID+SMALL signal me sector-pata hissa',round(float(sigU[[c for c in L.index]].values.sum()/tot),2),flush=True)
res={}
for HH,st in ((13,None),(26,15)):
    m=sim(b52&mk&U,HH=HH,stop=st);res[f'mk{HH}']=m;print(f'H{HH} bazaar-gate: dev {met(m,A0,HS)} | hold {met(m,HS,E)}',flush=True)
    for nm,L in (('L0',L0),('L1',L1),('L2',L2)):
        e=sim(b52&gate(L)&U,HH=HH,stop=st);a=cg(e,A0,HS);o=f'  H{HH} {nm}: dev {met(e,A0,HS)} daur {[round(float(cg(e,x,y)),1) for x,y in (("2005","2011"),("2011","2017"),("2017",HS))]} vs bazaar-gate {ex(e,m,A0,HS)} | hold {met(e,HS,E)} vs bazaar-gate {ex(e,m,HS,E)}'
        if nm!='L0':
            q=np.array([cg(sim(b52&gate(pd.Series(np.random.default_rng(k).permutation(L.values),index=L.index))&U,HH=HH,stop=st),A0,HS) for k in range(40)])
            o+=f' | shuffle med {np.median(q):.1f} 95pct {np.percentile(q,95):.1f} asli pct {(q<a).mean():.2f}'
        print(o,flush=True)
        if nm=='L1': e.to_pickle(f'/tmp/r524_L1_H{HH}.pkl')
