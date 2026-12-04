# ROBOT  r172: (A) Nifty Bollinger alert-candle system AI-43FC29/426B45/8FDA47/490DAC/912D59
#             (B) gap-up + opening high not broken by 9:30 -> short reversal AI-241200
#             (C) monthly FII net very high -> Nifty same/next month AI-8ED833
import pandas as pd, numpy as np, gzip, os
R='/home/claude/market-data/' if os.path.exists('/home/claude/market-data') else ''
np.random.seed(7)
d=pd.read_csv(R+'data/NIFTY.csv',parse_dates=['date']).dropna(subset=['close'])
d=d[d.close>0].reset_index(drop=True)
d['ma']=d.close.rolling(20).mean(); sd=d.close.rolling(20).std(ddof=0)
d['up']=d.ma+2*sd; d['lo']=d.ma-2*sd
COST=0.10  # % round trip index futures approx
def sim(i,side):
    # entry next open after alert day i; SL=alert extreme; target opposite band; exit if re-touch entry band
    if i+1>=len(d): return None
    e=d.open[i+1]; sl=d.low[i] if side==1 else d.high[i]
    if side==1 and e<=sl or side==-1 and e>=sl: return None
    for j in range(i+1,min(i+60,len(d))):
        r=d.iloc[j]
        if side==1:
            if r.low<=sl: return (sl/e-1)*100-COST, j-i, 0
            if r.high>=r.up: return (max(r.up,r.open)/e-1)*100-COST, j-i, 1
            if j>i+1 and r.low<=r.lo: return (r.close/e-1)*100-COST, j-i, 0
        else:
            if r.high>=sl: return (e/sl-1)*100-COST, j-i, 0
            if r.low<=r.lo: return (e/min(r.lo,r.open)-1)*100-COST, j-i, 1
            if j>i+1 and r.high>=r.up: return (e/r.close-1)*100-COST, j-i, 0
    r=d.iloc[min(i+59,len(d)-1)]; return ((r.close/e-1)*side)*100-COST,59,0
rows=[]
for i in range(21,len(d)-1):
    r=d.iloc[i]
    if r.low<=r.lo and r.close>r.lo: rows.append((i,1))
    if r.high>=r.up and r.close<r.up: rows.append((i,-1))
def summ(lst,name):
    res=[(d.date[i],s,)+sim(i,s) for i,s in lst if sim(i,s)]
    t=pd.DataFrame(res,columns=['date','side','ret','days','tgt'])
    out=[]
    for lab,m in [('all',t.date>'1900'),('2008-14',t.date<'2015'),('2015-20',(t.date>='2015')&(t.date<'2021')),('2021-26',t.date>='2021'),('last6m',t.date>=t.date.max()-pd.Timedelta(days=182))]:
        for s in (1,-1):
            x=t[m&(t.side==s)]
            if len(x): out.append(f"{name} {lab} {'long' if s==1 else 'short'} n{len(x)} avg {x.ret.mean():+.2f}% win {(x.ret>0).mean()*100:.0f}% tgt {x.tgt.mean()*100:.0f}% avgW {x.ret[x.ret>0].mean():+.2f} avgL {x.ret[x.ret<=0].mean():+.2f} days {x.days.mean():.1f}")
    return out,t
A,ta=summ(rows,'BB-alert')
# placebo: random days with same side count, same rules (alert extreme = that day)
pl=[]
for k in range(5):
    idx=np.random.choice(range(21,len(d)-1),len(rows),replace=False)
    sides=[s for _,s in rows]; np.random.shuffle(sides)
    pl.append(summ(list(zip(idx,sides)),'placebo')[1])
P=pd.concat(pl)
A.append(f"placebo(5x random days) long avg {P[P.side==1].ret.mean():+.2f} win {(P[P.side==1].ret>0).mean()*100:.0f}% | short avg {P[P.side==-1].ret.mean():+.2f} win {(P[P.side==-1].ret>0).mean()*100:.0f}%")
# B gap reversal
m=pd.read_csv(R+'data/intraday_long/nifty-50-minute-data__NIFTY 50_minute.csv.gz',parse_dates=['date'])
m['day']=m.date.dt.date; m['t']=m.date.dt.strftime('%H:%M')
pc=d.set_index(d.date.dt.date).close.shift(1)
B=[]
for day,g in m.groupby('day'):
    if day not in pc.index or pd.isna(pc[day]): continue
    g=g.set_index('t')
    if '09:15' not in g.index or '09:30' not in g.index or '15:15' not in g.index: continue
    o=g.loc['09:15','open']; gap=(o/pc[day]-1)*100
    first=g.loc['09:15':'09:19']; rest=g.loc['09:20':'09:29']
    brk=rest.high.max()>first.high.max()
    e=g.loc['09:30','open']; hi=g.loc['09:15':'09:29','high'].max()
    after=g.loc['09:30':'15:15']; hit=after.high>=hi
    if hit.any(): ret=(e/hi-1)*100
    else: ret=(e/g.loc['15:15','close']-1)*100
    B.append((pd.Timestamp(day),gap,brk,ret-0.05))
