"""r275 (16 Dec 2026) — Union Budget run-up and fade (i321 widened).
RULE written before results:
 R1 run-up: Sensex / equal-weight stocks, close T-30 -> close T-1 (T = first trading day on/after budget speech).
 R2 budget day: close T-1 -> close T.   R3 fade: close T -> close T+20.  Also T-60->T-30 (Dec->Jan window for Feb budgets).
 Sector excess vs EW market (today's industry list = survivorship caveat): capital mkts, infra/capgoods, defence, realty,
 FMCG, auto, fertiliser, PSU-ish banks (Banks-Regional).
 Chance: same statistic on 5000 random sets of the same number of dates (2003-2026 for stocks, 1998-2026 Sensex).
 Scenarios: run-up big/small; market >/< 200DMA at T-30; budget-day up/flat/down; era 2003-12 vs 2013-26; Feb vs July/interim.
 Costs: 0.25% round trip on stock legs (excess figures are spreads; stated gross)."""
import sys, numpy as np, pandas as pd, os
os.environ['U500']='/home/claude/md_universe500'
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
rng=np.random.default_rng(275)
B=['1998-06-01','1999-02-27','2000-02-29','2001-02-28','2002-02-28','2003-02-28','2004-02-03','2004-07-08','2005-02-28','2006-02-28','2007-02-28',
 '2008-02-29','2009-02-16','2009-07-06','2010-02-26','2011-02-28','2012-03-16','2013-02-28','2014-02-17','2014-07-10','2015-02-28',
 '2016-02-29','2017-02-01','2018-02-01','2019-02-01','2019-07-05','2020-02-01','2021-02-01','2022-02-01','2023-02-01','2024-02-01',
 '2024-07-23','2025-02-01','2026-02-01']
KIND={d:('interim/july' if d in ['2004-02-03','2004-07-08','2009-02-16','2009-07-06','2014-02-17','2014-07-10','2019-02-01','2019-07-05','2024-02-01','2024-07-23','1998-06-01'] else 'feb-full') for d in B}
sx=pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close
sx=sx[sx>0]; idx=sx.index
def tday(d):
    i=idx.searchsorted(pd.Timestamp(d)); return i
T=[tday(d) for d in B]
print('budget trading days:',[str(idx[i].date()) for i in T])
dma=sx.rolling(200).mean()
def w(s,i,a,b):
    if i+a<0 or i+b>=len(s): return np.nan
    return (s.iloc[i+b]/s.iloc[i+a]-1)*100
WIN={'T-60..T-30':(-60,-30),'run-up T-30..T-1':(-30,-1),'T-10..T-1':(-10,-1),'budget day':(-1,0),'fade T..T+20':(0,20),'T..T+60':(0,60)}
rows=[]
for d,i in zip(B,T):
    r={'budget':d,'tday':idx[i].date(),'kind':KIND[d],'above200':bool(sx.iloc[i-30]>dma.iloc[i-30]) if not np.isnan(dma.iloc[i-30]) else None}
    for k,(a,b) in WIN.items(): r[k]=w(sx,i,a,b)
    rows.append(r)
E=pd.DataFrame(rows)
def chance(s,a,b,obs,n,start=250):
    pool=np.arange(max(start,-a),len(s)-b-1)
    vals=s.values; R=(vals[pool+b]/vals[pool+a]-1)*100
    sims=np.array([rng.choice(R,n,replace=False).mean() for _ in range(5000)])
    return R.mean(), (sims>=obs).mean() if obs>=R.mean() else (sims<=obs).mean()
print('\n=== SENSEX, all budgets 1998-2026 ===')
print(E.round(2).to_string())
for k,(a,b) in WIN.items():
    x=E[k].dropna(); base,p=chance(sx,a,b,x.mean(),len(x))
    print(f"{k:18s} n{len(x)} mean {x.mean():+.2f} med {x.median():+.2f} up {(x>0).mean()*100:.0f}% | normal {base:+.2f} p{p:.2f}")
for era,(s,e) in {'1998-2012':('1998','2012'),'2013-2026':('2013','2026')}.items():
    m=(pd.to_datetime(E.budget)>=s)&(pd.to_datetime(E.budget)<=e+'-12-31')
    print(era, ' '.join(f"{k}:{E.loc[m,k].mean():+.2f}" for k in WIN))
print('\n=== scenarios (Sensex) ===')
E['ru']=pd.cut(E['run-up T-30..T-1'],[-99,-3,3,99],labels=['runup<-3','flat','runup>+3'])
E['bd']=pd.cut(E['budget day'],[-99,-1,1,99],labels=['bday<-1','bday flat','bday>+1'])
for g in ['ru','bd','above200','kind']:
    print(E.groupby(g,observed=True)[['run-up T-30..T-1','budget day','fade T..T+20','T..T+60']].agg(['mean','count']).round(2).to_string())
