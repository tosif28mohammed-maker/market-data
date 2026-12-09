"""r237 AI-1E8F89 / AI-05696F ETF step-averaging: 5 hisse; pehla start par, baaki har -5% (ya -2%) x N par initial se; jo na lage wo cash (6%/yr). Compare 1y/2y baad value vs lump-sum (sab start par). Nifty 2007-26 (+1.2% div), har mahine nayi shuruaat."""
import numpy as np,pandas as pd
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
tr=(n.pct_change().fillna(0)+(1.012**(1/250)-1)+1).cumprod()
cash_d=1.06**(1/250)-1
starts=[n.index.searchsorted(d) for d in pd.date_range(n.index[0],n.index[-1],freq='MS')]
for step in (0.05,0.02):
    for H in (250,500):
        res=[]
        for i0 in starts:
            if i0+H>=len(n): break
            p0=n.iloc[i0]; units=0.2/tr.iloc[i0]; cash=0.8; nxt=1
            for k in range(i0+1,i0+H+1):
                cash*=1+cash_d
                while nxt<5 and n.iloc[k]<=p0*(1-step*nxt):
                    units+=0.2/tr.iloc[k]; cash-=0.2*(1+cash_d)**0; nxt+=1
            val=units*tr.iloc[i0+H]+cash; lump=tr.iloc[i0+H]/tr.iloc[i0]
            res.append((val,lump,nxt))
        X=pd.DataFrame(res,columns=['step','lump','parts'])
        print(f"step -{int(step*100)}% H{H}d: step-avg better {(X.step>X.lump).mean()*100:.0f}% of {len(X)} | avg value step {X.step.mean():.3f} vs lump {X.lump.mean():.3f} | all 5 parts used {(X.parts==5).mean()*100:.0f}% | worst step {X.step.min():.2f} vs lump {X.lump.min():.2f}")
