"""r547 (31 Dec 2026 source run) — AI-75526B (Dhan): Nifty 15-min RSI bullish divergence (price lower low, RSI higher low) -> intraday long.
NIYAM PEHLE LIKHA: 15-min bar (9:15 se), RSI14 Wilder lagataar. Pivot low p = low < 2 bar pehle aur 2 baad ka low (pakka bar p+2 par). Pichhla pivot q 4-30 bar pehle (usi din ya pichhle din).
 Divergence: low_p < low_q AUR RSI_p > RSI_q. Entry p+2 ke close par (sirf 14:30 tak), stop low_p, exit 15:15 close. Kharch 0.03% (futures). Control: lower low + RSI bhi lower (bina div).
 DEV 2015..2024-06, HOLD 2024-07+. PASS: DEV net/saude >0 t>=3, control se behtar, HOLD same disha."""
import numpy as np,pandas as pd,os
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
a=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'}).set_index('time').sort_index()
a=a.between_time('09:15','15:29')
b=a.groupby(a.index.date).apply(lambda d:d.resample('15min',origin=d.index[0].normalize()+pd.Timedelta('9h15m')).agg({'open':'first','high':'max','low':'min','close':'last'})).dropna()
b.index=b.index.droplevel(0);b['day']=b.index.date
c=b.close;d=c.diff();au=d.clip(lower=0).ewm(alpha=1/14,min_periods=14).mean();ad=(-d).clip(lower=0).ewm(alpha=1/14,min_periods=14).mean();b['rsi']=100-100/(1+au/ad)
L=b.low.values;rs=b.rsi.values;n=len(b);piv=np.zeros(n,bool)
for i in range(2,n-2): piv[i]=L[i]<L[i-1] and L[i]<L[i-2] and L[i]<L[i+1] and L[i]<L[i+2]
days=pd.Series(b.day.values);dayidx=pd.factorize(days)[0]
tm=b.index.time;close=b.close.values;HI=b.high.values;LO=b.low.values
trades=[]
pv=np.flatnonzero(piv)
for k,p in enumerate(pv):
    e=p+2
    if e>=n or dayidx[e]!=dayidx[p] or tm[e]>pd.Timestamp('14:30').time(): continue
    prev=[q for q in pv[max(0,k-10):k] if 4<=p-q<=30 and dayidx[p]-dayidx[q]<=1]
    if not prev: continue
    q=prev[-1]
    if not L[p]<L[q]: continue
    div=rs[p]>rs[q]
    en=close[e];st=L[p];ex=None
    j=e+1
    while j<n and dayidx[j]==dayidx[e]:
        if LO[j]<=st: ex=st;break
        last=j;j+=1
    if ex is None: ex=close[j-1] if j-1>e else en
    trades.append(dict(time=b.index[e],div=div,ret=(ex/en-1)*100-0.03,risk=(en-st)/en*100))
T=pd.DataFrame(trades);T['yr']=T.time.dt.year;HO=pd.Timestamp('2024-07-01')
for per,m in (('DEV',T.time<HO),('HOLD',T.time>=HO)):
    for dv in (True,False):
        x=T[m&(T['div']==dv)]
        print(f'{per} {"DIV" if dv else "control(bina div)"}: n{len(x)} net/saude {x.ret.mean():+.3f}% t {x.ret.mean()/x.ret.std()*len(x)**.5:.1f} jeet {100*(x.ret>0).mean():.0f}% avg jeet {x.ret[x.ret>0].mean():.2f} avg haar {x.ret[x.ret<=0].mean():.2f} saal-jod {x.groupby("yr").ret.sum().mean():+.1f}%/saal')
x=T[T['div']];print('saal (DIV net% jod):',x.groupby('yr').ret.sum().round(1).to_dict())
for mo in (2,4,6):
    y=x[x.time>=pd.Timestamp('2026-12-31')-pd.DateOffset(months=mo)];print(f'last {mo}m DIV n{len(y)} net {y.ret.mean():+.3f}')
print('data aakhri',b.index.max())
