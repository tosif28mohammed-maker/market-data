"""r118 (rule before results, 1 Dec 2026): Nov 2026 = copper worst month since 2011, US crude biggest monthly loss since Mar 2020.
Rule: commodity calendar-month return <= -10% (crash month) -> next 1 and 3 months return of SAME commodity.
Pool all commodities (copper, aluminium, brent, wti, silver, gold, platinum, natgas) to widen sample.
Base = all months of that commodity; chance = shuffle (draw same n random months of each commodity, 5000x).
Scenarios inside crash months: dollar index same month up vs down; crash depth -10..-15 vs <=-15; era 2000-12 vs 2013-26.
India link: next-month excess (vs Nifty, NIFTY.csv/IN_SENSEX) of producers: copper->HINDCOPPER,HINDALCO,VEDL; aluminium->NATIONALUM,HINDALCO; brent/wti->ONGC,OIL; silver->HINDZINC."""
import pandas as pd, numpy as np, gzip, os
rng=np.random.default_rng(3)
def L(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); s=d['adj'] if 'adj' in d else d['close']
    s=s[s>0]; return s[~s.index.duplicated()].sort_index()
C={'COPPER':'CMD_COPPER','ALUMINIUM':'CMD_ALUMINIUM','BRENT':'CMD_BRENT','WTI':'CMD_CRUDE_WTI','SILVER':'CMD_SILVER','GOLD':'CMD_GOLD','PLATINUM':'CMD_PLATINUM','NATGAS':'CMD_NATGAS'}
dx=L('data/global/FX_DOLLAR_INDEX.csv').resample('ME').last().pct_change()*100
M={}
for k,f in C.items():
    s=L(f'data/global/{f}.csv'); m=s.resample('ME').last()
    r=m.pct_change()*100; r=r[(r.abs()<60)]  # WTI 2020 negative guard
    M[k]=r
rows=[]
for k,r in M.items():
    f1=r.shift(-1); f3=((1+r/100).rolling(3).apply(np.prod,raw=True).shift(-3)-1)*100
    for t in r.index[r<=-10]:
        if t>=pd.Timestamp('2026-11-01'): print('NOW', k, t.date(), round(r[t],1)); continue
        rows.append(dict(com=k,month=t,ret=r[t],f1=f1.get(t),f3=f3.get(t),dxy=dx.get(t)))
E=pd.DataFrame(rows).dropna(subset=['f1'])
print('crash months',len(E)); print(E.groupby('com').size().to_dict())
BC={}
def base(k,h):
    if (k,h) in BC: return BC[(k,h)]
    r=M[k]; BC[(k,h)]= (r.shift(-1) if h==1 else ((1+r/100).rolling(3).apply(np.prod,raw=True).shift(-3)-1)*100).dropna(); return BC[(k,h)]
for h in (1,3):
    col=f'f{h}'; obs=E[col].mean(); bm=np.mean([base(k,h).mean() for k in E.com])
    BV={k:base(k,h).values for k in M}; sims=[]
    for _ in range(3000):
        sims.append(np.mean([rng.choice(BV[k]) for k in E.com]))
    sims=np.array(sims)
    print(f'h{h}: crash next {obs:+.2f} (med {E[col].median():+.2f}, up% {(E[col]>0).mean()*100:.0f}) vs base {bm:+.2f}; p_hi {(sims>=obs).mean():.3f}')
E['era']=np.where(E.month<'2013-01-01','2000-12','2013-26')
E['deep']=np.where(E.ret<=-15,'<=-15','-10..-15')
E['dollar']=np.where(E.dxy>0,'DXY up','DXY down')
for c in ['com','era','deep','dollar']:
    print('--',c); print(E.groupby(c)[['f1','f3']].agg(['mean','count']).round(2).to_string())
print(E[E.com.isin(['COPPER','BRENT','WTI'])].sort_values('month').tail(12).round(1).to_string())
# India producers next month excess
nif=L('data/NIFTY.csv').resample('ME').last().pct_change()*100
def stock(sym):
    for u in ('u1000','u2000'):
        p=f'/home/claude/u500/{u}/daily/{sym}.csv.gz'
        if os.path.exists(p): return L(p).resample('ME').last().pct_change()*100
link={'COPPER':['HINDCOPPER','HINDALCO','VEDL'],'ALUMINIUM':['NATIONALUM','HINDALCO'],'BRENT':['ONGC','OIL'],'SILVER':['HINDZINC']}
print('--- India producers: next-month excess vs Nifty after crash month (and crash month itself)')
for k,syms in link.items():
    for sy in syms:
        s=stock(sy)
        if s is None: continue
        x=(s-nif).dropna(); ev=E[E.com==k].month
        same=[x.get(t) for t in ev if t in x.index]; nxt=[x.shift(-1).get(t) for t in ev if t in x.index]
        nxt=[v for v in nxt if v==v]; same=[v for v in same if v==v]
        if nxt: print(f'{k:9} {sy:10} n{len(nxt):2} same-month ex {np.mean(same):+.2f}  next-month ex {np.mean(nxt):+.2f} (up% {np.mean(np.array(nxt)>0)*100:.0f})  base {x.mean():+.2f}')
E.to_csv('study/research/r118_commodity_crash_month/r118_events.csv',index=False)
