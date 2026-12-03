# r165 (i207, 3 Dec 2026): "India sector decoupling" — US sector ETF rose >=+1% the night before,
# but the Indian sector (EW, u1000 stocks of that industry) fell >=1.5% vs all stocks that day.
# Trigger: 2 Dec 2026 Nifty IT -2.5% while global AI/tech rebounded.
# RULE (written before results):
#   signal day t: US_ETF(t-1 US close) >= +1.0%  AND  sector_excess(t) <= -1.5%   -> "DOWN-decouple"
#   mirror:       US_ETF(t-1) <= -1.0%  AND  sector_excess(t) >= +1.5%             -> "UP-decouple"
#   outcome: sector excess (vs EW all) from close t to t+1/5/20/60; first event per 20 trading days (non-overlap)
#   controls: (a) same sector-excess move WITHOUT the US condition, (b) random days (5000 bootstrap draws)
#   eras 2003-12 / 2013-20 / 2021-26 ; stock level: each stock of the sector, entry close t, 20d, T +6% / SL -3%, cost 0.25%
# Survivorship: today's u1000 list + today's industry tags (caveat).
import pandas as pd, numpy as np, glob, os, json
U='/home/claude/u500/u1000/daily'; G='/home/claude/market-data/data/global'
OUT=os.path.dirname(os.path.abspath(__file__))
lst=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol')
liq=pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.str[0]
A={};H={};L={}
for f in glob.glob(U+'/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if liq.get(s,'A')=='D': continue
    d=pd.read_csv(f,usecols=['date','high','low','close','adj'],index_col='date',parse_dates=True)
    d=d[~d.index.duplicated()]; d=d[d.index>='2002-01-01']
    if len(d)<300: continue
    f_=(d.adj/d.close).where(d.adj>0)
    A[s]=d.adj.where(d.adj>0); H[s]=d.high*f_; L[s]=d.low*f_
A=pd.DataFrame(A).sort_index(); H=pd.DataFrame(H).reindex(A.index); L=pd.DataFrame(L).reindex(A.index)
R=A.pct_change(fill_method=None); R=R.where(R.abs()<0.4)
EW=R.mean(axis=1)
def g(n):
    d=pd.read_csv(f'{G}/{n}.csv',index_col='date',parse_dates=True); c=d['adj'] if 'adj' in d and (d['adj']>0).all() else d.close
    return c[~c.index.duplicated()].sort_index()
PAIRS={'Information Technology':'ETF_US_TECH','Healthcare':'ETF_US_HEALTH','Metals & Mining':'ETF_US_METALS',
       'Oil Gas & Consumable Fuels':'ETF_US_ENERGY','Financial Services':'ETF_US_FIN','Automobile and Auto Components':'ETF_US_AUTO_EV'}
def us_prev(n):
    s=g(n).pct_change()
    # for each Indian date t: last US return strictly before t, within 4 days
    idx=A.index; pos=s.index.searchsorted(idx)-1
    v=pd.Series(np.where(pos>=0,s.values[np.clip(pos,0,None)],np.nan),index=idx)
    gap=pd.Series(idx-s.index[np.clip(pos,0,None)],index=idx).dt.days
    return v.where(gap<=4)
def fwd(x,k): return (1+x).rolling(k).apply(np.prod,raw=True).shift(-k)-1
def era(ix): y=ix.year; return np.where(y<=2012,'2003-12',np.where(y<=2020,'2013-20','2021-26'))
def thin(ix,gap=20):
    out=[];last=None;pos={d:i for i,d in enumerate(A.index)}
    for d in ix:
        if last is None or pos[d]-pos[last]>=gap: out.append(d); last=d
    return pd.DatetimeIndex(out)
rng=np.random.default_rng(7); res={}; rows=[]
nifty=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',index_col='date',parse_dates=True).close
nifty=nifty[~nifty.index.duplicated()].sort_index().reindex(A.index).ffill()
vix=pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv',index_col='date',parse_dates=True).close
vix=vix[~vix.index.duplicated()].sort_index().reindex(A.index).ffill()
inr=g('FX_USDINR').reindex(A.index).ffill()
for sec,etf in PAIRS.items():
    mem=[s for s in lst.index[lst.industry==sec] if s in R.columns]
    S=R[mem].mean(axis=1); n_ok=R[mem].notna().sum(axis=1)
    X=(S-EW).where(n_ok>=5)
    u=us_prev(etf)
    F={k:fwd(X.fillna(0),k).where(X.notna()) for k in (1,5,20,60)}
    ok=X.index[(X.index>='2003-01-01')&F[20].notna()]
    lvl=(1+X.fillna(0)).cumprod(); trend=lvl/lvl.rolling(200).mean()-1
    for name,cond in (('DOWN',(u>=0.01)&(X<=-0.015)),('UP',(u<=-0.01)&(X>=0.015)),
                      ('DOWN_noUS',(X<=-0.015)),('UP_noUS',(X>=0.015))):
        ev=thin(ok[cond.reindex(ok).fillna(False).values])
        if len(ev)<5: res[(sec,name)]={'n':len(ev)}; continue
        r={'n':len(ev)}
        for k in (1,5,20,60):
            v=F[k].reindex(ev).dropna(); base=F[k].reindex(ok).dropna().values
            bs=np.array([rng.choice(base,len(v)).mean() for _ in range(3000)])
            r[f'm{k}']=round(v.mean()*100,2); r[f'hit{k}']=round((v>0).mean()*100,0)
            r[f'p{k}']=round(((bs>=v.mean()).mean() if v.mean()>base.mean() else (bs<=v.mean()).mean()),3)
        v=F[20].reindex(ev).dropna(); e=pd.Series(era(v.index),index=v.index)
        r['era20']={k:round(v[e==k].mean()*100,2) for k in ('2003-12','2013-20','2021-26')}
        r['era_n']={k:int((e==k).sum()) for k in ('2003-12','2013-20','2021-26')}
        res[(sec,name)]=r
        if name in ('DOWN','UP'):
            for d in ev:
                rows.append(dict(sector=sec,type=name,date=d.date(),us=round(u[d]*100,2),sec_x=round(X[d]*100,2),
                    f5=round(F[5][d]*100,2) if pd.notna(F[5][d]) else None,f20=round(F[20][d]*100,2) if pd.notna(F[20][d]) else None,
                    f60=round(F[60][d]*100,2) if pd.notna(F[60][d]) else None,
                    sec_trend200=round(trend[d]*100,1),nifty20=round((nifty[d]/nifty.shift(20)[d]-1)*100,1),
                    vix=round(vix[d],1) if pd.notna(vix[d]) else None,inr20=round((inr[d]/inr.shift(20)[d]-1)*100,2),
                    us20=round((g(etf).reindex(A.index).ffill()[d]/g(etf).reindex(A.index).ffill().shift(20)[d]-1)*100,1)))
E2=pd.DataFrame(rows); E2.to_csv(f'{OUT}/events.csv',index=False)
out=pd.DataFrame(res).T; print(out.to_string())
# stock-level trade, DOWN-decouple, all sectors pooled and IT alone: buy each member stock at close t that itself fell >=1.5% vs EW
tr=[]
for sec,etf in PAIRS.items():
    mem=[s for s in lst.index[lst.industry==sec] if s in R.columns]; u=us_prev(etf)
    S=R[mem].mean(axis=1); X=(S-EW).where(R[mem].notna().sum(axis=1)>=5)
    ok=X.index[(X.index>='2003-01-01')&(X.index<=A.index[-25])]
    ev=thin(ok[((u>=0.01)&(X<=-0.015)).reindex(ok).fillna(False).values])
    ix={d:i for i,d in enumerate(A.index)}
    for d in ev:
        i=ix[d]
        for s in mem:
            if pd.isna(A[s].iloc[i]) or pd.isna(R[s].iloc[i]) or R[s].iloc[i]-EW.iloc[i]>-0.015: continue
            e=A[s].iloc[i]; T=e*1.06; SL=e*0.97; res_=None
            for j in range(i+1,min(i+21,len(A))):
                hi,lo=H[s].iloc[j],L[s].iloc[j]
                if pd.isna(lo): continue
                if lo<=SL: res_=-0.03; break
                if hi>=T: res_=0.06; break
            if res_ is None:
                last=A[s].iloc[i+1:i+21].dropna()
                if not len(last): continue
                res_=last.iloc[-1]/e-1
            ew20=(1+EW.iloc[i+1:i+21]).prod()-1
            tr.append(dict(sector=sec,date=d.date(),sym=s,ret=res_-0.0025,ew20=ew20,era=era(pd.DatetimeIndex([d]))[0]))
T_=pd.DataFrame(tr); T_.to_csv(f'{OUT}/trades.csv',index=False)
def summ(t):
    w=t.ret[t.ret>0];l=t.ret[t.ret<=0]
    return dict(n=len(t),days=t.date.nunique(),tgt=round((t.ret>=0.0575).mean()*100,1),win=round((t.ret>0).mean()*100,1),
                avg=round(t.ret.mean()*100,2),aw=round(w.mean()*100,2),al=round(l.mean()*100,2),
                ratio=round(-w.mean()/l.mean(),2) if len(l) else None,ew20=round(t.ew20.mean()*100,2))
print('\nSTOCK TRADES (T+6/SL-3, 20d, cost .25)')
print('ALL',summ(T_))
for k,v in T_.groupby('sector'): print(k[:20],summ(v))
for k,v in T_.groupby('era'): print(k,summ(v))
json.dump({f'{a}|{b}':v for (a,b),v in res.items()},open(f'{OUT}/summary.json','w'),default=str,indent=1)
