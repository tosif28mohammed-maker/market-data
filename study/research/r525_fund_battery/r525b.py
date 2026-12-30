"""r525b — r525 ke features (/tmp/r525_X.pkl) par S1-S5 basket excess, placebo, kharch, holdout, fail_why."""
import sys,os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/scripts');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V;HO=V.HO
X=pd.read_pickle('/tmp/r525_X.pkl');X=X[X.fr.notna()&(X.fr>-.95)];X['fr']=X.fr.clip(-.9,3)
S1=(X.rvg>.15)&(X.npg>.20)&(X.ttm>0)&(X.ttm4>0)
SIG={'S1 GROWTH':S1,'S2 GARP':S1&(X.pe<30)&(X.pe/(X.npg*100)<1),'S3 TURNAROUND':(X.ttm>0)&(X.ttm1<=0),
     'S4 DILUTION>10% (avoid)':X.dil>.10,'S5 PE>100 (avoid)':X.pe>100,'S5b LOSS (avoid)':X.ttm<=0}
rng=np.random.default_rng(7);res={}
print('coverage share/mahina:',X.groupby(['u','d']).size().groupby('u').describe()[['mean','min','max']].round(0).to_string())
for nm,m in SIG.items():
    for u in ('BADA','MID'):
        Z=X[X.u==u].assign(sg=m[X.u==u]);rows=[];prev=set()
        for d,g in Z.groupby('d'):
            bs=g[g.sg];
            if len(bs)<5: continue
            cur=set(bs.s);to=1 if not prev else len(cur-prev)/len(cur);prev=cur
            ex=bs.fr.mean()-g.fr.mean();pl=[g.fr.values[rng.choice(len(g),len(bs),replace=False)].mean()-g.fr.mean() for _ in range(100)]
            rows.append((d,ex,len(bs),to,np.array(pl)))
        if not rows: print(nm,u,'koi mahina nahi');continue
        T=pd.DataFrame(rows,columns=['d','ex','n','to','pl']).set_index('d')
        for per,a,z in (('DEV','2017-01-01',HO),('HOLD',HO,'2027')):
            t=T[(T.index>=a)&(T.index<z)]
            if len(t)<6: print(f'{nm:26s} {u:4s} {per}: mahine {len(t)}');continue
            mu=t.ex.mean()*12*100;tt=t.ex.mean()/t.ex.std()*len(t)**.5;net=mu-(0.8*t.to.mean()*12 if 'avoid' not in nm else 0)
            plm=np.stack(t.pl.values).mean(axis=0)*1200;pct=(plm<mu).mean()
            print(f'{nm:26s} {u:4s} {per}: excess {mu:+.1f}%/saal t{tt:.1f} | net(kharch) {net:+.1f} | n ausat {t.n.mean():.0f} mahine {len(t)} | jeet {100*(t.ex>0).mean():.0f}% | placebo pct {pct:.2f}',flush=True)
        res[(nm,u)]=T
pd.to_pickle(res,'/tmp/r525_res.pkl')
import fail_why_lib as fw
for k,T in res.items():
    t=T[T.index<HO];tr=pd.DataFrame({'entry_date':t.index,'exit_date':t.index+pd.offsets.MonthEnd(1),'ret':(t.ex*100).values})
    if k[0].startswith(('S1','S3','S5b')):
        print('\n',k);print(fw.check(tr,str(k))['text'])
