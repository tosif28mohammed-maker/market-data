"""r223 test_queue index batch (Nifty 2007-26, data/NIFTY.csv price index; cost 0.05% per side futures-like):
A AI-159529 Nifty close <= -1.5% -> next day open buy; exit same close / 5d close.  vs all days open->close.
B AI-6190D5 March-June long, July-Feb cash (6%) vs buy-hold.  C AI-8750E3 Sep-Oct short bias: Sep-Oct return vs other months.
D AI-5F4416 expiry series first 10 trading days Nifty <= -3% -> buy close, hold to expiry.  E AI-FF4C98 first 5 days >= +3% -> short to expiry.
F AI-3F1A18 Nifty consolidation (40d hi/lo range <=5%) -> next 20d mid/small (u500 turnover rank 101-250 / 251-500) minus large (1-100).
G AI-0B1F08 rotation after reversal (Nifty >=10% below 120d high then +5% off 20d low): windows 0-20,20-60,60-120d large vs mid vs small."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date')
n=n[n.close>0]; c=n.close; o=n.open
r=c.pct_change()*100
# A
ev=r<=-1.5
oc=(c/o-1)*100; nxt_oc=oc.shift(-1); nxt5=(c.shift(-5)/o.shift(-1)-1)*100
yrs=n.index.year
def show(lab,x):
    x=x.dropna(); print(f"{lab:38s} n{len(x):5d} avg {x.mean():+.3f} up {(x>0).mean()*100:.0f}% t {x.mean()/x.std()*np.sqrt(len(x)):.2f}")
show('A after <=-1.5%: next open->close',nxt_oc[ev]); show('A all days open->close',nxt_oc)
show('A after <=-1.5%: next open->5d close',nxt5[ev]); show('A all days open->5d',nxt5)
for a,b in ((2007,2013),(2014,2020),(2021,2026)):
    m=(yrs>=a)&(yrs<=b); show(f'  A {a}-{b} o->c',nxt_oc[ev&m]); 
# B,C
m=n.index.month; dr=c.pct_change().fillna(0)
cash=(1.06)**(1/250)-1
win=np.isin(m,[3,4,5,6]); 
eqB=(1+np.where(win,dr,cash)).cumprod(); eqH=(1+dr).cumprod(); Y=len(c)/250
print(f"B Mar-Jun only CAGR {(eqB[-1]**(1/Y)-1)*100:.2f}% vs B&H {(eqH.iloc[-1]**(1/Y)-1)*100:.2f}% (price, no div)")
mo=c.resample('ME').last().pct_change()*100; mm=mo.index.month
print('B/C avg monthly %: Mar-Jun',round(mo[np.isin(mm,[3,4,5,6])].mean(),2),'Jul-Feb',round(mo[~np.isin(mm,[3,4,5,6])].mean(),2),'Sep-Oct',round(mo[np.isin(mm,[9,10])].mean(),2),'others',round(mo[~np.isin(mm,[9,10])].mean(),2))
so=mo[np.isin(mm,[9,10])]; print('C Sep-Oct up%',round((so>0).mean()*100),'n',len(so),'| by era', {f'{a}-{b}':round(so[(so.index.year>=a)&(so.index.year<=b)].mean(),2) for a,b in ((2007,2013),(2014,2020),(2021,2026))})
# D,E expiry
def expiry(y,mn):
    d=pd.Timestamp(y,mn,1)+pd.offsets.MonthEnd(0)
    wd=3 if d<pd.Timestamp('2025-09-01') else 1
    while d.weekday()!=wd: d-=pd.Timedelta(days=1)
    i=c.index.searchsorted(d,side='right')-1
    return c.index[i] if i>=0 else None
ex=sorted(set(e for y in range(2007,2027) for mn in range(1,13) if (e:=expiry(y,mn)) is not None and e>c.index[0]))
rowsD=[];rowsE=[]
for a,b in zip(ex[:-1],ex[1:]):
    s=c.loc[a:b]
    if len(s)<12: continue
    d10=s.iloc[10]/s.iloc[0]-1; d5=s.iloc[5]/s.iloc[0]-1
    rest10=(s.iloc[-1]/s.iloc[10]-1)*100-0.1; rest5=(s.iloc[-1]/s.iloc[5]-1)*100-0.1
    rowsD.append((d10,rest10)); rowsE.append((d5,rest5))
D=pd.DataFrame(rowsD,columns=['f','rest']); E=pd.DataFrame(rowsE,columns=['f','rest'])
show('D first10d <=-3% -> rest to expiry',D.rest[D.f<=-0.03]); show('D other series rest',D.rest[D.f>-0.03])
show('E first5d >=+3% -> rest (long view)',E.rest[E.f>=0.03]); show('E other series rest',E.rest[E.f<0.03])
# F,G
P=N.load(); A=P['a']; to=(P['c']*P['v']).rolling(60).mean()
rk=to.rank(axis=1,ascending=False)
fr20=(A.shift(-20)/A-1)*100
def bucket_ret(frm,lo,hi):
    m=(rk>=lo)&(rk<=hi); return frm.where(m).mean(axis=1)
L20=bucket_ret(fr20,1,100); M20=bucket_ret(fr20,101,250); S20=bucket_ret(fr20,251,500)
ci=c.reindex(A.index).ffill()
cons=(ci.rolling(40).max()/ci.rolling(40).min()-1)<=0.05
idx=np.flatnonzero(cons.values); keep=[];last=-99
for i in idx:
    if i-last>=20: keep.append(i); last=i
kd=A.index[keep]; kd=kd[kd>=pd.Timestamp('2008-01-01')]
allm=A.index[A.index>=pd.Timestamp('2008-01-01')][::20]
for lab,dd in (('F consolidation',kd),('F all (every 20d)',allm)):
    print(f"{lab:20s} n{len(dd)} mid-large {(M20-L20)[dd].mean():+.2f} (pos {((M20-L20)[dd]>0).mean()*100:.0f}%)  small-large {(S20-L20)[dd].mean():+.2f} (pos {((S20-L20)[dd]>0).mean()*100:.0f}%)")
dd_=ci/ci.rolling(120).max()-1; up=ci/ci.rolling(20).min()-1
reg=(dd_.shift(1)<=-0.10)&(up>=0.05)&(up.shift(1)<0.05)
ev=[];lastd=None
for d in reg[reg].index:
    if d<pd.Timestamp('2008-01-01'): continue
    if lastd is None or (d-lastd).days>60: ev.append(d); lastd=d
out=[]
for d in ev:
    i=A.index.get_loc(d)
    for w0,w1 in ((0,20),(20,60),(60,120)):
        if i+w1>=len(A): continue
        fr=(A.iloc[i+w1]/A.iloc[i+w0]-1)*100
        rr=rk.iloc[i]
        out.append(dict(d=d,win=f'{w0}-{w1}',large=fr[(rr<=100)].mean(),mid=fr[(rr>100)&(rr<=250)].mean(),small=fr[(rr>250)&(rr<=500)].mean()))
G=pd.DataFrame(out); G['lead']=G[['large','mid','small']].idxmax(axis=1)
print('G events',len(ev)); print(G.groupby('win')[['large','mid','small']].mean().round(2)); print(G.groupby('win').lead.value_counts().unstack(fill_value=0))
print('B era: Mar-Jun vs Jul-Feb avg monthly')
for a,b in ((2007,2013),(2014,2020),(2021,2026)):
    x=mo[(mo.index.year>=a)&(mo.index.year<=b)]; xm=x.index.month
    print(a,b,round(x[np.isin(xm,[3,4,5,6])].mean(),2),round(x[~np.isin(xm,[3,4,5,6])].mean(),2))
