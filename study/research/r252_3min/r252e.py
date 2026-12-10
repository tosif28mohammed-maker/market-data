"""r252e: AI-D2A665 RBI policy day: BankNifty 10:00-10:30 direction -> Nifty 10:30-15:15 (cost 2 pts) vs all days."""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/'
def snap(f):
    m=pd.read_csv(R+'intraday_long/'+f,parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute; m['d']=m.date.dt.normalize()
    out={}
    for t in (1000,1030,1515): out[t]=m[m.hm<=t].groupby('d').close.last()
    return pd.DataFrame(out)
n=snap('NIFTY50_1min_2015_2026.csv.gz'); b=snap('BANKNIFTY_1min_2015_2026.csv.gz')
X=pd.DataFrame({'bmv':b[1030]-b[1000],'nmv':n[1515]-n[1030]}).dropna()
X['pts']=np.sign(X.bmv)*X.nmv-2
rb=pd.read_csv(R+'events_friend/rbi_policy.csv',parse_dates=['date'])
k=X.index.isin(rb.date)
for lab,s in (('RBI days',X.pts[k]),('all days',X.pts),('non-RBI',X.pts[~k])):
    w=s[s>0]; l=s[s<=0]
    print(f"{lab:10s} n{len(s)} avg {s.mean():+.2f} win {len(w)/len(s)*100:.0f}% t {s.mean()/s.std()*np.sqrt(len(s)):+.2f}")
