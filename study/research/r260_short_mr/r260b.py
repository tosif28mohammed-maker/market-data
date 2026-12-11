"""r260b: AI-5C9D64 'nosebleed' exit — rule fixed first: close >= 1.22*SMA50 (also 1.30, and close>=1.13*SMA21)
=> claim says future is weak (sell). Test fwd 5/20/60d excess vs equal-weight market, thinned 20d, eras; placebo = close>SMA50 (ordinary uptrend)."""
import sys,pandas as pd,numpy as np
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as nc
P=nc.load(); a=P['a']; F,_=nc.fwd(P)
s50=a.rolling(50).mean(); s21=a.rolling(21).mean()
plc=(a>s50)
rows=[]
for nm,ev in [('ext22_50',a>=1.22*s50),('ext30_50',a>=1.30*s50),('ext13_21',a>=1.13*s21)]:
    rows+=nc.evaluate(nc.thin(ev.fillna(False)),F,nm,placebo=plc)
R=pd.DataFrame(rows); pd.set_option('display.width',250)
print(R[['study','h','era','n','excess','win_vs_mkt','raw_net','t_dates','placebo_excess','vs_placebo']].to_string(index=False))
