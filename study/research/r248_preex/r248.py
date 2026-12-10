"""r248: GIB-14 follow-up - pre-ex-dividend run-up (u500 2003-26, ex-dates from adj/close jumps).
SEBI LODR: record date notice >= 7 working days -> realistic entry t-7 close, exit t-1 close (before ex, no dividend/tax).
Splits: dividend yield buckets, liquidity (Rs20cr+/day), month (Apr-Sep final vs Oct-Mar interim), eras, Nifty 200DMA;
placebo: same stock, same calendar window one year earlier (non-event if no ex within +-15d)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
P=N.load(); a=P['a']; c=P['c']; v=P['v']
tv=(c*v).rolling(20).mean(); liq=tv>2e7
ratio=a/c; dy=ratio/ratio.shift(1)-1
exd=(dy>0.002)&(dy<0.2)&liq
r1=a.pct_change(fill_method=None).where(lambda x:x.abs()<0.5); mk=r1.mean(axis=1)
lr=np.log1p(r1.fillna(0)).cumsum(); lm=np.log1p(mk.fillna(0)).cumsum()
idx=a.index; nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close.reindex(idx).ffill(); up=nf>nf.rolling(200).mean()
ev=[]
A=a.values; L=lr.values; M=lm.values; E=exd.values; DY=dy.values; TV=tv.values
for j in range(a.shape[1]):
    for i in np.flatnonzero(E[:,j]):
        for k0,k1,lab in ((7,1,'t-7..t-1'),(10,5,'t-10..t-5'),(5,1,'t-5..t-1'),(3,0,'t-3..t (incl div)')):
            if i-k0<0: continue
            if np.isnan(A[i-k0,j]) or np.isnan(A[i-k1,j]): continue
            x=(np.expm1(L[i-k1,j]-L[i-k0,j])-np.expm1(M[i-k1]-M[i-k0]))*100
            raw=np.expm1(L[i-k1,j]-L[i-k0,j])*100
            # placebo 1y earlier (250d), only if no ex-date within +-15 days there
            pl=np.nan
            ii=i-250
            if ii-k0>=0 and not E[max(0,ii-15):ii+15,j].any() and not np.isnan(A[ii-k0,j]):
                pl=(np.expm1(L[ii-k1,j]-L[ii-k0,j])-np.expm1(M[ii-k1]-M[ii-k0]))*100
            ev.append(dict(d=idx[i],s=a.columns[j],w=lab,ex=x,raw=raw,pl=pl,dy=DY[i,j]*100,tv=TV[i,j],mo=idx[i].month,up=bool(up.iloc[i])))
D=pd.DataFrame(ev); D.to_csv('r248_events.csv.gz',index=False)
def show(d,lab):
    bd=d.groupby('d').ex.mean(); t=bd.mean()/bd.std()*np.sqrt(len(bd))
    print(f"{lab:42s} n{len(d):6d} excess {d.ex.mean():+.2f} (net cost {d.ex.mean()-0.25:+.2f}) win {(d.ex>0).mean()*100:.0f}% t {t:+.1f} | placebo-1y {d.pl.mean():+.2f} (n{d.pl.notna().sum()}) | raw net {d.raw.mean()-0.25:+.2f}")
for w in ['t-7..t-1','t-10..t-5','t-5..t-1','t-3..t (incl div)']:
    show(D[D.w==w],w)
d=D[D.w=='t-7..t-1']
print('\n--- t-7..t-1 splits')
for lab,k in (('2003-12',d.d.dt.year<=2012),('2013-20',(d.d.dt.year>=2013)&(d.d.dt.year<=2020)),('2021-26',d.d.dt.year>=2021),('2024-26',d.d.dt.year>=2024),
              ('yield<0.5%',d.dy<0.5),('yield 0.5-1.5',(d.dy>=0.5)&(d.dy<1.5)),('yield 1.5-3',(d.dy>=1.5)&(d.dy<3)),('yield>=3',d.dy>=3),
              ('turnover>=20cr',d.tv>=2e8),('turnover 2-20cr',d.tv<2e8),('Apr-Sep (final)',d.mo.between(4,9)),('Oct-Mar (interim)',~d.mo.between(4,9)),
              ('Nifty>200DMA',d.up),('Nifty<200DMA',~d.up)):
    show(d[k],lab)
