"""r229 crude/gold/inter-market batch (daily, Nifty/BankNifty 2007-26, Sensex 1997-26, Brent 2007-26, gold/silver 2000-26, S&P/US VIX, Fed changes).
Forward = close-to-close (index price). Events thinned (no overlap within horizon)."""
import numpy as np,pandas as pd
G='/home/claude/market-data/data/'
rd=lambda f:pd.read_csv(G+f,parse_dates=['date']).set_index('date').close
nif=rd('NIFTY.csv'); bn=rd('BANKNIFTY.csv'); sx=rd('global/IN_SENSEX.csv'); br=rd('global/CMD_BRENT.csv'); gold=rd('global/CMD_GOLD.csv'); silv=rd('global/CMD_SILVER.csv')
spx=rd('global/US_SP500.csv'); uvix=rd('global/US_VIX.csv'); us10=rd('global/US_10Y.csv')
def thin(mask,gap):
    idx=np.flatnonzero(mask.values); keep=[];last=-10**9
    for i in idx:
        if i-last>=gap: keep.append(i); last=i
    m=pd.Series(False,index=mask.index); m.iloc[keep]=True; return m
def fw(ser,mask,lab,hs,gap=None):
    gap=gap or max(hs); m=thin(mask.reindex(ser.index).fillna(False).astype(bool),gap)
    s=[]
    for H in hs:
        f=(ser.shift(-H)/ser-1)*100
        s.append(f"{H}d {f[m].mean():+.2f} (up {(f[m]>0).mean()*100:.0f}%) vs all {f.mean():+.2f}")
    print(f"{lab:45s} n{int(m.sum()):3d} | "+' | '.join(s))
# AI-9CB6B1 annual drawdown from yearly high >=10%
y=sx.groupby(sx.index.year); dd=[]
for yr,s in y:
    if len(s)<200: continue
    dd.append((yr,(s/s.cummax()-1).min()))
D=pd.DataFrame(dd,columns=['y','dd']); print(f"AI-9CB6B1 Sensex {D.y.min()}-{D.y.max()}: years with >=10% fall from that year's running high: {(D.dd<=-0.10).sum()}/{len(D)} ({(D.dd<=-0.10).mean()*100:.0f}%), median {D.dd.median()*100:.0f}%")
X=pd.concat([nif.rename('n'),bn.rename('b'),br.rename('c')],axis=1,sort=True).ffill().dropna()
c5=X.c/X.c.shift(5)-1
fw(X.n,(c5>=0.08),'AI-558923 Brent +8% in 5d -> Nifty',(5,20))
fw(X.n,(X.c>95)&(X.n/X.n.shift(120)-1>0.10),'AI-C69711 Brent>95 after Nifty +10%/6m -> Nifty',(20,60))
fw(X.b,(X.c>78)&(X.c.shift(1)<=78),'AI-46B987 Brent crosses >78 -> BankNifty',(20,60))
fw(X.b,(X.c<75)&(X.c.shift(1)>=75),'AI-46B987 Brent crosses <75 -> BankNifty',(20,60))
c2=X.c/X.c.shift(2)-1; rel=X.b/X.n
fw(rel,(c2<=-0.08),'AI-1B37C6 Brent -8% in 2d -> BankNifty/Nifty rel',(5,20))
fw(X.n,(c2<=-0.08),'AI-1B37C6 Brent -8% in 2d -> Nifty',(5,20))
fw(X.n,(X.c<70)&(X.c.rolling(126).max()>=85)&(X.c.shift(1)>=70),'AI-965356 Brent falls <70 (from 85+ in 6m) -> Nifty',(60,250))
# gold
gq=pd.concat([gold.rename('g'),us10.rename('y')],axis=1,sort=True).ffill().dropna()
w=gq.resample('W-FRI').last(); dy=w.y.diff(); dg=w.g.pct_change()*100
print(f"AI-C955BF US10y +0.20 in week -> same-week gold: avg {dg[dy>=0.20].mean():+.2f}% (<=-2% in {(dg[dy>=0.20]<=-2).mean()*100:.0f}%, n{int((dy>=0.20).sum())}) vs all weeks {dg.mean():+.2f}; next week {dg.shift(-1)[dy>=0.20].mean():+.2f}")
fed=pd.read_csv(G+'macro/fed_changes_approx.csv',parse_dates=['date']).set_index('date').chg
fs=fed[fed.index>='2000-01-01']; lastchg=fs.reindex(gold.index,method='ffill')
hike=lastchg>0; cut=lastchg<0
gr=gold.pct_change()*100*252
print(f"AI-31B2ED/990525 gold annualised return when last Fed move = hike: {gr[hike].mean():+.1f}%/yr (days {int(hike.sum())}), cut: {gr[cut].mean():+.1f}%/yr")
s200=gold.rolling(200).mean(); e200=gold.ewm(span=200).mean(); dtr=gold.shift(20)<s200.shift(20)
fw(gold,(gold>s200)&(gold>e200)&(gold.shift(1)<=s200.shift(1))&dtr,'AI-27859A gold reclaims 200 SMA&EMA after downtrend',(63,126))
fw(gold,(gold>s200)&(gold.shift(1)<=s200.shift(1)),'  control: any 200SMA cross-up',(63,126))
sd=silv/silv.cummax()-1
fw(silv,(sd<=-0.60)&(sd.shift(1)>-0.60),'AI-C18007 silver -60% from peak -> silver',(250,500,750),gap=250)
q=pd.concat([spx.rename('s'),uvix.rename('v'),gold.rename('g'),silv.rename('a')],axis=1,sort=True).ffill().dropna()
cond=(q.s<q.s.rolling(200).mean())&(q.v>23)
fw(q.g,cond&~cond.shift(1,fill_value=False),'AI-5AAE2A S&P<200DMA & VIX>23 -> gold',(20,63))
fw(q.s,cond&~cond.shift(1,fill_value=False),'   same -> S&P',(20,63))
