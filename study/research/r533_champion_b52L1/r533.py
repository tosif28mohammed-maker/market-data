"""r533 (30 Dec 2026 raat, Budhvaar deep) — r521 dobara, r524 ke imaandar roop se: CHAMPION-3 ka stock-hissa COMBO20 ki jagah B52+SECTOR **L1 label (list1000 + dead_sector high/medium)**, H26 + stop 15% (r524 me ye roop holdout +4.5), aur H13 L1 bhi.
NIYAM PEHLE LIKHA: baaki sab r521 jaisa (N/C/G, saalana barabar, tax lot-saal STCG, 0.5% aana-jaana). PASS: B−A mahina-excess DEV (2011-02..2024-06) t>=2.5 aur DD 3 ank se zyada bura nahi. Holdout pehle dekha ja chuka -> sirf jaankari."""

import sys,os,numpy as np,pandas as pd,warnings,json;warnings.filterwarnings('ignore')
RT='/home/claude/market-data';sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;OUT=os.path.dirname(os.path.abspath(__file__))
# ---- C, N, G (champion jaisa) ----
P=V.prep();NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0);G=P['g']
# ---- B: r327 T1 jaisa ----
R,TV,ON=SP.load();R=R[R.index>='2003-01-01'];TV=TV.reindex(R.index);ON=ON.reindex(R.index)
et=[x for x in R if any(k in x for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX')) or x in ('GOLDSHARE','RELGOLD','KOTAKGOLD','AXISGOLD','HDFCMFGETF','SETFGOLD','QGOLDHALF','SILVER','GOLDCASE')]
R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns];I=(1+R.clip(-.95,1).fillna(0)).cumprod().where(ON)
Cw=I.resample('W-FRI').last();r=Cw.pct_change(fill_method=None);TW=TV.resample('W-FRI').sum().where(Cw.notna());rk=TW.rolling(26,min_periods=8).median().rank(axis=1,ascending=False);ok=Cw.notna();U=ok&(rk>100)&(rk<=600)
ind0=pd.read_csv('/home/claude/universe500/u1000/list1000.csv').set_index('symbol').industry.dropna();ds=pd.read_csv(RT+'/data/fund/dead_sector_ai.csv').drop_duplicates('symbol').set_index('symbol');ds=ds[(ds.sector!='UNKNOWN')&ds.confidence.isin(['high','medium'])].sector;ind=pd.concat([ind0,ds[~ds.index.isin(ind0.index)]])
hh=Cw.shift(1).rolling(52,min_periods=42).max();b52=(Cw>hh)&(Cw.shift(1)<=hh.shift(1));nr=lambda x:((lambda ix:ix>=.95*ix.rolling(26).max())((x.mean(axis=1).fillna(0)+1).cumprod())).values
ss=pd.DataFrame(np.repeat(nr(r.where(U.shift(1,fill_value=False)))[:,None],Cw.shape[1],1),index=Cw.index,columns=Cw.columns)
for g_,v in ind.groupby(ind):
    cs=[x for x in v.index if x in Cw]
    if len(cs)>=8: ss[cs]=np.repeat(nr(r[cs].where(ok[cs]))[:,None],len(cs),1)
rv=r.fillna(0).values;av=ok.values;rkv=rk.fillna(9999).values
def simB(sig,K=20,HH=13,cost=.5,dead=0.,stop=None):
    sv=sig.values;pos={};val={};eq=[1.]
    for t in range(1,len(sv)):
        pr=sum(rv[t,s] for s in pos)/K
        for s in list(pos):
            val[s]*=1+rv[t,s];gone=not av[t:t+4,s].any()
            if t-pos[s]>=HH or gone or (stop and val[s]<1-stop/100):
                if gone: pr-=dead/K
                pos.pop(s);pr-=cost/200/K
        nw=sorted([s for s in np.where(sv[t-1]&av[t])[0] if s not in pos],key=lambda s:rkv[t-1,s])
        for s in nw:
            if len(pos)>=K: break
            pos[s]=t;val[s]=1.;pr-=cost/200/K
        eq.append(eq[-1]*(1+pr))
    return pd.Series(eq,index=Cw.index)
def tax_yearly(n):
    """saal ke ant: shuddh munafa (pichhle saal-ant ke baad) x STCG; ghaata aage. NAV se kaat."""
    v=n.values;res=np.empty(len(v));k=1.;prev=v[0];carry=0.
    for i,d in enumerate(n.index):
        res[i]=v[i]*k
        if i==len(v)-1 or n.index[i+1].year!=d.year:
            g=res[i]-prev+carry;rate=.20 if d>=pd.Timestamp('2024-07-23') else .15
            if g>0: T=g*rate;carry=0.
            else: T=0.;carry=g
            k*=(res[i]-T)/res[i];res[i]-=T;prev=res[i]
    return pd.Series(res,index=n.index)
sig=b52&ss&U
B={}
for nm,HH_,st in (('B',26,15),('B13',13,None)):
    B[nm]=tax_yearly(simB(sig,HH=HH_,stop=st))
B['B_cost1']=tax_yearly(simB(sig,HH=26,stop=15,cost=1.0));Bpre=simB(sig,HH=26,stop=15)
# weekly sab
W=lambda s:s.resample('W-FRI').last()
S=pd.DataFrame({'N':W(NB),'C':W(c),'G':W(G),**{k:v for k,v in B.items()},'Bpre':Bpre}).dropna()
S=S[S.index>='2011-01-01'];Rt=S.pct_change().dropna()
def mix(w,R=Rt):
    ks=list(w);v=np.array([w[k] for k in ks],float);t=v/v.sum();v=t.copy();o=[];y=R.index[0].year;X=R[ks].values
    for d,x in zip(R.index,X):
        if d.year!=y: s=v.sum();tr=np.abs(t*s-v).sum();v=t*(s-tr*.0015);y=d.year
        v=v*(1+x);o.append(v.sum())
    return pd.Series(o,index=R.index)
def met(n):
    n=n.dropna();x=n.pct_change().dropna();yrs=(n.index[-1]-n.index[0]).days/365.25;yy=n.resample('YE').last().pct_change().dropna()
    return dict(CAGR=round(((n.iloc[-1]/n.iloc[0])**(1/yrs)-1)*100,1),DD=round((n/n.cummax()-1).min()*100,1),Sh=round((x.mean()*52-.06)/(x.std()*52**.5),2),worstY=round(yy.min()*100,1) if len(yy) else None)
M={'A N+C+G (aaj)':{'N':1,'C':1,'G':1},'B N+B+G':{'N':1,'B':1,'G':1},'AB N+C/2+B/2+G':{'N':2,'C':1,'B':1,'G':2},
   'B cost1%':{'N':1,'B_cost1':1,'G':1},'B13 N+B13+G':{'N':1,'B13':1,'G':1},'NIFTYBEES':{'N':1},'COMBO akela':{'C':1},'B akela (tax)':{'B':1},'B akela (bina tax)':{'Bpre':1}}
E={k:mix(w) for k,w in M.items()};mo=lambda n:n.resample('ME').last().pct_change().dropna();res={}
for k,n in E.items():
    a=n[n.index<HO];b=n[n.index>=HO];x=(mo(n)-mo(E['A N+C+G (aaj)']));xd=x[x.index<HO];xh=x[x.index>=HO]
    res[k]=dict(dev=met(a),hold=met(b),ex_vs_A_dev=round(xd.mean()*1200,2),t=round(xd.mean()/xd.std()*len(xd)**.5,2) if xd.std()>0 else None,ex_vs_A_hold=round(xh.mean()*1200,2),
               daur={str(p):round(float(z.mean()*1200),2) for p,z in xd.groupby(pd.cut(xd.index.year,[2010,2015,2020,2025]))})
    print(f'{k:20s}',res[k],flush=True)
nf=P['nf'];up=(nf>nf.rolling(200).mean()).resample('ME').last().shift(1)
x=(mo(E['B N+B+G'])-mo(E['A N+C+G (aaj)']));x=x[x.index<HO];u=up.reindex(x.index).fillna(False)
print('B-A Nifty>200DMA:',{bool(a):(round(z.mean()*1200,2),round(z.mean()/z.std()*len(z)**.5,2),len(z)) for a,z in x.groupby(u)})
cr=mo(S['B'])-mo(S['N']);cc=mo(S['C'])-mo(S['N']);print('corr(B-N, C-N) mahina',round(cr.corr(cc),2))
yy=pd.DataFrame({k:E[k].resample('YE').last().pct_change() for k in ['A N+C+G (aaj)','B N+B+G','AB N+C/2+B/2+G','NIFTYBEES']}).dropna().round(3)*100;print(yy.to_string())