b=pd.DataFrame(B,columns=['date','gap','brk','ret'])
Bo=[]
for gthr in (0.3,0.5,0.8):
    for lab,mm in [('all',b.date>'1900'),('2015-20',b.date<'2021'),('2021-26',b.date>='2021'),('last6m',b.date>=b.date.max()-pd.Timedelta(days=182))]:
        x=b[mm&(b.gap>=gthr)]
        s=x[~x.brk]; c=x[x.brk]
        Bo.append(f"gap>={gthr} {lab}: signal(no break) short n{len(s)} avg {s.ret.mean():+.3f}% win {(s.ret>0).mean()*100:.0f}% | control(broke) short n{len(c)} avg {c.ret.mean():+.3f}% win {(c.ret>0).mean()*100:.0f}%")
# C FII monthly
f=pd.read_csv(R+'data/fii/fii_monthly_tapetide.csv'); f['month']=pd.PeriodIndex(f.month,freq='M')
mc=d.set_index('date').close.resample('ME').last(); mr=(mc.pct_change()*100); mr.index=mr.index.to_period('M')
f['same']=f.month.map(mr); f['next']=f.month.map(mr.shift(-1)); f['n3']=f.month.map((mc.shift(-3)/mc-1).mul(100).set_axis(mr.index))
C=[]
q=f.fii_net_cr.quantile([.1,.9])
for lab,mm in [('top10% FII',f.fii_net_cr>=q[.9]),('bottom10%',f.fii_net_cr<=q[.1]),('all',f.fii_net_cr>-1e12),('>=40k cr',f.fii_net_cr>=40000)]:
    x=f[mm]; C.append(f"{lab} n{len(x)} same-month {x.same.mean():+.2f} next1m {x.next.mean():+.2f} (up {(x.next>0).mean()*100:.0f}%) next3m {x.n3.mean():+.2f}")
C.append(f"corr(FII, same month)={f.fii_net_cr.corr(f.same):.2f} corr(FII,next month)={f.fii_net_cr.corr(f.next):.2f}; >=1 lakh cr months: {list(f[f.fii_net_cr>=100000].month.astype(str))}")
print('\n'.join(['== A Bollinger alert ==']+A+['== B gap-up no-break short ==']+Bo+['== C FII monthly ==']+C))
# D: AI-EFA765 Nifty 5-min close above previous-day high -> long, SL day low so far, exit 15:15; control = random 5-min bar long same rules
m5=m.set_index('date').resample('5min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna().reset_index()
m5['day']=m5.date.dt.date; m5['t']=m5.date.dt.strftime('%H:%M')
pdh=d.set_index(d.date.dt.date).high.shift(1)
D=[];Dc=[]
for day,g in m5.groupby('day'):
    if day not in pdh.index or pd.isna(pdh[day]): continue
    g=g.reset_index(drop=True); ex=g[g.t<='15:15']
    if len(ex)<60 or g.open[0]>=pdh[day]: continue  # only days opening below PDH
    def trade(k):
        e=ex.close[k]; sl=ex.low[:k+1].min()
        for j in range(k+1,len(ex)):
            if ex.low[j]<=sl: return (sl/e-1)*100-0.05
        return (ex.close.iloc[-1]/e-1)*100-0.05
    br=ex.index[(ex.close>pdh[day])&(ex.t<'14:30')]
    if len(br): D.append((pd.Timestamp(day),trade(br[0])))
    k=np.random.randint(1,len(ex[ex.t<'14:30'])); Dc.append((pd.Timestamp(day),trade(k)))
for nm,L in (('PDH-break long',D),('random-bar long',Dc)):
    x=pd.DataFrame(L,columns=['date','ret'])
    for lab,mm in [('all',x.date>'1900'),('2015-20',x.date<'2021'),('2021-26',x.date>='2021')]:
        y=x[mm]; print(f"D {nm} {lab} n{len(y)} avg {y.ret.mean():+.3f}% win {(y.ret>0).mean()*100:.0f}%")
