"""r368 (21 Dec 2026) — Quantpedia (IBS effect 13 saal baad): din ke daayre me sabse neeche band (IBS=(C-L)/(H-L)<0.10) -> agle band tak long; IBS>0.80 par cash.
KARAN: aakhri ghante ki majboori wali bikri ko jo sambhale use raat ka inaam milta hai.
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 A) long band->agla band jab IBS<0.10; aas-paas 0.05/0.15/0.20/0.25. Nifty, BankNifty (2008-), Sensex (jab se H/L ho). Kharch future 0.05% aana-jaana (Nifty/Sensex), 0.06% BankNifty.
 B) sirf IBS<0.80 par nivesh, warna cash (6%): ETF 0.10% aana-jaana; aas-paas 0.7/0.9.
 Control: (1) usi din jitni girawat wale par IBS>=0.10 din; (2) IBS ko din-sthir rakh ulta-pulta placebo (block shift x1000); (3) agla open vs agla band (raat/din).
 PASS: A net t>=3 Nifty AUR BankNifty dono me, 4/5 aas-paas +, teeno daur +; phir holdout (2024-07+) ek baar. B: net Sharpe > Nifty+0.15 aur CAGR kam nahi, dono index.
 Warna: t 2-3 = analysis, neeche = bekaar. 2 index x 2 niyam = 4 jaanch."""
import pandas as pd,numpy as np,sys,os
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');HO='2024-07-01';HOLD='--hold' in sys.argv
F={'NIFTY':('data/NIFTY.csv',.05),'BANKNIFTY':('data/BANKNIFTY.csv',.06),'SENSEX':('data/global/IN_SENSEX.csv',.05)}
t=lambda x:x.mean()/x.std()*len(x)**.5
rng=np.random.default_rng(368)
def nav(r):
    n=(1+r).cumprod();y=len(r)/250;return f"CAGR {((n.iloc[-1])**(1/y)-1)*100:5.1f} DD {(n/n.cummax()-1).min()*100:4.0f} Sh {(r.mean()*250-.06)/(r.std()*250**.5):.2f}"
for k,(f,c) in F.items():
    d=pd.read_csv(RT+'/'+f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    d=d[(d.high>d.low)&(d.close<=d.high*1.0005)&(d.close>=d.low*.9995)]
    d['ibs']=((d.close-d.low)/(d.high-d.low)).clip(0,1);d['r0']=d.close.pct_change()*100;d['fw']=d.close.pct_change().shift(-1)*100;d['on']=(d.open.shift(-1)/d.close-1)*100
    d=d.iloc[1:-1]; d=d[d.index>='2008-01-01'] if k!='SENSEX' else d
    x=d[d.index>=HO] if HOLD else d[d.index<HO]
    print(f"\n== {k} {x.index[0].date()}..{x.index[-1].date()} n{len(x)} har din ausat {x.fw.mean():+.3f}%")
    for q in (.05,.10,.15,.20,.25):
        s=x[x.ibs<q];g=s.fw;er=[g[(g.index>=a)&(g.index<b)].mean()-c for a,b in (('1990','2013'),('2013','2019'),('2019','2030'))]
        print(f" A IBS<{q:.2f} n{len(s):4d} kaccha {g.mean():+.3f} net {g.mean()-c:+.3f} t {t(g-c):.2f} | farq aam din se t {(g.mean()-x.fw.mean())/(g.std()/len(g)**.5):.2f} jeet {((g-c)>0).mean():.0%} | raat {s.on.mean():+.3f} | daur {[round(float(v),3) for v in er]}")
    s=x[x.ibs<.10];o=x[x.ibs>=.10];b=pd.cut(x.r0,[-99,-2,-1.2,-.7,-.3,0,99]);m=o.groupby(b.reindex(o.index),observed=True).fw.mean();adj=s.fw-b.reindex(s.index).map(m).astype(float)
    print(f" control usi girawat ke din: farq {adj.mean():+.3f} t {t(adj):.2f}; placebo pct",round(float(np.mean([x.fw.values[np.roll(x.ibs.values<.10,int(j))].mean()<s.fw.mean() for j in rng.integers(5,len(x)-5,1000)])),3))
    al=(1+x.fw/100);r=x.fw/100
    print('  hamesha nivesh',nav(r))
    p=(x.ibs<.10).astype(float);print('  A sirf IBS<.10 (baaki cash 6%)',nav(p*(r-c/100)+(1-p)*.06/250))
    for q in (.7,.8,.9):
        p=(x.ibs<q).astype(float);cost=p.diff().abs().fillna(0)*.0005;z=p*r+(1-p)*.06/250-cost;print(f"  B IBS<{q} nivesh {p.mean():.0%} badlav/saal {p.diff().abs().sum()/len(p)*250:.0f}",nav(z),'| kharch bina',nav(z+cost))
