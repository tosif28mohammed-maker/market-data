"""r227 (rules_friend_batches 'Cipla template'): EMA cluster (10/20/50 within 3%) rebound bar: low<=cluster top, close>cluster top, vol>20d avg, RSI14>60, RS(20d vs EW) rising -> close entry; stop below cluster min; exit 10 days.  Placebo: cluster rebound without vol/RSI/RS conditions.
Also exit module on 20d-high breakouts (excess): trailing 5% from peak close | BE after +5% (else -8%) | 10d time exit."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(10,20)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']
liq=((c*v).rolling(20).mean()>2e7)
e10=a.ewm(span=10,adjust=False).mean(); e20=a.ewm(span=20,adjust=False).mean(); e50=a.ewm(span=50,adjust=False).mean()
top=np.maximum(np.maximum(e10,e20),e50); bot=np.minimum(np.minimum(e10,e20),e50)
clus=(top/bot-1)<=0.03
reb=clus&(l<=top)&(a>top)&liq
d=a.diff(); up=d.clip(lower=0).ewm(alpha=1/14,adjust=False).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/14,adjust=False).mean(); rsi=100-100/(1+up/dn)
ew=(1+mkt.fillna(0)).cumprod(); rs=a.div(ew,axis=0); rsu=rs/rs.shift(20)>rs.shift(5)/rs.shift(25)
A=reb&(v>v.rolling(20).mean())&(rsi>60)&rsu
rows=N.evaluate(N.thin(A.fillna(False),10),F,'A EMA-cluster rebound vol+RSI60+RS',hs=(10,20),placebo=N.thin(reb.fillna(False),10))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False)); R.to_csv('r227A.csv',index=False)
# trade sim with stop below cluster min, 10d exit (raw + excess)
mk=np.log1p(mkt.fillna(0)).cumsum().values; Av=a.values; Lv=l.values; Bt=bot.values
def sim(ev):
    out=[]
    for i,j in zip(*np.nonzero(N.thin(ev.fillna(False),10).values)):
        if i+11>=len(Av): continue
        e=Av[i,j]; st=Bt[i,j]*0.995; r=None
        for k in range(i+1,i+11):
            if np.isnan(Av[k,j]): break
            if Lv[k,j]<=st: r=(st/e-1)*100; kk=k; break
        if r is None: kk=i+10; r=(Av[kk,j]/e-1)*100
        if np.isnan(r): continue
        out.append((a.index[i].year,r-0.25,r-0.25-np.expm1(mk[kk]-mk[i])*100))
    X=pd.DataFrame(out,columns=['y','raw','ex']); w=X.raw[X.raw>0]; lo=X.raw[X.raw<=0]
    return f"n{len(X)} raw {X.raw.mean():+.2f} excess {X.ex.mean():+.2f} win {len(w)/len(X)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} | 2021-26 ex {X.ex[X.y>=2021].mean():+.2f}"
print('A trade:',sim(A)); print('placebo trade:',sim(reb))
# exit module
hi20=a.rolling(20).max().shift(1); bo=N.thin(((a>hi20)&liq).fillna(False),20)
res={'trail5':[],'BE+5':[],'time10':[]}
for i,j in zip(*np.nonzero(bo.values)):
    if i+252>=len(Av): continue
    e=Av[i,j]; pk=e; t=None; b=None; be=False
    for k in range(i+1,i+251):
        x=Av[k,j]
        if np.isnan(x): break
        pk=max(pk,x)
        if t is None and x<=pk*0.95: t=(k,x)
        if b is None:
            if x>=e*1.05: be=True
            if (be and x<=e) or (not be and x<=e*0.92): b=(k,x)
            elif k==i+60: b=(k,x)
        if t and b: break
    if t and b and not np.isnan(Av[i+10,j]):
        for key,(k,x) in (('trail5',t),('BE+5',b),('time10',(i+10,Av[i+10,j]))):
            res[key].append(((x/e-1)*100-0.25,(x/e-1)*100-0.25-np.expm1(mk[k]-mk[i])*100))
for key,vv in res.items():
    X=np.array(vv); w=X[X[:,0]>0,0]; lo=X[X[:,0]<=0,0]
    print(f"exit {key:7s} n{len(X)} raw {X[:,0].mean():+.2f} excess {X[:,1].mean():+.2f} win {len(w)/len(X)*100:.0f}% ratio {w.mean()/-lo.mean():.2f}")
