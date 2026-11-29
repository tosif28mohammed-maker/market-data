"""r099 (29 Nov 2026) i67: India 'sector-implied inflation' regime (Inflation Compass idea, India version).
RULES WRITTEN BEFORE RESULTS:
 Panel u1000+u2000 (adj, liq D dropped, |ret|<50%), industry from list1000.csv (u1000 names only, industry known).
 INF basket = EW of Oil Gas, Metals & Mining, Financial Services, Capital Goods ; DEF basket = EW of FMCG, Healthcare, Power.
 Signal at each month-end t: S = 60-trading-day return INF minus DEF (%). Regime HOT if S>0, COLD if S<=0.
   also strong: S >= +10 (HOT+) / S <= -10 (COLD+).
 Outcome: next calendar month excess return (vs EW market of the same panel) of each of the 20 industries; and spread INF-DEF
   next month (= is it just persistence/momentum?); Nifty next month.
 Chance: circular shift of the regime series (500 shifts, >=12 months) -> p for HOT-minus-COLD difference per industry.
 Eras 2004-12 / 2013-20 / 2021-26. Useful only if an industry difference has the same sign in all 3 eras and p<=0.1,
 AND is not explained by the industry's own 3m momentum (check: same test using industry own 3m rel return sign).
 Costs: monthly rotation ~0.25% per switch -> mention.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); from ni_common import load
P=load(); a=P['a']; r=a.pct_change(fill_method=None); r=r.where(r.abs()<0.5)
L=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol').industry
r=r[[s for s in r.columns if pd.notna(L.get(s))]].loc['2003-06':]
mkt=r.mean(axis=1)
ind={g:r[[s for s in r.columns if L[s]==g]].mean(axis=1) for g in sorted(L.dropna().unique())}
cnt={g:(r[[s for s in r.columns if L[s]==g]].notna().sum(axis=1)) for g in ind}
I=pd.DataFrame(ind); C=pd.DataFrame(cnt)
INF=['Oil Gas & Consumable Fuels','Metals & Mining','Financial Services','Capital Goods']; DEF=['Fast Moving Consumer Goods','Healthcare','Power']
ix=lambda s:(1+s.fillna(0)).cumprod()
inf=ix(I[INF].mean(axis=1)); dfn=ix(I[DEF].mean(axis=1)); mi=ix(mkt)
S=((inf/inf.shift(60))-(dfn/dfn.shift(60)))*100
me=S.resample('ME').last().index
# month-end sampled
Sm=S.resample('ME').last()
lvl=ix(I.sub(mkt,axis=0)) # excess index per industry
ex_m=(lvl.resample('ME').last().pct_change()*100).shift(-1)   # next month excess
spread_next=((inf.resample('ME').last().pct_change()-dfn.resample('ME').last().pct_change())*100).shift(-1)
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close.sort_index()
nm=(N.resample('ME').last().pct_change()*100).shift(-1).reindex(Sm.index)
mom3=(lvl.resample('ME').last().pct_change(3)*100)
D=pd.DataFrame({'S':Sm}).loc['2004-01':'2026-10']
hot=(D.S>0)
print('months',len(D),'HOT share',round(hot.mean(),2),'| now S =',round(S.iloc[-1],2),'on',S.index[-1].date(),'| HOT+ months',(D.S>=10).sum(),'COLD+',(D.S<=-10).sum())
eras=[('2004','2012'),('2013','2020'),('2021','2026')]
def diff(y,m):
    y=y.reindex(m.index); return y[m].mean()-y[~m].mean()
rng=np.random.default_rng(99)
def ptest(y,m):
    y=y.reindex(m.index).values; mv=m.values; obs=np.nanmean(y[mv])-np.nanmean(y[~mv]); sims=[]
    for k in rng.integers(12,len(mv)-12,500):
        mm=np.roll(mv,k); sims.append(np.nanmean(y[mm])-np.nanmean(y[~mm]))
    sims=np.array(sims); return obs,(np.abs(sims)>=abs(obs)).mean()
print('\nspread INF-DEF next month: HOT-COLD',[round(diff(spread_next,hot.loc[a:b]),2) for a,b in eras], 'p',round(ptest(spread_next,hot)[1],2))
print('Nifty next month: HOT',round(nm.reindex(D.index)[hot].mean(),2),'COLD',round(nm.reindex(D.index)[~hot].mean(),2),'eras diff',[round(diff(nm,hot.loc[a:b]),2) for a,b in eras],'p',round(ptest(nm,hot)[1],2))
print('\nindustry next-month excess, HOT minus COLD (by era) | p (circular) | own-3m-mom control diff')
rows=[]
for g in I.columns:
    y=ex_m[g]
    if C[g].loc['2005':].median()<3: continue
    ds=[diff(y,hot.loc[a:b]) for a,b in eras]; obs,p=ptest(y,hot)
    mm=(mom3[g].reindex(D.index)>0); dm=diff(y,mm)
    # does regime add beyond own momentum? HOT-COLD inside mom-up and mom-down months
    inside=[diff(y.reindex(D.index)[mm==k],hot[mm==k]) for k in (True,False)]
    rows.append((g,obs,p,ds,dm,inside,int(C[g].iloc[-1])))
for g,obs,p,ds,dm,ins,c in sorted(rows,key=lambda x:x[1]):
    same='SAME-SIGN' if (np.sign(ds)==np.sign(obs)).all() else ''
    print(f'{g[:30]:30s} n_stocks{c:4d} diff {obs:+.2f} p{p:.2f} eras {["%+.2f"%x for x in ds]} {same} | mom3 diff {dm:+.2f} | regime inside mom-up/down {ins[0]:+.2f}/{ins[1]:+.2f}')
# strong regime
for lab,m in [('HOT+ (S>=10)',D.S>=10),('COLD+ (S<=-10)',D.S<=-10)]:
    print('\n',lab,'n',m.sum())
    vals={g:ex_m[g].reindex(D.index)[m].mean() for g in I.columns if C[g].loc['2005':].median()>=3}
    print(' top',{k:round(v,2) for k,v in sorted(vals.items(),key=lambda x:-x[1])[:4]}, ' bottom',{k:round(v,2) for k,v in sorted(vals.items(),key=lambda x:x[1])[:4]})
    print(' Nifty next month',round(nm.reindex(D.index)[m].mean(),2),'all',round(nm.reindex(D.index).mean(),2))
# last 6 months readings
print('\nlast 8 month-end S:',Sm.loc['2026-03':].round(1).to_dict())
