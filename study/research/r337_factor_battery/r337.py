"""r337 (20 Dec 2026) — naye 'factor' niyam, survivorship-free SAB-NSE panel (2003-26, delisted sahit) par, har size-group alag.
NIYAM NATEEJE SE PEHLE LIKHA (badla nahi jayega):
 Universe har mahine ke aakhri din: us din trade, pichhle 251 me >=235 din trade, ETF/index bahar. Group = 125-din median turnover rank:
  G1 1-100 (~top50/large), G2 101-250 (large-mid), G3 251-500 (mid), G4 501-1000 (small), G5 1001-2000 (micro).
 Sauda: signal mahine ke aakhri din, return AGLE din ke close se agle mahine ke (aakhri din+1) close tak.
 Factor (sab nayi soch; pehle sirf F&O par MOM/MAX r160 me dekha tha):
  MOM   = 12-1 mahine return (tulna ke liye).
  SEAS  = Heston-Sadka: wahi calendar mahina pichhle 1..10 saal ka ausat return (>=5 saal). 'Har share ka apna mausam'.
  RESMOM= residual momentum: 36 mahine market(EW) par regression, pichhle 12-2 mahine ke residual ka jod / unka std (>=24 mahine).
  LOWMAX= -(pichhle 21 din ka sabse bada ek-din return) (lottery share se door).
  FIP   = frog-in-the-pan: MOM ke top 30% me 'dheere-dheere' chadhe (ID kam) — ID = sign(MOM)*(%ghate din - %badhe din) 12-1 window.
  MOMNOMAX = MOM top 30% me se MAX ke top 30% hatao.
 Mapa: (a) top 20% (FIP/MOMNOMAX: chuni hui soochi) EW ka mahine return - group EW = 'excess'; (b) Q5-Q1 (top 20% - bottom 20%).
 DEV = 2005-01..2024-06; daur E1 2005-12, E2 2013-19, E3 2020-24H1. HOLDOUT = 2024-07..2026-10 (panel ka ant).
 PASS (group-war): dev excess t>=2, 3 me se >=2 daur +, holdout excess > 0. 7x5=35 jaanch -> tukke se ~1 PASS sambhav; isliye
 PASS ke baad hi kharch (0.4%/taraf G1-3, 0.8% G4-5) ke saath turnover dekh ke 'kaam ka' kaha jayega. Koi PASS delete nahi."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV[R.columns].astype('float64');ON=ON[R.columns];D=R.index
RR=R.fillna(0).values;I=np.cumprod(1+RR,axis=0);ONv=ON.values
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
cnt=pd.DataFrame(ONv.astype(float),index=D).rolling(251).sum().values;T125=TV.rolling(125,min_periods=80).median().values
# calendar mahina return (aakhri din se aakhri din), share trade na ho to NaN
X=pd.DataFrame(I,index=D,columns=R.columns).where(ON).ffill(limit=5);CM=(X.iloc[me]/X.iloc[me].shift()-1);CM.index=[D[i] for i in me];CMv=CM.values
GR=[(1,100),(101,250),(251,500),(501,1000),(1001,2000)]
rows=[];k0=[k for k,i in enumerate(me) if D[i]>=pd.Timestamp('2004-12-01') and k+1<len(me)]
for k in k0:
    i=me[k];e1=i+1;e2=me[k+1]+1 if me[k+1]+1<len(D) else len(D)-1
    ok=ONv[i]&(cnt[i]>=235)&np.isfinite(T125[i]);idx=np.where(ok)[0]
    if len(idx)<100: continue
    rk=pd.Series(T125[i][idx]).rank(ascending=False).values
    fr=I[e2,idx]/I[e1,idx]-1
    mom=I[i-21,idx]/I[i-250,idx]-1
    mx=np.nanmax(np.where(ONv[i-20:i+1,idx],RR[i-20:i+1,idx],np.nan),axis=0)
    w=RR[i-250:i-20,idx];wo=ONv[i-250:i-20,idx];n_=wo.sum(0).clip(1);pos=((w>0)&wo).sum(0)/n_;neg=((w<0)&wo).sum(0)/n_;ID=np.sign(mom)*(neg-pos)
    # SEAS: agla calendar mahina = me[k+1] ka mahina; pichhle saalon ka wahi mahina -> CM index k+1-12*j
    sv=np.array([CMv[k+1-12*j,idx] if k+1-12*j>=1 else np.full(len(idx),np.nan) for j in range(1,11)]);ns=np.isfinite(sv).sum(0);seas=np.where(ns>=5,np.nanmean(sv,0),np.nan)
    # RESMOM
    if k>=36:
        Y=CMv[k-35:k+1][:,idx];mk=np.nanmean(Y,axis=1);res=np.full(len(idx),np.nan)
        for j in range(len(idx)):
            y=Y[:,j];m=np.isfinite(y)
            if m.sum()<24: continue
            b=np.polyfit(mk[m],y[m],1);e=y-(b[0]*mk+b[1]);z=e[-12:-1];z=z[np.isfinite(z)]
            if len(z)>=8 and z.std()>0: res[j]=z.sum()/z.std()
    else: res=np.full(len(idx),np.nan)
    for g,(lo,hi) in enumerate(GR,1):
        s=(rk>=lo)&(rk<=hi)
        if s.sum()<30: continue
        f=fr[s];ew=np.nanmean(f);out=dict(k=k,d=D[e1],g=f'G{g}',ew=ew,n=int(s.sum()))
        for nm,v in (('MOM',mom[s]),('SEAS',seas[s]),('RESMOM',res[s]),('LOWMAX',-mx[s])):
            m=np.isfinite(v)
            if m.sum()<25: continue
            q=pd.Series(v[m]).rank(pct=True).values;ff=f[m]
            out[nm+'_top']=np.nanmean(ff[q>.8]);out[nm+'_bot']=np.nanmean(ff[q<=.2]);out[nm+'_sel']=list(np.array(R.columns[idx][s][m])[q>.8])
        qm=pd.Series(mom[s]).rank(pct=True).values;top=qm>.7;idg=ID[s];mxg=mx[s]
        if top.sum()>=10:
            qi=pd.Series(idg[top]).rank(pct=True).values;out['FIP_top']=np.nanmean(f[top][qi<=.5]);out['FIP_bot']=np.nanmean(f[top][qi>.5]);out['FIP_sel']=list(np.array(R.columns[idx][s])[top][qi<=.5])
            qx=pd.Series(mxg).rank(pct=True).values;sel=top&(qx<=.7);out['MOMNOMAX_top']=np.nanmean(f[sel]);out['MOMNOMAX_bot']=np.nanmean(f[top&(qx>.7)]) if (top&(qx>.7)).sum() else np.nan;out['MOMNOMAX_sel']=list(np.array(R.columns[idx][s])[sel])
        rows.append(out)
df=pd.DataFrame(rows);df.to_pickle('/tmp/r337.pkl')
HO=pd.Timestamp('2024-07-01');ER=[('2005','2013'),('2013','2020'),('2020',str(HO.date()))]
tt=lambda x:(x.mean()*100,x.mean()/x.std()*len(x)**.5 if len(x)>2 and x.std()>0 else np.nan)
def turn(sel):
    t=[];p=None
    for s in sel:
        if not isinstance(s,list): p=None;continue
        if p is not None and len(s): t.append(1-len(set(s)&set(p))/len(s))
        p=s
    return np.mean(t) if t else np.nan
print('mahine:',df.k.nunique(),'| har group ke share (ausat):',df.groupby('g').n.mean().round(0).to_dict())
L=[]
for nm in ('MOM','SEAS','RESMOM','LOWMAX','FIP','MOMNOMAX'):
    for g,x in df.groupby('g'):
        if nm+'_top' not in x: continue
        x=x.dropna(subset=[nm+'_top']);ex=x[nm+'_top']-x.ew;sp=x[nm+'_top']-x[nm+'_bot'];dv=x.d<HO
        a,ta=tt(ex[dv]);b,tb=tt(sp[dv]);h,th=tt(ex[~dv]);hs,ths=tt(sp[~dv]);er=[tt(ex[(x.d>=p)&(x.d<q)])[0] for p,q in ER];to=turn(x[nm+'_sel'].tolist())
        cost=(.004 if g in('G1','G2','G3') else .008)*2*to*100;ps=(ta>=2)&(sum(e>0 for e in er)>=2)&(h>0)
        L.append(dict(factor=nm,group=g,dev_ex=round(a,2),dev_t=round(ta,1),dev_spread=round(b,2),spread_t=round(tb,1),E1=round(er[0],2),E2=round(er[1],2),E3=round(er[2],2),hold_ex=round(h,2),hold_t=round(th,1),hold_spread=round(hs,2),turn=round(to,2),cost_mo=round(cost,2),net_dev=round(a-cost,2),PASS='PASS' if ps else ''))
T=pd.DataFrame(L);T.to_csv(H+'/r337_table.csv',index=False);pd.set_option('display.width',250);print(T.to_string(index=False))
print('\n(excess/spread = % har mahine; cost_mo = turnover x kharch dono taraf; net_dev = dev_ex - cost)')
