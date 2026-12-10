"""r247b: GIB-14 ex-dividend (fix sign: ex-date where adj/close ratio jumps up by dividend yield)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
P=N.load(); F,mkt=N.fwd(P,(5,20)); a=P['a']; c=P['c']; v=P['v']
liq=((c*v).rolling(20).mean()>2e7)
ratio=a/c; dy=ratio/ratio.shift(1)-1
exd=(dy>0.002)&(dy<0.2)&liq
print('ex-days',int(exd.sum().sum()),'avg div yield %',round(dy.where(exd).stack().mean()*100,2))
pre=exd.shift(-10,fill_value=False); pre5=exd.shift(-5,fill_value=False)
big=exd&(dy>0.02)
rows=[]
for nm,ev,hs in (('buy ex-div day close',exd,(5,20)),('ex-div yield>2%',big,(5,20)),('buy 10d before ex (t-10..t-5)',pre,(5,)),('buy 5d before ex (t-5..t, incl div)',pre5,(5,))):
    rows+=N.evaluate(ev.fillna(False),F,nm,hs=hs)
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
print(R[['study','h','era','n','excess','win_vs_mkt','raw_net','t_dates']].to_string(index=False))
