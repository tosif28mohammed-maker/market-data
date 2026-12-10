# r257: dost-Claude packet index claims (FC-48C385, FC-45CD06, FC-457833, FC-B10F52)
import pandas as pd, numpy as np
R='/home/claude/market-data/data/'
def load(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date')['close'].dropna(); return d[d>0]
sx=load(R+'global/IN_SENSEX.csv'); nf=load(R+'NIFTY.csv')
def tstat(x): x=np.asarray(x); return x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan
out=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.append(s)
# A) flat year (cal year ret <=7%) -> next year
y=sx.resample('YE').last(); yr=y.pct_change()*100
df=pd.DataFrame({'r':yr,'nxt':yr.shift(-1)}).dropna()
df=df[df.index.year>=1998]
f=df[df.r<=7]; o=df[df.r>7]
P('A FC-48C385 Sensex cal years 1998-2025 n',len(df),'| flat(<=7%) n',len(f),'next yr mean %.1f median %.1f up %d/%d'%(f.nxt.mean(),f.nxt.median(),(f.nxt>0).sum(),len(f)),'| others n',len(o),'next mean %.1f median %.1f'%(o.nxt.mean(),o.nxt.median()))
P('  flat years:',', '.join('%d:%.0f->%.0f'%(i.year,a,b) for i,(a,b) in f[['r','nxt']].iterrows()))
# rolling version monthly sampling, 250d
for nm,s in [('Sensex',sx),('Nifty',nf)]:
    m=s.resample('ME').last(); r12=m.pct_change(12)*100; n12=m.shift(-12)/m*100-100
    d=pd.DataFrame({'r':r12,'n':n12}).dropna()
    a=d[d.r<=7].n; b=d[d.r>7].n
    P(f'  rolling12m {nm}: past<=7% n{len(a)} next12m mean {a.mean():.1f} med {a.median():.1f} up {(a>0).mean()*100:.0f}% | else n{len(b)} mean {b.mean():.1f} med {b.median():.1f} up {(b>0).mean()*100:.0f}%')
    for e0,e1 in [('1998','2007'),('2008','2015'),('2016','2025')]:
        dd=d[e0:e1]; a=dd[dd.r<=7].n; b=dd[dd.r>7].n
        P(f'    {e0}-{e1}: flat n{len(a)} {a.mean():.1f} vs else n{len(b)} {b.mean():.1f}')
# B) drawdown from 52w high >=18% -> next 300 trading days
for nm,s in [('Sensex',sx),('Nifty',nf)]:
    hi=s.rolling(250,min_periods=200).max(); dd=s/hi-1
    fw=s.shift(-300)/s*100-100
    d=pd.DataFrame({'dd':dd,'fw':fw}).dropna()
    sig=d.dd<=-0.18
    # first-touch events (new episode after 60d gap)
    ev=d[sig]; idx=[];last=None
    for t in ev.index:
        if last is None or (t-last).days>120: idx.append(t)
        last=t
    e=d.loc[idx]
    P(f'B FC-45CD06 {nm}: all-days 300d fwd mean {d.fw.mean():.1f} med {d.fw.median():.1f} up {(d.fw>0).mean()*100:.0f}% | dd<=-18% days n{sig.sum()} mean {d[sig].fw.mean():.1f} med {d[sig].fw.median():.1f} up {(d[sig].fw>0).mean()*100:.0f}% | first-touch episodes n{len(e)} mean {e.fw.mean():.1f} min {e.fw.min():.1f}')
    P('   episodes:',', '.join('%s:%+.0f'%(t.strftime('%Y-%m'),v) for t,v in e.fw.items()))
# C) FII index futures net selling streak >=6 days -> Nifty fwd
pf=pd.read_csv(R+'fii/participant_index_fut.csv',parse_dates=['date']).set_index('date')
net=(pf.fii_fl-pf.fii_fs); ch=net.diff()
sell=(ch<0).astype(int); streak=sell.groupby((sell!=sell.shift()).cumsum()).cumsum()*sell
n=nf.reindex(pf.index).ffill()
for h in (5,20):
    fw=nf.shift(-h)/nf*100-100; fw=fw.reindex(pf.index)
    trig=(streak==6)
    a=fw[trig].dropna(); b=fw.dropna()
    a2=fw[streak>=6].dropna()
    P(f'C FC-457833 FII fut sell streak=6 (2012-26) {h}d: n{len(a)} mean {a.mean():+.2f} up {(a>0).mean()*100:.0f}% | all days {b.mean():+.2f} up {(b>0).mean()*100:.0f}% | diff t {(a.mean()-b.mean())/(a.std()/np.sqrt(len(a))):.1f}')
    for e0,e1 in [('2012','2017'),('2018','2022'),('2023','2026')]:
        aa=fw[e0:e1][trig[e0:e1]].dropna(); bb=fw[e0:e1].dropna()
        P(f'    {e0}-{e1}: n{len(aa)} {aa.mean():+.2f} vs {bb.mean():+.2f}')
# D) oversold bounce: Nifty day <=-2% or 5d <=-5% -> next 1/5d
r1=nf.pct_change()*100; r5=nf.pct_change(5)*100
for h in (1,5):
    fw=nf.shift(-h)/nf*100-100
    for nm,m in [('day<=-2%',r1<=-2),('5d<=-5%',r5<=-5)]:
        a=fw[m].dropna(); b=fw.dropna()
        recent=fw['2016':][m['2016':]].dropna()
        P(f'D FC-B10F52 Nifty {nm} next {h}d: n{len(a)} {a.mean():+.2f} up {(a>0).mean()*100:.0f}% vs all {b.mean():+.2f} | 2016+ n{len(recent)} {recent.mean():+.2f}')
open('/home/claude/market-data/study/research/r257_fc_index/r257_out.txt','w').write('\n'.join(out)+'\n')
