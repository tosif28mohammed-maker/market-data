# r108 (i146) OPEC+ decision day -> Indian oil stocks. RULE WRITTEN BEFORE RESULTS:
# d0 = first NSE trading day whose date > announcement date (weekend/evening decisions) -- for weekday decisions announced during
# Europe afternoon India is closed, so d0 = next day too. Pre = close of last NSE day <= announcement date - 1? use close of day before d0.
# Measure excess vs NIFTY (stock - Nifty), close-to-close: day0 (pre->d0), d1-5 (d0 close -> d5 close; tradeable after seeing d0).
# Groups: upstream ONGC,OIL; OMC BPCL,HINDPETRO,IOC; RELIANCE; users ASIANPAINT,INDIGO(from 2015),APOLLOTYRE.
# Split by type (cut/hike/hold) AND by Brent reaction (Brent first close after decision vs last close before: up>+1%, down<-1%, flat).
# Chance: 3000 random sets of same number of NSE days (placebo), share of |placebo mean| >= |real| for group mean.
# Trade bar: d1-5 continuation must beat cost 0.25% and placebo; n is small (35 events) -> at most 'analysis'.
import pandas as pd, numpy as np, gzip
U='/home/claude/u500/u500/daily/'; R0='/home/claude/market-data/data/'
def ld(p, gz=True):
    d=pd.read_csv(p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    px=d['adj'].where(d['adj']>0, d['close']); r=px.pct_change(); px=px[(r.abs()<0.4)|r.isna()]; return px
N=ld(R0+'NIFTY.csv'); B=ld(R0+'global/CMD_BRENT.csv')
G={'upstream':['ONGC','OIL'],'OMC':['BPCL','HINDPETRO','IOC'],'RELIANCE':['RELIANCE'],'users':['ASIANPAINT','INDIGO','APOLLOTYRE']}
S={s:ld(U+s+'.csv.gz') for g in G.values() for s in g}
E=pd.read_csv('opec_events.csv',parse_dates=['date'])
idx=N.index
def ex_ret(s, a, b):  # excess return between NSE dates a,b (indices into idx)
    p=S[s]; da,db=idx[a],idx[b]
    if da not in p.index or db not in p.index: return np.nan
    return (p[db]/p[da]-1 - (N[db]/N[da]-1))*100
rows=[]
for e in E.itertuples():
    i0=idx.searchsorted(e.date, side='right')  # first NSE day > date
    if i0+5>=len(idx) or i0<1: continue
    bb=B[B.index<=e.date]; ba=B[B.index>e.date]
    br=(ba.iloc[0]/bb.iloc[-1]-1)*100 if len(bb) and len(ba) else np.nan
    for g,ss in G.items():
        for s in ss:
            rows.append(dict(date=e.date,type=e.type,brent=br,grp=g,sym=s,d0=ex_ret(s,i0-1,i0),d15=ex_ret(s,i0,i0+5)))
T=pd.DataFrame(rows).dropna(subset=['d0']); T['bre']=pd.cut(T.brent,[-99,-1,1,99],labels=['Brent<-1','flat','Brent>+1'])
T.to_csv('r108_rows.csv',index=False)
pd.set_option('display.width',200)
print('events',T.date.nunique()); print(T.drop_duplicates('date')[['date','type','brent']].round(2).to_string(index=False))
for key in ['type','bre']:
    print('\n== by',key,' mean excess % (n events)')
    print(T.groupby([key,'grp'],observed=True)[['d0','d15']].mean().round(2).unstack('grp').to_string())
    print(T.groupby(key,observed=True).date.nunique().to_string())
# placebo
rng=np.random.default_rng(7)
cand=np.arange(300,len(idx)-6)
cand=cand[idx[cand]>=pd.Timestamp('2016-06-01')]
def grp_mean(i0s,g,col):
    v=[]
    for i0 in i0s:
        for s in G[g]:
            v.append(ex_ret(s,i0-1,i0) if col=='d0' else ex_ret(s,i0,i0+5))
    return np.nanmean(v)
print('\n== chance check (placebo random days, 2000 sets)')
for key,lab in [('type','cut'),('type','hike'),('bre','Brent>+1'),('bre','Brent<-1')]:
    sub=T[T[key]==lab]; ne=sub.date.nunique()
    for g in ['upstream','OMC']:
        for col in ['d0','d15']:
            real=sub[sub.grp==g][col].mean()
            sims=np.array([grp_mean(rng.choice(cand,ne,replace=False),g,col) for _ in range(400)])
            print(f'{lab:9s} {g:9s} {col:4s} n_ev {ne:2d} real {real:+.2f}  placebo sd {sims.std():.2f}  p {np.mean(np.abs(sims-sims.mean())>=abs(real-sims.mean())):.3f}')
# era split for Brent-reaction d0 on upstream
T['era']=np.where(T.date<'2021-01-01','2016-20','2021-26')
print('\n== era x Brent reaction, upstream & OMC d0/d15')
print(T[T.grp.isin(['upstream','OMC'])].groupby(['era','bre','grp'],observed=True)[['d0','d15']].mean().round(2).to_string())
