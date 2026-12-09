"""r217: bulk/block deal event study (data/deals/tickertape_deals_2023_2026.csv, dost-Claude/Tickertape pull, deduped).
Events per (symbol,date): net big SELL (sum sells >= Rs 25 cr or >= 0.5% equity, and sells > buys) vs net big BUY. Entry = deal-day close (proxy; deals disclosed same evening -> realistic entry next day close: also shown).
Excess vs EW u500 at 1/5/20/60d. Also P15(7) 'block-sale reversion'. Survivorship small (2023-26)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
D=pd.read_csv('/home/claude/market-data/data/deals/tickertape_deals_2023_2026.csv',parse_dates=['date'])
D=D.drop_duplicates(['symbol','date','client','buy_sell','qty'])
D['v']=np.where(D.buy_sell.str.lower()=='sell',-D.value_cr,D.value_cr); D['p']=np.where(D.buy_sell.str.lower()=='sell',-D.pct_equity,D.pct_equity)
g=D.groupby(['symbol','date']).agg(sell=('value_cr',lambda x:x[D.loc[x.index,'buy_sell'].str.lower()=='sell'].sum()),buy=('value_cr',lambda x:x[D.loc[x.index,'buy_sell'].str.lower()=='buy'].sum()),
   sellp=('pct_equity',lambda x:x[D.loc[x.index,'buy_sell'].str.lower()=='sell'].sum()),buyp=('pct_equity',lambda x:x[D.loc[x.index,'buy_sell'].str.lower()=='buy'].sum())).reset_index()
print('symbols',g.symbol.nunique(),'events',len(g))
P=N.load(); a=P['a']; r=a.pct_change(fill_method=None).where(lambda x:x.abs()<0.5); mk=(1+r.mean(axis=1).fillna(0)).cumprod()
rows=[]
for t in g.itertuples():
    if t.symbol not in a.columns: continue
    s=a[t.symbol].dropna(); i=s.index.searchsorted(t.date)
    if i>=len(s) or s.index[i]!=t.date: continue
    big_sell=(t.sell>=25 or t.sellp>=0.5) and t.sell>t.buy; big_buy=(t.buy>=25 or t.buyp>=0.5) and t.buy>t.sell*1.5
    kind='SELL' if big_sell else ('BUY' if big_buy else None)
    if not kind: continue
    mi=mk.index.get_loc(s.index[i]); row=dict(sym=t.symbol,d=t.date,kind=kind,day0=(s.iloc[i]/s.iloc[i-1]-1)*100 if i>0 else np.nan)
    for h in (1,5,20,60):
        for lag,lab in ((0,''),(1,'_next')):
            j=i+lag; 
            if j+h<len(s) and mi+lag+h<len(mk): row[f'x{h}{lab}']=((s.iloc[j+h]/s.iloc[j])-(mk.iloc[mi+lag+h]/mk.iloc[mi+lag]))*100
    rows.append(row)
X=pd.DataFrame(rows); print(X.kind.value_counts().to_dict())
pd.set_option('display.width',220)
cols=['day0','x1','x5','x20','x60','x5_next','x20_next','x60_next']
print(X.groupby('kind')[cols].mean().round(2).to_string()); print(X.groupby('kind')[cols].median().round(2).to_string())
print('t-stat x20_next:',X.groupby('kind').x20_next.apply(lambda x:(x.mean()/x.std()*np.sqrt(x.count())).round(2)).to_dict())
X['yr']=X.d.dt.year; print(X.groupby(['kind','yr']).x20_next.agg(['count','mean']).round(2).unstack(0).to_string())
X.to_csv('/home/claude/market-data/study/research/r217_bulk_block/r217_events.csv',index=False)
