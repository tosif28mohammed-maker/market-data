"""r521b: fail_why ne dikhaya B (breakout) Nifty<200DMA / ghatna mahino me COMBO se haarta hai. NIYAM (r521 dekhne ke baad, isliye sirf sandeh-jaanch):
 SWITCH = pichhle mahine ke ant Nifty>200DMA -> stock-hissa B, warna C. Mel 1/3 N + 1/3 SWITCH + 1/3 G, mahina rebal of stock-hissa (0.3% switch kharch).
 Pehle aadhe (2011-17) me 'chuna', doosre (2018-24H1) me chala? placebo: 200 random switch patterns same switch-frequency. Holdout akhir me."""
import pandas as pd,numpy as np,sys
sys.path.insert(0,'/home/claude/market-data/study/champion');import champion_v2_survfree as V
E=pd.read_pickle('/tmp/r521_E.pkl');HO=V.HO
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
mo=lambda n:n.resample('ME').last().pct_change().dropna()
Bm=mo(E['B akela (tax)']);Cm=mo(E['COMBO akela']);Nm=mo(E['NIFTYBEES']);Am=mo(E['A N+C+G (aaj)'])
Gm=(3*Am-Nm-Cm)  # approx gold hissa (mahina, 1/3 mel se)
up=(nf>nf.rolling(200).mean()).resample('ME').last().shift(1).reindex(Bm.index).fillna(False)
sw=(up.astype(bool));Sm=np.where(sw,Bm,Cm)-.003*sw.astype(int).diff().abs().fillna(0)
X=pd.DataFrame({'S':(Nm+Sm+Gm)/3,'A':Am,'B':(Nm+Bm+Gm)/3},index=Bm.index)
def st(z): return f"{z.mean()*1200:+.2f}%/yr t{z.mean()/z.std()*len(z)**.5:.2f} n{len(z)}"
for nm,a,b in (('2011-17','2011','2018'),('2018-24H1','2018','2024-07'),('HOLD','2024-07','2027')):
    q=X[(X.index>=a)&(X.index<b)];print(nm,'SWITCH-A',st(q.S-q.A),'| SWITCH-B',st(q.S-q.B))
rng=np.random.default_rng(1);dv=X[X.index<HO];real=(dv.S-dv.A).mean();ps=[]
for _ in range(500):
    s=pd.Series(rng.permutation(sw[sw.index<HO].values),index=dv.index);Sr=np.where(s,Bm[dv.index],Cm[dv.index]);ps.append(((Nm[dv.index]+Sr+Gm[dv.index])/3-dv.A).mean())
print('placebo (switch mahine pheint): asli %.2f%%/yr, placebo 95pct %.2f, pct %.3f'%(real*1200,np.percentile(ps,95)*1200,(np.array(ps)<real).mean()))
