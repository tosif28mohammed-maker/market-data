# r166 (i189, 3 Dec 2026): OPEC member exit/suspension news -> Brent and Indian OMC / upstream excess vs Nifty.
# Rule (written first): d0 = first NSE day after announcement; excess = basket EW - Nifty, from close before d0 to d0/d5/d20.
# Events (from news; Indonesia 2016 overlaps the OPEC cut deal, Qatar 2018 overlaps OPEC+ meeting -> confounded).
import pandas as pd
U='/home/claude/u500/u1000/daily/'
def st(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); d=d[~d.index.duplicated()]; return d.adj.where(d.adj>0)
def loc(n,p):
    d=pd.read_csv(p,index_col='date',parse_dates=True); d=d[~d.index.duplicated()]; return d.close.sort_index()
b=loc('b','/home/claude/market-data/data/global/CMD_BRENT.csv'); n=loc('n','/home/claude/market-data/data/NIFTY.csv')
G={'OMC':['BPCL','IOC','HINDPETRO'],'UPSTREAM':['ONGC','OIL']}
P={k:pd.DataFrame({s:st(s) for s in v}) for k,v in G.items()}
# extend with data/ONGC.csv for days after u1000 end
ev={'Indonesia suspend (confounded: OPEC cut deal)':'2016-11-30','Qatar exit':'2018-12-03','Ecuador exit':'2019-10-01',
    'Angola exit':'2023-12-21','UAE exit (Iran war)':'2026-04-28','Iraq suspend REPORT, denied':'2026-11-30'}
for k,d in ev.items():
    d=pd.Timestamp(d); bi=b.index.searchsorted(d); ni=n.index.searchsorted(d)
    br={h:round((b.iloc[min(bi+h,len(b)-1)]/b.iloc[bi-1]-1)*100,1) for h in (0,5,20)}
    out={}
    for g_,p in P.items():
        x={}
        for h in (0,5,20):
            if ni+h>=len(n): continue
            i0=n.index[ni-1]; i1=n.index[ni+h]
            if i1 not in p.index or p.loc[i1].isna().all(): continue
            x[h]=round(((p.loc[i1]/p.loc[i0]-1).mean()-(n.loc[i1]/n.loc[i0]-1))*100,1)
        out[g_]=x
    print(k,d.date(),'Brent',br,out)
