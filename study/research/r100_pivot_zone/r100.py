"""r100 (29 Nov 2026) i66 / DHAN-06: R1+PDH upper zone, S1+PDL lower zone (classic pivots from previous day).
RULES WRITTEN BEFORE RESULTS (h1 candles, intraday_hist branch, Nov 2023 -> Nov 2026):
 Prev day H,L,C (from h1 bars). P=(H+L+C)/3, R1=2P-L, S1=2P-H. Upper zone U=[min(R1,PDH), max(R1,PDH)], lower Z=[min(S1,PDL), max(S1,PDL)].
 Decision at close of first h1 bar (09:15-10:15) = c1, h1/l1 its high/low.
  BRK_UP: c1>Umax -> long at c1, stop Umin.     BRK_DN: c1<Zmin -> short at c1, stop Zmax.
  REJ_UP: h1>=Umin and c1<Umin -> short, stop h1.  REJ_DN: l1<=Zmax and c1>Zmax -> long, stop l1.
  Exit: stop if a later h1 bar touches it (fill at stop), else close of last bar (15:30). No target (DHAN said 'go with/back to range').
 Cost: index 0.03% round trip (futures), stocks 0.10% (intraday charges + slippage).
 Placebo: same side on every day from c1 to close with the same stop distance rule unavailable -> use (a) unconditional long/short c1->close,
   and (b) 'first-hour direction' trades (c1>open long, else short) — r095 showed ~0.
 Scenarios: zone width (Umax-Umin)/C narrow vs wide (median split); trend (prev C vs 20d avg); halves of sample; last 2/4/6 months.
 Stocks: liquidity A/B only (study/results/liq_all.csv), all h1 files. Winners vs losers: avg win, avg loss, hit, R:R.
"""
import glob, os, numpy as np, pandas as pd
H='/home/claude/ih/intra/h1/'
liq=pd.read_csv('/home/claude/market-data/study/results/liq_all.csv')
good=set(liq.loc[liq.liquidity.astype(str).str[0].isin(['A','B']),'symbol'])
def run(sym, cost):
    d=pd.read_csv(H+sym+'.csv.gz',parse_dates=['time']).dropna()
    d=d[d.close>0]; d['day']=d.time.dt.normalize()
    g=d.groupby('day')
    day=pd.DataFrame({'o':g.open.first(),'h':g.high.max(),'l':g.low.min(),'c':g.close.last(),'n':g.size()})
    day=day[day.n>=5]
    out=[]
    days=day.index
    bars={k:v.reset_index(drop=True) for k,v in g}
    for i in range(20,len(days)):
        t=days[i]; p=days[i-1]; b=bars[t]
        if len(b)<5 or b.time.iloc[0].hour!=9: continue
        H_,L_,C_=day.h[p],day.l[p],day.c[p]
        P=(H_+L_+C_)/3; R1=2*P-L_; S1=2*P-H_
        Umin,Umax=min(R1,H_),max(R1,H_); Zmin,Zmax=min(S1,L_),max(S1,L_)
        c1,h1,l1,o1=b.close[0],b.high[0],b.low[0],b.open[0]
        rest=b.iloc[1:]; cl=b.close.iloc[-1]
        trend=C_>day.c.iloc[i-20:i].mean()
        w=(Umax-Umin)/C_*100
        def trade(side,stop):
            if side==1:
                hit=rest.low<=stop
                ex=stop if hit.any() else cl
            else:
                hit=rest.high>=stop
                ex=stop if hit.any() else cl
            return side*(ex/c1-1)*100-cost, (ex/c1-1)*100*side>0, abs(c1-stop)/c1*100
        sig=None
        if c1>Umax: sig=('BRK_UP',1,Umin)
        elif c1<Zmin: sig=('BRK_DN',-1,Zmax)
        elif h1>=Umin and c1<Umin: sig=('REJ_UP',-1,h1)
        elif l1<=Zmax and c1>Zmax: sig=('REJ_DN',1,l1)
        base=(cl/c1-1)*100
        fh=np.sign(c1-o1) if c1!=o1 else 0
        rec=dict(sym=sym,date=t,base=base,fh=fh*base-cost,w=w,trend=trend)
        if sig:
            pnl,win,risk=trade(sig[1],sig[2]); rec.update(sig=sig[0],pnl=pnl,risk=risk,uncond=sig[1]*base-cost)
        out.append(rec)
    return out
rows=[]
for sym,c in [('NIFTY',0.03),('BANKNIFTY',0.03)]:
    rows+=run(sym,c)
syms=[os.path.basename(f)[:-7] for f in glob.glob(H+'*.csv.gz')]
syms=[s for s in syms if s in good]
for s in syms:
    try: rows+=run(s,0.10)
    except Exception as e: pass
R=pd.DataFrame(rows); R.to_pickle('/tmp/r100.pkl')
print('stocks used',len(syms),'rows',len(R))
def summ(x,lab):
    if len(x)<10: print(f'  {lab}: n{len(x)}'); return
    w=x.pnl[x.pnl>0]; l=x.pnl[x.pnl<=0]
    print(f'  {lab:28s} n{len(x):6d} mean {x.pnl.mean():+.3f}% hit {len(w)/len(x)*100:4.1f}% avgW {w.mean():+.2f} avgL {l.mean():+.2f} RR {abs(w.mean()/l.mean()):.2f} | same-side no-stop {x.uncond.mean():+.3f}')
for grp,sub in [('NIFTY',R[R.sym=='NIFTY']),('BANKNIFTY',R[R.sym=='BANKNIFTY']),('STOCKS',R[~R.sym.isin(['NIFTY','BANKNIFTY'])])]:
    print('==',grp,'days',len(sub),'| first-hour-direction placebo',round(sub.fh.mean(),3))
    s=sub.dropna(subset=['sig'])
    for k in ['BRK_UP','BRK_DN','REJ_UP','REJ_DN']:
        x=s[s.sig==k]; summ(x,k)
        if grp=='STOCKS' and len(x)>100:
            med=s.w.median()
            summ(x[x.w<=med],k+' narrow'); summ(x[x.w>med],k+' wide')
            summ(x[x.trend],k+' trend-up'); summ(x[~x.trend],k+' trend-dn')
            mid=x.date.sort_values().iloc[len(x)//2]
            summ(x[x.date<mid],k+' 1st half'); summ(x[x.date>=mid],k+' 2nd half')
            for m in (2,4,6): summ(x[x.date>=x.date.max()-pd.DateOffset(months=m)],k+f' last{m}m')
