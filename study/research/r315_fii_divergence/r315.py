"""r315 (17 Dec 2026): FII-divergence mahina. Dec 2026: FII roz kharid rahe (+16.7k cr 13 Dec tak, 17 Dec +1,473 cr) par Nifty gir raha.
Pehle likha niyam: mahine me FII net >= +5,000 cr (tapetide 2014-26) AUR Nifty us mahine <= 0% ('divergence': videshi kharid, bhaav phir bhi neeche)
-> agle 1 / 3 mahine Nifty return. Tulna: (a) sab mahine (b) FII buy + Nifty up (c) FII sell + Nifty down. Chance: future returns shuffle 5000x.
Hypothesis: majboot haath dheere-dheere le rahe -> aage behtar. Ulta khatra: FII kharid ke bawajood girna = ghar ka paisa (DII/retail) bech raha."""
import numpy as np,pandas as pd
R='/home/claude/market-data'; rng=np.random.default_rng(3)
f=pd.read_csv(f'{R}/data/fii/fii_monthly_tapetide.csv'); f['m']=pd.PeriodIndex(f.month,freq='M'); f=f.set_index('m').fii_net_cr
n=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
nm=n.resample('ME').last(); nm.index=nm.index.to_period('M'); r=nm.pct_change()*100
D=pd.DataFrame(dict(fii=f,r0=r)).dropna(subset=['fii'])
D['f1']=r.shift(-1).reindex(D.index); D['f3']=((nm.shift(-3)/nm-1)*100).reindex(D.index)
D=D.dropna(subset=['r0'])
D['grp']=np.select([(D.fii>=5000)&(D.r0<=0),(D.fii>=5000)&(D.r0>0),(D.fii<=-5000)&(D.r0<=0),(D.fii<=-5000)&(D.r0>0)],['FIIbuy_down','FIIbuy_up','FIIsell_down','FIIsell_up'],'mixed')
pd.set_option('display.width',200)
print(D.groupby('grp')[['f1','f3']].agg(['count','mean','median',lambda s:(s>0).mean()]).round(2).to_string())
def p(mask,col):
    x=D[col].dropna(); m=mask.reindex(x.index).fillna(False).values; obs=x[m].mean(); v=x.values.copy(); c=0
    for _ in range(5000): rng.shuffle(v); c+=v[m].mean()>=obs
    return round(obs,2),round(x.mean(),2),c/5000,int(m.sum())
for col in ('f1','f3'): print(col,'FIIbuy_down vs all (one-sided up):',p(D.grp=='FIIbuy_down',col))
print(D[D.grp=='FIIbuy_down'].round(2).to_string())
D['era']=np.where(D.index.year<=2019,'2014-19','2020-26')
print(D[D.grp=='FIIbuy_down'].groupby('era')[['f1','f3']].agg(['count','mean']).round(2))
print(D.groupby('era')[['f1','f3']].mean().round(2))
D.to_csv(f'{R}/study/research/r315_fii_divergence/r315_months.csv')
