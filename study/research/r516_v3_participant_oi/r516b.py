"""r516b scenario: BANKNIFTY/NIFTY gbm BASE+OI sauda — long vs short, VIX tihai, daur; aur har OI feature ka akela IC (dev) open->close agle din."""
import sys,numpy as np,pandas as pd;sys.path.insert(0,'/home/claude/market-data/study/research/r516_v3_participant_oi');sys.path.insert(0,'/home/claude/market-data/study/research/r322_v3_index_ml')
import r516 as A,r322 as M
for nm in ['NIFTY','BANKNIFTY']:
    M.feats=A.feats_oi;t=M.run(nm,'gbm');X,y,d=A.feats_oi(nm);t['vix']=X.vix.reindex(t.index);n=t.pos*t.y-.0007*t.pos.abs();z=t[t.pos!=0].copy();z['n']=n[t.pos!=0]
    z['vq']=pd.qcut(z.vix,3,labels=['VIXkam','VIXbeech','VIXzyada'])
    print(nm,'long/short net%',z.groupby('pos').n.agg(['count','mean']).round(4).to_dict(),'| VIX',z.groupby('vq').n.agg(lambda s:round(s.mean()*100,3)).to_dict())
    dev=(X.index>='2013')&(X.index<'2024-07-01')
    for c in A.O:
        a=X.loc[dev,c];b=y[dev];ok=a.notna()&(b.abs()<.12);ic=np.corrcoef(a[ok],b[ok])[0,1];print('   IC',c,round(ic,3),'t',round(ic*np.sqrt(ok.sum()),1))
