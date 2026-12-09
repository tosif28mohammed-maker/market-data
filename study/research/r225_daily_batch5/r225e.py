"""r225e AI-08728F realistic: entry jab index >=30% drawdown ke baad apne low se +20% upar aaye (bottom pata hone ka asli din); 2 saal return vs aam 2 saal."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,)); ew=(1+mkt.fillna(0)).cumprod()
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
for lab,s in (('Nifty',n),('u500 EW',ew)):
    pk=s.cummax(); out=[]; inb=False; low=None
    for d,x in s.items():
        if not inb and x/pk[d]-1<=-0.30: inb=True; low=x
        if inb:
            low=min(low,x)
            if x>=low*1.20: out.append(d); inb=False
    r2=s.shift(-500)/s-1; r1=s.shift(-250)/s-1
    print(lab,[(str(d.date()),round(r1[d]*100,1),round(r2[d]*100,1)) for d in out],'| avg 1y',round(r1.mean()*100,1),'2y',round(r2.mean()*100,1))
