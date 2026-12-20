"""r337d (20 Dec 2026) — 'BURA mausam' guardrail momentum par (pehle likha):
 Har mahine: share ka agla calendar mahina pichhle 10 saal me (>=7 saal data) ausat rel <= -3% aur <=25% saal + => BAD. Ulta >= +3%, >=75% => GOOD.
 MOM top 20% (group-war, r337 jaisa) vs MOM top 20% me se BAD hatao (MOM-noBAD) vs MOM top 20% + GOOD ko pehle (MOM top 30% me GOOD wale + baaki top 20%).
 Mapa: group EW se excess; dev 2005-24H1 / holdout. Kaam ka: MOM-noBAD dev aur holdout dono me MOM se upar."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV[R.columns].astype('float64');ON=ON[R.columns];D=R.index;C=R.columns
RR=R.fillna(0).values;I=np.cumprod(1+RR,axis=0);ONv=ON.values;me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
cnt=pd.DataFrame(ONv.astype(float),index=D).rolling(251).sum().values;T125=TV.rolling(125,min_periods=80).median().values
X=pd.DataFrame(I,index=D,columns=C).where(ON).ffill(limit=5);CM=X.iloc[me]/X.iloc[me].shift()-1
RKm=pd.DataFrame(T125[me],columns=C).rank(axis=1,ascending=False).shift().values;CMv=CM.values;LQ=RKm<=1000
REL=np.where(LQ,CMv,np.nan);REL=REL-np.nanmean(REL,axis=1,keepdims=True)
GR=[(1,100),(101,250),(251,500),(501,1000),(1001,2000)];rows=[]
for k,i in enumerate(me):
    if D[i]<pd.Timestamp('2004-12-01') or k+1>=len(me): continue
    e1=i+1;e2=me[k+1]+1 if me[k+1]+1<len(D) else len(D)-1
    ok=ONv[i]&(cnt[i]>=235)&np.isfinite(T125[i]);idx=np.where(ok)[0];rk=pd.Series(T125[i][idx]).rank(ascending=False).values
    fr=I[e2,idx]/I[e1,idx]-1;mom=I[i-21,idx]/I[i-250,idx]-1
    sv=np.array([REL[k+1-12*j,idx] if k+1-12*j>=1 else np.full(len(idx),np.nan) for j in range(1,11)]);n=np.isfinite(sv).sum(0)
    mu=np.where(n>=7,np.nanmean(sv,0),np.nan);hit=np.where(n>=7,(sv>0).sum(0)/n.clip(1),np.nan)
    BAD=(mu<=-.03)&(hit<=.25);GOOD=(mu>=.03)&(hit>=.75)
    for g,(lo,hi) in enumerate(GR,1):
        s=(rk>=lo)&(rk<=hi)
        if s.sum()<30: continue
        f=fr[s];q=pd.Series(mom[s]).rank(pct=True).values;b=BAD[s];gd=GOOD[s];top=q>.8
        o=dict(d=D[e1],g=f'G{g}',ew=np.nanmean(f),MOM=np.nanmean(f[top]),noBAD=np.nanmean(f[top&~b]),nbad=int((top&b).sum()),BADonly=np.nanmean(f[top&b]) if (top&b).any() else np.nan,
               GOODfirst=np.nanmean(f[(top&~b)|((q>.7)&gd)]),allBAD=np.nanmean(f[b]) if b.sum() else np.nan,allGOOD=np.nanmean(f[gd]) if gd.sum() else np.nan)
        rows.append(o)
df=pd.DataFrame(rows);HO=pd.Timestamp('2024-07-01');tt=lambda x:(x.mean()*100,x.mean()/x.std()*len(x)**.5 if len(x)>2 else np.nan)
L=[]
for g,x in df.groupby('g'):
    for nm in ('MOM','noBAD','GOODfirst','BADonly','allBAD','allGOOD'):
        ex=(x[nm]-x.ew).dropna();dd=x.d[ex.index];a,ta=tt(ex[dd<HO]);h,th=tt(ex[dd>=HO]);L.append(dict(group=g,sig=nm,dev=round(a,2),t=round(ta,1),hold=round(h,2),hold_t=round(th,1),months=len(ex)))
    L.append(dict(group=g,sig='noBAD-MOM',dev=round(tt((x.noBAD-x.MOM)[x.d<HO])[0],2),t=round(tt((x.noBAD-x.MOM)[x.d<HO])[1],1),hold=round(tt((x.noBAD-x.MOM)[x.d>=HO])[0],2),hold_t=round(tt((x.noBAD-x.MOM)[x.d>=HO])[1],1),months=len(x)))
T=pd.DataFrame(L);T.to_csv(H+'/r337d_table.csv',index=False);print(T.to_string(index=False));print('MOM top20% me ausat BAD share/mahina:',df.groupby('g').nbad.mean().round(2).to_dict())
