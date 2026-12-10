"""r247: Gibson/Selden queue rules testable with price data (u500 2003-26 survivors, liq>=2cr; industry = data/fund/info.csv today).
GIB-03 Nifty drawdowns>=20%: cyclical vs defensive EW groups peak-to-trough ratio
GIB-05 Nifty>200DMA: hold top industry by 3m return (>=5 liquid names) next month vs EW market
SEL-03 downtrend stock (<200DMA, 120d<=-20%): first day 20d up-vol > down-vol -> 60/120d vs downtrend placebo
SEL-04 Nifty gap-down day (open<=-0.7%): stock closes >= prev close -> 20d vs stocks that fell same day
GIB-14 ex-dividend (from adj/close jumps): buy ex-day close -> 5/20d; pre-ex 10d run-up (excess t-10..t-1)
SEL-17 liquid vs less-liquid: 60d max swing % (info)"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
P=N.load(); F,mkt=N.fwd(P,(5,20,60,120)); a=P['a']; c=P['c']; v=P['v']; o=P['o']
liq=((c*v).rolling(20).mean()>2e7); r1=a.pct_change(fill_method=None)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol'); ind=info.industry.reindex(a.columns)
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date')
cyc=['Steel','Auto Parts','Auto Manufacturers','Engineering & Construction','Real Estate - Development','Specialty Industrial Machinery','Building Materials','Aluminum','Other Industrial Metals & Mining']
dfn=['Packaged Foods','Household & Personal Products','Utilities - Regulated Electric','Drug Manufacturers - Specialty & Generic','Drug Manufacturers - General','Tobacco','Confectioners','Beverages - Non-Alcoholic','Telecom Services']
def ewidx(cols):
    rr=r1[cols].where(liq[cols]).where(r1[cols].abs()<0.5).mean(axis=1).fillna(0); return (1+rr).cumprod()
C=ewidx([s for s in a.columns if ind.get(s) in cyc]); D=ewidx([s for s in a.columns if ind.get(s) in dfn]); M=ewidx(list(a.columns))
print('=== GIB-03 Nifty drawdowns >=20%: peak-to-trough fall of EW groups (same dates)')
n=nf.close.reindex(a.index).ffill(); dd=n/n.cummax()-1; i=0; out=[]
while i<len(n):
    if dd.iloc[i]<=-0.2:
        pk=n.iloc[:i].idxmax() if False else n.loc[:n.index[i]].cummax().idxmax()
        j=i
        while j<len(n) and dd.iloc[j]<0: j+=1
        tr=n.iloc[i:j].idxmin()
        f=lambda X:(X.loc[tr]/X.loc[pk]-1)*100
        out.append((pk.date(),tr.date(),round(f(n),1),round(f(C),1),round(f(D),1),round(f(C)/f(D),2))); i=j
    i+=1
print(pd.DataFrame(out,columns=['peak','trough','Nifty','cyclical','defensive','cyc/def']).to_string(index=False))
print('\n=== GIB-05 top-industry rotation in Nifty uptrend (monthly)')
me=a.resample('ME').last().index; me=[a.index[a.index<=d][-1] for d in me]
groups={g:[s for s in a.columns if ind.get(s)==g] for g in ind.dropna().unique()}
res=[]
for t0,t1 in zip(me[:-1],me[1:]):
    up=n.loc[t0]>n.loc[:t0].tail(200).mean()
    best=None; bv=-9
    for g,cols in groups.items():
        cl=[s for s in cols if liq.loc[t0,s]]
        if len(cl)<5: continue
        r3=(a.loc[t0,cl]/a.shift(63).loc[t0,cl]-1).mean()
        if r3>bv: bv=r3; best=(g,cl)
    if best is None: continue
    nxt=(a.loc[t1]/a.loc[t0]-1)
    allr=nxt[liq.loc[t0]].clip(-0.9,3).mean(); gr=nxt[best[1]].clip(-0.9,3).mean()
    res.append(dict(t=t0,up=up,ex=(gr-allr)*100-0.25,g=best[0]))
R=pd.DataFrame(res).set_index('t')
for lab,k in (('Nifty>200DMA',R.up),('Nifty<200DMA',~R.up)):
    x=R.ex[k]; print(f"{lab}: months {len(x)} top-industry excess {x.mean():+.2f}%/m (t {x.mean()/x.std()*np.sqrt(len(x)):+.2f}, + {(x>0).mean()*100:.0f}%) | 2003-12 {x[:'2012'].mean():+.2f} 2013-20 {x['2013':'2020'].mean():+.2f} 2021-26 {x['2021':].mean():+.2f}")
pc=a.shift(1)
uv=(v.where(a>pc,0)).rolling(20).sum(); dv=(v.where(a<pc,0)).rolling(20).sum(); ud=uv>dv
down=(a<a.rolling(200).mean())&(a/a.shift(120)-1<=-0.2)&liq
S3=down&ud&~ud.shift(1,fill_value=False)&(~ud.shift(1,fill_value=False)).rolling(20).min().astype(bool)
gd=(nf.open/nf.close.shift(1)-1<=-0.007).reindex(a.index).fillna(False)
G1=liq&(r1>=0); G0=liq&(r1<0)
S4=G1.mul(gd,axis=0).astype(bool); S4p=G0.mul(gd,axis=0).astype(bool)
ratio=a/c; dv_=ratio.shift(1)/ratio-1
exd=(dv_>0.002)&(dv_<0.2)&liq
pre=exd.shift(-10,fill_value=False)
T=lambda e:N.thin(e.fillna(False),20)
rows=[]
for nm,ev,pl,hs in (('SEL-03 downtrend first upvol>dnvol',S3,down,(20,60,120)),('SEL-04 green on Nifty gap-down',S4,S4p,(5,20,60)),
                    ('GIB-14 buy ex-div day close',exd,liq,(5,20)),('GIB-14 buy 10d before ex-date',pre,liq,(5,)),):
    rows+=N.evaluate(T(ev) if 'SEL-04' not in nm else ev.fillna(False),F,nm,hs=hs,placebo=T(pl) if 'SEL-04' not in nm else pl.fillna(False))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
print('note GIB-14 10d-before window: h=5 covers t-10..t-5; dividend yield avg on ex-days', round(dv_.where(exd).stack().mean()*100,2),'%')
print('\n=== SEL-17 60d max swing % (max/min-1) by liquidity tercile, same price band Rs100-1000, 2015-26')
tv=(c*v).rolling(60).mean(); sw=(a.rolling(60).max()/a.rolling(60).min()-1)*100
x=pd.DataFrame({'tv':tv.loc['2015':].iloc[::60].stack(),'sw':sw.loc['2015':].iloc[::60].stack(),'p':c.loc['2015':].iloc[::60].stack()}).dropna()
x=x[(x.p>=100)&(x.p<=1000)&(x.tv>2e7)]
x['q']=pd.qcut(x.tv,3,labels=['low','mid','high'])
print(x.groupby('q').sw.median().round(1).to_dict())
