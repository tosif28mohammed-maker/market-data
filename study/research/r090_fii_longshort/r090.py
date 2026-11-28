"""r090 (28 Nov 2026): FII index-futures long% (participant OI, NSE 2012-26) -> Nifty/BankNifty next 5/20/60 days.
RULE written before results:
 A) level: FII long% bucket (<20, 20-35, 35-50, 50-65, >=65) and trailing-250d percentile (<=10%, >=90%).
 B) change: 5-day change in long% >= +8pp (short covering) / <= -8pp (fresh shorts).
 C) retail (client) long% of index futures, trailing pct extremes (contrarian?).
 Forward returns from close of signal day (data published after close -> use NEXT day close as entry to be safe).
 Events: non-overlapping (cooldown = horizon). Scenarios: Nifty above/below 200DMA, VIX high/low, era 2012-18 / 2019-26.
 Chance: circular-shift the signal series 500x, compare mean fwd20.
"""
import pandas as pd, numpy as np
R='/home/claude/market-data/data/'
p=pd.read_csv(R+'fii/participant_index_fut.csv',parse_dates=['date']).set_index('date').sort_index()
p=p[~p.index.duplicated()]
def px(n):
    d=pd.read_csv(R+n+'.csv',parse_dates=['date']).set_index('date'); c=d['adj'].where(d['adj']>0,d['close']); return c[~c.index.duplicated()].sort_index()
nf=px('NIFTY'); bn=px('BANKNIFTY'); vix=px('INDIAVIX')
ix=p.index.intersection(nf.index)
p=p.loc[ix]
L=p['fii_long_pct']; CL=100*p.client_fl/(p.client_fl+p.client_fs); DL=100*p.dii_fl/(p.dii_fl+p.dii_fs); PL=100*p.pro_fl/(p.pro_fl+p.pro_fs)
nfa=nf.reindex(nf.index); 
def fwd(s,h):
    s=s.reindex(nf.index).ffill(); e=s.shift(-1); x=s.shift(-1-h)  # entry next close
    return (x/e-1).reindex(ix)*100
F={h:fwd(nf,h) for h in (5,20,60)}; FB={h:fwd(bn,h) for h in (5,20,60)}
dma=(nf/nf.rolling(200).mean()-1).reindex(ix); v=vix.reindex(ix).ffill(); vmed=v.rolling(250,min_periods=100).median()
pct=lambda s: s.rolling(250,min_periods=120).apply(lambda a:(a[:-1]<a[-1]).mean(),raw=True)
LP=pct(L); CP=pct(CL); ch5=L.diff(5)
def events(mask,cool):
    out=[];last=None
    for d in mask[mask.fillna(False)].index:
        i=ix.get_loc(d)
        if last is None or i-last>=cool: out.append(d); last=i
    return pd.DatetimeIndex(out)
def row(name,mask,h=20,cool=20):
    ev=events(mask,cool); f=F[h].reindex(ev).dropna(); fb=FB[h].reindex(ev).dropna()
    base=F[h].dropna()
    e1=f[f.index<'2019-01-01']; e2=f[f.index>='2019-01-01']
    up=f[dma.reindex(f.index)>0]; dn=f[dma.reindex(f.index)<=0]
    return dict(rule=name,h=h,N=len(f),mean=f.mean(),med=f.median(),hit=(f>0).mean()*100,base=base.mean(),basehit=(base>0).mean()*100,
                bn=fb.mean(),era12_18=f'{e1.mean():.2f}({len(e1)})',era19_26=f'{e2.mean():.2f}({len(e2)})',
                above200=f'{up.mean():.2f}({len(up)})',below200=f'{dn.mean():.2f}({len(dn)})')
rules={'L<20':L<20,'L20-35':(L>=20)&(L<35),'L35-50':(L>=35)&(L<50),'L50-65':(L>=50)&(L<65),'L>=65':L>=65,
       'Lpct<=10':LP<=0.10,'Lpct>=90':LP>=0.90,'ch5>=+8':ch5>=8,'ch5<=-8':ch5<=-8,
       'Client pct>=90':CP>=0.90,'Client pct<=10':CP<=0.10,
       'L<20 & ch5>=+5':(L<20)&(ch5>=5)}
out=[]
for h in (5,20,60):
    for k,m in rules.items(): out.append(row(k,m,h,cool=h))
T=pd.DataFrame(out); pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(T.round(2).to_string())
# chance: circular shift
rng=np.random.default_rng(1); print('\nCHANCE (circular shift 500x, fwd20 mean, cool20):')
for k in ['Lpct<=10','Lpct>=90','ch5>=+8','ch5<=-8','Client pct>=90','Client pct<=10','L<20']:
    m=rules[k].fillna(False).values; real=row(k,rules[k])['mean']; sims=[]
    for i in range(500):
        sh=rng.integers(200,len(m)-200); ms=pd.Series(np.roll(m,sh),index=ix)
        ev=events(ms,20); sims.append(F[20].reindex(ev).dropna().mean())
    sims=np.array(sims); print(f'{k:16s} real {real:.2f}  chance mean {sims.mean():.2f}  p(sim>=real) {(sims>=real).mean():.3f} p(sim<=real) {(sims<=real).mean():.3f}')
print('\nNOW', L.index[-1].date(), 'FII long%',L.iloc[-1],'pct250',round(LP.iloc[-1],3),'ch5',round(ch5.iloc[-1],2),'client long%',round(CL.iloc[-1],1),'client pct',round(CP.iloc[-1],3),'DII long%',round(DL.iloc[-1],1),'Pro',round(PL.iloc[-1],1),'Nifty vs200',round(dma.iloc[-1]*100,1))
print('years long% median:'); print(L.groupby(L.index.year).median().round(1).to_dict())
T.to_csv('/home/claude/market-data/study/research/r090_fii_longshort/table.csv',index=False)
