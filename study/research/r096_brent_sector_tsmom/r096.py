# r096 (29 Nov 06:11): (A) r093 aage: Brent +3%/+5% din ke baad oil-users (OMC/paint/aviation/tyre) vs producers (ONGC/OIL) excess vs EW market.
# Signal din t (Brent US close, India band hone ke baad) -> reaction t close->t+1 close (non-tradeable), tradeable t+1 close -> +5/+20.
# (B) P15-2 Nifty TSMOM: month-end Nifty 12m (and 6m) return>0 -> agle mahine Nifty, warna cash (0); vol-scaled variant; costs 0.1% per switch.
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); from ni_common import load
D='/home/claude/market-data/data/'
P=load(); a=P['a']; r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5); mkt=r1.mean(axis=1)
b=pd.read_csv(D+'global/CMD_BRENT.csv',parse_dates=['date']).set_index('date')['close']
b=b.reindex(a.index).ffill(); br=b.pct_change()*100
G={'OMC':['BPCL','HINDPETRO','IOC'],'paint':['ASIANPAINT','BERGEPAINT','KANSAINER','INDIGOPNTS'],'aviation':['INDIGO','SPICEJET'],
   'tyre':['MRF','APOLLOTYRE','CEATLTD','JKTYRE','BALKRISIND'],'producer':['ONGC','OIL'],'refiner':['RELIANCE','MRPL','CHENNPETRO']}
lr=np.log1p(r1.fillna(0)); cl=lr.cumsum(); cm=np.log1p(mkt.fillna(0)).cumsum()
def ex(s,st,h):  # excess % from st offset to st+h
    return (np.expm1(cl[s].shift(-st-h)-cl[s].shift(-st))-np.expm1(cm.shift(-st-h)-cm.shift(-st)))*100
eras={'2004-12':('2004','2012'),'2013-20':('2013','2020'),'2021-26':('2021','2026'),'last6m':('2026-05-29','2026'),'all':('2004','2026')}
for th in [3,5,-3]:
    sig=(br>=th) if th>0 else (br<=th)
    print(f'=== Brent {th:+d}% din (N all={int(sig.loc["2004":].sum())})')
    for g,ss in G.items():
        ss=[s for s in ss if s in a.columns]
        line=f'  {g:9s}'
        for e,(x,z) in eras.items():
            m=sig.loc[x:z]; idx=m[m].index
            vals=[]
            for (st,h) in [(0,1),(1,5),(1,20)]:
                v=pd.concat([ex(s,st,h).loc[idx] for s in ss],axis=1).mean(axis=1).dropna()
                base=pd.concat([ex(s,st,h).loc[x:z] for s in ss],axis=1).mean(axis=1).dropna().mean()
                vals.append(f'{v.mean()-base:+.2f}')
            line+=f' | {e} N{len(idx)} r{vals[0]} f5 {vals[1]} f20 {vals[2]}'
        print(line, '(r=reaction t->t+1, excess vs mkt minus own all-days avg; f5/f20 tradeable from t+1 close, before cost 0.25)')
print('members found:',{g:[s for s in ss if s in a.columns] for g,ss in G.items()})
# (B) TSMOM
n=pd.read_csv(D+'NIFTY.csv',parse_dates=['date']).set_index('date')['close'].sort_index()
me=n.resample('ME').last().dropna(); mr=me.pct_change()
dv=n.pct_change().rolling(60).std().resample('ME').last()*np.sqrt(252)
print('\n=== TSMOM Nifty monthly, data',me.index[0].date(),'->',me.index[-1].date())
def run(L, vs=False, start='2000'):
    sig=(me/me.shift(L)-1>0).astype(float)
    w=sig.copy()
    if vs: w=(sig*(0.15/dv)).clip(0,1.5)
    w=w.shift(1); turn=w.diff().abs().fillna(0)
    st=(w*mr - turn*0.001).loc[start:].dropna(); bh=mr.loc[st.index]
    def stats(x):
        c=(1+x).prod()**(12/len(x))-1; eq=(1+x).cumprod(); dd=(eq/eq.cummax()-1).min()
        return f'CAGR {c*100:5.1f}% maxDD {dd*100:5.1f}% sharpe {x.mean()/x.std()*np.sqrt(12):.2f}'
    return stats(st), stats(bh), (w.loc[start:]>0).mean()
for L in [12,6,3]:
    for vs in [False,True]:
        for e,s0 in [('all','2000'),('2013+','2013'),('2021+','2021'),('last24m','2024-11')]:
            s,bh,inm=run(L,vs,s0)
            print(f'  L{L:2d} {"vol" if vs else "bin"} {e:8s} TSMOM {s} | buyhold {bh} | invested {inm*100:.0f}%')
