"""r245: arXiv 2211.07080 (Jaydip Sen) cointegration pair trading, Indian sectors - honest walk-forward.
Paper: 5 sectors top-10 stocks, coint p<0.05 on 2018-20, trade 2021 with z(+-1) of price ratio, no costs, one year only.
Ours: every year Y=2008..2026: per industry (data/fund/info.csv, >=6 liquid names) top-10 by 3y turnover (>=Rs5cr/day),
Engle-Granger coint on 3y log-prices (p<0.05), OLS hedge b. Trade Y: spread z from FORMATION mean/sd (no look-ahead);
enter |z|>1 (or 2), exit z crosses 0 or year end; cost 0.3% of gross per round trip (futures-like); pnl gross-normalised.
Control: same-industry NON-cointegrated pairs (p>0.5) with identical rules. Paper-style look-ahead (z from test-year mean/sd) also shown.
NOTE: u500 = today's survivors; shorting cash shares overnight not possible in India (needs stock futures = F&O names)."""
import sys,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from statsmodels.tsa.stattools import coint
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; c=P['c']; v=P['v']
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
ind=info.industry.reindex(a.columns)
tv=(c*v)
la=np.log(a)
rows=[]
def trade(sA,sB,b,mu,sd,thr,Y):
    s=(sA-b*sB-mu)/sd
    rA=np.exp(sA).pct_change(fill_method=None).fillna(0).values; rB=np.exp(sB).pct_change(fill_method=None).fillna(0).values
    z=s.values; pos=0; pnl=0.0; trades=0; wins=[]; cur=0.0
    for t in range(1,len(z)):
        pnl_t=pos*(rA[t]-b*rB[t])/(1+abs(b)); pnl+=pnl_t; cur+=pnl_t
        if np.isnan(z[t]): continue
        if pos==0:
            if z[t]>thr: pos=-1; trades+=1; pnl-=0.0015; cur=-0.0015
            elif z[t]<-thr: pos=1; trades+=1; pnl-=0.0015; cur=-0.0015
        elif (pos==1 and z[t]>=0) or (pos==-1 and z[t]<=0):
            pos=0; pnl-=0.0015; cur-=0.0015; wins.append(cur)
    if pos!=0: pnl-=0.0015; cur-=0.0015; wins.append(cur)
    return pnl*100,trades,wins
for Y in range(2008,2027):
    f0,f1=f'{Y-3}-01-01',f'{Y-1}-12-31'; t0,t1=f'{Y}-01-01',f'{Y}-12-31'
    F=la.loc[f0:f1]; T=la.loc[t0:t1]
    if len(T)<50: continue
    ok=F.notna().mean()>0.97
    tvm=tv.loc[f0:f1].mean()
    ok&= (tvm>5e7) & T.notna().mean().gt(0.95)
    for g,cols in ind[ok[ok].index].groupby(ind[ok[ok].index]):
        cols=list(cols.index)
        if len(cols)<6: continue
        cols=list(tvm[cols].sort_values(ascending=False).index[:10])
        for i in range(len(cols)):
            for j in range(i+1,len(cols)):
                A_,B_=cols[i],cols[j]
                x=F[[A_,B_]].dropna()
                if len(x)<500: continue
                p=coint(x[A_],x[B_])[1]
                if 0.05<=p<=0.5: continue
                b=np.polyfit(x[B_],x[A_],1)[0]
                spr=x[A_]-b*x[B_]; mu,sd=spr.mean(),spr.std()
                if b<=0 or sd==0: continue
                tt=T[[A_,B_]].ffill()
                for thr in (1.0,2.0):
                    pnl,n,w=trade(tt[A_],tt[B_],b,mu,sd,thr,Y)
                    rows.append(dict(Y=Y,ind=g,A=A_,B=B_,p=p,coint=p<0.05,thr=thr,ret=pnl,trades=n,wins=sum(1 for q in w if q>0),closed=len(w),avgw=np.mean([q for q in w if q>0]) if any(q>0 for q in w) else np.nan,avgl=np.mean([q for q in w if q<=0]) if any(q<=0 for q in w) else np.nan))
                    if thr==1.0:
                        s2=tt[A_]-b*tt[B_]; pl,_,_=trade(tt[A_],tt[B_],b,s2.mean(),s2.std(),1.0,Y)
                        rows[-1]['lookahead']=pl
    print(Y,len(rows),flush=True)
D=pd.DataFrame(rows); D.to_csv('r245_pairs.csv',index=False)
pd.set_option('display.width',220)
for thr in (1.0,2.0):
    d=D[D.thr==thr]
    print(f'\n=== threshold z {thr}: per-pair annual return % (net 0.3%/round trip), mean over pairs per year')
    t=d.groupby(['Y','coint']).ret.mean().unstack(); t.columns=['control p>0.5','coint p<0.05']
    t['n_coint']=d[d.coint].groupby('Y').size()
    if thr==1.0: t['coint_lookahead(paper-style)']=d[d.coint].groupby('Y').lookahead.mean()
    print(t.round(2).to_string())
    for lab,k in (('coint',d.coint),('control',~d.coint)):
        yy=d[k].groupby('Y').ret.mean()
        print(f'{lab:8s} avg/yr {yy.mean():+.2f}% t {yy.mean()/yy.std()*np.sqrt(len(yy)):+.2f} years+ {int((yy>0).sum())}/{len(yy)} | pair-years {k.sum()} | closed trades win {d[k].wins.sum()/max(1,d[k].closed.sum())*100:.0f}% avgW {d[k].avgw.mean():.3f} avgL {d[k].avgl.mean():.3f}')
    yy=d[d.coint].groupby('Y').lookahead.mean() if thr==1.0 else None
    if yy is not None: print(f'paper-style look-ahead coint avg/yr {yy.mean():+.2f}%')
