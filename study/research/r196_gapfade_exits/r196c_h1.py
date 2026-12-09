"""r196c: GAPFADE on intraday_hist h1 bars (Nov 2023 - Nov 2026, same feed as live 5m). gap-up>=2% (first bar open / prev day last close),
universe = paper/gap_universe.csv (A/B) minus liquidity D, top-5 gaps/day, cost 0.12%. Stop-or-close exits are exact with hourly bars when entry is a bar open."""
import os,glob,numpy as np,pandas as pd
R='/home/claude/market-data'; H='/home/claude/ih/intra/h1'
GU=pd.read_csv(f'{R}/paper/gap_universe.csv').set_index('symbol')
AV={l.strip() for l in open(f'{R}/paper/avoid_liquidity_D.txt') if l.strip() and not l.startswith('#')}
recs=[]
for f in glob.glob(f'{H}/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if s in AV or s not in GU.index: continue
    z=pd.read_csv(f,parse_dates=[0]); z.columns=['time','open','high','low','close','vol']
    z=z.dropna(); z['d']=z.time.dt.normalize(); z['hh']=z.time.dt.strftime('%H:%M')
    g=z.groupby('d')
    first=g.first(); last=g.last()
    pc=last.close.shift(1)
    gap=first.open/pc-1
    for d in gap.index[(gap>=0.02)&(gap<0.2)]:
        b=z[z.d==d]
        if len(b)<6 or b.hh.iloc[0]!='09:15': continue
        recs.append(dict(date=d,sym=s,gap=gap[d],liq=GU.loc[s,'liq'],O=b.open.values,Hh=b.high.values,L=b.low.values,C=b.close.values,TT=b.hh.values))
D=pd.DataFrame(recs); D['rk']=D.groupby('date').gap.rank(ascending=False,method='first'); D['ncand']=D.groupby('date').gap.transform('size')
D=D[D.rk<=5].reset_index(drop=True); print('trades',len(D),'days',D.date.nunique(),D.date.min().date(),D.date.max().date())
COST=0.12
def run(t,ent=0,stop=0.02,tex=None,need_red=False):
    O,Hh,L,C,T=t.O,t.Hh,t.L,t.C,t.TT
    if need_red and not C[0]<O[0]: return np.nan
    e=O[ent]; sp=e*(1+stop) if stop else np.inf
    for i in range(ent,len(O)):
        if tex and T[i]>=tex: return (e-O[i])/e*100-COST
        if Hh[i]>=sp: return (e-sp)/e*100-COST
    return (e-C[-1])/e*100-COST
V={'open, stop 1%':dict(stop=0.01),'open, stop 2%':dict(stop=0.02),'open, stop 3%':dict(stop=0.03),'open, stop 5%':dict(stop=0.05),'open, no stop':dict(stop=None),
   'open, stop 2%, exit 12:15':dict(tex='12:15'),'open, stop 2%, exit 14:15':dict(tex='14:15'),
   '10:15 if 1st hr red, stop 2%':dict(ent=1,need_red=True),'10:15 all, stop 2%':dict(ent=1),'10:15 if red, stop 3%':dict(ent=1,need_red=True,stop=0.03)}
D['half']=np.where(D.date<'2025-05-15','H1 (Nov23-May25)','H2 (May25-Nov26)')
rows=[]
for n,kw in V.items():
    r=D.apply(lambda t: run(t,**kw),axis=1); D[n]=r
    for lab,m in (('all',D.index==D.index),('H1',D.half.str.startswith('H1')),('H2',D.half.str.startswith('H2')),('last6m',D.date>='2026-05-01')):
        x=r[m].dropna(); w=x[x>0]; l=x[x<=0]
        rows.append(dict(variant=n,part=lab,n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),worst=x.min(),t=x.mean()/x.std()*np.sqrt(len(x))))
S=pd.DataFrame(rows).round(2); pd.set_option('display.width',200)
print(S.pivot(index='variant',columns='part',values=['avg','win','ratio']).to_string())
print(S[S.part=='all'].to_string(index=False))
D['ym']=D.date.dt.to_period('Q')
print(D.groupby('ym')[['open, stop 2%','open, no stop','10:15 if 1st hr red, stop 2%']].agg(['mean','count']).round(2).to_string())
for col,b in (('gap',[0.02,0.03,0.05,0.08,0.2]),('ncand',[0,10,30,60,500])):
    print(D.groupby([pd.cut(D[col],b),'half'],observed=True)['open, stop 2%'].agg(['count','mean']).round(2).unstack().to_string())
print(D.groupby(['liq','half'])['open, stop 2%'].agg(['count','mean']).round(2).unstack())
d=os.path.dirname(os.path.abspath(__file__)); S.to_csv(f'{d}/r196c_h1.csv',index=False)
D.drop(columns=['O','Hh','L','C','TT']).to_csv(f'{d}/r196c_trades.csv',index=False)
