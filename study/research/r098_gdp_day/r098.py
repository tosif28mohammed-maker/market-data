"""r098 (29 Nov 2026) GDP-01: India quarterly GDP release (after market close, last working day of Feb/May/Aug/Nov)
-> Nifty/BankNifty next day and next 5 days; is it an 'event day' worth the d07 #6 rule?
RULES WRITTEN BEFORE RESULTS:
 E = last NSE trading day of Feb/May/Aug/Nov, 2011-2026 (proxy: actual release date mostly = last working day; a few
     exceptions e.g. Feb 2015 new-series -> caveat). Release ~17:30 (old) / 16:00 (new) IST = after close.
 Reaction = E close -> E+1 close (tradeable only by holding overnight). Drift = E+1 close -> E+5 close.
 Controls: (a) month-end placebo = last trading day of the other 8 months, same years; (b) all days.
 Chance: 10,000 random draws of same N from month-end placebo days -> p for mean and for mean |move|.
 Scenarios: E+1 up(>+0.5) / flat / down(<-0.5) -> prior 20d Nifty, 200DMA gap, VIX level at E, E-day return.
 Sector split (u1000 panel): next-day excess vs EW market of cyclicals (Financial Services, Capital Goods, Construction,
     Automobile, Metals, Realty) minus defensives (FMCG, Healthcare, IT) on E vs placebo.
 Eras 2011-18 / 2019-26.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); from ni_common import load
D='/home/claude/market-data/data/'
def ser(n):
    d=pd.read_csv(D+n+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    return d['close']
N=ser('NIFTY').loc['2010':]; B=ser('BANKNIFTY').reindex(N.index); V=ser('INDIAVIX').reindex(N.index).ffill()
idx=N.index
me=pd.Series(idx,index=idx).groupby([idx.year,idx.month]).last()
me=pd.DatetimeIndex(me.values); me=me[(me>='2011-01-01')&(me<'2026-11-01')]
E=me[me.month.isin([2,5,8,11])]; PL=me[~me.month.isin([2,5,8,11])]
pos={d:i for i,d in enumerate(idx)}
def fr(s,d,a,b):
    i=pos[d]
    if i+b>=len(s): return np.nan
    return (s.iloc[i+b]/s.iloc[i+a]-1)*100
rng=np.random.default_rng(98)
def tab(s,lab):
    out=[]
    for a,b,nm in [(0,1,'r1'),(1,5,'d5'),(0,5,'r5')]:
        e=np.array([fr(s,d,a,b) for d in E]); e=e[~np.isnan(e)]
        p=np.array([fr(s,d,a,b) for d in PL]); p=p[~np.isnan(p)]
        sims=np.array([rng.choice(p,len(e),replace=False).mean() for _ in range(10000)])
        sa=np.array([np.abs(rng.choice(p,len(e),replace=False)).mean() for _ in range(10000)])
        out.append(f'{nm}: E n{len(e)} mean {e.mean():+.2f} up{(e>0).mean()*100:.0f}% |m| {np.abs(e).mean():.2f} | placebo {p.mean():+.2f} |m| {np.abs(p).mean():.2f} | p_lo {(sims<=e.mean()).mean():.2f} p_absHi {(sa>=np.abs(e).mean()).mean():.2f}')
    print(lab); [print('   ',x) for x in out]
for s,l in [(N,'NIFTY'),(B,'BANKNIFTY')]:
    tab(s,l+' all 2011-26')
    for a,b in [('2011','2018'),('2019','2026')]:
        Eb=E; Pb=PL
        E=Eb[(Eb.year>=int(a))&(Eb.year<=int(b))]; PL=Pb[(Pb.year>=int(a))&(Pb.year<=int(b))]
        tab(s,f'{l} {a}-{b}'); E=Eb; PL=Pb
# all-days abs move
r=N.pct_change()*100; print('all days Nifty |r1| mean',round(r.loc['2011':].abs().mean(),2))
# by quarter month
for m in [2,5,8,11]:
    e=np.array([fr(N,d,0,1) for d in E if d.month==m]); print(f'month {m}: r1 mean {np.nanmean(e):+.2f} |m| {np.nanmean(np.abs(e)):.2f} n{len(e)}')
# scenarios
rows=[]
dma=N/N.rolling(200).mean()-1
for d in E:
    i=pos[d]; rows.append(dict(date=d.date(),r1=fr(N,d,0,1),d5=fr(N,d,1,5),b1=fr(B,d,0,1),eday=(N.iloc[i]/N.iloc[i-1]-1)*100,
        pr20=(N.iloc[i]/N.iloc[i-20]-1)*100,dma=dma.iloc[i]*100,vix=V.iloc[i]))
S=pd.DataFrame(rows); S['sc']=np.where(S.r1>0.5,'up',np.where(S.r1<-0.5,'down','flat'))
print(S.groupby('sc')[['r1','d5','eday','pr20','dma','vix']].agg(['mean','count']).round(2).to_string())
print('corr r1 vs eday/pr20/dma/vix:',[round(S.r1.corr(S[c]),2) for c in ['eday','pr20','dma','vix']])
print('corr d5 vs r1', round(S.d5.corr(S.r1),2))
S.to_csv('r098_events.csv',index=False)
# sector split
P=load(); a=P['a']; r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5); mkt=r1.mean(axis=1)
L=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol').industry
cyc=['Financial Services','Capital Goods','Construction','Automobile and Auto Components','Metals & Mining','Realty']
dfn=['Fast Moving Consumer Goods','Healthcare','Information Technology']
print('industries present:',sorted(L.dropna().unique())[:40])
cs=[s for s in a.columns if L.get(s) in cyc]; ds=[s for s in a.columns if L.get(s) in dfn]
spread=(r1[cs].mean(axis=1)-r1[ds].mean(axis=1))*100
nxt=spread.shift(-1)
e=nxt.reindex(E).dropna(); p=nxt.reindex(PL).dropna()
sims=np.array([rng.choice(p.values,len(e),replace=False).mean() for _ in range(10000)])
print(f'cyc-def next day spread: E {e.mean():+.3f} (n{len(e)}, >0 {(e>0).mean()*100:.0f}%) vs placebo {p.mean():+.3f}; p_hi {(sims>=e.mean()).mean():.2f}  p_lo {(sims<=e.mean()).mean():.2f}')
for a_,b_ in [('2011','2018'),('2019','2026')]:
    ee=e.loc[a_:b_]; pp=p.loc[a_:b_]; print(f'  {a_}-{b_}: E {ee.mean():+.3f} n{len(ee)} vs {pp.mean():+.3f}')
