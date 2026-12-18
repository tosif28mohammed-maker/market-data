"""r327b — T1 ki sandeh-jaanch (dev par; niyam wahi, tuning nahi): (1) aaj ki sector-soochi ka leak? gate (i) sabke liye sirf MID+SMALL bazaar, (ii) koi gate nahi, (iii) sector; (2) STCG tax ke baad;
(3) aas-paas ke parameter; (4) T2 me jo config dev PASS hua (COMBO30 rank 101-500) uska holdout — EK baar; (5) champion me teesra hissa B52+SECTOR jodna."""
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

mk=pd.DataFrame(np.repeat(nr(r.where(U.shift(1,fill_value=False)))[:,None],Cw.shape[1],1),index=Cw.index,columns=Cw.columns);dead=~surv.reindex(U.columns).fillna(False)
def taxed(n):
    y=n.resample('YE').last();y0=pd.concat([pd.Series([n.iloc[0]],index=[n.index[0]]),y]);cf=0;o=1.;out=n.copy()*0;prev=n.iloc[0]
    for t in y.index:
        k=n[n.index.year==t.year];g=k.iloc[-1]/prev-1;tr=.15 if t.year<2025 else .20;x=g+cf;tax=max(0,x)*tr;cf=min(0,x);out[k.index]=o*k/prev;o*=(1+g-tax);out[k.index[-1]]=o;prev=k.iloc[-1]
    return out
ew=(r.where(U.shift(1,fill_value=False)).mean(axis=1).fillna(0)+1).cumprod();print('EW',met(ew,A0,HS))
for nm,sg in (('koi gate nahi',b52),('sirf bazaar gate',b52&mk),('sector gate',b52&ss),('sector gate, sirf sector-pata share',b52&ss&Cw.columns.isin(ind.index)),('bazaar gate, sirf mare/hate share',b52&mk&dead.values)):
    for HH,st in ((13,None),(26,15)):
        e=sim(sg&U,HH=HH,stop=st);q=np.array([cg(sim(sg&U,HH=HH,stop=st,rng=np.random.default_rng(k)),A0,HS) for k in range(40)]);t=taxed(e);print(f"{nm} H{HH} SL{st}: {met(e,A0,HS)} tax-baad {met(t,A0,HS)} vs EW {ex(e,ew,A0,HS)} random med/95 {np.percentile(q,[50,95]).round(1)} pct {(q<cg(e,A0,HS)).mean():.2f}",flush=True)
print('aas-paas (sector gate, tax ke baad CAGR/DD, dev):')
for NN in (26,52,104):
    hh=Cw.shift(1).rolling(NN,min_periods=int(NN*.8)).max();bx=(Cw>hh)&(Cw.shift(1)<=hh.shift(1))
    print(NN,{f'K{K}H{HH}':met(taxed(sim(bx&ss&U,K=K,HH=HH,stop=st)),A0,HS).split('/Sh')[0] for K in (10,20,40) for HH,st in ((8,None),(13,None),(26,15))},flush=True)
E1=sim(b52&ss&U);E2=sim(b52&ss&U,HH=26,stop=15);pd.to_pickle(dict(A=taxed(E1),B=taxed(E2)),'/tmp/r327_b52.pkl')
c=pd.read_pickle('/tmp/r327_100_COMBO30.pkl');w=pd.read_pickle('/tmp/r327_100_EW.pkl');print('COMBO30 rank101-500 HOLDOUT (ek baar):',met(c,HS,E),'EW',met(w,HS,E),'NIFTYBEES',met(NB,HS,E),'vs Nifty',ex(c,NB,HS,E),'vs EW',ex(c,w,HS,E))
g=(lambda a,b:(a*b.reindex(a.index).ffill()).reindex(D,method='ffill'))(V.rd('data/global/CMD_GOLD.csv'),V.rd('data/global/FX_USDINR.csv')).bfill()
W=pd.DataFrame({'N':NB,'C':pd.read_pickle('/tmp/r327_0_COMBO20.pkl'),'G':g}).dropna().resample('W-FRI').last();W['B']=taxed(E1).reindex(W.index);W['B2']=taxed(E2).reindex(W.index);x=W.pct_change().fillna(0);print('haftewar corr',x[x.index<HO].corr().round(2).to_dict())
def mix(w):
    v=np.array(list(w.values()),float);t=v.copy();o=[];y=x.index[0].year
    for d,rr in zip(x.index,x[list(w)].values):
        if d.year!=y: v=t*v.sum();y=d.year
        v=v*(1+rr);o.append(v.sum())
    return pd.Series(o,index=x.index)
for k,w in {'Nifty':{'N':1},'Gold':{'G':1},'COMBO20(1-200)':{'C':1},'B52sec H13':{'B':1},'B52sec H26':{'B2':1},'CHAMPION-3 N+C+G':{'N':1/3,'C':1/3,'G':1/3},'2/3N+1/3G':{'N':2/3,'G':1/3},'N+B+G':{'N':1/3,'B':1/3,'G':1/3},'C+B+G':{'C':1/3,'B':1/3,'G':1/3},'N+C+B+G /4':{'N':.25,'C':.25,'B':.25,'G':.25}}.items():
    m=mix(w);print(f'{k:18s} dev {met(m,A0,HS)} | hold {met(m,HS,E)}')
