"""r240: hike-cycle sector rules (u500 info.csv industries, EW rel vs u500 EW, monthly).
AI-D88392 RBI hike cycle -> consumer durables (Furnishings/Fixtures/Appliances, Household & Personal? no: 'Furnishings, Fixtures & Appliances','Consumer Electronics') + Auto (Manufacturers, Parts) underperform?
AI-B271C5 hike cycle -> Pharma (Drug Manufacturers*), Hospitals (Medical Care Facilities) outperform?
AI-F17DC7 Fed hike cycle (fed_changes_approx last move>0) -> IT (Information Technology Services, Software*) underperform?
AI-C8A0C1 / AI-347124: u500 shares with 10y CAGR>=25% (2015-12 -> 2025-12): max drawdown and longest flat (no new high) stretch distribution."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5); mkt=r1.mean(axis=1)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol'); ind=info.industry.reindex(a.columns).fillna('')
G={'durables+auto':ind.isin(['Furnishings, Fixtures & Appliances','Consumer Electronics','Auto Manufacturers','Auto Parts']),
   'pharma+hospitals':ind.str.startswith('Drug Manufacturers')|ind.isin(['Medical Care Facilities']),
   'IT':ind.isin(['Information Technology Services'])|ind.str.startswith('Software')}
rep=pd.read_csv('/home/claude/market-data/data/macro/rbi_repo_changes.csv',parse_dates=['date']).set_index('date').chg.reindex(a.index,method='ffill')
fed=pd.read_csv('/home/claude/market-data/data/macro/fed_changes_approx.csv',parse_dates=['date']).set_index('date').chg
fed=fed[~fed.index.duplicated()].reindex(a.index,method='ffill')
for g,msk in G.items():
    rel=(r1.loc[:,msk.values].mean(axis=1)-mkt).fillna(0); mr=((1+rel).resample('ME').prod()-1)*100
    for cyc,lab in ((rep,'RBI'),(fed,'Fed')):
        lm=cyc.resample('ME').last()
        h=mr[lm>0]; c=mr[lm<0]
        print(f"{g:17s} n_stocks {int(msk.sum()):3d} | {lab} hike months {h.mean():+.2f}%/m (pos {(h>0).mean()*100:.0f}%, n{len(h)}) vs cut {c.mean():+.2f}% | hike by era "+' '.join(f"{x}-{y}:{h[(h.index.year>=x)&(h.index.year<=y)].mean():+.2f}" for x,y in ((2003,2012),(2013,2020),(2021,2026))))
s0,s1=a.index.searchsorted(pd.Timestamp('2015-12-31')),a.index.searchsorted(pd.Timestamp('2025-12-31'))
w=a.iloc[s0:s1]; ok=w.columns[w.iloc[0].notna()&w.iloc[-1].notna()]
cg=(w[ok].iloc[-1]/w[ok].iloc[0])**(1/10)-1; win=cg[cg>=0.25].index
mdd=(w[win]/w[win].cummax()-1).min()*100
flat=[]
for s in win:
    x=w[s].dropna(); hi=x.cummax(); newhi=(x>=hi).values; best=cur=0
    for v in newhi:
        cur=0 if v else cur+1; best=max(best,cur)
    flat.append(best/250)
flat=np.array(flat)
print(f"winners 10y CAGR>=25% (2016-2025): n{len(win)} | maxDD median {np.median(mdd):.0f}% (<=-40% in {(mdd<=-40).mean()*100:.0f}%, <=-60% {(mdd<=-60).mean()*100:.0f}%, <=-80% {(mdd<=-80).mean()*100:.0f}%) | longest no-new-high median {np.median(flat):.1f}y (>=3y in {(flat>=3).mean()*100:.0f}%)")
