"""r203: test_queue 'Monthly 20EMA two-step exit (close<20EMA + next low break) vs simple close<20EMA exit'. u500 daily -> monthly (adj), 2004-2026.
Entry: monthly close crosses above 20-month EMA (fresh) -> buy at that month close (proxy). Exit A: first month close < EMA -> sell at that close.
Exit B: after close<EMA (alert month m), sell when a later month trades below alert-month low (fill at that low, or open if gap) ; cancel alert if a month closes back > EMA.
Turnover filter top (20d avg >= Rs 5 cr at entry). Cost 0.5% round trip. Excess vs EW monthly market over same months. Survivorship: today's names."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); from ni_common import load
P=load(); a=P['a']; h=P['h']; l=P['l']; o=P['o']; v=P['v']; c=P['c']
ME=a.resample('ME').last(); MH=h.resample('ME').max(); ML=l.resample('ME').min(); MO=o.resample('ME').first()
to=(c*v).rolling(20).mean().resample('ME').last()/1e7
ema=ME.ewm(span=20,adjust=False,min_periods=20).mean()
mret=ME.pct_change(fill_method=None).where(lambda x:x.abs()<1).mean(axis=1); mk=(1+mret.fillna(0)).cumprod()
rows=[]
for s in ME.columns:
    x=ME[s]; e=ema[s]; hi=MH[s]; lo=ML[s]; op=MO[s]
    ok=x.notna()&e.notna()
    idx=np.where(ok)[0]
    if len(idx)<30: continue
    X=x.values; E=e.values; LO=lo.values; OP=op.values; TO=to[s].values
    i=1
    while i<len(X):
        if not(np.isfinite(X[i]) and np.isfinite(E[i]) and np.isfinite(X[i-1]) and np.isfinite(E[i-1])): i+=1; continue
        if X[i]>E[i] and X[i-1]<=E[i-1] and np.nan_to_num(TO[i])>=5:
            ent=X[i]; res={}
            # A
            j=i+1
            while j<len(X) and np.isfinite(X[j]) and X[j]>=E[j]: j+=1
            jA=min(j,len(X)-1); res['A']=(X[jA]/ent-1,jA)
            # B
            j=i+1; alert=None; jB=None; px=None
            while j<len(X) and np.isfinite(X[j]):
                if alert is not None:
                    if LO[j]<LO[alert]: px=min(LO[alert],OP[j]) if np.isfinite(OP[j]) else LO[alert]; jB=j; break
                    if X[j]>E[j]: alert=None
                if alert is None and X[j]<E[j]: alert=j
                j+=1
            if jB is None: jB=min(j,len(X)-1); px=X[jB]
            res['B']=(px/ent-1,jB)
            for k,(r,jj) in res.items():
                m=mk.iloc[jj]/mk.iloc[i]-1
                rows.append(dict(sym=s,date=ME.index[i],exit=k,ret=r*100-0.5,ex=(r-m)*100-0.5,months=jj-i))
            i=max(res['A'][1],res['B'][1])+1
        else: i+=1
D=pd.DataFrame(rows); D['era']=pd.cut(D.date.dt.year,[2003,2012,2020,2027],labels=['2004-12','2013-20','2021-26'])
def st(g):
    w=g.ret[g.ret>0]; L=g.ret[g.ret<=0]
    return pd.Series(dict(n=len(g),avg=g.ret.mean(),median=g.ret.median(),win=(g.ret>0).mean()*100,ratio=w.mean()/-L.mean(),excess=g.ex.mean(),months=g.months.mean(),per_month_ex=(g.ex/g.months.clip(lower=1)).mean()))
pd.set_option('display.width',200)
print(D.groupby(['exit','era'],observed=True).apply(st).round(2).to_string())
print(D.groupby('exit').apply(st).round(2).to_string())
W=D.pivot_table(index=['sym','date'],columns='exit',values='ex'); print('B better than A share',(W.B>W.A).mean().round(3),'mean diff',(W.B-W.A).mean().round(2))
D.to_csv('/home/claude/market-data/study/research/r203_monthly_ema_exit/r203_trades.csv',index=False)
