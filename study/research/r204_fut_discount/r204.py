"""r204: AI-B83F09 'Nifty futures 25-30+ pts discount to spot at close = bearish; short next session'. nse_hist fo (near-month NIFTY fut close) vs data/NIFTY.csv spot close 2010-2026.
Signals: (a) raw basis <= -25 pts; (b) basis% <= -0.15%; (c) basis 'premium gap' = basis% minus its own 60d median <= 10th pct. Outcomes: next day O->C, C->C, 5d, 20d Nifty."""
import glob,numpy as np,pandas as pd
R='/home/claude/market-data'
F=pd.concat(pd.read_csv(f,parse_dates=['date']) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz')))
f=F[F.symbol=='NIFTY'].drop_duplicates('date').set_index('date').fut_close
n=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date')
D=n[['open','close']].join(f.rename('fut'),how='inner').dropna()
D['basis']=D.fut-D.close; D['bp']=D.basis/D.close*100
D['gap']=D.bp-D.bp.rolling(60).median()
D['oc1']=(D.close.shift(-1)/D.open.shift(-1)-1)*100; D['cc1']=(D.close.shift(-1)/D.close-1)*100
D['c5']=(D.close.shift(-5)/D.close-1)*100; D['c20']=(D.close.shift(-20)/D.close-1)*100
print(D.index.min().date(),D.index.max().date(),len(D)); print(D.basis.describe().round(1))
D['era']=pd.cut(D.index.year,[2009,2015,2020,2027],labels=['2010-15','2016-20','2021-26'])
sig={'raw<=-25pts':D.basis<=-25,'bp<=-0.15%':D.bp<=-0.15,'gap<=p10':D.gap<=D.gap.quantile(0.1),'gap>=p90 (high premium)':D.gap>=D.gap.quantile(0.9),'all days':D.basis==D.basis}
rows=[]
for k,m in sig.items():
    for era in ['ALL','2010-15','2016-20','2021-26']:
        X=D[m&((D.era==era) if era!='ALL' else True)]
        rows.append(dict(signal=k,era=era,n=len(X),oc1=X.oc1.mean(),cc1=X.cc1.mean(),c5=X.c5.mean(),c20=X.c20.mean(),down5=(X.c5<0).mean()*100))
S=pd.DataFrame(rows).round(3); pd.set_option('display.width',200); print(S.to_string(index=False))
# non-overlap 5d for raw signal
X=D[sig['raw<=-25pts']]; keep=[];last=None
for d in X.index:
    if last is None or (d-last).days>7: keep.append(d); last=d
print('raw<=-25 non-overlap 5d:',len(keep),D.loc[keep,'c5'].mean().round(3),'down%',(D.loc[keep,'c5']<0).mean().round(2))
S.to_csv(f'{R}/study/research/r204_fut_discount/r204.csv',index=False)
