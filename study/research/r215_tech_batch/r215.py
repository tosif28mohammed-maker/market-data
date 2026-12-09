"""r215: test_queue technical batch on u500 (survivorship caveat), event close entry, 20/60d excess vs EW, thinned 20d, placebo where natural.
A AI-28ADEC CMP > 30/50/200 DMA and within 10% of 200DMA (fresh entry into condition)  vs placebo: >all three but >10% above 200DMA
B AI-CA3390 close crosses above 20SMA (fresh) vs placebo: any day above 20SMA
C AI-FC6627/22455F 50EMA crosses above 200EMA then first retest (low <= EMA50 within 30d, close above) vs plain cross day
D AI-2CE656 RSI14 crosses up 30 (sideways regime: |200DMA slope 60d| < 3%) vs RSI cross-up 30 in trending
E AI-AFB2B8 December breakouts weaker: 52w-high close breakout in Dec vs other months (excess 20/60)"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60)); a=P['a']; c=P['c']; v=P['v']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
s20=a.rolling(20).mean(); s30=a.rolling(30).mean(); s50=a.rolling(50).mean(); s200=a.rolling(200).mean()
cond=(a>s30)&(a>s50)&(a>s200)&liq
A=cond&((a/s200-1)<=0.10); Ap=cond&((a/s200-1)>0.10)
A=A&~A.shift(1,fill_value=False); Ap=Ap&~Ap.shift(1,fill_value=False)
B=(a>s20)&(a.shift(1)<=s20.shift(1))&liq; Bp=(a>s20)&liq
e50=a.ewm(span=50,adjust=False).mean(); e200=a.ewm(span=200,adjust=False).mean()
X=(e50>e200)&(e50.shift(1)<=e200.shift(1))&liq
# retest: within 30d after cross, first day low<=e50 and close>e50 while e50>e200
cr=X.copy().astype(float).replace(0,np.nan); last=cr.ffill(limit=30).fillna(0).astype(bool)
touch=(l<=e50)&(a>e50)&(e50>e200)&last&~X
C=touch&~touch.rolling(30,min_periods=1).max().shift(1).fillna(0).astype(bool)
d=a.diff(); up=d.clip(lower=0).ewm(alpha=1/14,adjust=False).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/14,adjust=False).mean(); rsi=100-100/(1+up/dn)
rx=(rsi>30)&(rsi.shift(1)<=30)&liq; slope=(s200/s200.shift(60)-1).abs()
D=rx&(slope<0.03); Dp=rx&(slope>=0.03)
hi=a>=a.rolling(250,min_periods=200).max().shift(1); bo=hi&~hi.shift(1,fill_value=False)&liq
E=bo&(bo.index.month==12)[:,None]; Ep=bo&(bo.index.month!=12)[:,None]
rows=[]
for nm,ev,pl in (('A triple DMA <=10% of 200',A,Ap),('B close x above 20SMA',B,Bp),('C 50/200 EMA cross RETEST',C,X),('D RSI x30 sideways',D,Dp),('E 52wH breakout in December',E,Ep)):
    rows+=N.evaluate(N.thin(ev.fillna(False),20),F,nm,hs=(20,60),placebo=N.thin(pl.fillna(False),20))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
R.to_csv('/home/claude/market-data/study/research/r215_tech_batch/r215.csv',index=False)
