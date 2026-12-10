"""r254: Harper/Brandenburg/Duguid stock-level rules (u500 2003-26 survivors, liq>=2cr, excess vs EW, thinned, placebo).
PSY-05/PSE-05 yield anchor: TTM dividend yield (from adj/close jumps) vs own 5y median: <=0.5x (sell) / >=1.5x (buy) -> 120/250d
PSY-07 up>=50% in 126d & 20d avg vol >=2x 120d avg -> 20/60d (placebo: up>=50% & vol <1.2x)
TSE-01 gap up >=4% & vol>=2x -> 5/20d (placebo: gap up 1-2%); mirror gap down
PSE-03 grid depth: how often a dividend payer falls >22% below 250DMA, and days until back to 250DMA (info)"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
P=N.load(); F,mkt=N.fwd(P,(5,20,60,120,250)); a=P['a']; c=P['c']; v=P['v']; o=P['o']
liq=((c*v).rolling(20).mean()>2e7)
ratio=a/c; dy=(ratio/ratio.shift(1)-1).where(lambda x:(x>0.002)&(x<0.2)).fillna(0)
ttm=dy.rolling(250).sum()*100
payer=ttm>0.3
med5=ttm.where(payer).rolling(1250,min_periods=750).median()
rel=ttm/med5
lowY=payer&(rel<=0.5)&liq; highY=payer&(rel>=1.5)&liq; plY=payer&(rel>=0.8)&(rel<=1.25)&liq
up=a/a.shift(126)-1; vr=v.rolling(20).mean()/v.rolling(120).mean()
S7=(up>=0.5)&(vr>=2)&liq; S7p=(up>=0.5)&(vr<1.2)&liq
gap=o/a.shift(1)*(a/a)-1  # o is adj-scaled open
gap=P['o']/P['a'].shift(1)-1
vb=v>=2*v.rolling(50).mean().shift(1)
GU=(gap>=0.04)&vb&liq; GUp=(gap>=0.01)&(gap<0.02)&liq; GD=(gap<=-0.04)&vb&liq; GDp=(gap<=-0.01)&(gap>-0.02)&liq
T=lambda e:N.thin(e.fillna(False),20)
rows=[]
for nm,ev,pl,hs in (('PSY-05 yield <=0.5x own 5y median',lowY,plY,(120,250)),('PSE-05 yield >=1.5x own 5y median',highY,plY,(120,250)),
                    ('PSY-07 +50% 6m & vol 2x',S7,S7p,(20,60)),('TSE-01 gap up>=4% vol2x',GU,GUp,(5,20)),('TSE-01 gap down<=-4% vol2x',GD,GDp,(5,20))):
    rows+=N.evaluate(T(ev),F,nm,hs=hs,placebo=T(pl))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
print('\n=== PSE-03 grid depth (dividend payers, liquid)')
d250=a/a.rolling(250).mean()-1
deep=payer&liq&(d250<=-0.22); first=deep&~deep.shift(1,fill_value=False)
ev=N.thin(first.fillna(False),250)
A=a.values; M=a.rolling(250).mean().values; days=[]
for i,j in zip(*np.nonzero(ev.values)):
    k=i
    while k<len(A) and not (A[k,j]>=M[k,j]): k+=1
    days.append(k-i if k<len(A) else np.nan)
dd=pd.Series(days)
yrs_payer=(payer&liq).sum().sum()/250
print(f"episodes {len(dd)} per 100 payer-years {len(dd)/yrs_payer*100:.1f}; days back to 250DMA median {dd.median():.0f}, 75% {dd.quantile(.75):.0f}, never (till now) {dd.isna().mean()*100:.0f}%")
