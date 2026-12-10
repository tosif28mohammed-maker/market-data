"""r242: AI-093C0C penny (<Rs10 raw close) vs Rs10-50 -> 60/250d excess (u500, survivor bias -> penny favoured); AI-96D364 India CPI YoY>7% -> Sensex next 12m vs CPI<=7%; AI-2BA42C 4% withdrawal 100% Sensex(+1.2% div) 1997-2026 rolling 20y start years; AI-6AE1AB Sensex rolling 15/20y real (vs CPI) CAGR."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(60,250)); c=P['c']; v=P['v']
liq=((c*v).rolling(20).mean()>5e6)
ms=pd.Series(c.index.to_period('M'),index=c.index); fm=(ms!=ms.shift(1)).values[:,None]
pen=(c<10)&liq&fm; mid=(c>=10)&(c<50)&liq&fm
R=pd.DataFrame(N.evaluate(pen,F,'penny <Rs10',hs=(60,250),placebo=mid)); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
G='/home/claude/market-data/data/'
sx=pd.read_csv(G+'global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close.resample('ME').last()
cpi=pd.read_csv(G+'macro/india_cpi_index.csv',parse_dates=[0]).set_index('observation_date').iloc[:,0].resample('ME').last().ffill()
yoy=(cpi/cpi.shift(12)-1)*100
f12=(sx.shift(-12)/sx-1)*100+1.2
X=pd.concat([yoy.rename('cpi'),f12.rename('f')],axis=1).dropna()
for lab,m in (('CPI>7',X.cpi>7),('CPI<=7',X.cpi<=7)): print(f"AI-96D364 {lab}: Sensex next 12m {X.f[m].mean():+.1f}% (up {(X.f[m]>0).mean()*100:.0f}%, months {int(m.sum())})")
tr=sx.pct_change().fillna(0)+0.001; 
for Y in (20,15):
    ok=0;tot=0;ends=[]
    for i in range(0,len(tr)-12*Y):
        bal=1.0; w=0.04
        for k in range(i,i+12*Y):
            if (k-i)%12==0: bal-=w*(1.0)*(cpi.iloc[min(k,len(cpi)-1)]/cpi.iloc[i] if False else 1)  # flat 4% of initial (no inflation step-up)
            bal*=1+tr.iloc[k]
            if bal<=0: break
        tot+=1; ok+=bal>0; ends.append(bal)
    print(f"AI-2BA42C {Y}y windows: 4% of initial withdrawn yearly, 100% Sensex: survived {ok}/{tot}, median end balance {np.median(ends):.2f}x")
real=sx.div(cpi.reindex(sx.index).ffill())
for Y in (15,20):
    rc=((real/real.shift(12*Y))**(1/Y)-1)*100
    print(f"AI-6AE1AB Sensex {Y}y real CAGR (price only): min {rc.min():.1f}% median {rc.median():.1f}% (<0 in {(rc<0).mean()*100:.0f}% of {rc.notna().sum()})")
