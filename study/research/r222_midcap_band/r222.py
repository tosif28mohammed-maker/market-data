"""r222 WCS30 R4 'mid caps hunting ground' -- survivorship-free F&O panel (nse_hist fo 2010-26, delisted incl.).
Size proxy = 20d avg OI value (fut_oi*fut_close) on 1st Jan-day. Tercile: top / middle / bottom. EW buy-hold 3y & 5y (series end -> last price, cash). Futures close (no dividend). Also % that 4x (wealth creator jaisa)."""
import glob,numpy as np,pandas as pd
F=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
F=F[~F.symbol.str.contains('NIFTY')]
PX=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index()
OV=F.assign(ov=F.fut_oi*F.fut_close).pivot_table(index='date',columns='symbol',values='ov',aggfunc='last').sort_index()
r=PX.pct_change(fill_method=None); r=r.where((r.abs()<=0.25)|r.isna(),0.0)   # roll/split glitch guard
I=(1+r.fillna(0)).cumprod().where(PX.notna())
ov20=OV.rolling(20,min_periods=10).mean()
rows=[]
for y in range(2011,2025):
    d0=I.index[I.index.searchsorted(pd.Timestamp(f'{y}-01-01'))]
    s=ov20.loc[d0].dropna(); s=s[I.loc[d0,s.index].notna()]
    q=pd.qcut(s.rank(ascending=False),3,labels=['top','mid','bottom'])
    for H in (3,5):
        if y+H>2026: continue
        d1=pd.Timestamp(f'{y+H}-01-01')
        sub=I.loc[:d1]
        last=sub.ffill().iloc[-1]
        ret=(last/I.loc[d0]-1).reindex(s.index)
        for g in ('top','mid','bottom'):
            x=ret[q==g].dropna()
            rows.append(dict(year=y,H=H,grp=g,n=len(x),cagr=((1+x.mean())**(1/H)-1)*100,median=x.median()*100,x4=(x>=3).mean()*100 if H==5 else np.nan,x2=(x>=1).mean()*100))
R=pd.DataFrame(rows).round(2); R.to_csv('r222.csv',index=False)
pv=R.pivot_table(index=['H','year'],columns='grp',values='cagr'); print(pv.round(1).to_string())
for H in (3,5):
    p=pv.loc[H]; print(f"H{H}: avg CAGR top {p.top.mean():.1f} mid {p.mid.mean():.1f} bottom {p.bottom.mean():.1f} | mid>top {int((p.mid>p.top).sum())}/{len(p)} | mid>bottom {int((p.mid>p.bottom).sum())}/{len(p)}")
print(R[R.H==5].groupby('grp')[['x4','x2']].mean().round(1))
