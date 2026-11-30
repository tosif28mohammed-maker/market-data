# r107 (i157, loss review 27 Nov). RULE WRITTEN BEFORE RESULTS:
# Base = exact engine INTRA_GAPFADE: liq A/B (gap_universe, not AVOID), gap>=2%, short 9:20 (1st candle close),
# stop 1st-candle high*1.005, exit 15:15 close, cost 0.12%. Paper takes top-5 gaps/day.
# Filter F157: SKIP if stock gap >=4% AND Nifty opened flat/down (Nifty open/prev close <= +0.10%)  ['relative-strength gap = real news'].
# Variants: F157b uses Nifty 1st 5-min candle red instead of gap; F157c thresholds Nifty gap <= -0.3%.
# Judge: mean/trade of skipped group vs kept; permutation p; halves (Aug-Sep / Oct-Nov); paper top5 with/without filter.
import glob, os, numpy as np, pandas as pd
R0='/home/claude/market-data'; G=R0+'/data/gapday'
GU=pd.read_csv(R0+'/paper/gap_universe.csv').set_index('symbol')
AV=set(open(R0+'/paper/avoid_liquidity_D.txt').read().split()) if os.path.exists(R0+'/paper/avoid_liquidity_D.txt') else set()
N=pd.read_csv(R0+'/data/NIFTY.csv',parse_dates=[0]); N.columns=['date','open','high','low','close','adj','vol']
N=N.set_index('date').sort_index(); N['pc']=N.close.shift(1); N['ngap']=(N.open/N.pc-1)*100; N['nday']=(N.close/N.pc-1)*100
n5=pd.read_csv(R0+'/data/intraday/NIFTY_5m.csv',parse_dates=['time'])
f0=n5[n5.time.dt.strftime('%H:%M')=='09:15']; first=f0.set_index(f0.time.dt.date)
days=sorted(os.path.basename(f)[:10] for f in glob.glob(G+'/2026-*.csv.gz'))
rows=[]
for day in days:
    X=pd.read_csv(f'{G}/{day}.csv.gz',parse_dates=['time'])
    for sym,z in X.groupby('symbol'):
        if sym in AV or sym not in GU.index or GU.loc[sym,'liq'] not in ('A','B'): continue
        z=z.sort_values('time').reset_index(drop=True)
        if len(z)<60 or z.time.iloc[0].strftime('%H:%M')!='09:15': continue
        g=z.open.iloc[0]/z.prev_close.iloc[0]-1
        if g<0.02: continue
        entry=z.close.iloc[0]; stop=z.high.iloc[0]*1.005; ex=None; why='close'
        for r in z.iloc[1:].itertuples():
            t=r.time.strftime('%H:%M')
            if t>'15:15': break
            if r.high>=stop: ex=stop; why='SL'; break
            if t=='15:15': ex=r.close; break
        if ex is None: ex=z[z.time.dt.strftime('%H:%M')<='15:15'].close.iloc[-1]
        rows.append(dict(day=day,sym=sym,gap=g*100,pnl=(entry/ex-1)*100-0.12,why=why,liq=GU.loc[sym,'liq']))
T=pd.DataFrame(rows); T['d']=pd.to_datetime(T.day)
T['ngap']=T.d.map(N.ngap); T['nday']=T.d.map(N.nday)
fc=pd.Series({pd.Timestamp(k):(v.close<v.open) for k,v in first.iterrows()})
T['nred1']=T.d.map(fc)
T['rk']=T.groupby('day').gap.rank(ascending=False,method='first'); T['top5']=T.rk<=5
T['half']=np.where(T.day<'2026-10-01','Aug-Sep','Oct-Nov')
T.to_csv('trades.csv',index=False)
def s(g):
    w=g.pnl[g.pnl>0]; l=g.pnl[g.pnl<=0]
    return pd.Series({'n':len(g),'mean':g.pnl.mean(),'win%':len(w)/max(len(g),1)*100,'avgW':w.mean(),'avgL':l.mean(),'SL%':(g.why=='SL').mean()*100})
def perm(mask,v,k=5000):
    rng=np.random.default_rng(1); real=v[mask].mean()-v[~mask].mean()
    sims=np.array([v[p].mean()-v[~p].mean() for p in (rng.permutation(mask) for _ in range(k))])
    return round(real,3), round(np.mean(np.abs(sims)>=abs(real)),3)
print('days',len(days),days[0],days[-1],'trades',len(T),'nifty gap missing',T.ngap.isna().sum())
filters={'F157 gap>=4 & Ngap<=+0.1':(T.gap>=4)&(T.ngap<=0.1),
         'F157c gap>=4 & Ngap<=-0.3':(T.gap>=4)&(T.ngap<=-0.3),
         'F157b gap>=4 & Nifty 1st candle red':(T.gap>=4)&(T.nred1==True)}
for univ,U in [('ALL',T),('TOP5 (paper)',T[T.top5])]:
    print('\n=====',univ, s(U).round(2).to_dict())
    for nm,m in filters.items():
        m=m.loc[U.index].fillna(False).values
        print(nm,'| skipped:',s(U[m]).round(2).to_dict(),'| kept:',s(U[~m]).round(2).to_dict(),'| diff,p',perm(m,U.pnl.values))
        for h in ['Aug-Sep','Oct-Nov']:
            hh=(U.half==h).values; print('   ',h,'skip mean',round(U.pnl[m&hh].mean(),3),'n',int((m&hh).sum()),'kept mean',round(U.pnl[~m&hh].mean(),3))
# scenario grid: Nifty gap bucket x stock gap bucket
T['nb']=pd.cut(T.ngap,[-9,-0.3,0.1,0.5,9],labels=['N<=-0.3','N flat','N +0.1..0.5','N>0.5'])
T['gb']=pd.cut(T.gap,[2,4,8,99],labels=['2-4','4-8','8+'])
print('\nGRID mean (n) ALL'); print(T.groupby(['nb','gb'],observed=True).pnl.agg(['size','mean']).round(2).unstack('gb').to_string())
print('\nGRID TOP5'); print(T[T.top5].groupby(['nb','gb'],observed=True).pnl.agg(['size','mean']).round(2).unstack('gb').to_string())
# whole-day Nifty (hindsight) to explain why
T['ndb']=pd.cut(T.nday,[-9,-0.5,0.5,9],labels=['Nday<=-0.5','flat','Nday>=0.5'])
print('\nskip-group by whole-day Nifty (hindsight)'); m=filters['F157 gap>=4 & Ngap<=+0.1'].fillna(False)
print(T[m].groupby('ndb',observed=True).pnl.agg(['size','mean']).round(2).to_string())
# 27 Nov check
print('\n27 Nov top5'); print(T[(T.day=='2026-11-27')&T.top5][['sym','gap','ngap','nred1','pnl','why']].round(2).to_string())
# paper what-if: top5 with replacement
for nm,m in filters.items():
    K=T[~m.fillna(False)].copy(); K['rk2']=K.groupby('day').gap.rank(ascending=False,method='first'); K=K[K.rk2<=5]
    d=K.groupby('day').pnl.sum()
    print('what-if',nm,'trades',len(K),'mean',round(K.pnl.mean(),3),'sum%',round(K.pnl.sum(),1),'worst day',round(d.min(),2))
d=T[T.top5].groupby('day').pnl.sum(); print('paper now trades',int(T.top5.sum()),'mean',round(T[T.top5].pnl.mean(),3),'sum%',round(T[T.top5].pnl.sum(),1),'worst day',round(d.min(),2))
