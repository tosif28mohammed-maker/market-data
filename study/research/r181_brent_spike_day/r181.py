# r181 (i225, 7 Dec 2026): Brent 1-day jump >= +3% (supply-shock proxy, e.g. Gulf/Hormuz attack news) ->
# OMC vs UPSTREAM vs PAINTS vs TYRES vs AVIATION excess vs Nifty over next 1/5/10 NSE days.
# RULE (written before results): Brent date t (settles after NSE close). d0 = first NSE day > t.
#   entry = NSE close of d0 (realistic: you see Brent after India close, act next day close) and also
#   'gap' view = close(t_india) -> close(d0) (what happens on reaction day itself).
#   excess = equal-weight basket return - Nifty return. Non-overlapping: next event only >=10 NSE days later.
#   Cost: 0.25% round trip on long/short pair legs noted. Chance: 2000 random NSE dates, same horizons.
# Scenarios: (A) Brent next 5 days continued (>+2%) / flat / reversed (<-2%) (hindsight - for WHY);
#   (B) Brent prior 20d trend up/down; (C) Nifty above/below 200DMA; (D) era 2007-12 / 2013-19 / 2020-26.
import pandas as pd, numpy as np, json
U='/home/claude/u500/u1000/daily/'; R='/home/claude/market-data/data/'
def st(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); d=d[~d.index.duplicated()].sort_index()
    a=d.adj.where(d.adj>0); r=a.pct_change(); a=a.where(~(r.abs()>0.4)); return a
def loc(p):
    d=pd.read_csv(p,index_col='date',parse_dates=True); d=d[~d.index.duplicated()]; return d.close.sort_index()
b=loc(R+'global/CMD_BRENT.csv'); n=loc(R+'NIFTY.csv')
G={'OMC':['BPCL','IOC','HINDPETRO'],'UPSTREAM':['ONGC','OIL'],'PAINTS':['ASIANPAINT','BERGEPAINT'],
   'TYRES':['MRF','APOLLOTYRE','CEATLTD','BALKRISIND'],'AVIATION':['INDIGO'],'GAS':['GAIL','PETRONET'],'REFINER':['RELIANCE','MRPL','CHENNPETRO']}
P={k:pd.DataFrame({s:st(s) for s in v}).reindex(n.index) for k,v in G.items()}
end=min(p.dropna(how='all').index.max() for p in P.values()); nn=n[n.index<=end]
br=b.pct_change()*100
ev=br[(br>=3)&(br.index>=nn.index[0])&(br.index<nn.index[-12])]
H=(1,5,10)
def basket_ex(g,i0,i1):
    p=P[g]; a=p.iloc[i0]; c=p.iloc[i1]; ok=a.notna()&c.notna()
    if ok.sum()==0: return np.nan
    return ((c[ok]/a[ok]-1).mean()-(nn.iloc[i1]/nn.iloc[i0]-1))*100
rows=[]; last=-99
for t,v in ev.items():
    i=nn.index.searchsorted(t,side='right')   # d0
    if i>=len(nn)-11 or i<220: continue
    if i-last<10: continue
    last=i
    r={'brent_date':t.date(),'brent_ret':round(v,2),'d0':nn.index[i].date()}
    for g in G:
        r[g+'_d0']=basket_ex(g,i-1,i)   # reaction day
        for h in H: r[f'{g}_{h}']=basket_ex(g,i,i+h)   # after reaction day close
    bi=b.index.get_loc(t)
    r['brent_next5']=(b.iloc[min(bi+5,len(b)-1)]/b.iloc[bi]-1)*100
    r['brent_prev20']=(b.iloc[bi-1]/b.iloc[bi-21]-1)*100
    r['nifty_200']=nn.iloc[i]>nn.iloc[i-200:i].mean()
    r['nifty_d0']=(nn.iloc[i]/nn.iloc[i-1]-1)*100
    r['year']=t.year
    rows.append(r)
E=pd.DataFrame(rows); E.to_csv('events.csv',index=False)
print('events',len(E), 'data end',end.date())
# chance: random d0
rng=np.random.default_rng(7); idx=rng.choice(np.arange(220,len(nn)-11),2000,replace=False)
base={}
for g in G:
    base[g+'_d0']=np.nanmean([basket_ex(g,i-1,i) for i in idx])
    for h in H: base[f'{g}_{h}']=np.nanmean([basket_ex(g,i,i+h) for i in idx])
def summ(df,label):
    out={'label':label,'n':len(df)}
    for g in G:
        for k in ['d0']+[str(h) for h in H]:
            c=f'{g}_{k}'; x=df[c].dropna()
            if len(x)<3: continue
            # perm p: share of random-sample means (same n) <= / >= observed
            pool=np.array([basket_ex(g,i-1,i) if k=='d0' else basket_ex(g,i,i+int(k)) for i in idx[:600]]); pool=pool[~np.isnan(pool)]
            sims=np.array([rng.choice(pool,len(x)).mean() for _ in range(1000)])
            p=min((sims<=x.mean()).mean(),(sims>=x.mean()).mean())*2
            out[c]=f"{x.mean():+.2f} (base {base[c]:+.2f}, win {(x>0).mean()*100:.0f}%, p{p:.2f})"
    return out
res=[summ(E,'ALL')]
E['era']=pd.cut(E.year,[2006,2012,2019,2027],labels=['2007-12','2013-19','2020-26'])
for e,df in E.groupby('era',observed=True): res.append(summ(df,'era '+str(e)))
E['brent_after']=pd.cut(E.brent_next5,[-99,-2,2,99],labels=['reversed','flat','continued'])
for e,df in E.groupby('brent_after',observed=True): res.append(summ(df,'brent next5 '+str(e)))
for e,df in E.groupby(E.brent_prev20>0): res.append(summ(df,'brent prev20 up' if e else 'brent prev20 down'))
for e,df in E.groupby('nifty_200'): res.append(summ(df,'nifty>200DMA' if e else 'nifty<200DMA'))
E['big']=E.brent_ret>=5
for e,df in E.groupby('big'): res.append(summ(df,'brent>=5%' if e else 'brent 3-5%'))
json.dump(res,open('summary.json','w'),ensure_ascii=False,indent=1,default=str)
for r in res:
    print('\n==',r['label'],'n',r['n'])
    for k,v in r.items():
        if k not in('label','n'): print('  ',k,v)
