"""r337b (20 Dec 2026) — r337 ke PASS ki sandeh-jaanch (pehle likha):
 (a) SEAS roop: saal 1-5, 6-10, 1-10 (asli), aur SEAS-MINUS (wahi mahina - baaki mahino ka ausat, Heston-Sadka 'sach me mausam' ya sirf 'achha share').
 (b) Double sort: MOM top 30% ke andar SEAS upar-aadha minus neeche-aadha (kya mausam momentum me kuch jodta hai?).
 (c) Mila-jula: MS = rank(MOM)+rank(SEAS), MR = rank(MOM)+rank(RESMOM), MSR = teeno; top 20% vs group EW, turnover, kharch ke baad.
 Wahi universe/group/DEV/holdout/daur r337 jaise. PASS: dev t>=2, >=2/3 daur +, holdout >0; 'kaam ka' tabhi jab kharch ke baad bhi MOM se behtar."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV[R.columns].astype('float64');ON=ON[R.columns];D=R.index;C=R.columns
RR=R.fillna(0).values;I=np.cumprod(1+RR,axis=0);ONv=ON.values
me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
cnt=pd.DataFrame(ONv.astype(float),index=D).rolling(251).sum().values;T125=TV.rolling(125,min_periods=80).median().values
X=pd.DataFrame(I,index=D,columns=C).where(ON).ffill(limit=5);CM=(X.iloc[me]/X.iloc[me].shift()-1);CMv=CM.values
GR=[(1,100),(101,250),(251,500),(501,1000),(1001,2000)];rows=[]
pr=lambda v:pd.Series(v).rank(pct=True).values
for k,i in enumerate(me):
    if D[i]<pd.Timestamp('2004-12-01') or k+1>=len(me): continue
    e1=i+1;e2=me[k+1]+1 if me[k+1]+1<len(D) else len(D)-1
    ok=ONv[i]&(cnt[i]>=235)&np.isfinite(T125[i]);idx=np.where(ok)[0];rk=pd.Series(T125[i][idx]).rank(ascending=False).values
    fr=I[e2,idx]/I[e1,idx]-1;mom=I[i-21,idx]/I[i-250,idx]-1
    sv=np.array([CMv[k+1-12*j,idx] if k+1-12*j>=1 else np.full(len(idx),np.nan) for j in range(1,11)])
    def sm(a,b,mn):
        z=sv[a:b];n=np.isfinite(z).sum(0);return np.where(n>=mn,np.nanmean(z,0),np.nan)
    s10=sm(0,10,5);s15=sm(0,5,3);s610=sm(5,10,3)
    allm=np.array([CMv[j,idx] for j in range(max(1,k-119),k+1)]);oth=np.where(np.isfinite(allm).sum(0)>=60,np.nanmean(allm,0),np.nan);smin=s10-oth
    res=np.full(len(idx),np.nan)
    if k>=36:
        Y=CMv[k-35:k+1][:,idx];mk=np.nanmean(Y,axis=1)
        for j in range(len(idx)):
            y=Y[:,j];m=np.isfinite(y)
            if m.sum()<24: continue
            b=np.polyfit(mk[m],y[m],1);e=y-(b[0]*mk+b[1]);z=e[-12:-1];z=z[np.isfinite(z)]
            if len(z)>=8 and z.std()>0: res[j]=z.sum()/z.std()
    for g,(lo,hi) in enumerate(GR,1):
        s=(rk>=lo)&(rk<=hi)
        if s.sum()<30: continue
        f=fr[s];o=dict(d=D[e1],g=f'G{g}',ew=np.nanmean(f));nm_=C[idx][s]
        for nm,v in (('S10',s10[s]),('S1_5',s15[s]),('S6_10',s610[s]),('SMINUS',smin[s])):
            m=np.isfinite(v)
            if m.sum()>=25: q=pr(v[m]);o[nm]=np.nanmean(f[m][q>.8])
        mg,sg,rg=mom[s],s10[s],res[s];qm=pr(mg);top=qm>.7;mm=top&np.isfinite(sg)
        if mm.sum()>=10: q=pr(sg[mm]);o['DS_hi']=np.nanmean(f[mm][q>.5]);o['DS_lo']=np.nanmean(f[mm][q<=.5])
        for nm,parts in (('MOM',[mg]),('MS',[mg,sg]),('MR',[mg,rg]),('MSR',[mg,sg,rg])):
            m=np.all([np.isfinite(p) for p in parts],axis=0)
            if m.sum()<25: continue
            sc=np.sum([pr(p[m]) for p in parts],axis=0);q=pr(sc);o[nm]=np.nanmean(f[m][q>.8]);o[nm+'_sel']=set(nm_[m][q>.8])
        rows.append(o)
df=pd.DataFrame(rows);df.to_pickle('/tmp/r337b.pkl');HO=pd.Timestamp('2024-07-01');ER=[('2005','2013'),('2013','2020'),('2020','2024-07-01')]
tt=lambda x:(x.mean()*100,x.mean()/x.std()*len(x)**.5 if len(x)>2 else np.nan)
L=[]
for g,x in df.groupby('g'):
    for nm in ('S10','S1_5','S6_10','SMINUS','DS','MOM','MS','MR','MSR'):
        ex=(x.DS_hi-x.DS_lo) if nm=='DS' else (x[nm]-x.ew);ex=ex.dropna();dd=x.d[ex.index];dv=dd<HO
        a,ta=tt(ex[dv]);h,th=tt(ex[~dv]);er=[tt(ex[(dd>=p)&(dd<q)])[0] for p,q in ER]
        to=np.nan
        if nm+'_sel' in x:
            S=x[nm+'_sel'].tolist();to=np.nanmean([1-len(S[j]&S[j-1])/len(S[j]) for j in range(1,len(S)) if isinstance(S[j],set) and isinstance(S[j-1],set) and S[j]])
        c=(.004 if g in('G1','G2','G3') else .008)*2*to*100
        L.append(dict(group=g,sig=nm,dev=round(a,2),t=round(ta,1),E1=round(er[0],2),E2=round(er[1],2),E3=round(er[2],2),hold=round(h,2),hold_t=round(th,1),turn=round(to,2),net=round(a-c,2) if to==to else None,net_hold=round(h-c,2) if to==to else None,PASS='PASS' if ta>=2 and sum(e>0 for e in er)>=2 and h>0 else ''))
T=pd.DataFrame(L);T.to_csv(H+'/r337b_table.csv',index=False);pd.set_option('display.width',250);print(T.to_string(index=False))
print('\nDS = MOM top30% ke andar SEAS upar-aadha minus neeche-aadha (spread). net = dev - turnover x kharch.')
