"""r199: EQ_FOCUS exit variants (23 focus stocks, paper/focus_rules.csv; MA rule fit on 2021-Oct23). u500 daily adj OHLC 2004-2026.
Signal: dist=close/MA-1 crosses below thr (fresh) -> buy next open; one position per stock. Cost 0.25%.
Eras: pre-2021 (backward OOS), 2021-Oct23 (fit = in-sample), Nov23-2026 (forward OOS)."""
import os,sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); sys.path.insert(0,'/home/claude/market-data/paper')
from ni_common import load
P=load()
def _wma(p,n):
    w=np.arange(1,n+1); return pd.Series(p).rolling(n).apply(lambda x:(x*w).sum()/w.sum(),raw=True).to_numpy()
def ma_any(T,p,n):
    if T=='SMA': return pd.Series(p).rolling(n).mean().to_numpy()
    if T=='EMA': e=pd.Series(p).ewm(span=n,adjust=False).mean().to_numpy(copy=True); e[:n]=np.nan; return e
    if T=='WMA': return _wma(p,n)
    h=_wma(2*np.nan_to_num(_wma(p,max(n//2,1)),nan=p[0])-np.nan_to_num(_wma(p,n),nan=p[0]),max(int(round(np.sqrt(n))),1)).copy(); h[:n]=np.nan; return h
FR=pd.read_csv('/home/claude/market-data/paper/focus_rules.csv').set_index('symbol')
COST=0.25
V={'base (3ATR stop, close>=MA, 60d)':dict(),'no stop':dict(atr=None),'2 ATR':dict(atr=2),'4 ATR':dict(atr=4),
   'exit MA+3%':dict(mab=0.03),'exit MA+6%':dict(mab=0.06),'MA hit then trail 2ATR':dict(trail=2),
   'target +5% (no MA)':dict(tgt=0.05,ma=False),'target +8% (no MA)':dict(tgt=0.08,ma=False),'target +12% (no MA)':dict(tgt=0.12,ma=False),
   'time 20d (MA exit too)':dict(maxd=20),'time 120d':dict(maxd=120),'half at MA, rest trail 2ATR':dict(half=True,trail=2)}
rows=[]
for s,r in FR.iterrows():
    if s not in P['a'].columns: print('missing',s); continue
    a=P['a'][s].dropna(); o=P['o'][s].reindex(a.index); h=P['h'][s].reindex(a.index); l=P['l'][s].reindex(a.index)
    ma=ma_any(r['type'],a.values,int(r['L'])); dist=a.values/ma-1
    tr=pd.concat([h-l,(h-a.shift()).abs(),(l-a.shift()).abs()],axis=1).max(axis=1); atr=tr.rolling(14).mean().values
    sig=np.where((dist[1:]<=r['thr'])&(dist[:-1]>r['thr']))[0]+1
    for name,kw in V.items():
        busy=-1
        for i in sig:
            if i<=busy or i+1>=len(a) or np.isnan(atr[i]) or np.isnan(ma[i]): continue
            e=o.iloc[i+1]; k=kw.get('atr',3); stop=a.iloc[i]-k*atr[i] if k else -1e18
            maxd=kw.get('maxd',60); pos=1.0; got=0.0; trailing=False; hi=e; ex=None
            for j in range(i+1,min(i+1+maxd,len(a))):
                if l.iloc[j]<=stop: px=min(stop,o.iloc[j]) if j>i+1 else stop; got+=pos*(px/e-1); ex=j; break
                c=a.iloc[j]; hi=max(hi,h.iloc[j])
                if kw.get('tgt') and h.iloc[j]>=e*(1+kw['tgt']): got+=pos*kw['tgt']; ex=j; break
                if kw.get('ma',True) and not trailing and c>=ma[j]*(1+kw.get('mab',0)):
                    if kw.get('trail'):
                        if kw.get('half'): got+=0.5*(c/e-1); pos=0.5
                        trailing=True; stop=max(stop,c-kw['trail']*atr[j])
                    else: got+=pos*(c/e-1); ex=j; break
                if trailing: stop=max(stop,hi-kw['trail']*atr[j])
            if ex is None: j=min(i+maxd,len(a)-1); got+=pos*(a.iloc[j]/e-1); ex=j
            rows.append(dict(sym=s,variant=name,date=a.index[i],ret=got*100-COST,days=ex-i)); busy=ex
D=pd.DataFrame(rows)
D['era']=np.where(D.date<'2021-01-01','pre-2021 (OOS)',np.where(D.date<'2023-11-01','2021-Oct23 (fit)','Nov23-26 (OOS)'))
def st(x):
    w=x[x>0];L=x[x<=0]; return pd.Series(dict(n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-L.mean() if len(L) else np.nan))
S=D.groupby(['variant','era'])['ret'].apply(st).unstack().round(2)
pd.set_option('display.width',220); print(S.unstack('era').to_string())
print(D.groupby(['variant','era']).days.mean().round(1).unstack().to_string())
dd=os.path.dirname(os.path.abspath(__file__)); S.to_csv(f'{dd}/r199_variants.csv'); D.to_csv(f'{dd}/r199_trades.csv',index=False)
