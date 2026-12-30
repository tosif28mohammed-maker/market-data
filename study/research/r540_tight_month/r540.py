"""r540 (31 Dec 2026 raat deep, FC-36FF66): 'Nifty ka mahina bahut tang range (~1%... ) me rahe to agle mahine badi chaal (vol expansion)'.
PEHLE LIKHA: mahine ki range = (max high - min low)/pichhle mahine close. Tang = range sabse neeche 20% (expanding, sirf pehle ke mahino se percentile) — 1% asli me lagbhag kabhi nahi hota, isliye percentile.
 Naap: agle mahine |return| aur agle mahine range, tang ke baad vs baaki; placebo = shuffle (5000). Daur 2008-2018 DEV, 2019-2026 HOLD.
 PASS: dono daur me agle mahine range/|ret| tang ke baad ZYADA, shuffle pct >=95. (Dhyan: vol clustering ulta kehta hai — tang ke baad tang.)"""
import numpy as np,pandas as pd
d=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date')
d=d[(d.high>0)&(d.low>0)]
m=d.resample('ME').agg({'high':'max','low':'min','close':'last'}).dropna()
m['rng']=(m.high-m.low)/m.close.shift(1);m['ret']=m.close.pct_change()
m['pct']=[np.mean(m.rng.iloc[:i].dropna()<=m.rng.iloc[i]) if i>24 else np.nan for i in range(len(m))]
m['tight']=m.pct<=0.2;m['nr']=m.rng.shift(-1);m['nabs']=m.ret.shift(-1).abs();m['nret']=m.ret.shift(-1)
m=m.dropna(subset=['pct','nr'])
rng=np.random.default_rng(1)
print('sabse tang mahina range',round(m.rng.min()*100,2),'%; range<=1% mahine',int((m.rng<=0.01).sum()), '; <=3%',int((m.rng<=0.03).sum()),'of',len(m))
for lab,a,b in (('DEV','2008','2018-12-31'),('HOLD','2019','2027')):
    x=m[a:b];t=x[x.tight];o=x[~x.tight]
    obs=t.nr.mean()-o.nr.mean();pl=[]
    for k in range(5000):
        s=rng.permutation(x.tight.values);pl.append(x.nr[s].mean()-x.nr[~s].mean())
    print(f"{lab}: tang n{len(t)} agla range {t.nr.mean()*100:.2f}% vs baaki {o.nr.mean()*100:.2f}% (shuffle pct {np.mean(np.array(pl)<obs):.2f}) | agla |ret| {t.nabs.mean()*100:.2f}% vs {o.nabs.mean()*100:.2f}% | agla ret {t.nret.mean()*100:+.2f}% vs {o.nret.mean()*100:+.2f}%")
    print('   agla range tang ke baad bhi tang (pct<=0.2):',f"{np.mean([np.mean(m.rng.loc[:i].iloc[:-1]<=v) <=0.2 for i,v in t.nr.items()]):.0%}")
m.to_csv('r540_months.csv')
