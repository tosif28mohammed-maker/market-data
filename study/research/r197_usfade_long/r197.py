"""r197: IDX_USFADE long history (Tosif 9 Dec: live +83k, replay 90 sauda sirf +5k, DD -72k). Same rule as paper/engine.py:
S&P daily move in top/bottom 10% of 2013-20 (ex-crisis) -> next Indian session: trade index OPPOSITE to US move at open, exit close, stop 1% against.
Daily OHLC exact for stop-or-close. Index points as futures proxy (no basis/roll). Cost Rs100/lot -> in %: ~0.01%. Variants: stop 0.5/1/1.5/2/none, 'with US' direction (control)."""
import os,numpy as np,pandas as pd
R='/home/claude/market-data'
us=pd.read_csv(f'{R}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
mv=us.pct_change(); base=mv[(mv.index>='2013-01-01')&(mv.index<='2020-12-31')&~((mv.index>='2020-02-15')&(mv.index<='2020-06-30'))].dropna()
lo,hi=base.quantile(0.1),base.quantile(0.9); print('thresholds',round(lo*100,2),round(hi*100,2))
out=[];allt=[]
for sym,lot in (('NIFTY',65),('BANKNIFTY',30)):
    d=pd.read_csv(f'{R}/data/{sym}.csv',parse_dates=['date']).dropna(subset=['open','close']).drop_duplicates('date').set_index('date').sort_index()
    d=d[(d.open>0)]; d['pc']=d.close.shift(1)
    bad=(d.open==d.pc)|(d.open==d.close)&(d.high==d.low)
    print(sym,'open==prevclose share by year', (d.open==d.pc).groupby(d.index.year).mean().round(2).to_dict())
    for day in d.index[1:]:
        p=mv[mv.index<day]
        if not len(p) or (day-p.index[-1]).days>4: continue
        m=p.iloc[-1]; side=-1 if m>=hi else (1 if m<=lo else 0)
        if not side or bad.loc[day]: continue
        o,h,l,c,pc=d.loc[day,['open','high','low','close','pc']]
        rec=dict(sym=sym,date=day,us=m*100,side=side,gap=(o/pc-1)*100*side*-1,oc=(c/o-1)*100*side,mfe=((h/o-1) if side==1 else (1-l/o))*100,mae=((1-l/o) if side==1 else (h/o-1))*100)
        for s in (0.005,0.01,0.015,0.02,None):
            if s is None: r=rec['oc']
            else: r=-s*100 if rec['mae']>=s*100 else rec['oc']
            rec[f's{s}']=r-0.01
        allt.append(rec)
T=pd.DataFrame(allt); T['yr']=T.date.dt.year
T['era']=pd.cut(T.yr,[2000,2012,2020,2024,2027],labels=['2007-12','2013-20','2021-24','2025-26'])
def st(x):
    w=x[x>0];l=x[x<=0]; return pd.Series(dict(n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),t=x.mean()/x.std()*np.sqrt(len(x))))
pd.set_option('display.width',200)
for sym in ('NIFTY','BANKNIFTY'):
    X=T[T.sym==sym]
    for s in ('s0.005','s0.01','s0.015','s0.02','sNone'):
        g=X.groupby('era',observed=True)[s].apply(st).unstack().round(2); g['stop']=s; g['sym']=sym; out.append(g.reset_index())
O=pd.concat(out); print(O.to_string(index=False))
print('gap (index opens same way as US? + = yes):',T.groupby(['sym','era'],observed=True).gap.mean().round(2).to_dict())
print(T[T.sym=='BANKNIFTY'].groupby('yr')[['s0.01','sNone']].agg(['mean','count']).round(2).T.to_string())
# side split
print(T.groupby(['sym','side','era'],observed=True)['s0.01'].mean().round(2).unstack().to_string())
# US move size
T['usb']=pd.cut(T.us.abs(),[0,1.5,2.5,10])
print(T.groupby(['sym','usb','era'],observed=True)['s0.01'].mean().round(2).unstack().to_string())
dd=os.path.dirname(os.path.abspath(__file__)); O.to_csv(f'{dd}/r197_summary.csv',index=False); T.to_csv(f'{dd}/r197_trades.csv',index=False)
