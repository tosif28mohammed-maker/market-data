"""r387b: MOM+52wH aur MOM ki majbooti — rebalance din badlo (offset 0/7/14), n 15/30/50, aur universe rank 1-200 vs 201-500. Kharch 0.5%."""
import sys,numpy as np,pandas as pd
exec(open('r387.py').read().split('rows=[]')[0].replace("idx=list(range(D.searchsorted(pd.Timestamp('2004-06-01')),len(D),21))","idx=None"))
def run2(fn,n=30,off=0,lo=0,hi_=500):
    ix=list(range(D.searchsorted(pd.Timestamp('2004-06-01'))+off,len(D),21));out=[];prev=set()
    for a,b in zip(ix[:-1],ix[1:]):
        d=D[a];t=tov.loc[d].where(ON.loc[d]).dropna();uni=list(t[t>=1].nlargest(hi_).index[lo:])
        g=(1+R.iloc[a+1:b+1][uni].fillna(0)).prod()-1;pick=list(fn(d,uni).dropna().nlargest(n).index)
        turn=len(set(pick)-prev)/n;out.append((d,g[pick].mean()-turn*.005,g.mean(),N.iloc[b]/N.iloc[a]-1,1));prev=set(pick)
    return pd.DataFrame(out,columns=['d','p','b','n','inv']).set_index('d')
for k in ('MOM12-1','MOM+52wH'):
    for lab,kw in (('off7',dict(off=7)),('off14',dict(off=14)),('n15',dict(n=15)),('n50',dict(n=50)),('rank1-200',dict(hi_=200)),('rank201-500',dict(lo=200))):
        df=run2(S[k],**kw)
        for part,x in (('DEV',df['2005':'2024-06']),('HOLD',df['2024-07':])): print(f"{k:9s} {lab:12s} {part:4s} {st(x)}",flush=True)
