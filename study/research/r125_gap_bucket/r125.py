# r125 (i182, loss review 1 Dec). RULE WRITTEN BEFORE RESULTS (2 Dec 2026):
# Q: INTRA_GAPFADE में gap 2-3.5% वाले shorts बाकी से कमज़ोर? अगर हाँ, तो paper का min gap 2% -> 3.5% करें?
# Data A (3 साल): intraday_hist h1 (Nov 2023 - Nov 2026), proxy = r035 H_GAPFADE:
#   liq A/B (paper/gap_universe.csv, AVOID D नहीं), gap = day open / prev day last close -1 >= 2%,
#   short at 9:15 open, stop open*1.02 (any h1 bar high touches -> exit at stop), else exit last bar close, cost 0.12%.
#   Proxy 2: entry = close of 1st h1 bar (10:15), stop = 1st bar high*1.005 (later entry; closer to 'wait for candle').
# Data B (exact engine, 5m, Aug-Dec 2026): data/gapday (r107 code), 9:20 entry.
# Buckets: 2-3, 3-3.5, 3.5-5, 5-8, 8+. Two selections: ALL A/B, and TOP5 per day (paper) under min gap 2% vs 3.5%.
# Judge: mean/trade after cost, win%, avgW/avgL; halves (Nov23-May25 / May25-Nov26); permutation p (2-3.5 vs >=3.5);
# scenarios: Nifty gap (<=-0.3 / flat / >+0.3), Nifty above/below 200DMA (daily), stock prior 20d return (<0 / 0-20 / >20).
# Paper-rule change only if top5(min3.5) beats top5(min2) in BOTH halves AND 5m data, per d06 guardrail.
import glob, os, sys, numpy as np, pandas as pd
R0='/home/claude/market-data'; H='/home/claude/ih/intra/h1/'
GU=pd.read_csv(R0+'/paper/gap_universe.csv').set_index('symbol')
AV=set(open(R0+'/paper/avoid_liquidity_D.txt').read().split())
N=pd.read_csv(R0+'/data/NIFTY.csv',parse_dates=[0]); N.columns=['date','open','high','low','close','adj','vol']
N=N.set_index('date').sort_index(); N['pc']=N.close.shift(1); N['ngap']=(N.open/N.pc-1)*100
N['above200']=N.close.shift(1)>N.close.rolling(200).mean().shift(1)
rows=[]
for f in sorted(glob.glob(H+'*.csv.gz')):
    sym=os.path.basename(f)[:-7]
    if sym in AV or sym not in GU.index or GU.loc[sym,'liq'] not in ('A','B'): continue
    try: z=pd.read_csv(f,parse_dates=['time'])
    except Exception: continue
    if len(z)<200: continue
    z['d']=z.time.dt.normalize()
    g=z.groupby('d')
    o=g.open.first(); c=g.close.last(); hi=g.high.max(); n=g.size()
    first=g.first(); 
    pc=c.shift(1); gap=o/pc-1
    r20=c.shift(1)/c.shift(21)-1
    for d in gap[gap>=0.02].index:
        if n[d]<5: continue
        b=z[z.d==d].reset_index(drop=True)
        if b.time.iloc[0].strftime('%H:%M')!='09:15': continue
        e=b.open.iloc[0]; st=e*1.02
        hit=b.high>=st
        ex1=st if hit.any() else b.close.iloc[-1]
        p1=(e/ex1-1)*100-0.12
        e2=b.close.iloc[0]; st2=b.high.iloc[0]*1.005; hit2=b.high.iloc[1:]>=st2
        ex2=st2 if hit2.any() else b.close.iloc[-1]
        p2=(e2/ex2-1)*100-0.12
        rows.append(dict(day=d,sym=sym,gap=gap[d]*100,p1=p1,sl1=bool(hit.any()),p2=p2,sl2=bool(hit2.any()),r20=r20.get(d,np.nan)*100,liq=GU.loc[sym,'liq']))
T=pd.DataFrame(rows); T.to_csv(os.path.dirname(os.path.abspath(__file__))+'/h1_trades.csv',index=False)
T['ngap']=T.day.map(N.ngap); T['a200']=T.day.map(N.above200)
T['half']=np.where(T.day<'2025-05-15','H1 Nov23-May25','H2 May25-Nov26')
T['b']=pd.cut(T.gap,[2,3,3.5,5,8,999],right=False,labels=['2-3','3-3.5','3.5-5','5-8','8+'])
T['small']=T.gap<3.5
def s(v,sl=None):
    w=v[v>0]; l=v[v<=0]
    return dict(n=len(v),mean=round(v.mean(),3),win=round(len(w)/max(len(v),1)*100,1),avgW=round(w.mean(),2),avgL=round(l.mean(),2))
def perm(m,v,k=5000):
    rng=np.random.default_rng(7); real=v[m].mean()-v[~m].mean()
    sims=np.array([v[p].mean()-v[~p].mean() for p in (rng.permutation(m) for _ in range(k))])
    return round(real,3), round(np.mean(np.abs(sims)>=abs(real)),4)
print('days',T.day.nunique(),T.day.min().date(),T.day.max().date(),'trades',len(T))
for pc in ['p1','p2']:
    print(f'\n######## proxy {pc} ########')
    print('ALL by bucket'); 
    for b,g in T.groupby('b',observed=True): print(' ',b,s(g[pc]), {h:round(x[pc].mean(),3) for h,x in g.groupby('half')})
    print(' perm small(<3.5) vs >=3.5 ALL:',perm(T.small.values,T[pc].values))
    # top5 selections
    for mg in [2,3,3.5,4]:
        K=T[T.gap>=mg].copy(); K['rk']=K.groupby('day').gap.rank(ascending=False,method='first'); K=K[K.rk<=5]
        dd=K.groupby('day')[pc].sum()
        print(f' TOP5 min{mg}:',s(K[pc]),'| H1',round(K[K.half.str.startswith("H1")][pc].mean(),3),'H2',round(K[K.half.str.startswith("H2")][pc].mean(),3),
              '| days',K.day.nunique(),'sum%/day',round(dd.mean(),2),'total%',round(dd.sum(),1),'worst',round(dd.min(),2))
    K=T.copy(); K['rk']=K.groupby('day').gap.rank(ascending=False,method='first'); K=K[K.rk<=5]
    D=K[K.small]; print(' TOP5(min2) trades with gap<3.5:',s(D[pc]),{h:round(x[pc].mean(),3) for h,x in D.groupby('half')})
    print(' perm inside TOP5 small vs rest:',perm(K.small.values,K[pc].values))
    # scenarios for small vs big
    for nm,col in [('Nifty gap',pd.cut(T.ngap,[-99,-0.3,0.3,99],labels=['N<=-0.3','N flat','N>+0.3'])),
                   ('Nifty>200DMA',T.a200),('stock r20',pd.cut(T.r20,[-999,0,20,999],labels=['r20<0','0-20','>20']))]:
        tab=T.groupby([col,'small'],observed=True)[pc].agg(['count','mean']).round(3)
        print(' scen',nm,'\n',tab.unstack().to_string())
