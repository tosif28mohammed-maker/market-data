"""r216: test_queue technical batch 2 (u500 2003-26, close entry, thinned, 20/60/120d excess, placebo).
A AI-06C048 20EMA crosses above 50EMA, price>200EMA, cross above 200EMA, volume > 20d avg  (placebo: same cross without volume/200 filter)
B AI-18DC1F 50DMA and 200DMA within 1% for >=20 days (merge) then 6-8 month (120d) return  (placebo: all liquid days)
C AI-6922EF stock fell >=30% from 250d high, then makes higher low and closes above last 60d swing high (re-entry)  (placebo: >=30% fallen stocks any day)
D AI-C63129 close reclaims 200DMA after >=60 days below, with 20d low > prior 60d low (higher low)  (placebo: any 200DMA reclaim)
E AI-8A1F7F NSE sector/broad indices: hold while daily close RSI14 > 50 vs buy&hold (index_valuation close series 2016-26 where continuous)"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60,120)); a=P['a']; c=P['c']; v=P['v']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
e20=a.ewm(span=20,adjust=False).mean(); e50=a.ewm(span=50,adjust=False).mean(); e200=a.ewm(span=200,adjust=False).mean()
x=(e20>e50)&(e20.shift(1)<=e50.shift(1))&liq
A=x&(a>e200)&(e20>e200)&(v>v.rolling(20).mean()); Ap=x
s50=a.rolling(50).mean(); s200=a.rolling(200).mean()
merge=((s50/s200-1).abs()<0.01); m20=merge.rolling(20).sum()>=20
B=m20&~m20.shift(1,fill_value=False)&liq; Bp=liq
hi250=a.rolling(250,min_periods=200).max(); fallen=(a<=hi250*0.7)
sw=a.rolling(60).max().shift(5); hl=l.rolling(20).min()>l.rolling(60).min().shift(20)
C=fallen.shift(1,fill_value=False)&(a>sw)&(a.shift(1)<=sw.shift(1))&hl&liq; Cp=fallen&liq
below=(a<s200).rolling(60).sum()>=60
D=(a>s200)&(a.shift(1)<=s200.shift(1))&below.shift(1,fill_value=False)&hl&liq; Dp=(a>s200)&(a.shift(1)<=s200.shift(1))&liq
rows=[]
for nm,ev,pl in (('A 20/50 EMA cross >200 +vol',A,Ap),('B 50/200 DMA merge',B,Bp),('C 30% fall then HL + swing-high break',C,Cp),('D 200DMA reclaim after 60d below + HL',D,Dp)):
    rows+=N.evaluate(N.thin(ev.fillna(False),20),F,nm,hs=(20,60,120),placebo=N.thin(pl.fillna(False),20))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
R.to_csv('/home/claude/market-data/study/research/r216_tech_batch2/r216.csv',index=False)
# E
I=pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv',parse_dates=['date'])
out=[]
for nm,g in I.groupby('index'):
    s=g.drop_duplicates('date').set_index('date').close.sort_index().dropna()
    s=s[s.index>='2016-01-01']
    if len(s)<1500 or s.index.to_series().diff().dt.days.max()>10: continue
    d=s.diff(); up=d.clip(lower=0).ewm(alpha=1/14,adjust=False).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/14,adjust=False).mean(); rsi=100-100/(1+up/dn)
    r=s.pct_change(); hold=(rsi>50).shift(1).fillna(False)
    strat=(1+r.where(hold,0.06/252)).prod(); bh=(1+r.fillna(0)).prod(); yrs=len(r)/252
    eq=(1+r.where(hold,0.06/252).fillna(0)).cumprod(); eqb=(1+r.fillna(0)).cumprod()
    out.append(dict(index=nm,yrs=round(yrs,1),rsi50_cagr=(strat**(1/yrs)-1)*100,bh_cagr=(bh**(1/yrs)-1)*100,rsi50_dd=(eq/eq.cummax()-1).min()*100,bh_dd=(eqb/eqb.cummax()-1).min()*100,switches=int((hold!=hold.shift()).sum())))
E=pd.DataFrame(out).round(1)
if len(E): print(E.sort_values('bh_cagr').to_string(index=False)); print('beats B&H in',(E.rsi50_cagr>E.bh_cagr).sum(),'of',len(E),'| median diff',(E.rsi50_cagr-E.bh_cagr).median().round(2),'| DD better',(E.rsi50_dd>E.bh_dd).sum())
