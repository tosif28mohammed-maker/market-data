"""r187 (8 Dec 2026) idea i229: Kospi/Taiwan >=4% fall day -> India next 1/5/20 days.
RULE (written before results): event = KOSPI or TAIEX close-to-close <= -4%; de-cluster 10 trading days.
Entry = Sensex close of the same calendar day (Asia closes ~12:00 IST). Measure Sensex fwd 1/5/20d,
Sensex minus KOSPI fwd 20d (rotation), vs all-days baseline and shuffle (random same-n date sets, 5000x).
Trade: buy at entry, stop -3%, target +6% (2:1) within 20d, cost 0.25%.
Scenarios: India same-day reaction (up/flat >-0.5, mild -0.5..-2, big <=-2); circumstances: Sensex>200DMA,
US S&P prior day <=-1.5%, VIX (India VIX from 2008) above 200DMA. Eras 1998-2012 / 2013-26 / AI 2023-26."""
import pandas as pd, numpy as np
G='data/global/'
def L(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); s=d['adj'].where(d['adj']>0,d['close']); return s[s.pct_change().abs().fillna(0)<0.4]
ks,tw,sx,sp=L(G+'KR_KOSPI.csv'),L(G+'TW_TAIEX.csv'),L(G+'IN_SENSEX.csv'),L(G+'US_SP500.csv')
vix=L('data/INDIAVIX.csv')
sxd=pd.read_csv(G+'IN_SENSEX.csv',parse_dates=['date']).set_index('date')
idx=sx.index
r=lambda s: s.pct_change()*100
kr=r(ks).reindex(idx); tr=r(tw).reindex(idx); spr=r(sp).shift(0)
# US day before India date: last US close strictly before
spr_prev=spr.reindex(idx,method=None)
us_prev=pd.Series([spr.loc[:d-pd.Timedelta(days=1)].iloc[-1] if len(spr.loc[:d-pd.Timedelta(days=1)]) else np.nan for d in idx],index=idx)
f={h:(sx.shift(-h)/sx-1)*100 for h in (1,5,20)}
ksi=ks.reindex(idx,method='ffill')
rot20=f[20]-(ksi.shift(-20)/ksi-1)*100
d0=r(sx)
dma=sx.rolling(200).mean()
vixi=vix.reindex(idx,method='ffill'); vdma=vixi.rolling(200).mean()
ev_raw=((kr<=-4)|(tr<=-4)).fillna(False)
ev=[];last=-99
for i,v in enumerate(ev_raw.values):
    if v and i-last>=10: ev.append(idx[i]); last=i
ev=pd.DatetimeIndex(ev); ev=ev[ev>='1998-01-01']; ev=ev[ev<=idx[-21]]
# trade sim
hi=sxd['high'].reindex(idx); lo=sxd['low'].reindex(idx)
def trade(d):
    i=idx.get_loc(d); e=sx.iloc[i]
    for j in range(i+1,min(i+21,len(idx))):
        if lo.iloc[j]<=e*0.97: return -3-0.25,'stop'
        if hi.iloc[j]>=e*1.06: return 6-0.25,'tgt'
    return (sx.iloc[min(i+20,len(idx)-1)]/e-1)*100-0.25,'time'
T=pd.DataFrame(index=ev)
T['kr']=kr[ev].round(1);T['tw']=tr[ev].round(1);T['d0']=d0[ev].round(2);T['us_prev']=us_prev[ev].round(2)
for h in (1,5,20): T[f'f{h}']=f[h][ev].round(2)
T['rot20']=rot20[ev].round(2);T['above200']=(sx>dma)[ev];T['vix_hi']=(vixi>vdma)[ev].where(vixi[ev].notna())
tt=[trade(d) for d in ev];T['tr']=[a for a,b in tt];T['how']=[b for a,b in tt]
T['scen']=pd.cut(T.d0,[-99,-2,-0.5,99],labels=['big_dn','mild_dn','flat_up'])
T.to_csv('study/research/r187_asia_crash_india/events.csv')
base={h:f[h].loc['1998':idx[-21]].dropna() for h in (1,5,20)}
rng=np.random.default_rng(7)
def chance(col,h,sub):
    n=len(sub); b=base[h].values; m=np.array([rng.choice(b,n,replace=False).mean() for _ in range(5000)])
    obs=sub[col].mean(); return round(obs,2),round(b.mean(),2),round((m>=obs).mean(),3)
