"""r196: GAPFADE (gap-up >=2% short at 9:20) exit/stop variants on all data/gapday days (Tosif 9 Dec: avg jeet/haar 2:1 nahi).
Same entry as paper/engine.py; cost 0.12% per trade. Variants: time exits, fixed targets, half-at-1R, breakeven/trailing stops, stop widths.
Also: why replay (Aug-Oct) >> live (Oct 29+): gap size, Nifty gap, day breadth."""
import os, pandas as pd, numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); GD=os.path.join(R,'data','gapday')
GU=pd.read_csv(os.path.join(R,'paper','gap_universe.csv')).set_index('symbol')
AV={l.strip() for l in open(os.path.join(R,'paper','avoid_liquidity_D.txt')) if l.strip() and not l.startswith('#')}
nif=pd.read_csv(os.path.join(R,'data','NIFTY.csv'),parse_dates=['date']).set_index('date')
COST=0.0012; TOP=int(os.environ.get('TOP','5'))
trades=[]
for fn in sorted(f for f in os.listdir(GD) if f.endswith('.csv.gz')):
    d=fn[:10]; X=pd.read_csv(os.path.join(GD,fn),parse_dates=['time']); c=[]; ngap=0; nall=0
    for s,z in X.groupby('symbol'):
        z=z.sort_values('time').reset_index(drop=True)
        if len(z)<60 or z.time.iloc[0].strftime('%H:%M')!='09:15': continue
        g=z.open.iloc[0]/z.prev_close.iloc[0]-1; nall+=1
        if s in AV or s not in GU.index: continue
        if g>=0.02: c.append((g,s,z))
    c.sort(key=lambda x:-x[0])
    dd=pd.Timestamp(d); ng=np.nan
    if dd in nif.index:
        i=nif.index.get_loc(dd); ng=nif.open.iloc[i]/nif.close.iloc[i-1]-1; nret=nif.close.iloc[i]/nif.open.iloc[i]-1
    else: nret=np.nan
    for rank,(g,s,z) in enumerate(c[:TOP]):
        z=z[z.time.dt.strftime('%H:%M')<='15:15'].reset_index(drop=True)
        trades.append(dict(date=d,sym=s,gap=g,rank=rank,ncand=len(c),liq=GU.loc[s,'liq'],fo=GU.loc[s,'fo'],nifty_gap=ng,nifty_oc=nret,
            e=float(z.close.iloc[0]),h0=float(z.high.iloc[0]),o=float(z.open.iloc[0]),pc=float(z.prev_close.iloc[0]),
            T=z.time.dt.strftime('%H:%M').values[1:],H=z.high.values[1:],L=z.low.values[1:],C=z.close.values[1:]))
print('trades',len(trades),'days',len({t['date'] for t in trades}))
def sim(t,stop_kind='h05',tgt=None,half=None,be=None,trail=None,tex='15:15'):
    e=t['e']; stop={'h05':t['h0']*1.005,'h10':t['h0']*1.01,'e1':e*1.01,'e2':e*1.02,'e3':e*1.03,'none':1e18,'gap_open':max(t['o'],t['h0'])*1.01}[stop_kind]
    risk=max(stop-e,1e-9) if stop<1e17 else e*0.02
    tp=e-tgt*risk if tgt else None; hp=e-half*risk if half else None
    pos=1.0; got=0.0; low=e; moved_be=False
    for T,H,L,C in zip(t['T'],t['H'],t['L'],t['C']):
        if H>=stop: got+=pos*(e-stop)/e; return got-COST
        if hp is not None and pos==1.0 and L<=hp: got+=0.5*(e-hp)/e; pos=0.5; 
        if tp is not None and L<=tp: got+=pos*(e-tp)/e; return got-COST
        low=min(low,L)
        if be is not None and not moved_be and e-low>=be*risk: stop=min(stop,e); moved_be=True
        if trail is not None and e-low>=risk: stop=min(stop,low+trail*risk)
        if hp is not None and pos==0.5: stop=min(stop,e)   # after half, rest at breakeven
        if T>=tex: got+=pos*(e-C)/e; return got-COST
    got+=pos*(e-t['C'][-1])/e; return got-COST
