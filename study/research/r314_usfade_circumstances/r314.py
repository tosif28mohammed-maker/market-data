"""r314 (17 Dec 2026): IDX_USFADE ke andar circumstances (judge method). Paper me 15/16 Dec lagaatar 2 USFADE long haare
(S&P 3-4 din se gir raha, Fed hike 9 Dec, dollar 1-saal upar). Pehle likha niyam / hypothesis (results se pehle):
 H1: USFADE long (S&P <=10th pct -> agle Indian din open long, stop 1%, close exit) tab kharab hota hai jab US girawat
     'trend' ho: S&P ka 2nd+ lagaatar down din, pichhla Indian din bhi USFADE long tha, S&P 50DMA ke neeche, S&P 52w high se >=5% neeche,
     DXY 20d >= +1.5% (Fed-hike/dollar regime). Aur behtar jab akela jhatka (uptrend me).
 H2: Entry ke waqt pata chalne wala gap (9:15 open vs prev close): bada gap-down (<= -0.7%) = pehle se price -> kam fayda?
Outcome: trade % (stop 1%, cost 0.01), BankNifty & Nifty, eras 2007-12/2013-20/2021-26. Chance: label shuffle 2000x (diff of means).
Same trade-generation as r197."""
import os,numpy as np,pandas as pd
R='/home/claude/market-data'; rng=np.random.default_rng(7)
def rd(p): return pd.read_csv(p,parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
usd=rd(f'{R}/data/global/US_SP500.csv'); us=usd.close
mv=us.pct_change(); base=mv[(mv.index>='2013-01-01')&(mv.index<='2020-12-31')&~((mv.index>='2020-02-15')&(mv.index<='2020-06-30'))].dropna()
lo,hi=base.quantile(0.1),base.quantile(0.9)
dn=(mv<0).astype(int); streak=dn.groupby((dn!=dn.shift()).cumsum()).cumsum()*dn
upstreak=(mv>0).astype(int); upstreak=upstreak.groupby((upstreak!=upstreak.shift()).cumsum()).cumsum()*upstreak
ma50=us.rolling(50).mean(); ma200=us.rolling(200).mean(); hi252=us.rolling(252).max(); r5=us.pct_change(5)
dxy=rd(f'{R}/data/global/FX_DOLLAR_INDEX.csv').close; dxy20=dxy.pct_change(20)
uvix=rd(f'{R}/data/global/US_VIX.csv').close
T=[]
for sym in ('NIFTY','BANKNIFTY'):
    d=rd(f'{R}/data/{sym}.csv'); d=d[d.open>0]; d['pc']=d.close.shift(1)
    bad=(d.open==d.pc)|((d.open==d.close)&(d.high==d.low))
    nma50=d.close.rolling(50).mean(); nr1=d.close.pct_change(); nr5=d.close.pct_change(5)
    prev_sig=None
    for i,day in enumerate(d.index[1:],1):
        p=mv[mv.index<day]
        if not len(p) or (day-p.index[-1]).days>4: continue
        ud=p.index[-1]; m=p.iloc[-1]; side=-1 if m>=hi else (1 if m<=lo else 0)
        if not side or bad.loc[day]: prev=None; continue
        pdy=d.index[i-1]
        o,h,l,c,pc=d.loc[day,['open','high','low','close','pc']]
        mae=((1-l/o) if side==1 else (h/o-1))*100; oc=(c/o-1)*100*side
        r=(-1.0 if mae>=1.0 else oc)-0.01
        T.append(dict(sym=sym,date=day,side=side,us=m*100,ret=r,oc=oc,
            gap=(o/pc-1)*100, streak=int(streak.loc[ud] if side==1 else upstreak.loc[ud]),
            consec=int(prev_sig==pdy), sp_ma50=us.loc[ud]>ma50.loc[ud], sp_ma200=us.loc[ud]>ma200.loc[ud],
            sp_dd=(us.loc[ud]/hi252.loc[ud]-1)*100, sp5=r5.loc[ud]*100,
            dxy20=(dxy20[:ud].iloc[-1]*100 if len(dxy20[:ud].dropna()) else np.nan),
            vix=uvix[:ud].iloc[-1], n_ma50=d.close.loc[pdy]>nma50.loc[pdy], n_r1=nr1.loc[pdy]*100, n_r5=nr5.loc[pdy]*100))
        prev_sig=day
T=pd.DataFrame(T); T['era']=pd.cut(T.date.dt.year,[2000,2012,2020,2027],labels=['2007-12','2013-20','2021-26'])
def st(x): 
    w=x[x>0];l=x[x<=0]; return pd.Series(dict(n=len(x),avg=round(x.mean(),3),win=round((x>0).mean()*100),ratio=round(w.mean()/-l.mean(),2) if len(l) and len(w) else np.nan))
def perm(a,b,k=2000):
    allv=np.r_[a,b]; na=len(a); obs=a.mean()-b.mean(); cnt=0
    for _ in range(k):
        rng.shuffle(allv); cnt+= abs(allv[:na].mean()-allv[na:].mean())>=abs(obs)
    return round(obs,3),round(cnt/k,3)
splits={
 'streak>=2': lambda X: X.streak>=2, 'streak>=3': lambda X: X.streak>=3, 'consec_signal': lambda X: X.consec==1,
 'SP<50DMA': lambda X: ~X.sp_ma50, 'SP<200DMA': lambda X: ~X.sp_ma200, 'SP_dd<=-5': lambda X: X.sp_dd<=-5,
 'SP_dd<=-10': lambda X: X.sp_dd<=-10, 'SP5<=-3': lambda X: X.sp5<=-3, 'DXY20>=1.5': lambda X: X.dxy20>=1.5,
 'USVIX>=25': lambda X: X.vix>=25, 'Nifty<50DMA': lambda X: ~X.n_ma50, 'IndiaPrevDay<=-0.5': lambda X: X.n_r1<=-0.5,
 'gap<=-0.7': lambda X: X.gap*X.side<=-0.7, 'gap>=0': lambda X: X.gap*X.side>=0, 'US<=-2': lambda X: X.us.abs()>=2,
}
pd.set_option('display.width',250)
rows=[]
for sym in ('BANKNIFTY','NIFTY'):
  for side in (1,-1):
    X=T[(T.sym==sym)&(T.side==side)]
    b=st(X.ret); rows.append(dict(sym=sym,side=side,split='ALL',grp='all',**b))
    for nm,f in splits.items():
        msk=f(X).fillna(False).astype(bool)
        if msk.sum()<8 or (~msk).sum()<8: continue
        diff,p=perm(X.ret[msk].values.copy(),X.ret[~msk].values.copy())
        er={str(e):round(X[msk&(X.era==e)].ret.mean(),2) for e in X.era.cat.categories}
        ern={str(e):int((msk&(X.era==e)).sum()) for e in X.era.cat.categories}
        er_o={str(e):round(X[~msk&(X.era==e)].ret.mean(),2) for e in X.era.cat.categories}
        rows.append(dict(sym=sym,side=side,split=nm,grp='yes',**st(X.ret[msk]),diff=diff,p=p,eras_yes=er,eras_no=er_o,n_era=ern))
O=pd.DataFrame(rows); print(O.to_string(index=False))
dd=os.path.dirname(os.path.abspath(__file__)); O.to_csv(f'{dd}/r314_splits.csv',index=False); T.to_csv(f'{dd}/r314_trades.csv',index=False)
print(T[T.date>='2026-11-01'][['sym','date','side','us','ret','streak','consec','sp_ma50','sp_dd','dxy20','gap','n_r1']].round(2).to_string())
