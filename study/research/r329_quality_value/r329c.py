"""r329c — majbooti (dev-only, 101-500): (1) 2018-20 me ek-do timahi data gayab -> 4 me se 3 timahi ho to bhi lo (ausat x4), coverage badhao; (2) N 20/40; (3) post-hoc: COMBO me se sirf GROW ke neeche 20% bahar (avoid roop)."""
import sys;sys.argv=['x']
import r329 as M
from r329 import *
def feat2(s,d):
    z=feat(s,d)
    if z: return z
    for bs in ('consolidated','standalone'):
        g=G.get((s,bs))
        if g is None: continue
        g=g[[x<=d and y==y for x,y in zip(g[:,1],g[:,2])]]
        if len(g)<3 or (d-g[-1,5]).days>200: continue
        q0=g[-1,0];m={x[0]:x for x in g};L=[m[q0-k] for k in range(5) if q0-k in m][:4]
        sh=[x[4] for x in L if x[4]>0]
        if len(L)<3 or not sh: continue
        iq=RAW.index.searchsorted(g[-1,5],side='right')-1
        if iq<0: continue
        r0,a0,a1=RAW[s].values[iq],ADJ[s].values[iq],ADJ[s].values[RAW.index.searchsorted(d,side='right')-1]
        if not(r0>0 and a0>0 and a1>0): continue
        mc=sh[0]*r0*a1/a0;mg=[m[q0-k][2]/m[q0-k][3] for k in range(8) if q0-k in m and m[q0-k][3]>0];y=m.get(q0-4)
        return np.mean([x[2] for x in L])*4/mc,-np.std(np.clip(mg,-1,1)) if len(mg)>=5 else np.nan,(L[0][2]-y[2])/mc if y is not None else np.nan,mc/1e7
V.COST=.004
for lab,fn in (('asli (4 timahi)',feat),('dheela (3+ timahi)',feat2)):
    S={};UU=pd.DataFrame(False,index=D,columns=R.columns);cov=[];ls=[]
    for i in me:
        ok=ON.iloc[i]&(cnt.iloc[i]>=235);k=T60.iloc[i][ok].rank(ascending=False);c=k.index[(k>100)&(k<=500)];x={s:fn(s,D[i]) for s in c};x=pd.DataFrame({s:v for s,v in x.items() if v},index=['EY','STAB','GROW','MC']).T;cov.append((D[i].year,len(x)/len(c)));c=x.index
        UU.iloc[i+1:min(i+24,len(D)),UU.columns.get_indexer(c)]=True;m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c];pr=lambda z:z.rank(pct=True);qv=pd.concat([pr(x.EY),pr(x.STAB),pr(x.GROW)],axis=1).mean(axis=1,skipna=False);co=pr(m)+pr(-v)
        S[i]={q:z.dropna().sort_values(ascending=False) for q,z in {'GROW':x.GROW,'QV':qv,'COMBO':co,'COMBO+QV':co+2*pr(qv),'COMBO bina GROW-Q1':co[~(pr(x.GROW)<=.2)]}.items()}
        if i+22<len(D) and D[i+22]<HO:
            fr=If.iloc[i+22][c]/If.iloc[i+1][c]-1;g_=pr(x.GROW);ls.append((fr[g_>.8].mean()-fr[g_<=.2].mean(),fr[g_<=.2].mean()-fr.mean()))
    P=dict(R=RR[D<LAST],D=D[D<LAST],me=[i for i in me if i+1<(D<LAST).sum()],S=S,g=pd.Series(1.,index=D),f2=pd.Series(True,index=D));ew=(1+RR.where(ON).where(UU).mean(axis=1).fillna(0)+V.DIV).cumprod();l=np.array(ls)*100
    print(lab,'coverage',pd.DataFrame(cov).groupby(0)[1].mean().round(2).to_dict(),'EW',met(ew,A0,HS),'| GROW Q5-Q1 %.2f t%.1f, Q1 %.2f t%.1f'%tuple(v for j in (0,1) for v in (l[:,j].mean(),l[:,j].mean()/l[:,j].std()*len(l)**.5)),flush=True)
    for N_ in (20,30,40):
        Z={s:V.sim(P,s,N_,0,0)[0] for s in S[me[0]]}
        for s,n in Z.items(): print(f"  N{N_} {s:20s} {met(n,A0,HS)} vs EW {ex(n,ew,A0,HS)} vs COMBO {ex(n,Z['COMBO'],A0,HS) if s!='COMBO' else '-'}",flush=True)
