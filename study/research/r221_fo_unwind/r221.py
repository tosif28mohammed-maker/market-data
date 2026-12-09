"""r221 AI-4AC22A: short-unwinding daur (Nifty 120d high se >=10% neeche, phir 20d low se +5% = pehla din) -> agle 60d F&O (point-in-time, nse_hist fo) vs non-F&O liquid shares, same turnover bucket (top 100 / 101-250 / 251-500 by 60d turnover). Control: baaki sab mahine ke pehle din."""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; c=P['c']; v=P['v']
F=pd.concat([pd.read_csv(f,usecols=['date','symbol','fut_close']) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
fo=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').notna()
fo=fo.reindex(a.index).ffill(limit=3).fillna(False).astype(bool)
fo=fo.reindex(columns=a.columns,fill_value=False)
nif=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close.reindex(a.index).ffill()
dd=nif/nif.rolling(120).max()-1; up=nif/nif.rolling(20).min()-1
reg=(dd.shift(1)<=-0.10)&(up>=0.05)&(up.shift(1)<0.05)
ev=[]; last=None
for d in reg[reg].index:
    if d<pd.Timestamp('2010-03-01'): continue
    if last is None or (d-last).days>60: ev.append(d); last=d
to=(c*v).rolling(60).mean()
H=60; fr=a.shift(-H)/a-1
def spread(d):
    i=a.index.get_loc(d); rk=to.iloc[i].rank(ascending=False)
    out=[]
    for lo,hi in ((1,100),(101,250),(251,500)):
        m=(rk>=lo)&(rk<=hi); f=fr.iloc[i][m&fo.iloc[i]].dropna(); n=fr.iloc[i][m&~fo.iloc[i]].dropna()
        if len(f)>=5 and len(n)>=5: out.append((f.mean()-n.mean())*100)
    return np.mean(out) if out else np.nan
E=pd.Series({d:spread(d) for d in ev}).dropna()
ms=pd.Series(a.index.to_period('M'),index=a.index); fm=a.index[(ms!=ms.shift(1)).values]
ctl=pd.Series({d:spread(d) for d in fm if d>=pd.Timestamp('2010-03-01') and d not in ev and a.index.get_loc(d)+H<len(a)}).dropna()
print('events',len(E)); print(E.round(2).to_string())
print(f"event spread F&O-nonF&O 60d: mean {E.mean():+.2f} median {E.median():+.2f} pos {(E>0).mean()*100:.0f}% | control months mean {ctl.mean():+.2f} pos {(ctl>0).mean()*100:.0f}% n{len(ctl)}")
pd.DataFrame({'event':E}).to_csv('r221_events.csv')
