# ROBOT  (r512, 27 Dec 2026 source run) - repo data only
# T1 AI-8504B7 VIX stretch (VIX>=1.05*SMA10 & Nifty>200DMA) buy Nifty
# T2 AI-99D74A sector 12m reversal (buy laggard sectors, trim winners)
# T3 AI-B1D5A1 end-of-month pullback (>=25th, 2 down days, >200DMA) -> hold to 3rd day next month
import pandas as pd, numpy as np
np.random.seed(7)
D='/home/claude/market-data/data/'
HO=pd.Timestamp('2024-07-01'); COST=0.0025; CASH=0.06
def ld(f):
    x=pd.read_csv(D+f,parse_dates=['date']).set_index('date')['close'].dropna(); return x[~x.index.duplicated()]
N=ld('NIFTY.csv'); V=ld('INDIAVIX.csv').reindex(N.index).ffill()
sma200=N.rolling(200).mean(); r=N.pct_change().fillna(0)
def stats(inm,trades_days,label,idx):
    # inm: boolean series position held at close of t-1 -> earns r[t]
    out=[]
    for nm,m in [('DEV',idx<HO),('HOLD',idx>=HO)]:
        rr=r[m]; pos=inm[m]
        cash=(1+CASH)**(1/250)-1
        sw=pos.astype(int).diff().abs().fillna(0)
        st=np.where(pos,rr,cash)-sw*COST/2
        eq=(1+pd.Series(st,index=rr.index)).cumprod(); yrs=len(rr)/250
        bh=(1+rr).cumprod()
        cg=eq.iloc[-1]**(1/yrs)-1; bcg=bh.iloc[-1]**(1/yrs)-1
        dd=(eq/eq.cummax()-1).min(); bdd=(bh/bh.cummax()-1).min()
        yr=pd.Series(st,index=rr.index).groupby(rr.index.year).apply(lambda s:(1+s).prod()-1)
        out.append(f"{label} {nm}: CAGR {cg*100:.1f}% DD {dd*100:.1f}% worst-yr {yr.min()*100:.1f}% inmkt {pos.mean()*100:.0f}% | B&H {bcg*100:.1f}% DD {bdd*100:.1f}%")
    return out
def trades(sig,exitf,maxh):
    pos=pd.Series(False,index=N.index); tr=[]; i=0; idx=N.index
    while i<len(idx)-1:
        if sig.iloc[i]:
            j=i+1
            while j<len(idx)-1 and j-i<maxh and not exitf(j): j+=1
            pos.iloc[i+1:j+1]=True; tr.append((idx[i],N.iloc[j]/N.iloc[i]-1-COST)); i=j
        i+=1
    return pos,pd.DataFrame(tr,columns=['d','ret'])
def tsum(t,lab):
    s=[]
    for nm,m in [('DEV',t.d<HO),('HOLD',t.d>=HO)]:
        x=t[m].ret
        if len(x)<2: s.append(f"{lab} {nm}: n{len(x)}"); continue
        w=x[x>0];l=x[x<=0]
        s.append(f"{lab} {nm}: n{len(x)} avg {x.mean()*100:+.2f}% t {x.mean()/x.std()*np.sqrt(len(x)):.1f} win {len(w)/len(x)*100:.0f}% avgW {w.mean()*100:+.2f} avgL {l.mean()*100:+.2f}")
    for a,b in [('2008','2013'),('2014','2019'),('2020','2024-06')]:
        x=t[(t.d>=a)&(t.d<=b+'-12-31' if len(b)==4 else (t.d>=a)&(t.d<=b+'-30'))].ret
        s.append(f"   era {a}-{b}: n{len(x)} avg {x.mean()*100:+.2f}%")
    return s
L=[]
# ---------- T1
s10=V.rolling(10).mean(); up=N>sma200
sig=(V>=1.05*s10)&up
for maxh,lab in [(10,'T1 exitVIX<SMA10 max10'),(5,'T1 hold5 fixed')]:
    ex=(lambda j:V.iloc[j]<s10.iloc[j]) if maxh==10 else (lambda j:False)
    pos,t=trades(sig,ex,maxh); L+=tsum(t,lab); L+=stats(pos,t,lab,N.index)
    # placebo: random uptrend days, same count, same rule
    pl=[]
    for k in range(200):
        cand=np.where(up.values & (N.index<HO))[0]; pick=np.random.choice(cand,len(t[t.d<HO]),replace=False)
        ps=pd.Series(False,index=N.index); ps.iloc[pick]=True
        _,tp=trades(ps,ex,maxh); pl.append(tp.ret.mean())
    dv=t[t.d<HO].ret.mean(); L.append(f"   placebo DEV mean {np.mean(pl)*100:+.2f}%  signal pctile {np.mean(np.array(pl)<dv)*100:.0f}")
