"""r546 (31 Dec 2026 source run) — AI-190CA4 (ET Markets 'RSI Trending Up' scan): Nifty500 share ka RSI14 kal <50, aaj >=50 AUR din ka gain >3% -> momentum kharid.
NIYAM PEHLE LIKHA: survfree sab-NSE panel, universe = 60d median turnover rank 1-500 (Nifty500 jaisa), ETF bahar. Kharid aaj ke close par, 5/10/20 din,
 excess = share − universe EW, kharch 0.25%. Ek share 20 din me ek hi baar. Control: (A) +3% din par RSI pehle se >=50 / ab bhi <50, (B) RSI 50 cross bina 3%.
 PASS: 20d excess − 0.25 >= +0.5% AUR tareekh-clustered t>=3 (DEV 2005..2024-06) AUR dono control se behtar AUR HOLD (2024-07+) same disha. Tab portfolio jaanch."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
HO=pd.Timestamp('2024-07-01');R,TV,ON=SP.load();R=R[R.index>='2003-01-01'];TV=TV.reindex(R.index);ON=ON.reindex(R.index)
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX'))];R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
Rc=R.clip(-.95,1)
I=(1+Rc.fillna(0)).cumprod().where(ON)
rk=TV.rolling(60,min_periods=20).median().rank(axis=1,ascending=False);U=ON&(rk<=500)&(ON.cumsum()>=60)
d=I.diff();up=d.clip(lower=0);dn=(-d).clip(lower=0)
au=up.ewm(alpha=1/14,min_periods=14).mean();ad=dn.ewm(alpha=1/14,min_periods=14).mean();RSI=100-100/(1+au/ad)
cross=(RSI.shift(1)<50)&(RSI>=50);big=Rc>.03
def thin(ev,k=20):
    v=ev.values.copy();last=np.full(v.shape[1],-999)
    for t in range(v.shape[0]):
        m=v[t]&(t-last<k);v[t]=v[t]&~m;last[v[t]]=t
    return pd.DataFrame(v,index=ev.index,columns=ev.columns)
G={'SIGNAL cross+3%':thin(cross&big&U),'A: 3% bina cross':thin(big&~cross&U),'B: cross bina 3%':thin(cross&~big&U)}
If=I.ffill(limit=5)
F={h:(If.shift(-h)/If-1).clip(-.95,5) for h in (5,10,20)};EW={h:F[h].where(U).mean(axis=1) for h in F}
A0=pd.Timestamp('2005-01-01');E=pd.Timestamp('2026-12-31');res={}
for nm,ev in G.items():
    for h in (5,10,20):
        x=F[h].sub(EW[h],axis=0).where(ev);dt=x.mean(axis=1)
        for per,a,z in (('DEV',A0,HO),('HOLD',HO,E)):
            s=x[(x.index>=a)&(x.index<z)].stack().dropna();w=dt[(dt.index>=a)&(dt.index<z)].dropna();raw=F[h].where(ev)[(x.index>=a)&(x.index<z)].stack().dropna()
            ws=w.iloc[::h]
            print(f'{nm:18s} h{h:2d} {per}: n{len(s):6d} excess {100*s.mean():+.2f}% (net {100*s.mean()-.25:+.2f}) med {100*s.median():+.2f} jeet {100*(s>0).mean():.0f}% raw {100*raw.mean():+.2f} | t(din) {w.mean()/w.std()*len(w)**.5:.1f} t(non-ovl) {ws.mean()/ws.std()*len(ws)**.5:.1f}',flush=True)
        res[(nm,h)]=dt
x=F[20].sub(EW[20],axis=0).where(G['SIGNAL cross+3%']).mean(axis=1).dropna()
print('daur h20 SIGNAL:',{f'{a}-{b}':round(100*x[(x.index>=a)&(x.index<b)].mean(),2) for a,b in (('2005','2011'),('2011','2017'),('2017','2024-07'),('2024-07','2025-07'),('2025-07','2027'))})
for m in (2,4,6):
    a=pd.Timestamp('2026-12-31')-pd.DateOffset(months=m)-pd.Timedelta(days=30);print(f'last {m}m (20d poore hue) excess',round(100*x[x.index>=a].mean(),2),'n',int((x.index>=a).sum()))
# portfolio: har signal 20 din, barabar paisa har khule saude me (max 1/20 ek din ka), kharch 0.25 round trip
ev=G['SIGNAL cross+3%'];Rn=Rc.fillna(0)
hold=sum(ev.shift(k).fillna(False).astype(float) for k in range(1,21))
cnt=hold.sum(axis=1);pr=(hold*Rn).sum(axis=1)/cnt.replace(0,np.nan)
new=ev.sum(axis=1)/cnt.replace(0,np.nan);pr=(pr-new.fillna(0)*0.0025*0.05).fillna(0)  # approx: daily churn ~1/20
ewu=Rn.where(U.shift(1).fillna(False)).mean(axis=1).fillna(0)
for per,a,z in (('DEV',A0,HO),('HOLD',HO,E)):
    for nm,s in (('SIGNAL port',pr),('universe EW',ewu)):
        q=s[(s.index>=a)&(s.index<z)];eq=(1+q).cumprod();yrs=len(q)/248
        cg=eq.iloc[-1]**(1/yrs)-1;dd=(eq/eq.cummax()-1).min();yr=(1+q).groupby(q.index.year).prod()-1
        print(f'{per} {nm:12s}: CAGR {100*cg:.1f}% maxDD {100*dd:.0f}% worst yr {100*yr.min():.0f}% sharpe {q.mean()/q.std()*248**.5:.2f} avg_khule {cnt[(cnt.index>=a)&(cnt.index<z)].mean():.0f}')
sys.path.insert(0,RT+'/scripts');import fail_why_lib as fw
y=F[20].sub(EW[20],axis=0).where(ev).stack().dropna().reset_index();y.columns=['entry_date','s','ret'];y=y[y.entry_date<HO];y['ret']*=100
y=y.groupby('entry_date',as_index=False).agg(ret=('ret','mean'));y['exit_date']=y.entry_date+pd.Timedelta(days=28)
print(fw.check(y,'r546 RSI50+3% 20d DEV')['text'])
