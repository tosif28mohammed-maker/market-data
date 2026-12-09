"""r210: GAPBOUNCE (intra paper: gap DOWN 2-8%, first 15 min green, Nifty 20d > -6% -> buy 9:30, stop first-15 low, target prev close) exit test.
5m: data/gapday (83 days), A/B liquidity, all qualifying (top-5 by gap size). Cost 0.1%.
Variants: base (tgt prev close), half-gap target, no target 15:15, stop first15 low vs entry-2% vs entry-3%, BE after 1R; also NO 'green first 15' filter (buy 9:20 / 9:30 regardless).
h1 3y: gap down 2-8%, first HOUR green -> buy 10:15 open, stop first-hour low, target prev close (stop checked first in a bar = conservative) / 15:15."""
import os,numpy as np,pandas as pd
R='/home/claude/market-data'; GD=f'{R}/data/gapday'
GU=pd.read_csv(f'{R}/paper/gap_universe.csv').set_index('symbol')
AV={l.strip() for l in open(f'{R}/paper/avoid_liquidity_D.txt') if l.strip() and not l.startswith('#')}
nif=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close; n20=nif/nif.shift(20)-1
COST=0.1; T=[]
for fn in sorted(f for f in os.listdir(GD) if f.endswith('.csv.gz')):
    d=pd.Timestamp(fn[:10]); X=pd.read_csv(f'{GD}/{fn}',parse_dates=['time'])
    nf=n20[n20.index<d]; okm=(nf.iloc[-1]>-0.06) if len(nf) else True
    c=[]
    for s,z in X.groupby('symbol'):
        if s in AV or s not in GU.index: continue
        z=z.sort_values('time'); z=z[z.time.dt.strftime('%H:%M')<='15:15'].reset_index(drop=True)
        if len(z)<60 or z.time.iloc[0].strftime('%H:%M')!='09:15': continue
        g=z.open.iloc[0]/z.prev_close.iloc[0]-1
        if -0.08<=g<=-0.02: c.append((g,s,z))
    c.sort(key=lambda x:x[0])
    for g,s,z in c[:5]:
        f15=z.iloc[:3]; green=f15.close.iloc[-1]>f15.open.iloc[0]
        T.append(dict(date=d,sym=s,gap=g,green=green,okm=okm,pc=z.prev_close.iloc[0],o=z.open.iloc[0],l15=f15.low.min(),e930=z.open.iloc[3],e920=z.close.iloc[0],
                      H=z.high.values[3:],L=z.low.values[3:],C=z.close.values[3:],H2=z.high.values[1:],L2=z.low.values[1:],C2=z.close.values[1:]))
print('5m candidates',len(T),'green+okm',sum(t['green'] and t['okm'] for t in T))
def sim(e,stop,tp,H,L,C,be=None):
    risk=e-stop
    for h,l,c in zip(H,L,C):
        if l<=stop: return (stop/e-1)*100-COST
        if tp and h>=tp: return (tp/e-1)*100-COST
        if be and h>=e+be*risk: stop=max(stop,e)
    return (C[-1]/e-1)*100-COST
def run(t,v):
    if v.get('nofilter'):
        e=t['e920']; return sim(e,e*0.98,None if v.get('notgt') else t['pc'],t['H2'],t['L2'],t['C2'])
    if not(t['green'] and t['okm']): return np.nan
    e=t['e930']; stop={'l15':t['l15'],'e2':e*0.98,'e3':e*0.97}[v.get('stop','l15')]
    if stop>=e: return np.nan
    tp=None if v.get('notgt') else (e+(t['pc']-e)/2 if v.get('half') else t['pc'])
    return sim(e,stop,tp,t['H'],t['L'],t['C'],v.get('be'))
V={'base (stop 15m low, tgt prev close)':{},'tgt half-gap':dict(half=True),'no tgt 15:15':dict(notgt=True),'stop e-2%, tgt pc':dict(stop='e2'),'stop e-3%, tgt pc':dict(stop='e3'),
   'stop e-2%, no tgt':dict(stop='e2',notgt=True),'BE after 1R':dict(be=1),'NO green filter: buy 9:20, stop 2%, tgt pc':dict(nofilter=True),'NO filter, 9:20, stop 2%, 15:15':dict(nofilter=True,notgt=True)}
rows=[]
for k,v in V.items():
    x=pd.Series([run(t,v) for t in T]).dropna(); w=x[x>0]; l=x[x<=0]
    rows.append(dict(variant=k,n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),t=x.mean()/x.std()*np.sqrt(len(x))))
print(pd.DataFrame(rows).round(2).to_string(index=False))
# h1 3 years
import glob
recs=[]
for f in glob.glob('/home/claude/ih/intra/h1/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if s in AV or s not in GU.index: continue
    z=pd.read_csv(f,parse_dates=[0]); z.columns=['time','open','high','low','close','vol']; z=z.dropna(); z['d']=z.time.dt.normalize()
    g=z.groupby('d'); first=g.first(); pc=g.last().close.shift(1); gap=first.open/pc-1
    for d in gap.index[(gap<=-0.02)&(gap>=-0.08)]:
        b=z[z.d==d]
        if len(b)<6 or b.time.iloc[0].strftime('%H:%M')!='09:15': continue
        recs.append(dict(date=d,sym=s,gap=gap[d],pc=pc[d],O=b.open.values,H=b.high.values,L=b.low.values,C=b.close.values))
D=pd.DataFrame(recs); D['rk']=D.groupby('date').gap.rank(method='first'); D=D[D.rk<=5]
D=D[D.date.map(lambda d:(n20[n20.index<d].iloc[-1]>-0.06) if len(n20[n20.index<d]) else True)]
out=[]
for t in D.itertuples():
    green=t.C[0]>t.O[0]; e=t.O[1]; stop=t.L[0]
    r_base=sim(e,stop,t.pc,t.H[1:],t.L[1:],t.C[1:]) if green and stop<e else np.nan
    r_nt=sim(e,stop,None,t.H[1:],t.L[1:],t.C[1:]) if green and stop<e else np.nan
    r_e2=sim(e,e*0.98,None,t.H[1:],t.L[1:],t.C[1:]) if green else np.nan
    r_open=sim(t.O[0],t.O[0]*0.98,None,t.H,t.L,t.C)
    out.append(dict(date=t.date,green=green,base=r_base,notgt=r_nt,e2=r_e2,open_all=r_open))
O=pd.DataFrame(out); O['half']=np.where(O.date<'2025-05-15','H1','H2')
for c in ('base','notgt','e2','open_all'):
    x=O[c].dropna(); w=x[x>0]; l=x[x<=0]
    print(f"h1 {c:9s} n{len(x)} avg {x.mean():+.2f} win {(x>0).mean()*100:.0f}% ratio {w.mean()/-l.mean():.2f} | H1 {O[O.half=='H1'][c].mean():+.2f} H2 {O[O.half=='H2'][c].mean():+.2f}")
