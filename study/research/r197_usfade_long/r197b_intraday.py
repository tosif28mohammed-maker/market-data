"""r197b: USFADE exits on BankNifty/Nifty 1-min (Kaggle 2015-May 2026). Signal as r197 (S&P top/bottom 10% of 2013-20). Entry 9:15 first-minute open, stop 1%.
Exits: 15:15 (base), time 10:30/12:00/13:30, target 0.5%/1%/1.5%, BE after +0.5%, trail 0.5% after +0.5%. Cost 0.01%."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
us=pd.read_csv(f'{R}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
mv=us.pct_change(); base=mv[(mv.index>='2013-01-01')&(mv.index<='2020-12-31')&~((mv.index>='2020-02-15')&(mv.index<='2020-06-30'))].dropna(); lo,hi=base.quantile(.1),base.quantile(.9)
for f in ('BANKNIFTY_1min_2015_2026.csv.gz','NIFTY50_1min_2015_2026.csv.gz'):
    m=pd.read_csv(f'{R}/data/intraday_long/{f}',parse_dates=['date']).rename(columns={'date':'time'}); m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute
    m=m[(m.hm>=915)&(m.hm<1530)]; rows=[]
    for d,z in m.groupby('d'):
        p=mv[mv.index<d]
        if not len(p) or (d-p.index[-1]).days>4 or len(z)<300 or z.hm.iloc[0]!=915: continue
        s=-1 if p.iloc[-1]>=hi else (1 if p.iloc[-1]<=lo else 0)
        if not s: continue
        O,H,L,C,HM=z.open.values,z.high.values,z.low.values,z.close.values,z.hm.values; e=O[0]
        def sim(tex=1515,tg=None,be=None,trail=None):
            stop=e*(1-0.01*s); best=e
            for k in range(len(z)):
                if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return s*(stop/e-1)*100-0.01
                if tg and ((s==1 and H[k]>=e*(1+tg)) or (s==-1 and L[k]<=e*(1-tg))): return tg*100-0.01
                best=max(best,H[k]) if s==1 else min(best,L[k]); fav=abs(best/e-1)
                if be and fav>=be: stop=max(stop,e) if s==1 else min(stop,e)
                if trail and fav>=0.005: stop=max(stop,best*(1-trail)) if s==1 else min(stop,best*(1+trail))
                if HM[k]>=tex: return s*(C[k]/e-1)*100-0.01
            return s*(C[-1]/e-1)*100-0.01
        rows.append(dict(d=d,base=sim(),t1030=sim(1030),t1200=sim(1200),t1330=sim(1330),tg05=sim(tg=0.005),tg10=sim(tg=0.01),tg15=sim(tg=0.015),be05=sim(be=0.005),trail05=sim(trail=0.005)))
    X=pd.DataFrame(rows).set_index('d'); X['era']=pd.cut(X.index.year,[2014,2020,2027],labels=['2015-20','2021-26'])
    print(f,len(X))
    out=[]
    for c in X.columns[:-1]:
        x=X[c]; w=x[x>0]; l=x[x<=0]
        out.append(dict(v=c,avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),e1=X[X.era=='2015-20'][c].mean(),e2=X[X.era=='2021-26'][c].mean()))
    print(pd.DataFrame(out).round(3).to_string(index=False))