# ---- stocks
P=N.load(); a=P['a']; ret=a.pct_change(fill_method=None); ret=ret.where(ret.abs()<0.4)
mk=ret.mean(axis=1); lm=np.log1p(mk.fillna(0)).cumsum()
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv')
G={'capital_mkts':['Capital Markets','Asset Management','Financial Data & Stock Exchanges'],
   'infra_capgoods':['Engineering & Construction','Building Materials','Farm & Heavy Construction Machinery','Specialty Industrial Machinery','Electrical Equipment & Parts'],
   'defence':['Aerospace & Defense'],'realty':['Real Estate - Development'],
   'fmcg':['Packaged Foods','Household & Personal Products','Confectioners','Tobacco'],
   'auto':['Auto Manufacturers','Auto Parts'],'fertiliser':['Agricultural Inputs'],'banks':['Banks - Regional','Banks - Diversified'],
   'railways_logistics':['Railroads','Integrated Freight & Logistics'],'IT':['Information Technology Services','Software - Application']}
lr=np.log1p(ret.fillna(0)).cumsum()
gidx={}
for g,inds in G.items():
    syms=[s for s in info[info.industry.isin(inds)].symbol if s in a.columns]
    gr=ret[syms].mean(axis=1); gidx[g]=(np.log1p((gr-mk).fillna(0)).cumsum(), ret[syms].notna().sum(axis=1))
pidx=a.index
TS=[pidx.searchsorted(pd.Timestamp(d)) for d in B if pd.Timestamp(d)>=pd.Timestamp('2003-01-01')]
mkt_c=lm
def wl(c,i,a_,b_):
    if i+a_<0 or i+b_>=len(c): return np.nan
    return (np.exp(c.iloc[i+b_]-c.iloc[i+a_])-1)*100
print('\n=== EW market (all stocks) and sector excess, budgets 2003-2026 ===')
out=[]
for nm,c in [('EW_market',mkt_c)]+[(g,v[0]) for g,v in gidx.items()]:
    for k,(a_,b_) in WIN.items():
        xs=np.array([wl(c,i,a_,b_) for i in TS]); xs=xs[~np.isnan(xs)]
        pool=np.arange(250,len(c)-b_-1); pool=pool[pool+a_>=0]
        R=np.expm1(c.values[pool+b_]-c.values[pool+a_])*100
        sims=np.array([rng.choice(R,len(xs),replace=False).mean() for _ in range(3000)])
        p=(sims>=xs.mean()).mean() if xs.mean()>=R.mean() else (sims<=xs.mean()).mean()
        n_st=int(gidx[nm][1].iloc[TS].median()) if nm in gidx else 0
        out.append(dict(group=nm,window=k,n=len(xs),mean=round(xs.mean(),2),up=round((xs>0).mean()*100),normal=round(R.mean(),2),p=round(p,3),stocks=n_st,
                        e1=round(np.nanmean([wl(c,i,a_,b_) for i in TS if pidx[i].year<=2012]),2),e2=round(np.nanmean([wl(c,i,a_,b_) for i in TS if pidx[i].year>=2013]),2)))
O=pd.DataFrame(out); print(O.to_string()); O.to_csv('/home/claude/market-data/study/research/r275_budget_runup/r275_groups.csv',index=False)
E.to_csv('/home/claude/market-data/study/research/r275_budget_runup/r275_sensex_events.csv',index=False)
# per-stock pooled: capital markets run-up hit-rate as a trade (enter T-30, exit T-1), cost 0.25
fr=[]
for g in ['capital_mkts','defence','infra_capgoods','realty']:
    syms=[s for s in info[info.industry.isin(G[g])].symbol if s in a.columns]
    for i in TS:
        if i-30<0: continue
        r=(a[syms].iloc[i-1]/a[syms].iloc[i-30]-1)*100 - (np.exp(mkt_c.iloc[i-1]-mkt_c.iloc[i-30])-1)*100
        r=r.dropna(); fr+= [dict(g=g,year=pidx[i].year,ex=v) for v in r.values]
F=pd.DataFrame(fr)
print('\npooled stock-level run-up excess (gross):'); print(F.groupby('g').ex.agg(['count','mean','median',lambda s:(s>0).mean()*100]).round(2))
print(F.groupby(['g',F.year>=2013]).ex.agg(['count','mean']).round(2))
