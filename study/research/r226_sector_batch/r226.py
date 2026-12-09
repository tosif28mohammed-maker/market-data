"""r226 test_queue daily batch 6 (u500 2003-26; sector = data/fund/info.csv sector, sector index = EW of u500 members).
A FC-3EE6B5 stock 50/200 golden cross (fresh) jab sector EW bhi 50>200 -> trade till death cross (max 500d) ; vs golden cross jab sector 50<200.  Excess vs EW market.
B AI-8F26EE Nifty 40d sideways (range<=6%) ke dauran jo shares 60d high tod chuke (RS leaders) -> agle 20/60d excess vs baaki liquid.
E AI-D0B434 sit tight: 20d-high breakout entry; exit (i) +5% target (stop -8%) vs (ii) close<50DMA (stop -8%, max 250d)."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,60)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol').sector
sec=info.reindex(a.columns)
r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5)
SI={}
for s,cols in sec.dropna().groupby(sec.dropna()).groups.items():
    if len(cols)>=8: SI[s]=(1+r1[list(cols)].mean(axis=1).fillna(0)).cumprod()
SIdf=pd.DataFrame(SI); sup=(SIdf.rolling(50).mean()>SIdf.rolling(200).mean())
secup=pd.DataFrame({col:(sup[sec[col]] if sec[col] in sup else pd.Series(np.nan,index=a.index)) for col in a.columns})
s50=a.rolling(50).mean(); s200=a.rolling(200).mean(); gc=(s50>s200)&(s50.shift(1)<=s200.shift(1))&liq&(a.index>=pd.Timestamp('2004-06-01'))[:,None]
mk=np.log1p(mkt.fillna(0)).cumsum().values
Av=a.values; GC=gc.values; SU=secup.values; D=((s50<s200)).values
res={'sector up':[],'sector down':[]}
for i,j in zip(*np.nonzero(GC)):
    if np.isnan(SU[i,j]) or i>=len(Av)-2: continue
    e=Av[i,j]; k=i+1
    while k<len(Av)-1 and k<i+500 and not D[k,j] and not np.isnan(Av[k,j]): k+=1
    if np.isnan(Av[k,j]): k-=1
    ex=(Av[k,j]/e-1)*100-np.expm1(mk[k]-mk[i])*100-0.25
    res['sector up' if SU[i,j]==1 else 'sector down'].append((a.index[i].year,ex,(Av[k,j]/e-1)*100))
for kx,vv in res.items():
    X=pd.DataFrame(vv,columns=['y','ex','raw'])
    w=X.raw[X.raw>0];lo=X.raw[X.raw<=0]
    print(f"A {kx:12s} n{len(X)} excess {X.ex.mean():+.2f} median {X.ex.median():+.2f} | raw win {len(w)/len(X)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} | eras", {f'{a_}-{b_}':round(X.ex[(X.y>=a_)&(X.y<=b_)].mean(),2) for a_,b_ in ((2004,2012),(2013,2020),(2021,2026))})
# B
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close.reindex(a.index).ffill()
side=(n.rolling(40).max()/n.rolling(40).min()-1)<=0.06
lead=(a>=a.rolling(60).max().shift(1)).rolling(40).max().astype(bool)&liq
ms=pd.Series(a.index.to_period('M'),index=a.index); fm=(ms!=ms.shift(1)).values
B=lead&side.values[:,None]&fm[:,None]; Bp=liq&~lead&side.values[:,None]&fm[:,None]
R=pd.DataFrame(N.evaluate(B,F,'B RS leaders in Nifty sideways',hs=(20,60),placebo=Bp)); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
# E
hi20=a.rolling(20).max().shift(1); bo=N.thin(((a>hi20)&liq).fillna(False),20)
Lv=l.values; Hv=h.values; S50=s50.values; t5=[];tm=[]
for i,j in zip(*np.nonzero(bo.values)):
    e=Av[i,j]; r5=rm=None
    for k in range(i+1,min(i+251,len(Av))):
        if np.isnan(Av[k,j]): break
        if r5 is None:
            if Lv[k,j]<=e*0.92: r5=-8.0-np.expm1(mk[k]-mk[i])*100
            elif Hv[k,j]>=e*1.05: r5=5.0-np.expm1(mk[k]-mk[i])*100
        if rm is None:
            if Lv[k,j]<=e*0.92: rm=-8.0-np.expm1(mk[k]-mk[i])*100
            elif Av[k,j]<S50[k,j]: rm=(Av[k,j]/e-1)*100-np.expm1(mk[k]-mk[i])*100
        if r5 is not None and rm is not None: break
    if r5 is not None and rm is not None: t5.append(r5-0.25); tm.append(rm-0.25)
for lab,x in (('E +5% target EXCESS',t5),('E hold <50DMA EXCESS',tm)):
    x=np.array(x); w=x[x>0]; lo=x[x<=0]; print(f"{lab:20s} n{len(x)} avg {x.mean():+.2f}% win {len(w)/len(x)*100:.0f}% avgwin {w.mean():.2f} avgloss {lo.mean():.2f} ratio {w.mean()/-lo.mean():.2f}")
