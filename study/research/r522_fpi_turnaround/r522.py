"""r522 / i449 (30 Dec 2026) FPI 'palta saal': pichhle 12 mahine (m-13..m-2) bhaari bikri + pichhle 2 mahine (m-1,m) bhaari kharid -> aage?
NIYAM PEHLE LIKHA: data fii_monthly_tapetide 2014-01..2026-11 (FPI net cr). Mahina m ke ant par:
 SELL12 = sum(m-13..m-2) ; BUY2 = sum(m-1..m). Signal: SELL12 < 0 aur us samay tak ke itihaas (expanding, min 24 mahine) ke neeche 1/3 me,
 aur BUY2 > 0 aur expanding upar 1/3 me. Signal ke baad 6 mahine naya signal nahi (non-overlap).
 Outcome: agle 3 / 6 / 12 mahine Nifty return (div bina) vs sab mahine ka ausat (bootstrap p); aur bade (turnover rank 1-100) vs mid/small (101-600) EW (survfree panel, Oct-2026 tak).
 Aarthik kaaran: FPI kam-vazan (underweight) ke baad palat kar aate hain to kai mahine kharid chalti hai (flow persistence, Froot-O'Connell-Seasholes 2001), aur wo bade share kharidte hain.
 Dev = signal ..2024-06; holdout = baad ke (aaj ka Nov/Dec 2026 signal -> forward). PASS: dev 6m excess > 0 ka bootstrap p<0.05 aur dono aadhe (2014-18/2019-24) me sahi disha; n chhota -> zyada se zyada UNCLEAR."""
import numpy as np,pandas as pd,os,sys
RT='/home/claude/market-data'
f=pd.read_csv(RT+'/data/fii/fii_monthly_tapetide.csv');f.index=pd.PeriodIndex(f.month,freq='M');f=f.fii_net_cr
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nm=nf.resample('ME').last();nm.index=nm.index.to_period('M')
S12=f.shift(2).rolling(12).sum();B2=f.rolling(2).sum()
sig=[];last=None
for i,m in enumerate(f.index):
    h12=S12.iloc[:i+1].dropna();h2=B2.iloc[:i+1].dropna()
    if len(h12)<24: continue
    ok=S12.iloc[i]<0 and S12.iloc[i]<=h12.quantile(1/3) and B2.iloc[i]>0 and B2.iloc[i]>=h2.quantile(2/3)
    if ok and (last is None or (m-last).n>=6): sig.append(m);last=m
fw=lambda k:(nm.shift(-k)/nm-1)*100
out=pd.DataFrame({f'N{k}m':fw(k) for k in (3,6,12)})
# bade vs mid/small
try:
    R,TV,ON=pd.read_pickle('/tmp/surv_panel.pkl');T60=TV.rolling(125,min_periods=60).median();me=R.resample('ME').last().index
    rk=T60.resample('ME').last().rank(axis=1,ascending=False);Rm=(1+R.fillna(0)).resample('ME').prod()-1;Rm=Rm.where(ON.astype(int).resample('ME').max()>0)
    L=Rm.where(rk.shift(1)<=100).mean(axis=1);M=Rm.where((rk.shift(1)>100)&(rk.shift(1)<=600)).mean(axis=1);d=(L-M);d.index=d.index.to_period('M')
    for k in (3,6): out[f'L-M{k}m']=d[::-1].rolling(k).sum()[::-1].shift(-1)*100
except Exception as e: print('panel nahi',e)
print('signal mahine:',[str(m) for m in sig])
ev=out.reindex(sig);print(ev.round(2).to_string())
base=out[(out.index<=pd.Period('2024-06','M'))&(out.index>=pd.Period('2016-01','M'))]
dev=ev[ev.index<=pd.Period('2024-06','M')];rng=np.random.default_rng(0)
for c in out:
    x=dev[c].dropna();b=base[c].dropna()
    if len(x)==0: continue
    bs=np.array([rng.choice(b.values,len(x)).mean() for _ in range(5000)])
    print(f'{c}: dev n{len(x)} ausat {x.mean():+.2f} vs sab mahine {b.mean():+.2f} | p(mauka>=) {(bs>=x.mean()).mean():.3f} | jeet% {100*(x>0).mean():.0f}')
print('aaj:',f.tail(4).round(0).to_dict(),'S12',round(S12.iloc[-1]),'B2',round(B2.iloc[-1]))
ho=ev[ev.index>pd.Period('2024-06','M')];print('HOLDOUT:',ho.round(2).to_dict('index'))
# kyon: har signal ka mahaul
for m in sig:
    t=m.to_timestamp('M');n0=nf[:t];print(m,'Nifty 200DMA upar' if n0.iloc[-1]>n0.rolling(200).mean().iloc[-1] else '200DMA neeche','| high se',round((n0.iloc[-1]/n0[-252:].max()-1)*100,1),'%')
