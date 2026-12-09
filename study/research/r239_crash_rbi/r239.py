"""r239: AI-E9BFBB/AI-A2FA89 crash cycle (Sensex 1997-2026: >=30% drawdowns, gap between, recovery months). AI-B7988D RBI >=50bp hike vs 25bp hike day -> BankNifty/Nifty 1/5/20d."""
import numpy as np,pandas as pd
G='/home/claude/market-data/data/'
sx=pd.read_csv(G+'global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close
dd=sx/sx.cummax()-1; eps=[]; inb=False
for d,x in dd.items():
    if not inb and x<=-0.30: inb=True; pk=sx[:d].idxmax()
    if inb and x>=0: eps.append((pk,dd[pk:d].idxmin(),d,dd[pk:d].min())); inb=False
if inb: eps.append((pk,dd[pk:].idxmin(),None,dd[pk:].min()))
for p,t,r,m in eps: print(f"crash peak {p.date()} trough {t.date()} {m*100:.0f}% | recovered {r.date() if r is not None else 'no'} ({(r-t).days/30.4:.0f} months from trough)" if r is not None else f"crash peak {p.date()} trough {t.date()} {m*100:.0f}% | not recovered")
pk=[e[0] for e in eps]; print('years between crash peaks:',[round((b-a).days/365.25,1) for a,b in zip(pk[:-1],pk[1:])])
rep=pd.read_csv(G+'macro/rbi_repo_changes.csv',parse_dates=['date']).set_index('date').chg
bn=pd.read_csv(G+'BANKNIFTY.csv',parse_dates=['date']).set_index('date').close; nf=pd.read_csv(G+'NIFTY.csv',parse_dates=['date']).set_index('date').close
for lab,mask in (('hike>=0.5',rep>=0.5),('hike 0.25',(rep>0)&(rep<0.5))):
    ds=rep[mask].index; ds=ds[ds>=pd.Timestamp('2007-10-01')]
    rows=[]
    for d in ds:
        i=bn.index.searchsorted(d)
        if i<1 or i+20>=len(bn): continue
        rows.append([ (bn.iloc[i+h]/bn.iloc[i-1]-1)*100 for h in (0,5,20)]+[(nf.iloc[nf.index.searchsorted(d)+20]/nf.iloc[nf.index.searchsorted(d)-1]-1)*100])
    X=np.array(rows); print(f"AI-B7988D {lab}: n{len(X)} dates {[str(x.date()) for x in ds]} | BankNifty day {X[:,0].mean():+.2f} 5d {X[:,1].mean():+.2f} 20d {X[:,2].mean():+.2f} | Nifty 20d {X[:,3].mean():+.2f}")
