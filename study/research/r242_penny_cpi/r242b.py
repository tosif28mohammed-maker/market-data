"""r242b: 4% rule properly = 4% of initial, raised each year by CPI (India), 100% Sensex (+1.2% div/yr). Rolling monthly starts."""
import numpy as np,pandas as pd
G='/home/claude/market-data/data/'
sx=pd.read_csv(G+'global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close.resample('ME').last()
cpi=pd.read_csv(G+'macro/india_cpi_index.csv',parse_dates=[0]).set_index('observation_date').iloc[:,0].resample('ME').last().ffill()
X=pd.concat([sx.rename('s'),cpi.rename('c')],axis=1).dropna()
print('range',X.index[0].date(),X.index[-1].date())
tr=(X.s.pct_change().fillna(0)+0.001).values; c=X.c.values
for W in (0.03,0.04,0.05):
  for Y in (15,20):
    ok=tot=0; ends=[]
    for i in range(0,len(tr)-12*Y):
        bal=1.0
        for k in range(i,i+12*Y):
            if (k-i)%12==0: bal-=W*c[k]/c[i]
            if bal<=0: break
            bal*=1+tr[k]
        tot+=1; ok+=bal>0; ends.append(max(bal,0)*c[i]/c[i+12*Y-1])
    print(f'withdraw {W*100:.0f}% +CPI, {Y}y: survived {ok}/{tot} ({ok/tot*100:.0f}%), median real end {np.median(ends):.2f}x, worst {min(ends):.2f}x')
