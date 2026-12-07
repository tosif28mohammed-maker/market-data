# r184 (7 Dec 2026): AI-2377F9 "buy fertilizer/agri stocks 15-20 days before Union Budget".
# Basket = industry from data/fund/info.csv (today's list -> survivorship note). Entry close T-20 / T-15 (trading days before budget day),
# exit close T-1 (pre-budget run) and T+20 (after budget). Excess vs equal-weight u500 market. Cost 0.25%.
# Placebo: same basket, 400 random start days (same holding length), outside +-30d of budgets.
# Also scan ALL industries (>=6 stocks) for pre-budget run -> multiple-testing guard (how many beat placebo by chance).
# Budget dates: from memory (Feb main + July full budgets in election years) - check if doubtful.
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; r=a.pct_change(fill_method=None); r=r.where(r.abs()<0.5); mkt=r.mean(axis=1)
idx=a.index
B=['2003-02-28','2004-02-03','2004-07-08','2005-02-28','2006-02-28','2007-02-28','2008-02-29','2009-02-16','2009-07-06','2010-02-26',
   '2011-02-28','2012-03-16','2013-02-28','2014-02-17','2014-07-10','2015-02-28','2016-02-29','2017-02-01','2018-02-01','2019-02-01',
   '2019-07-05','2020-02-01','2021-02-01','2022-02-01','2023-02-01','2024-02-01','2024-07-23','2025-02-01','2026-02-01']
B=[pd.Timestamp(x) for x in B]; bi=[idx.searchsorted(b) for b in B]   # first trading day >= budget date (Sat/Sun budgets were special sessions; use that or next)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv')
def basket_ret(cols,i0,i1):
    c=[x for x in cols if x in a.columns]; x=a[c]; s=(x.iloc[i1]/x.iloc[i0]-1); s=s[x.iloc[i0].notna()&x.iloc[i1].notna()]
    m=(np.exp(np.log1p(mkt.iloc[i0+1:i1+1].fillna(0)).sum())-1)
    return (len(s), s.mean()*100, (s.mean()-m)*100) if len(s)>=3 else (len(s),np.nan,np.nan)
near=set()
for i in bi:
    near|=set(range(i-30,i+31))
rng=np.random.default_rng(7); pool=[i for i in range(30,len(idx)-30) if i not in near]; rnd=rng.choice(pool,400,replace=False)
def study(cols,lab,verbose=True):
    out={}
    for nm,(e0,e1) in {'T-20..T-1':(-20,-1),'T-15..T-1':(-15,-1),'T-1..T+20':(-1,20)}.items():
        ev=[(B[k].year,)+basket_ret(cols,i+e0,i+e1) for k,i in enumerate(bi) if i+e1<len(idx)]
        E=pd.DataFrame(ev,columns=['yr','n','ret','ex']).dropna()
        pl=np.array([basket_ret(cols,i,i+(e1-e0))[2] for i in rnd]); pl=pl[~np.isnan(pl)]
        net=E.ex-0.25
        out[nm]=(len(E),E.ex.mean(),(E.ex>0).mean()*100,np.nanmean(pl),(pl>0).mean()*100,
                 E[E.yr<2013].ex.mean(),E[(E.yr>=2013)&(E.yr<2021)].ex.mean(),E[E.yr>=2021].ex.mean(),net.mean())
        if verbose:
            o=out[nm]; print(f"{lab:34s} {nm:10s} n{o[0]:2d} ex {o[1]:+5.2f} up {o[2]:3.0f}% | placebo {o[3]:+5.2f} up {o[4]:3.0f}% | eras <13 {o[5]:+.2f} 13-20 {o[6]:+.2f} 21+ {o[7]:+.2f} | net {o[8]:+.2f}")
    return out
for k in ['Agricultural Inputs','Farm & Heavy Construction Machinery','Railroads','Aerospace & Defense','Engineering & Construction','Infrastructure Operations','Insurance - Life','Insurance - Property & Casualty','Auto Manufacturers']:
    study(info[info.industry==k].symbol.tolist(),k)
fx=['NFL','MADRASFERT','MANGCHEFER','RCF','FACT','CHAMBLFERT','GSFC','COROMANDEL','ZUARI','SPIC','PARADEEP','VSTTILLERS','ESCORTS']
study(fx,'Claim basket (fert+tillers)')
# all-industry scan (multiple testing)
print('\nALL industries >=6 stocks, T-20..T-1:')
rows=[]
for k,g in info.groupby('industry'):
    c=[x for x in g.symbol if x in a.columns]
    if len(c)<6: continue
    o=study(c,k,verbose=False)['T-20..T-1']; rows.append((k,len(c))+o)
S=pd.DataFrame(rows,columns=['ind','stocks','n','ex','up','pl','plup','e1','e2','e3','net']).sort_values('ex',ascending=False)
S['beat']=S.ex-S.pl; S['all3']=(S[['e1','e2','e3']]>0).all(axis=1)
print(S.round(2).head(12).to_string(index=False)); print('...'); print(S.round(2).tail(5).to_string(index=False))
print(f"industries {len(S)}, ex>placebo+1pp: {(S.beat>1).sum()}, all 3 eras +: {S.all3.sum()}, up>=70%: {(S.up>=70).sum()}")
S.to_csv('industry_scan.csv',index=False)
