"""r344 (20 Dec 2026) — paper ka sabse achha live niyam IDX_USFADE ka WALK-FORWARD (Tosif 27 Nov: har din aise jaise aage ka data hai hi nahi). Pehle likha:
 Engine wala niyam: S&P ka pichhla din apne 10%/90% quantile ke bahar -> Nifty/BankNifty future 9:15 open par ULTA, 1% stop (din ke high/low se), warna 15:15 (close).
 Engine quantile 2013-20 se FIX leta (2013-20 khud ke liye aage ka gyaan). Walk-forward roop: har din quantile sirf PICHHLE 5 saal (min 3) ke S&P din se.
 Kharch 0.03% notional/sauda (brokerage+STT+slippage). Saal-war: sauda, jeet%, ausat jeet/haar (%), jod %. Aur S&P 50DMA upar/neeche alag (r314 tag).
 PASS (pehle likha): 2008-2026 walk-forward me jod >0, kam se kam 60% saal +, jeet% >=40 aur ausat jeet/ausat haar >=1.5 (scoreboard paimana), dono index par."""
import os,numpy as np,pandas as pd
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')
us=pd.read_csv(f'{RT}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
mv=us.pct_change().dropna();ab50=(us>us.rolling(50).mean())
def idx(n): return pd.read_csv(f'{RT}/data/{n}.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()[['open','high','low','close']].dropna()
out=[]
for sym in ('NIFTY','BANKNIFTY'):
    d=idx(sym);d=d[d.index>='2008-01-01'];T=[]
    for day,row in d.iterrows():
        pu=mv[mv.index<day]
        if not len(pu) or (day-pu.index[-1]).days>4: continue
        hist=pu[(pu.index>=day-pd.Timedelta(days=5*365))&(pu.index<pu.index[-1])]
        if len(hist)<750: continue
        lo,hi=hist.quantile(.1),hist.quantile(.9);m=pu.iloc[-1];side=-1 if m>=hi else (1 if m<=lo else 0)
        if not side or not (row.open>0): continue
        stop=row.open*(1-.01*side);hit=(side==1 and row.low<=stop) or (side==-1 and row.high>=stop);ex=stop if hit else row.close
        T.append(dict(date=day,side=side,r=side*(ex/row.open-1)*100-.03,hit=hit,ab50=bool(ab50.get(pu.index[-1],True)),gap=side*(row.open/d.close.shift().get(day,np.nan)-1)*100))
    T=pd.DataFrame(T);T['y']=T.date.dt.year
    w=T[T.r>0];l=T[T.r<=0];yr=T.groupby('y').r.sum()
    print(f"\n== {sym} walk-forward 2008-26: sauda {len(T)} | jeet {len(w)/len(T):.0%} | ausat jeet {w.r.mean():.2f}% haar {l.r.mean():.2f}% (anupaat {abs(w.r.mean()/l.r.mean()):.2f}) | jod {T.r.sum():.1f}% | + saal {(yr>0).mean():.0%} ({(yr>0).sum()}/{len(yr)})")
    print('  saal-war jod %:',yr.round(1).to_dict())
    for k,x in T.groupby('ab50'): print(f"  S&P 50DMA {'UPAR' if k else 'NEECHE'}: n{len(x)} ausat {x.r.mean():+.3f}% jeet {(x.r>0).mean():.0%}")
    for k,x in T.groupby('side'): print(f"  {'US gira -> LONG' if k==1 else 'US chadha -> SHORT'}: n{len(x)} ausat {x.r.mean():+.3f}% jeet {(x.r>0).mean():.0%}")
    for a,b in (('2008','2013'),('2013','2021'),('2021','2027')):
        x=T[(T.date>=a)&(T.date<b)];print(f"  daur {a}-{int(b)-1}: n{len(x)} ausat {x.r.mean():+.3f}% t {x.r.mean()/x.r.std()*len(x)**.5:.1f}")
    T.to_csv(os.path.dirname(os.path.abspath(__file__))+f'/r344_{sym}_trades.csv',index=False)
