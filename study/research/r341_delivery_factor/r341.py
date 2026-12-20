"""r341 (20 Dec 2026) — DELIVERY % ek naya cross-section factor (survfree adj 2016-26 DELIV_PER, delisted sahit). Pehle sirf ghatna-roop (r148/r307) dekha tha.
NIYAM PEHLE LIKHA: har mahine ka ant, group G1-G5 (r337 jaise turnover rank), sauda agle din close se agle mahine tak.
 DLVLVL = pichhle 63 din ka ausat delivery% (zyada = niveshak ka share, kam = satta).  DLVABN = 21 din ausat - apna 250 din ausat (achanak zyada delivery = jama karna?).
 DLVABN_UP = DLVABN sirf un share me jinka 21 din return > 0 (chadhte hue jama), DLVABN_DN = gire hue me (girte me jama = 'smart money'?).
 MOMxDLV = MOM top 30% me DLVABN upar-aadha minus neeche-aadha.
 DEV 2017-01..2024-06 (daur 17-19, 20-21, 22-24H1), HOLDOUT 2024-07..2026-10. PASS: top20% - group EW t>=2, 2/3 daur +, holdout +. 6 factor x 5 group = 30 jaanch."""
import sys,os,glob,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad);R=R[R.index>='2015-06-01'].clip(-.95,1).astype('float64');TV=TV.reindex(R.index)[R.columns].astype('float64');ON=ON.reindex(R.index)[R.columns];D=R.index;C=R.columns
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','DELIV_PER']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last');DL=b.pivot(index='DATE',columns='SYMBOL',values='DELIV_PER').reindex(index=D,columns=C).astype('float64')
DL=DL.where(ON&(DL>0)&(DL<=100));print('deliv coverage',DL.notna().sum().sum()/ON.sum().sum())
RRv=R.fillna(0).values;I=np.cumprod(1+RRv,axis=0);ONv=ON.values;me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
cnt=pd.DataFrame(ONv.astype(float)).rolling(251).sum().values;T125=TV.rolling(125,min_periods=80).median().values
d63=DL.rolling(63,min_periods=40).mean().values;d21=DL.rolling(21,min_periods=12).mean().values;d250=DL.rolling(250,min_periods=150).mean().values
GR=[(1,100),(101,250),(251,500),(501,1000),(1001,2000)];rows=[];pr=lambda v:pd.Series(v).rank(pct=True).values
for k,i in enumerate(me):
    if D[i]<pd.Timestamp('2016-12-01') or k+1>=len(me): continue
    e1=i+1;e2=me[k+1]+1 if me[k+1]+1<len(D) else len(D)-1
    ok=ONv[i]&(cnt[i]>=235)&np.isfinite(T125[i]);idx=np.where(ok)[0];rk=pd.Series(T125[i][idx]).rank(ascending=False).values
    fr=I[e2,idx]/I[e1,idx]-1;mom=I[i-21,idx]/I[i-250,idx]-1;r21=I[i,idx]/I[i-21,idx]-1;lv=d63[i,idx];ab=d21[i,idx]-d250[i,idx]
    for g,(lo,hi) in enumerate(GR,1):
        s=(rk>=lo)&(rk<=hi)
        if s.sum()<30: continue
        f=fr[s];o=dict(d=D[e1],g=f'G{g}',ew=np.nanmean(f))
        for nm,v,flt in (('DLVLVL',lv[s],None),('DLVLOW',-lv[s],None),('DLVABN',ab[s],None),('DLVABN_UP',ab[s],r21[s]>0),('DLVABN_DN',ab[s],r21[s]<=0)):
            m=np.isfinite(v)&(flt if flt is not None else True)
            if m.sum()<20: continue
            q=pr(v[m]);o[nm]=np.nanmean(f[m][q>.8]);o[nm+'_b']=np.nanmean(f[m][q<=.2])
        qm=pr(mom[s]);top=(qm>.7)&np.isfinite(ab[s])
        if top.sum()>=10: q=pr(ab[s][top]);o['MOMxDLV']=np.nanmean(f[top][q>.5])-np.nanmean(f[top][q<=.5])
        rows.append(o)
df=pd.DataFrame(rows);HO=pd.Timestamp('2024-07-01');ER=[('2017','2020'),('2020','2022'),('2022','2024-07-01')]
tt=lambda x:(x.mean()*100,x.mean()/x.std()*len(x)**.5 if len(x)>2 else np.nan);L=[]
for g,x in df.groupby('g'):
    for nm in ('DLVLVL','DLVLOW','DLVABN','DLVABN_UP','DLVABN_DN','MOMxDLV'):
        if nm not in x: continue
        ex=(x[nm] if nm=='MOMxDLV' else x[nm]-x.ew).dropna();sp=(x[nm]-x[nm+'_b']).dropna() if nm!='MOMxDLV' else ex;dd=x.d[ex.index];dv=dd<HO
        a,ta=tt(ex[dv]);h,th=tt(ex[~dv]);er=[tt(ex[(dd>=p)&(dd<q)])[0] for p,q in ER];s_,ts=tt(sp[x.d[sp.index]<HO])
        L.append(dict(group=g,factor=nm,dev=round(a,2),t=round(ta,1),spread=round(s_,2),spread_t=round(ts,1),E1=round(er[0],2),E2=round(er[1],2),E3=round(er[2],2),hold=round(h,2),hold_t=round(th,1),PASS='PASS' if ta>=2 and sum(e>0 for e in er)>=2 and h>0 else ''))
T=pd.DataFrame(L);T.to_csv(H+'/r341_table.csv',index=False);pd.set_option('display.width',220);print(T.to_string(index=False))