V={'base (stop 5m-high+0.5%, 15:15)':{},
   'time 11:00':dict(tex='11:00'),'time 12:30':dict(tex='12:30'),'time 14:00':dict(tex='14:00'),
   'target 1R':dict(tgt=1),'target 1.5R':dict(tgt=1.5),'target 2R':dict(tgt=2),'target 3R':dict(tgt=3),
   'half@1R + rest BE->15:15':dict(half=1),'half@1R + target 2R':dict(half=1,tgt=2),'half@0.5R + rest BE':dict(half=0.5),
   'BE after 1R':dict(be=1),'BE after 0.5R':dict(be=0.5),'trail 1R (after 1R)':dict(trail=1),'trail 0.5R':dict(trail=0.5),
   'stop 5m-high+1%':dict(stop_kind='h10'),'stop entry+1%':dict(stop_kind='e1'),'stop entry+2%':dict(stop_kind='e2'),'stop entry+3%':dict(stop_kind='e3'),'no stop (15:15)':dict(stop_kind='none'),
   'stop e+2% + target 2R':dict(stop_kind='e2',tgt=2),'stop e+2% + BE 1R':dict(stop_kind='e2',be=1),}
rows=[]; per={}
for name,kw in V.items():
    r=np.array([sim(t,**kw) for t in trades])*100; per[name]=r
    for lab,m in (('all',np.ones(len(r),bool)),('replay',np.array([t['date']<'2026-10-29' for t in trades])),('live',np.array([t['date']>='2026-10-29' for t in trades]))):
        x=r[m]; w=x[x>0]; l=x[x<=0]
        # month stability
        rows.append(dict(variant=name,part=lab,n=len(x),avg=x.mean(),win=(x>0).mean()*100,avgwin=w.mean() if len(w) else 0,avgloss=l.mean() if len(l) else 0,
                         ratio=(w.mean()/-l.mean()) if len(w) and len(l) and l.mean()<0 else np.nan,total=x.sum(),t=x.mean()/x.std(ddof=1)*np.sqrt(len(x))))
S=pd.DataFrame(rows).round(3); out=os.path.dirname(os.path.abspath(__file__)); S.to_csv(os.path.join(out,'r196_variants.csv'),index=False)
pd.set_option('display.width',220); print(S[S.part=='all'].sort_values('avg',ascending=False).to_string(index=False))
print(S[S.part!='all'].pivot(index='variant',columns='part',values=['avg','win','ratio']).round(2).to_string())
# month split for base and best
D=pd.DataFrame([{k:v for k,v in t.items() if k not in ('T','H','L','C')} for t in trades]); 
for name in per: D[name]=per[name]
D['month']=D.date.str[:7]
print(D.groupby('month')[list(V)[:1]+['target 2R','half@1R + rest BE->15:15','stop entry+2%','no stop (15:15)','time 12:30']].mean().round(2).to_string())
# replay vs live drivers
D['base']=D['base (stop 5m-high+0.5%, 15:15)']; D['era']=np.where(D.date<'2026-10-29','replay','live')
print(D.groupby('era')[['gap','nifty_gap','nifty_oc','ncand']].mean().round(4))
D['gapb']=pd.cut(D.gap,[0.02,0.03,0.05,0.08,1]); D['ngb']=pd.cut(D.nifty_gap,[-1,-0.003,0.003,1]); D['nocb']=pd.cut(D.nifty_oc,[-1,-0.003,0.003,1])
for col in ('gapb','ngb','nocb','liq','fo','rank'):
    print(D.groupby([col,'era'],observed=True)['base'].agg(['count','mean']).round(3).unstack().to_string())
D.drop(columns=['gapb','ngb','nocb']).to_csv(os.path.join(out,'r196_trades.csv'),index=False)
