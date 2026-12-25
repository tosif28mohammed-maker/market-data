"""r505c (AI-EA32AA Quantified Strategies): Laguerre RSI (gamma 0.5 aur 0.6/0.7 plateau) = 0 par close kharid, theek 2 din baad close bech. Nifty (+BankNifty agar ho) 2008-2024/06 DEV, 2024/07+ HOLD.
Kharch 0.1% round trip (futures/ETF). PASS: DEV avg net>0, t>=3, placebo (random din, 2-din hold, 1000 baar) 95 pct se upar; HOLD same disha."""
import numpy as np,pandas as pd,sys,os
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')
def lrsi(c,g):
    L0=L1=L2=L3=c.iloc[0];out=[]
    for x in c.values:
        l0=(1-g)*x+g*L0;l1=-g*l0+L0+g*L1;l2=-g*l1+L1+g*L2;l3=-g*l2+L2+g*L3
        cu=max(l0-l1,0)+max(l1-l2,0)+max(l2-l3,0);cd=max(l1-l0,0)+max(l2-l1,0)+max(l3-l2,0)
        out.append(cu/(cu+cd) if cu+cd>0 else 0.5);L0,L1,L2,L3=l0,l1,l2,l3
    return pd.Series(out,index=c.index)
rng=np.random.default_rng(0)
for f in ('NIFTY','BANKNIFTY'):
    p=RT+f'/data/{f}.csv'
    if not os.path.exists(p): continue
    c=pd.read_csv(p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;c=c[c>0]
    f2=(c.shift(-2)/c-1)
    for g in (0.5,0.6,0.7,0.8):
        L=lrsi(c,g);sig=(L<=0.0001)
        # no overlap: skip signals within 2 days
        idx=[];last=None
        for i,d in enumerate(c.index):
            if sig.iloc[i] and (last is None or i-last>2) and i<len(c)-2: idx.append(d);last=i
        r=f2.loc[idx]-0.001
        for nm,m in (('DEV',(r.index>='2008')&(r.index<'2024-07')),('HOLD',r.index>='2024-07')):
            x=r[m]
            if len(x)<5: print(f,g,nm,'n',len(x));continue
            base=f2[(f2.index>='2008')&(f2.index<'2024-07') if nm=='DEV' else f2.index>='2024-07'].dropna()
            pl=[base.sample(len(x),random_state=k).mean() for k in range(500)]
            print(f"{f} g{g} {nm}: n{len(x)} net {x.mean()*100:+.3f}% t{x.mean()/x.std()*len(x)**.5:.2f} jeet {(x>0).mean()*100:.0f}% | gross-vs-random pctile {(np.array(pl)<x.mean()+0.001).mean()*100:.0f}")