print('events',len(T)); out=[]
for name,s in [('ALL',T),('1998-2012',T.loc[:'2012']),('2013-26',T.loc['2013':]),('2023-26',T.loc['2023':])]:
    if len(s)<3: continue
    row=dict(set=name,n=len(s))
    for h in (1,5,20):
        o,b,p=chance(f'f{h}',h,s); row[f'f{h}']=o; row[f'base{h}']=b; row[f'p{h}']=p
    row['up20%']=round((s.f20>0).mean()*100); row['rot20']=round(s.rot20.mean(),2)
    row['tgt%']=round((s.how=='tgt').mean()*100); row['stop%']=round((s.how=='stop').mean()*100); row['tr_avg']=round(s.tr.mean(),2)
    out.append(row)
print(pd.DataFrame(out).to_string())
print('\nSCENARIOS (India same-day reaction)')
print(T.groupby('scen',observed=True).agg(n=('f20','size'),f5=('f5','mean'),f20=('f20','mean'),up20=('f20',lambda x:(x>0).mean()*100),tgt=('how',lambda x:(x=='tgt').mean()*100),tr=('tr','mean')).round(2))
for c in ['above200','vix_hi']:
    print('\n',c);print(T.groupby(c).agg(n=('f20','size'),f20=('f20','mean'),up20=('f20',lambda x:(x>0).mean()*100),tgt=('how',lambda x:(x=='tgt').mean()*100),tr=('tr','mean')).round(2))
T['us_dn']=T.us_prev<=-1.5
print('\n us_prev<=-1.5');print(T.groupby('us_dn').agg(n=('f20','size'),f20=('f20','mean'),up20=('f20',lambda x:(x>0).mean()*100),tr=('tr','mean')).round(2))
for era,s in [('98-12',T.loc[:'2012']),('13-26',T.loc['2013':])]:
    print(era,s.groupby('scen',observed=True).f20.agg(['size','mean']).round(2).to_dict())
print(T.tail(12).to_string())
print('\n--- CONTROL: India days with same-day move matched, no Asia crash')
nonev=~ev_raw
for lo_,hi_,lab in [(-99,-2,'big_dn'),(-2,-0.5,'mild_dn'),(-0.5,99,'flat_up')]:
    m=(d0>lo_)&(d0<=hi_)&nonev; m=m&(idx>='1998')&(idx<=idx[-21])
    e=T[T.scen==lab]
    print(lab,'event f1',round(e.f1.mean(),2),'win',round((e.f1>0).mean()*100),'| control f1',round(f[1][m].mean(),2),'win',round((f[1][m]>0).mean()*100),'n',int(m.sum()))
print('f1 win% all events',round((T.f1>0).mean()*100),' median',T.f1.median())
print('above200 check, last sx/dma', sx.iloc[-1], dma.iloc[-1], sx.index[-1])
print('by year-half f1:', T.groupby(T.index.year//5*5).f1.agg(['size','mean']).round(2).to_dict())
print('\n--- KEY: event & India d0<=-0.5 -> next day, vs control (India d0<=-0.5, no Asia crash), shuffle')
E=T[T.d0<=-0.5]; ctrl=f[1][(d0<=-0.5)&nonev&(idx>='1998')&(idx<=idx[-21])].dropna()
sims=np.array([rng.choice(ctrl.values,len(E)).mean() for _ in range(5000)])
print('n',len(E),'f1',round(E.f1.mean(),2),'win',round((E.f1>0).mean()*100),'ctrl',round(ctrl.mean(),2),'p',(sims>=E.f1.mean()).mean())
for n_,s in [('98-12',E.loc[:'2012']),('13-26',E.loc['2013':]),('23-26',E.loc['2023':])]:
    print(n_,len(s),round(s.f1.mean(),2),'win',round((s.f1>0).mean()*100),'f5',round(s.f5.mean(),2))
E2=E.copy(); E2['us_dn']=E2.us_prev<=-1.5
print(E2.groupby('us_dn').f1.agg(['size','mean',lambda x:(x>0).mean()*100]).round(2))
print('avg win',round(E.f1[E.f1>0].mean(),2),'avg loss',round(E.f1[E.f1<=0].mean(),2))
