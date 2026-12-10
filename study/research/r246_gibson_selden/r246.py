"""r246: Gibson 'Cycles of Speculation' (1907) + Selden 'Psychology of the Stock Market' (1912) testable rules (subagent extracted, quotes in README).
Nifty daily 2007-26 (data/NIFTY.csv), u500 stocks 2003-26 (survivors, liq>=2cr), excess vs EW, thinned 20d, placebo.
GIB-04 half-year turn calendar; GIB-16 shock day -3% above vs below 200DMA; GIB-12 yearly range;
GIB-17 dull near 52w low (20d vol & ATR at 1y low, within 10% of 52wL); SEL-07 dullness (ATR% & vol at 1y low) general;
SEL-02 after 12m +50%: 20d up-vol/down-vol <1 (top warning); SEL-08 capitulation day (ret<=-3 sd & vol>=2x) -> 5d rally, retest low in 30d;
SEL-11 after 12m +30%: 30d range <=8% (distribution) ; SEL-01 falls faster than rises (Nifty 5% zigzag legs);
SEL-10 Nifty drawdown>=20%: first RSI<30 then +5% bounce -> new low within 60d?; SEL-15 breadth (% u500 >50DMA) >=90 / <=10 -> Nifty 20/60d."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
r=nf.pct_change()*100
def fwdn(h): return (nf.shift(-h)/nf-1)*100
print('=== GIB-04 half-year turn (Nifty 2008-26): 10 trading-day windows')
d=pd.DataFrame({'r':r}); d['m']=d.index.month; d['day']=d.index.day
w=[]
for y in range(2008,2027):
    for mo,lab in ((12,'late Dec'),(6,'late Jun')):
        x=nf[(nf.index.year==y)&(nf.index.month==mo)]
        if len(x)>10: w.append((lab,(x.iloc[-1]/x.iloc[-11]-1)*100))
    for mo,lab in ((1,'early Jan'),(7,'early Jul')):
        x=nf[(nf.index.year==y)&(nf.index.month==mo)]
        if len(x)>10:
            prev=nf[nf.index<x.index[0]].iloc[-1]; w.append((lab,(x.iloc[9]/prev-1)*100))
W=pd.DataFrame(w,columns=['win','ret']); all10=(nf.shift(-10)/nf-1).dropna()*100
print(W.groupby('win').ret.agg(['mean','median','count',lambda s:(s>0).mean()*100]).round(2).to_string(), f"\n all 10d windows mean {all10.mean():.2f} up {(all10>0).mean()*100:.0f}%")
print('\n=== GIB-16 shock day (Nifty <=-3%): fwd 20/60d by 200DMA')
dma=nf.rolling(200).mean(); sh=r<=-3
for lab,k in (('above 200DMA',sh&(nf>dma)),('below 200DMA',sh&(nf<=dma))):
    print(f"{lab}: n{k.sum()} 20d {fwdn(20)[k].mean():+.2f} (up {(fwdn(20)[k]>0).mean()*100:.0f}%) 60d {fwdn(60)[k].mean():+.2f} | all days 20d {fwdn(20).mean():+.2f} 60d {fwdn(60).mean():+.2f}")
print('\n=== GIB-12 Nifty yearly (high-low)/avg and buy-at-year-average best gain')
yy=nf.groupby(nf.index.year).agg(['max','min','mean','last'])
yy['rng%']=(yy['max']-yy['min'])/yy['mean']*100; yy['avg->high%']=(yy['max']/yy['mean']-1)*100
print(yy[['rng%','avg->high%']].describe().round(1).T.to_string())
print('\n=== SEL-01 Nifty 5% zigzag legs: %/day up vs down')
z=nf.values; piv=[0]; dirn=0; ext=0
for i in range(1,len(z)):
    if dirn>=0 and z[i]>z[ext] : ext=i if dirn==1 or dirn==0 else ext
    if dirn==0:
        if z[i]/z[0]-1>=0.05: dirn=1; ext=i
        elif z[i]/z[0]-1<=-0.05: dirn=-1; ext=i
        continue
    if dirn==1:
        if z[i]>z[ext]: ext=i
        elif z[i]/z[ext]-1<=-0.05: piv.append(ext); dirn=-1; ext=i
    else:
        if z[i]<z[ext]: ext=i
        elif z[i]/z[ext]-1>=0.05: piv.append(ext); dirn=1; ext=i
legs=[(z[b]/z[a]-1)*100/(b-a) for a,b in zip(piv[:-1],piv[1:]) if b>a]
L=pd.Series(legs); up=L[L>0]; dn=L[L<0]
lg=[(b-a,(z[b]/z[a]-1)*100) for a,b in zip(piv[:-1],piv[1:]) if b>a]; LG=pd.DataFrame(lg,columns=['days','pct'])
print(f"up legs n{len(up)} median {up.median():.2f}%/day days {LG[LG.pct>0].days.median():.0f} size {LG[LG.pct>0].pct.median():.1f}% | down legs n{len(dn)} median {dn.median():.2f}%/day days {LG[LG.pct<0].days.median():.0f} size {LG[LG.pct<0].pct.median():.1f}%")
print('\n=== SEL-10 false bottoms: Nifty drawdown>=20% episodes, first RSI14<30 then +5% bounce -> new low within 60d?')
dd=nf/nf.cummax()-1
de=nf.diff(); rs=100-100/(1+de.clip(lower=0).ewm(alpha=1/14).mean()/(-de.clip(upper=0)).ewm(alpha=1/14).mean())
inep=dd<=-0.20; res=[]; i=0; idx=nf.index
while i<len(nf):
    if inep.iloc[i]:
        j=i
        while j<len(nf) and dd.iloc[j]<0: j+=1
        seg=range(i,j); fired=False
        for k in seg:
            if rs.iloc[k]<30 and not fired:
                lo=nf.iloc[k:k+1].min(); kk=k
                while kk<j and nf.iloc[kk]<lo*1.05: lo=min(lo,nf.iloc[kk]); kk+=1
                if kk<j:
                    nl=nf.iloc[kk:kk+60].min()<lo
                    res.append((idx[i].date(),idx[kk].date(),bool(nl),round((nf.iloc[min(kk+60,len(nf)-1)]/nf.iloc[kk]-1)*100,1)))
                fired=True
        i=j
    i+=1
print(pd.DataFrame(res,columns=['episode_start','bounce_day','new_low_60d','fwd60%']).to_string(index=False))
# breadth SEL-15
P=N.load(); F,mkt=N.fwd(P,(20,60,120)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
br=((a>a.rolling(50).mean())&liq).sum(axis=1)/liq.sum(axis=1)*100
br=br.reindex(nf.index).ffill()
print('\n=== SEL-15 breadth (% liquid u500 above 50DMA) -> Nifty fwd (first day of each crossing, 20d gap)')
for lab,k in (('>=90',br>=90),('>=80',br>=80),('<=10',br<=10),('<=20',br<=20)):
    k=k&~k.shift(1,fill_value=False); ev=[];last=None
    for t in k[k].index:
        if last is None or (t-last).days>30: ev.append(t); last=t
    f20=fwdn(20).reindex(ev); f60=fwdn(60).reindex(ev)
    print(f"breadth {lab}: n{len(ev)} 20d {f20.mean():+.2f} (up {(f20>0).mean()*100:.0f}%) 60d {f60.mean():+.2f} (up {(f60>0).mean()*100:.0f}%)")
print(f"all days: 20d {fwdn(20).mean():+.2f} 60d {fwdn(60).mean():+.2f}")
# stock-level
pc=a.shift(1); atr=np.maximum(np.maximum(h-l,(h-pc).abs()),(l-pc).abs()).rolling(20).mean()/a
v20=v.rolling(20).mean()
dull=(atr<=atr.rolling(250).min().shift(1)*1.05)&(v20<=v20.rolling(250).min().shift(1)*1.05)&liq.shift(20,fill_value=False)
near_lo=a<=a.rolling(250).min()*1.10
up12=a/a.shift(250)-1
uv=(v.where(a>pc,0)).rolling(20).sum(); dv=(v.where(a<pc,0)).rolling(20).sum(); udr=uv/dv
r1=a.pct_change(fill_method=None); sd=r1.rolling(60).std().shift(1)
cap=(r1<=-3*sd)&(v>=2*v.rolling(50).mean().shift(1))&liq
rng30=a.rolling(30).max()/a.rolling(30).min()-1
rows=[]
T=lambda e:N.thin(e.fillna(False),20)
for nm,ev,pl in (('GIB-17 dull near 52wL',dull&near_lo&liq,near_lo&liq),('SEL-07 dull (ATR&vol 1y low)',dull&liq,liq),
                 ('SEL-02 up12>50% & upvol/dnvol<1',(up12>0.5)&(udr<1)&liq,(up12>0.5)&(udr>=1)&liq),
                 ('SEL-08 capitulation day',cap,liq&(r1<0)),
                 ('SEL-11 up12>30% & 30d range<=8%',(up12>0.3)&(rng30<=0.08)&liq,(up12>0.3)&(rng30>0.08)&liq)):
    rows+=N.evaluate(T(ev),F,nm,hs=(20,60,120),placebo=T(pl))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
# SEL-08 rally/retest
ev=T(cap); lo30=l.rolling(30).min().shift(-30); a5=a.shift(-5)/a-1
print(f"SEL-08 capitulation: 5d raw {a5.where(ev).stack().mean()*100:+.2f}% (all-liquid {a5.where(liq).stack().mean()*100:+.2f}); low taken out within 30d: {(lo30<l).where(ev).stack().mean()*100:.0f}% vs liquid random {(lo30<l).where(T(liq)).stack().mean()*100:.0f}%")
