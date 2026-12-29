"""r516c (likha pehle): akela feature fiin1 = FII index-futures net% (L-S)/(L+S) ka 1-din badlaav (t-1 shaam tak). Niyam: |fiin1| apne pichhle 500 din ke 67 pct se upar ho to
din t open par uski DISHA me future (long jab badha, short jab ghata), close par band. Kharch 0.07%. Dev 2013..2024-06; chance = fiin1 ko din-dar shuffle 500x; daur; dono index. 
PASS: dev net t>=3 dono index, shuffle 99 pct. Tabhi holdout."""
import sys,numpy as np,pandas as pd;sys.path.insert(0,'/home/claude/market-data/study/research/r516_v3_participant_oi');sys.path.insert(0,'/home/claude/market-data/study/research/r322_v3_index_ml')
import r516 as A,r322 as M
show_hold='--hold' in sys.argv
for nm in ['NIFTY','BANKNIFTY']:
    X,y,d=A.feats_oi(nm);ok=M.o_ok(d)&(y.abs()<.12)&X.fiin1.notna();f=X.fiin1[ok];y=y[ok]
    thr=f.abs().rolling(500,min_periods=250).quantile(.67).shift();pos=np.sign(f).where(f.abs()>thr,0).fillna(0)
    def stat(pos,a,b):
        m=(pos.index>=a)&(pos.index<b)&(pos!=0);n=(pos*y-.0007*pos.abs())[m];return len(n),n.mean()*100,n.mean()/n.std()*np.sqrt(len(n)) if len(n)>2 else np.nan,(n>0).mean()*100,((pos*y-.0007*pos.abs())[(pos.index>=a)&(pos.index<b)]).pipe(lambda s:s.mean()/s.std()*250**.5)
    s=stat(pos,'2013','2024-07-01');print(nm,'DEV sauda %d net %.3f%% t %.2f jeet %.0f%% Sh %.2f'%s)
    for e,a,b in [('13-16','2013','2017'),('17-20','2017','2021'),('21-24H1','2021','2024-07-01')]:print('   ',e,'n %d net %.3f t %.2f jeet %.0f Sh %.2f'%stat(pos,a,b))
    L=pos.where(pos>0,0);S=pos.where(pos<0,0);print('    long',' n %d net %.3f t %.2f'%stat(L,'2013','2024-07-01')[:3],'| short',' n %d net %.3f t %.2f'%stat(S,'2013','2024-07-01')[:3])
    rng=np.random.default_rng(1);sh=[]
    for _ in range(500):
        p2=pd.Series(rng.permutation(pos.values),index=pos.index);sh.append(stat(p2,'2013','2024-07-01')[2])
    print('    shuffle t 99pct %.2f asli pct %.3f'%(np.percentile(sh,99),np.mean(np.array(sh)<s[2])))
    if show_hold: print('    HOLDOUT 2024-07..: n %d net %.3f t %.2f jeet %.0f Sh %.2f'%stat(pos,'2024-07-01','2030'))
