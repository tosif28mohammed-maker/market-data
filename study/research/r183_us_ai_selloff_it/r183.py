# r183 (new i228, 7 Dec 2026): US tech/AI sell-off night (XLK <= -2.5% or SMH-type semis <= -4%) -> Indian IT basket
# (TCS,INFY,HCLTECH,WIPRO,TECHM) excess vs Nifty: d0 reaction (next NSE day), then f5/f20 from d0 close.
# Live trigger: Fri 4 Dec 2026 Nasdaq -2.4%, Nvidia -7.8% (OpenAI revenue miss report); Mon 7 Dec Nifty IT +4.6% ("India = hedge vs AI").
# Scenarios (known at d0 close): IT d0 excess >= +1.5 ('hedge-bid' like 7 Dec) / -1.5..+1.5 / <= -1.5; eras; chance = random days.
import pandas as pd, numpy as np
U='/home/claude/u500/u1000/daily/'; R='/home/claude/market-data/data/'
def st(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); d=d[~d.index.duplicated()].sort_index(); a=d.adj.where(d.adj>0); return a.where(~(a.pct_change().abs()>0.4))
def loc(p):
    d=pd.read_csv(p,index_col='date',parse_dates=True); d=d[~d.index.duplicated()]; return d.close.sort_index()
n=loc(R+'NIFTY.csv'); xlk=loc(R+'global/ETF_US_TECH.csv'); smh=loc(R+'global/ETF_US_SEMIS.csv')
IT=pd.DataFrame({s:st(s) for s in ['TCS','INFY','HCLTECH','WIPRO','TECHM']}).reindex(n.index)
end=IT.dropna(how='all').index.max(); n=n[:end]; IT=IT[:end]
def ex(i0,i1):
    a=IT.iloc[i0];c=IT.iloc[i1];ok=a.notna()&c.notna(); return ((c[ok]/a[ok]-1).mean()-(n.iloc[i1]/n.iloc[i0]-1))*100
sig=(xlk.pct_change()*100<=-2.5)|(smh.pct_change()*100<=-4)
rows=[];last=-99
for t in sig[sig].index:
    i=n.index.searchsorted(t,side='right')
    if i<1 or i>=len(n)-21 or i-last<5: continue
    last=i
    rows.append({'us':t.date(),'d0':n.index[i].date(),'xlk':round(xlk.pct_change().get(t)*100,2),'d0x':ex(i-1,i),'f1':ex(i,i+1),'f5':ex(i,i+5),'f20':ex(i,i+20),'yr':t.year})
E=pd.DataFrame(rows); E.to_csv('events.csv',index=False)
rng=np.random.default_rng(3); idx=rng.choice(np.arange(1,len(n)-21),1500,replace=False)
base={k:np.nanmean([ex(i,i+h) if k!='d0x' else ex(i-1,i) for i in idx]) for k,h in [('d0x',0),('f1',1),('f5',5),('f20',20)]}
def show(df,lab):
    s=f"{lab:28s} n{len(df):3d} "
    for k in ['d0x','f1','f5','f20']:
        s+=f"| {k} {df[k].mean():+.2f} (base {base[k]:+.2f}, up {(df[k]>0).mean()*100:.0f}%) "
    print(s)
show(E,'ALL')
for e,g in E.groupby(pd.cut(E.yr,[2000,2012,2019,2027],labels=['to2012','2013-19','2020-26']),observed=True): show(g,'era '+str(e))
for e,g in E.groupby(pd.cut(E.d0x,[-99,-1.5,1.5,99],labels=['IT d0 weak','IT d0 flat','IT d0 hedge-bid>=1.5']),observed=True): show(g,str(e))
print(E[E.d0x>=1.5].to_string())
# chance for the hedge-bid subgroup f20
hb=E[E.d0x>=1.5]
if len(hb)>=3:
    pool=np.array([ex(i,i+20) for i in idx]); pool=pool[~np.isnan(pool)]
    sims=np.array([rng.choice(pool,len(hb)).mean() for _ in range(3000)])
    print('hedge-bid f20 p_high',(sims>=hb.f20.mean()).mean(),'p_low',(sims<=hb.f20.mean()).mean())
