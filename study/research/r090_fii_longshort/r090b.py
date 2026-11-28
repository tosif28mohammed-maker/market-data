# r090b: scenario split (Step 3) for client-short extreme and FII-low-percentile; expiry-week exclusion; overlapping-daily with block bootstrap
import pandas as pd,numpy as np,runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('study/research/r090_fii_longshort/r090.py')
ix=g['ix'];F=g['F'];events=g['events'];v=g['v'];vmed=g['vmed'];dma=g['dma'];CP=g['CP'];LP=g['LP'];L=g['L'];CL=g['CL']
R='/home/claude/market-data/data/'
sp=pd.read_csv(R+'global/US_SP500.csv',parse_dates=['date']).set_index('date')
spc=sp['adj'].where(sp['adj']>0,sp['close']); sp20=(spc.pct_change(20)*100).reindex(ix,method='ffill')
nf=g['nf']; prior20=(nf.pct_change(20)*100).reindex(ix)
# expiry-week flag: last Thursday-ish -> approximate as days where FII total fut OI drops >10% within 3 days (rollover)
tot=(g['p'].fii_fl+g['p'].fii_fs); roll=(tot.pct_change(3)<-0.10)
for name,m in [('Client pct<=10',CP<=0.10),('FII Lpct<=10',LP<=0.10),('FII Lpct>=90',LP>=0.90),('Client pct>=90',CP>=0.90)]:
    ev=events(m,20); f=F[20].reindex(ev).dropna(); d=pd.DataFrame({'f':f,'vixhi':(v>vmed).reindex(f.index),'up200':(dma>0).reindex(f.index),'sp20neg':(sp20<0).reindex(f.index),'prior20neg':(prior20<0).reindex(f.index),'roll':roll.rolling(5).max().reindex(f.index)>0})
    print(f'\n{name} N{len(d)} mean {d.f.mean():.2f} | winners {(d.f>0).sum()} losers {(d.f<=0).sum()}')
    for c in ['vixhi','up200','sp20neg','prior20neg','roll']:
        a=d[d[c]==True].f; b=d[d[c]==False].f
        print(f'  {c:10s} True {a.mean():6.2f} (N{len(a)},hit {100*(a>0).mean():.0f}%)  False {b.mean():6.2f} (N{len(b)},hit {100*(b>0).mean():.0f}%)')
    print('  last 8 events:', [(x.date().isoformat(), round(y,1)) for x,y in f.tail(8).items()])
# overlapping daily, block bootstrap (20d blocks) for Client pct<=10
f20=F[20]; m=(CP<=0.10).reindex(f20.index).fillna(False); s=f20[m].dropna(); base=f20.dropna()
print(f'\nOverlapping daily Client pct<=10: days {len(s)} mean {s.mean():.2f} vs base {base.mean():.2f}')
rng=np.random.default_rng(2); arr=m.values; sims=[]
for i in range(1000):
    sh=rng.integers(200,len(arr)-200); ms=np.roll(arr,sh); sims.append(f20[ms].dropna().mean())
print(' circular shift p(sim>=real)=',(np.array(sims)>=s.mean()).mean())
