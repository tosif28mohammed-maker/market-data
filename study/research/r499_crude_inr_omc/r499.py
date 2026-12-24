"""r499 (24 Dec 2026, value-chain kadam crude-users) — kya KAMZOR RUPEE ke daur me crude ka asar OMC par zyada hai? (22 Dec chain note ki 'nayi kadi')
Aarthik kaaran: OMC tel dollar me kharidte, rupee me bechte -> input cost = Brent(USD) x USDINR; rupee girna = chhupa crude-jhatka.
NIYAM PEHLE LIKHA: OMC tokri (BPCL, IOC, HINDPETRO barabar) ka Nifty se excess, non-overlap 20-din khidkiyan 2005-2024H1 (DEV).
 Jaanch 1: excess ~ Brent(USD) 20d badlaav vs ~ Brent(INR) 20d badlaav — kaunsa zyada samjhata (R2). Jaanch 2: Brent(USD) asar (beta) jab rupee 20d >=+1% kamzor vs nahi.
 Jaanch 3 (aage ka andaza): PICHHLE 20d Brent(INR) badlaav -> AGLE 20d excess (kya bazaar der se daam lagata?). PASS (jaanch 3 ke liye): t>=3, dono daur (2005-14, 2015-24H1) same disha.
 Jaanch 1-2 sirf samajh (same-khidki), signal nahi."""
import numpy as np,pandas as pd
U='/home/claude/universe500/u1000/daily/';R='/home/claude/market-data/data/'
def st(s):
    z=pd.read_csv(U+s+'.csv.gz',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    c=z['adj'].where(z['adj']>0,z['close']) if 'adj' in z else z['close'];r=c.pct_change();return r.where(r.abs()<.4)
rd=lambda s:pd.read_csv(R+s+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
N=rd('NIFTY');B=rd('global/CMD_BRENT');FX=rd('global/FX_USDINR')
om=pd.concat([st(s) for s in ('BPCL','IOC','HINDPETRO')],axis=1).mean(axis=1)
D=N.index[(N.index>='2005-01-01')];om=om.reindex(D).fillna(0);n=N.reindex(D).pct_change().fillna(0)
Bu=B.reindex(D).ffill();Fx=FX.reindex(D).ffill();Bi=Bu*Fx
idx=np.arange(0,len(D)-20,20);rows=[]
for i in idx[1:]:
    a,b=D[i],D[i+20] if i+20<len(D) else None
    if b is None: break
    ex=((1+om.iloc[i+1:i+21]).prod()-(1+n.iloc[i+1:i+21]).prod())*100
    rows.append(dict(d=a,ex=ex,bu=(Bu.iloc[i+20]/Bu.iloc[i]-1)*100,bi=(Bi.iloc[i+20]/Bi.iloc[i]-1)*100,fx=(Fx.iloc[i+20]/Fx.iloc[i]-1)*100))
T=pd.DataFrame(rows).set_index('d');T['bi_prev']=T.bi.shift();T['bu_prev']=T.bu.shift();T['fx_prev']=T.fx.shift()
HO=pd.Timestamp('2024-07-01');Dv=T[T.index<HO].dropna()
def ols(y,x):
    X=np.c_[np.ones(len(x)),x];b,res,_,_=np.linalg.lstsq(X,y,rcond=None);e=y-X@b;s=np.sqrt(e@e/(len(y)-2)*np.linalg.inv(X.T@X)[1,1]);r2=1-e@e/((y-y.mean())@(y-y.mean()));return b[1],b[1]/s,r2
print('DEV khidkiyan',len(Dv))
for nm,c in [('Brent USD',Dv.bu),('Brent INR',Dv.bi),('USDINR',Dv.fx)]:
    b,t,r2=ols(Dv.ex.values,c.values);print(f'J1 same-khidki excess ~ {nm:10s} beta {b:+.3f} t {t:+.2f} R2 {r2:.3f}')
w=Dv.fx>=1;print('J2 rupee 20d >=+1% kamzor: n',w.sum(),'beta Brent USD %+.3f t %+.2f'%ols(Dv.ex[w].values,Dv.bu[w].values)[:2],'| baaki n',(~w).sum(),'beta %+.3f t %+.2f'%ols(Dv.ex[~w].values,Dv.bu[~w].values)[:2])
for nm,c in [('pichhla Brent INR',Dv.bi_prev),('pichhla Brent USD',Dv.bu_prev),('pichhla USDINR',Dv.fx_prev)]:
    b,t,r2=ols(Dv.ex.values,c.values);e=[ols(Dv.ex[(Dv.index>=a)&(Dv.index<z)].values,c[(Dv.index>=a)&(Dv.index<z)].values)[:2] for a,z in (('2005','2015'),('2015','2024-07'))]
    print(f'J3 agla excess ~ {nm:18s} beta {b:+.3f} t {t:+.2f} | 2005-14 {e[0][0]:+.3f} (t{e[0][1]:+.1f}) 2015-24H1 {e[1][0]:+.3f} (t{e[1][1]:+.1f})')
q=Dv.bi_prev;lo,hi=q.quantile(.2),q.quantile(.8)
print('J3 scenario: pichhla Brent INR <=%.1f%% (gira) agla excess %+.2f n%d | >=%.1f%% (chadha) %+.2f n%d | beech %+.2f'%(lo,Dv.ex[q<=lo].mean(),(q<=lo).sum(),hi,Dv.ex[q>=hi].mean(),(q>=hi).sum(),Dv.ex[(q>lo)&(q<hi)].mean()))
Ho=T[T.index>=HO].dropna();print('HOLD khidkiyan',len(Ho),'J3 INR beta %+.3f t %+.2f'%ols(Ho.ex.values,Ho.bi_prev.values)[:2])
print('aaj: Brent 20d %.1f%%, Brent INR 20d %.1f%%, USDINR 20d %.1f%%'%((Bu.iloc[-1]/Bu.iloc[-21]-1)*100,(Bi.iloc[-1]/Bi.iloc[-21]-1)*100,(Fx.iloc[-1]/Fx.iloc[-21]-1)*100))
