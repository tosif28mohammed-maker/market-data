# r255: Sensex se bahar (exit) -> announcement se effective tak, aur effective ke baad 5/20/60 din excess vs Sensex
# Rule likha results se pehle (10 Dec 2026). Events: Wikipedia List of BSE SENSEX companies + BS/Kotak; ann date news-citation (approx).
import pandas as pd, numpy as np, gzip
U='/home/claude/u500/u1000/daily/'
ev=[ # eff, symbol, ann(approx or None)
('2010-05-03','SUNPHARMA','2010-03-21'),('2010-05-26','GRASIM','2010-05-19'),('2010-12-06','ACC','2010-10-23'),
('2012-06-11','DLF','2012-04-20'),('2013-12-23','JINDALSTEL','2013-11-25'),('2015-06-22','TATAPOWER','2015-05-22'),
('2015-12-21','HINDALCO','2015-11-20'),('2015-12-21','VEDL','2015-11-20'),('2016-06-20','BHEL','2016-05-20'),
('2017-06-19','GAIL','2017-05-19'),('2017-12-18','CIPLA','2017-11-17'),('2017-12-18','LUPIN','2017-11-17'),
('2018-06-18','DRREDDY','2018-05-18'),('2018-12-24','WIPRO','2018-11-22'),('2018-12-24','ADANIPORTS','2018-11-22'),
('2019-06-24','COALINDIA','2019-05-24'),('2019-12-23','TMPV',None),('2019-12-23','VEDL',None),('2019-12-23','YESBANK',None),
('2020-06-22','HEROMOTOCO','2020-05-22'),('2021-06-21','ONGC',None),('2021-12-20','BAJAJ-AUTO',None),
('2022-12-19','DRREDDY','2022-11-18'),('2024-06-24','WIPRO','2024-05-25'),('2024-12-23','JSWSTEEL',None),
('2025-06-23','INDUSINDBK','2025-05-22'),('2025-06-23','NESTLEIND','2025-05-22'),('2025-12-22','TMPV','2025-11-23')]
def load(s):
    d=pd.read_csv(gzip.open(U+s+'.csv.gz'),parse_dates=['date']).set_index('date')
    p=d['adj'].where(d['adj']>0,d['close']); r=p.pct_change(); p=p[(r.abs()<0.4)|r.isna()]
    return p
sx=pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv',parse_dates=['date']).set_index('date')['close']
COST=0.25
def ex(p,i0,i1):  # excess % from index pos i0 to i1 in p's calendar
    d0,d1=p.index[i0],p.index[min(i1,len(p)-1)]
    a=p.iloc[min(i1,len(p)-1)]/p.iloc[i0]-1; b=sx.asof(d1)/sx.asof(d0)-1; return 100*(a-b)
rows=[];rng=np.random.default_rng(7);chance={h:[] for h in (5,20,60)};chance['trade']=[]
for eff,s,ann in ev:
    p=load(s); eff=pd.Timestamp(eff); ie=p.index.searchsorted(eff)  # first day out of index
    t0=ie-1   # last close inside index (index funds sell here)
    ia=p.index.searchsorted(pd.Timestamp(ann)) if ann else p.index.searchsorted(eff-pd.Timedelta(days=30))
    r={'eff':eff.date(),'sym':s,'ann_known':ann is not None,
       'pre60':ex(p,t0-60,t0),'ann_to_eff':ex(p,ia,t0),'last5':ex(p,t0-5,t0),
       'post5':ex(p,t0,t0+5),'post20':ex(p,t0,t0+20),'post60':ex(p,t0,t0+60),
       'above200':p.iloc[t0]>p.iloc[t0-200:t0].mean(),'sx60':100*(sx.asof(p.index[t0])/sx.asof(p.index[t0-60])-1)}
    # trade: buy t0 close, stop -5%, target +10%, max 40d
    path=p.iloc[t0:t0+41]/p.iloc[t0]-1; hit=None
    for v in path.iloc[1:]:
        if v<=-0.05: hit=-5;break
        if v>=0.10: hit=10;break
    r['trade']=(hit if hit is not None else 100*path.iloc[-1])-COST
    rows.append(r)
    # chance: same stock, random t0 >=120 days away from event
    ok=[i for i in range(260,len(p)-61) if abs(i-t0)>120]
    for i in rng.choice(ok,300):
        for h in (5,20,60): chance[h].append(ex(p,i,i+h))
        pa=p.iloc[i:i+41]/p.iloc[i]-1; hh=None
        for v in pa.iloc[1:]:
            if v<=-0.05: hh=-5;break
            if v>=0.10: hh=10;break
        chance['trade'].append((hh if hh is not None else 100*pa.iloc[-1])-COST)
R=pd.DataFrame(rows); pd.set_option('display.width',200)
print(R.round(2).to_string())
print('\nN',len(R))
for c in ['pre60','ann_to_eff','last5','post5','post20','post60','trade']:
    print(f"{c:10s} mean {R[c].mean():6.2f} median {R[c].median():6.2f} up% {100*(R[c]>0).mean():4.0f}")
for h in (5,20,60,'trade'):
    ch=np.array(chance[h]); ch=ch[~np.isnan(ch)]; col=f'post{h}' if h!='trade' else 'trade'; m=R[col].mean(); n=len(R)
    sims=[rng.choice(ch,n).mean() for _ in range(5000)]
    print(f"chance {h}: base mean {ch.mean():.2f} median {np.median(ch):.2f} hit10 {(ch>9).mean():.2f} stop {(ch<-5).mean():.2f}; obs {m:.2f}; p(sim>=obs) {np.mean(np.array(sims)>=m):.3f}")
R['era']=np.where(pd.to_datetime(R.eff).dt.year<=2017,'2010-17','2018-25')
for k in ['era','above200']:
    print(R.groupby(k)[['pre60','ann_to_eff','post20','post60','trade']].agg(['mean','count']).round(2))
R['fell_before']=R.pre60<-5
print(R.groupby('fell_before')[['post20','post60','trade']].agg(['mean','count']).round(2))
R['mkt_up']=R.sx60>0
print(R.groupby('mkt_up')[['post20','post60']].agg(['mean','count']).round(2))
w=R.post60>0; print('winners vs losers (post60):'); print(R.groupby(w)[['pre60','ann_to_eff','sx60','above200']].mean().round(2))
print('trade hit+10:',(R.trade>9).mean().round(2),'stop:',(R.trade<-5).mean().round(2),'avg',R.trade.mean().round(2))
R.to_csv('/home/claude/market-data/study/research/r255_sensex_exit/events.csv',index=False)
# live: TRENT
p=load('TRENT'); i=len(p)-1; ia=p.index.searchsorted(pd.Timestamp('2026-11-20'))
print('TRENT last',p.index[-1].date(),'ann->now excess',round(ex(p,ia,i),2),'pre60',round(ex(p,i-60,i),2),'above200',p.iloc[-1]>p.iloc[-200:].mean())
