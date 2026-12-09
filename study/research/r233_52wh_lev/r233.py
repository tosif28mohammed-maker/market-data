"""r233 daily batch: (u500 2003-26, Nifty, Sensex, India 10y)
A AI-4B42E2 52wH breakout (fresh) with ADX14>30 vs ADX<20 (daily proxy for 2h).
B AI-8F1ED0 non-defensive sectors (Industrials, Basic Materials, Financial Services) within 0-10% of 52wH & above 50DMA vs defensive (Consumer Defensive, Healthcare, Utilities) same condition. monthly check, 20/60d.
C AI-AF7EB2 52wH breakout stopped out (-3% from entry within 10d) then re-breaks 52wH within 30d -> second attempt vs first attempts.
D AI-FFFD65 3x daily-rebalanced Nifty: 3x daily vs 3x of period return over 20d windows; sideways (|Nifty 20d|<2%) vs trending.
E AI-EAAA48 equity vs bond 10y rolling: Sensex(+1.2% div) vs India 10y G-sec bond index (yield carry - 7*dy), 2011-26 monthly; 5y windows (10y too few)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
hi=a>=a.rolling(250,min_periods=200).max().shift(1); bo=hi&~hi.shift(1,fill_value=False)&liq
up=h.diff(); dn=-l.diff(); pdm=up.where((up>dn)&(up>0),0); ndm=dn.where((dn>up)&(dn>0),0)
tr=np.maximum(h-l,np.maximum((h-a.shift()).abs(),(l-a.shift()).abs()))
atr=tr.ewm(alpha=1/14,adjust=False).mean(); pdi=100*pdm.ewm(alpha=1/14,adjust=False).mean()/atr; ndi=100*ndm.ewm(alpha=1/14,adjust=False).mean()/atr
adx=(100*(pdi-ndi).abs()/(pdi+ndi)).ewm(alpha=1/14,adjust=False).mean()
rows=N.evaluate(N.thin((bo&(adx>30)).fillna(False),20),F,'A 52wH bo ADX>30',hs=(20,60),placebo=N.thin((bo&(adx<20)).fillna(False),20))
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol').sector.reindex(a.columns)
nd=info.isin(['Industrials','Basic Materials','Financial Services']).values; de=info.isin(['Consumer Defensive','Healthcare','Utilities']).values
near=(a/a.rolling(250).max()>=0.90)&(a>a.rolling(50).mean())&liq
ms=pd.Series(a.index.to_period('M'),index=a.index); fm=(ms!=ms.shift(1)).values[:,None]
rows+=N.evaluate(near&fm&nd[None,:],F,'B near 52wH non-defensive',hs=(20,60),placebo=near&fm&de[None,:])
# C
Av=a.values; BO=N.thin(bo.fillna(False),5).values; first=np.zeros_like(BO); second=np.zeros_like(BO)
for j in range(Av.shape[1]):
    ib=np.flatnonzero(BO[:,j]); stopped_until=-1
    for i in ib:
        if i<=stopped_until: second[i,j]=True; stopped_until=-1; continue
        first[i,j]=True; e=Av[i,j]
        seg=Av[i+1:i+11,j]
        if len(seg) and np.nanmin(seg)<=e*0.97: stopped_until=i+40
first=pd.DataFrame(first.astype(bool),index=a.index,columns=a.columns); second=pd.DataFrame(second.astype(bool),index=a.index,columns=a.columns)
rows+=N.evaluate(second,F,'C 2nd-attempt 52wH after stop',hs=(20,60),placebo=first)
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False)); R.to_csv('r233ABC.csv',index=False)
# D
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
r=n.pct_change().fillna(0); lev=(1+3*r).cumprod()
W=20; idx=range(0,len(n)-W,W); out=[]
for i in idx:
    pr=n.iloc[i+W]/n.iloc[i]-1; lr=lev.iloc[i+W]/lev.iloc[i]-1
    out.append((pr,lr-3*pr))
D=pd.DataFrame(out,columns=['pr','gap']); side=D.pr.abs()<0.02
print(f"D 3x daily vs 3x period (20d): sideways gap {D.gap[side].mean()*100:+.2f}% (n{side.sum()}) | trending gap {D.gap[~side].mean()*100:+.2f}% | 1y: 3x daily CAGR {((lev.iloc[-1])**(250/len(lev))-1)*100:.1f}% vs Nifty {((n.iloc[-1]/n.iloc[0])**(250/len(n))-1)*100:.1f}% maxDD 3x {(lev/lev.cummax()-1).min()*100:.0f}%")
# E
gy=pd.read_csv('/home/claude/market-data/data/macro/india_10y_gsec_pct.csv',parse_dates=[0]).set_index(pd.read_csv('/home/claude/market-data/data/macro/india_10y_gsec_pct.csv',parse_dates=[0]).columns[0]).iloc[:,0].apply(pd.to_numeric,errors='coerce').resample('ME').last().dropna()
br=(gy.shift(1)/100/12-7*(gy-gy.shift(1))/100).dropna(); bidx=(1+br).cumprod()
sx=pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close.resample('ME').last()
er=sx.pct_change()+0.001; eidx=(1+er.reindex(bidx.index).fillna(0)).cumprod()
for Y in (3,5):
    k=12*Y; e=(eidx/eidx.shift(k)); b=(bidx/bidx.shift(k)); z=pd.concat([e,b],axis=1).dropna()
    print(f"E {Y}y windows {gy.index[0].year}-: equity beat bonds {(z.iloc[:,0]>z.iloc[:,1]).mean()*100:.0f}% of {len(z)} | avg eq CAGR {((z.iloc[:,0])**(1/Y)-1).mean()*100:.1f}% bond {((z.iloc[:,1])**(1/Y)-1).mean()*100:.1f}%")
