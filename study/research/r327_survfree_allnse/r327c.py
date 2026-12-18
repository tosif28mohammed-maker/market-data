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

# r327c: sector gate me asli sector-jaankari hai ya sirf 'zinda share' ki taraf jhukaav? -> industry label survivors ke beech shuffle (placebo)
def gate(lab):
    z=mk.copy()
    for g0,v in lab.groupby(lab):
        cs=[c for c in v.index if c in Cw]
        if len(cs)>=8: z[cs]=np.repeat(nr(r[cs].where(ok[cs]))[:,None],len(cs),1)
    return z
lab=ind[ind.index.isin(Cw.columns)]
for HH,st in ((13,None),(26,15)):
    a=cg(sim(b52&gate(lab)&U,HH=HH,stop=st),A0,HS);q=[]
    for k in range(40): q.append(cg(sim(b52&gate(pd.Series(np.random.default_rng(k).permutation(lab.values),index=lab.index))&U,HH=HH,stop=st),A0,HS))
    q=np.array(q);print(f'H{HH} asli sector {a:.1f}% | shuffle sector med {np.median(q):.1f} 95pct {np.percentile(q,95):.1f} asli ka pct {(q<a).mean():.2f}',flush=True)
everU=U.any();dl=[c for c in U.columns if everU[c] and c not in lab.index];print('U me kabhi aaye, sector nahi pata:',len(dl),'| MID+SMALL 52w signal me unka hissa',round(float((b52&U)[dl].values.sum()/(b52&U).values.sum()),2))
pd.DataFrame({'symbol':dl,'pehla':[ON[c].idxmax().date() for c in dl],'aakhri':[ON[c][::-1].idxmax().date() for c in dl],'signal':[int((b52&U)[c].sum()) for c in dl]}).sort_values('signal',ascending=False).to_csv(H+'/dead_need_sector.csv',index=False)
for lo in (0,100):
    for q in ('COMBO20','COMBO30','MOM1220','MOM1230','LOWVOL20','LOWVOL30'):
        n=pd.read_pickle(f'/tmp/r327_{lo}_{q[:-2]}{q[-2:]}.pkl');print(lo,q,'hold',met(n,HS,E))
