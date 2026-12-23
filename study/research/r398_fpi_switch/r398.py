"""r398 (23 Dec 2026 deep, r397b): PLAYBOOK SMALL sleeve — jis mahine FPI ne exchange par net becha (NSDL, mahina-ant tak pata), agle mahine SMALL ki jagah NIFTYBEES.
Andaza-hisaab: r346 mashin ki SMALL NAV (tax+kharch sahit) ka mahina-return; switch mahine me NIFTYBEES return; har switch (nikalna+lautna) par 1.6% kharch + 3% (andaza tax/slippage, kyunki 15 share bechne se munafa vasool hota) — rudhivadi.
Roop: FULL (100% switch), HALF (50%). PEHLE LIKHA: apnao (d06) agar 2018-24H1 me net farq >= +2%/saal, mahina-t >= 2, DD bura nahi, 3/4 offset +. Warna बेकार."""
import sys,os,numpy as np,pandas as pd
sys.argv=['x'];H='/home/claude/market-data/study/research';sys.path.insert(0,H+'/r393_pead_guard');import r393 as M
f=pd.read_csv('/home/claude/survfree/adj/fpi_daily_nsdl.csv.gz',parse_dates=['DATE']);f=f[f.ASSET.str.contains('Equity',case=False)&f.ROUTE.str.startswith('Stock')]
exc=f.groupby(f.DATE.dt.to_period('M')).NET_INR_CR.sum()
A,HS='2018-01-01',str(M.HO.date())
lo,hi,gu,c=M.SL['SMALL'];M.V.COST=c;M.MODE='PB'
mo=lambda n:n.resample('ME').last().pct_change().dropna()
nb=mo(M.NB)
def stats(r):
    r=r[(r.index>=A)&(r.index<HS)];eq=(1+r).cumprod();y=len(r)/12
    return eq.iloc[-1]**(1/y)-1,(eq/eq.cummax()-1).min()
for o in M.OFF:
    q,_=M.V.sim(M.signals(o,lo,hi,gu,'2016-12-01'),'CR',15,0,0);s=mo(q)
    sig=pd.Series([exc.get((d-pd.offsets.MonthEnd(1)).to_period('M'),np.nan)<0 for d in s.index],index=s.index)
    out=[]
    for lab,w in (('FULL',1.),('HALF',.5)):
        sw=sig.astype(float)*w;chg=sw.diff().abs().fillna(sw.iloc[0])
        r=(1-sw)*s+sw*nb.reindex(s.index).fillna(0)-chg*(.016+.03)/2
        x=(r-s)[(s.index>=A)&(s.index<HS)];cg,dd=stats(r);cb,db=stats(s)
        out.append(f"{lab}: {cg*100:.1f}%/DD{dd*100:.0f} vs SMALL {cb*100:.1f}%/DD{db*100:.0f} farq {x.mean()*1200:+.1f}%/saal t{x.mean()/x.std()*len(x)**.5:+.1f} switch-mahine {int(sig[(sig.index>=A)&(sig.index<HS)].sum())}")
    print(f"off{o}: "+' | '.join(out),flush=True)