# variants of threshold
for th in [1.10,1.15,1.20]:
    pos,t=trades((V>=th*s10)&up,lambda j:V.iloc[j]<s10.iloc[j],10); L+=tsum(t,f'T1 th{th}')[:2]
# ---------- T2 sector 12m reversal
iv=pd.read_csv(D+'indices/index_valuation.csv',parse_dates=['date'],low_memory=False)
SEC=['Nifty Auto','Nifty Bank','Nifty Energy','Nifty FMCG','Nifty IT','Nifty Media','Nifty Metal','Nifty Pharma','Nifty PSU Bank','Nifty Realty','Nifty Infrastructure','Nifty Commodities','Nifty Financial Services','Nifty India Consumption','Nifty PSE','Nifty Services Sector','Nifty MNC']
P=iv[iv['index'].isin(SEC)].pivot_table(index='date',columns='index',values='close').sort_index().ffill()
M=P.resample('ME').last()
rows=[]
for i in range(12,len(M)-12):
    f=M.iloc[i]/M.iloc[i-12]-1; fwd=M.iloc[i+12]/M.iloc[i]-1
    ok=f.dropna().index.intersection(fwd.dropna().index)
    if len(ok)<10: continue
    f=f[ok];fwd=fwd[ok]; o=f.sort_values()
    rows.append(dict(d=M.index[i],low3=fwd[o.index[:3]].mean()-COST,high3=fwd[o.index[-3:]].mean()-COST,allw=fwd.mean(),win25=fwd[f>0.25].mean() if (f>0.25).any() else np.nan,lag=fwd[f<0].mean() if (f<0).any() else np.nan))
R=pd.DataFrame(rows)
for nm,m in [('DEV',R.d<pd.Timestamp('2023-07-01')),('HOLDish',R.d>=pd.Timestamp('2023-07-01'))]:
    x=R[m]; dlo=x.low3-x.allw; dhi=x.high3-x.allw
    L.append(f"T2 {nm} (12m form,12m hold, overlapping monthly n{len(x)}): low3 {x.low3.mean()*100:+.1f}% high3 {x.high3.mean()*100:+.1f}% all {x.allw.mean()*100:+.1f}% | low3-all {dlo.mean()*100:+.1f} (t_eff {dlo.mean()/dlo.std()*np.sqrt(len(x)/12):.1f}) high3-all {dhi.mean()*100:+.1f}")
    L.append(f"   >25% winners fwd {x.win25.mean()*100:+.1f}%  negative-12m laggards fwd {x.lag.mean()*100:+.1f}%")
dec=R[R.d.dt.month==12]
L.append("T2 Dec-only yearly: "+' '.join(f"{d.year}:{(a-b)*100:+.0f}" for d,a,b in zip(dec.d,dec.low3,dec.allw)))
# ---------- T3 EOM pullback
idx=N.index; dfm=pd.DataFrame({'c':N,'dn':r<0,'up':up}); dfm['ym']=idx.to_period('M')
# exit: 3rd trading day of next month
first=dfm.groupby('ym').apply(lambda g:list(g.index)[:3]); exitday={}
yms=list(first.index)
for a,b in zip(yms[:-1],yms[1:]):
    if len(first[b])>=3: exitday[a]=first[b][2]
def eom(kind):
    tr=[]
    for ym,g in dfm.groupby('ym'):
        if ym not in exitday: continue
        cand=g[g.index.day>=25]
        if kind=='pull': cand=cand[cand.dn & cand.dn.shift(1).reindex(cand.index).fillna(False) & cand.up] if False else cand[(cand.index.map(lambda d:bool(dfm.dn.loc[d] and dfm.dn.shift(1).loc[d])) ) & cand.up]
        if kind=='plain25': cand=cand[:1]
        if kind=='plain25up': cand=cand[cand.up][:1]
        if len(cand)==0: continue
        e=cand.index[0]; x=exitday[ym]
        tr.append((e,N.loc[x]/N.loc[e]-1-COST))
    return pd.DataFrame(tr,columns=['d','ret'])
for k in ['pull','plain25','plain25up']:
    t=eom(k); L+=tsum(t,f'T3 {k}')
    pos=pd.Series(False,index=idx)
    for d in t.d:
        ym=d.to_period('M'); pos.loc[(idx>d)&(idx<=exitday[ym])]=True
    L+=stats(pos,t,f'T3 {k}',idx)
open('/home/claude/market-data/study/research/r512_vix_sector_eom/r512_out.txt','w').write('\n'.join(L)); print('\n'.join(L))
