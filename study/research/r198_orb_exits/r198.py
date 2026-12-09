"""r198: INTRA_ORB (Nifty) exit variants on Kaggle 1-min 2015-May 2026 (+ data/intraday NIFTY_5m for Jun-Dec 2026 not used).
Entry = engine rule: 9:15-9:30 range, first 5-min close (9:30..14:25) beyond range -> entry at that close; SL other side; target 2x range; exit 15:15.
Exits simulated on 1-min bars after entry. Cost 2 Nifty points per round trip (futures slippage+charges, andaza)."""
import os,numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']); m=m.rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute
COST=2.0
days=[]
for d,z in m.groupby('d'):
    z=z[(z.hm>=915)&(z.hm<1530)]
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    orb=z[z.hm<930]; H,L=orb.high.max(),orb.low.min(); rng=H-L
    if rng<=0: continue
    rest=z[z.hm>=930]
    # 5-min closes: bar ending at hm where (minute+1)%5==0 -> close of 1-min bar at :x4/:x9
    b5=rest[(rest.time.dt.minute%5)==4]
    ent=None
    for r in b5.itertuples():
        if r.hm>=1425: break
        if r.close>H: ent=(1,r.close,r.hm); break
        if r.close<L: ent=(-1,r.close,r.hm); break
    if ent is None: continue
    side,e,t0=ent; after=z[z.hm>t0]
    days.append(dict(d=d,side=side,e=e,H=H,L=L,rng=rng,t0=t0,hm=after.hm.values,hi=after.high.values,lo=after.low.values,cl=after.close.values,
                     open=z.open.iloc[0],dclose=z.close.iloc[-1]))
print('days with entry',len(days))
def sim(t,sl='other',tg=2.0,be=None,trail=None,tex=1515,half=None):
    s,e,rng=t['side'],t['e'],t['rng']
    stop={'other':(t['L'] if s==1 else t['H']),'mid':(t['L']+t['H'])/2,'e1r':e-s*rng,'e05r':e-s*0.5*rng}[sl]
    risk=abs(e-stop); tp=e+s*tg*rng if tg else None; hp=e+s*half*risk if half else None
    pos=1.0; got=0.0; best=e
    for hm,hi,lo,cl in zip(t['hm'],t['hi'],t['lo'],t['cl']):
        adv=lo if s==1 else hi; fav=hi if s==1 else lo
        if (s==1 and lo<=stop) or (s==-1 and hi>=stop): return (got+pos*s*(stop-e))-COST, risk
        if hp is not None and pos==1.0 and ((s==1 and hi>=hp) or (s==-1 and lo<=hp)): got+=0.5*s*(hp-e); pos=0.5; stop=e
        if tp is not None and ((s==1 and hi>=tp) or (s==-1 and lo<=tp)): return (got+pos*s*(tp-e))-COST, risk
        best=max(best,hi) if s==1 else min(best,lo)
        if be is not None and abs(best-e)>=be*risk: stop=max(stop,e) if s==1 else min(stop,e)
        if trail is not None and abs(best-e)>=risk: stop=max(stop,best-trail*risk) if s==1 else min(stop,best+trail*risk)
        if hm>=tex: return (got+pos*s*(cl-e))-COST, risk
    return (got+pos*s*(t['cl'][-1]-e))-COST, risk
V={'base (SL other side, tgt 2x rng, 15:15)':{},'tgt 1x':dict(tg=1),'tgt 1.5x':dict(tg=1.5),'tgt 3x':dict(tg=3),'no tgt (15:15)':dict(tg=None),
   'SL mid':dict(sl='mid'),'SL mid + no tgt':dict(sl='mid',tg=None),'BE after 1R':dict(be=1),'BE 1R + no tgt':dict(be=1,tg=None),'trail 1R no tgt':dict(trail=1,tg=None),
   'trail 0.5R no tgt':dict(trail=0.5,tg=None),'half@1R rest BE, tgt 2x':dict(half=1),'half@1R rest BE, no tgt':dict(half=1,tg=None),
   'exit 12:00':dict(tex=1200),'exit 13:30':dict(tex=1330)}
T=pd.DataFrame([{k:v for k,v in t.items() if k not in ('hm','hi','lo','cl')} for t in days])
T['yr']=T.d.dt.year; T['era']=pd.cut(T.yr,[2014,2018,2021,2024,2027],labels=['2015-18','2019-21','2022-24','2025-26'])
rows=[]
for n,kw in V.items():
    res=[sim(t,**kw) for t in days]; T[n]=[r[0] for r in res]; T[n+'_R']=[r[0]/r[1] if r[1]>0 else np.nan for r in res]
    for era in ['ALL','2015-18','2019-21','2022-24','2025-26']:
        x=T[n] if era=='ALL' else T.loc[T.era==era,n]; w=x[x>0]; l=x[x<=0]
        rows.append(dict(variant=n,era=era,n=len(x),avg_pts=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),avgR=(T[n+'_R'] if era=='ALL' else T.loc[T.era==era,n+'_R']).mean(),t=x.mean()/x.std()*np.sqrt(len(x))))
S=pd.DataFrame(rows).round(2); pd.set_option('display.width',220)
print(S[S.era=='ALL'].sort_values('avg_pts',ascending=False).to_string(index=False))
print(S.pivot(index='variant',columns='era',values='avg_pts').to_string())
print(S.pivot(index='variant',columns='era',values='win').round(0).to_string())
print(S.pivot(index='variant',columns='era',values='ratio').to_string())
# range-size filter (rng relative to open)
T['rngp']=T.rng/T.open*100; T['rq']=pd.qcut(T.rngp,4,labels=['small','m1','m2','big'])
print(T.groupby(['rq','era'],observed=True)['base (SL other side, tgt 2x rng, 15:15)'].mean().round(1).unstack().to_string())
print(T.groupby(['rq','era'],observed=True)['no tgt (15:15)'].mean().round(1).unstack().to_string())
T['entry_t']=pd.cut(T.t0,[929,1000,1100,1430],labels=['9:30-10','10-11','11-14:30'])
print(T.groupby(['entry_t','era'],observed=True)['base (SL other side, tgt 2x rng, 15:15)'].mean().round(1).unstack().to_string())
dd=os.path.dirname(os.path.abspath(__file__)); S.to_csv(f'{dd}/r198_variants.csv',index=False); T.to_csv(f'{dd}/r198_trades.csv',index=False)
