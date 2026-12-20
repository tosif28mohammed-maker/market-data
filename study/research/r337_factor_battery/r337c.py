"""r337c (20 Dec 2026) — 'har share ka apna mausam' list, bahar-namoona jaanch (pehle likha):
 Calendar mahina return - us mahine ke liquid universe (turnover rank<=1000) ka EW = rel. Share-mahina joda sirf jab share us mahine ki shuruaat me rank<=1000.
 KHOJ 2005-2016: joda chuno jab >=8 saal ka data, ausat rel >= +3%, aur >=75% saal rel>0 (ACHHA mausam). Ulta: <= -3% aur <=25% (BURA mausam).
 JAANCH 2017-2026 (holdout 2024-07+ alag): un jodon ka ausat rel, jeet%, mahina-cluster t; placebo = usi mahine ke random joda (200 baar) ka ausat.
 Agar KHOJ->JAANCH me asar bachta hai (t>=2, placebo 95% se upar) to POORE itihaas (2005-2026) se aaj ki 'mausam soochi' (Jan..Dec) banegi."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad).clip(-.95,1).astype('float64');TV=TV[R.columns].astype('float64');ON=ON[R.columns];D=R.index;C=R.columns
I=(1+R.fillna(0)).cumprod();me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
X=I.where(ON).ffill(limit=5);CM=X.iloc[me]/X.iloc[me].shift()-1;CM.index=[D[i] for i in me]
T125=TV.rolling(125,min_periods=80).median().iloc[me];T125.index=CM.index;RK=T125.rank(axis=1,ascending=False).shift()   # mahine ki shuruaat ka rank
LQ=RK<=1000;REL=CM.where(LQ).sub(CM.where(LQ).mean(axis=1),axis=0);REL=REL[REL.index>='2005-01-01']
mo=REL.index.month;yr=REL.index.year
def pick(P,good,mn=8):
    out=[]
    for m in range(1,13):
        z=P[P.index.month==m];n=z.notna().sum();mu=z.mean();hit=(z>0).sum()/n.clip(1)
        s=(n>=mn)&((mu>=.03)&(hit>=.75) if good else (mu<=-.03)&(hit<=.25))
        out+= [(m,c,mu[c],hit[c],int(n[c])) for c in s[s].index]
    return pd.DataFrame(out,columns=['m','sym','mu','hit','n'])
def test(pairs,P,lab):
    v=[];rng=np.random.default_rng(1)
    for _,r in pairs.iterrows():
        z=P.loc[P.index.month==r.m,r.sym].dropna();v+= [(d,x) for d,x in z.items()]
    if not v: print(lab,'koi joda nahi');return
    s=pd.Series([x for _,x in v],index=[d for d,_ in v]);g=s.groupby(level=0).mean()
    ho=s[s.index>='2024-07-01'];pl=[]
    for _ in range(200):
        q=[]
        for d,c in s.groupby(level=0).size().items():
            row=P.loc[d].dropna();q.append(row.sample(min(c,len(row)),random_state=int(rng.integers(1e9))).mean())
        pl.append(np.mean(q))
    print(f"{lab}: joda {len(pairs)} | jaanch ghatna {len(s)} ausat rel {s.mean()*100:+.2f}% med {s.median()*100:+.2f}% jeet {(s>0).mean():.0%} | mahina-cluster t {g.mean()/g.std()*len(g)**.5:.1f} | placebo 95% {np.percentile(pl,95)*100:+.2f} 5% {np.percentile(pl,5)*100:+.2f} | holdout(24-07+) n{len(ho)} {ho.mean()*100:+.2f}% jeet {(ho>0).mean():.0%}")
K=REL[REL.index<'2017-01-01'];T=REL[REL.index>='2017-01-01']
for good in (True,False):
    for mn,thr in ((8,None),):
        p=pick(K,good,mn);test(p,T,('ACHHA' if good else 'BURA')+' mausam KHOJ05-16->JAANCH17-26')
# rolling: har saal pichhle 10 saal se chuno, agle saal jaancho (2015-2026)
for good in (True,False):
    v=[]
    for y in range(2015,2027):
        P=REL[(yr>=y-10)&(yr<y)];p=pick(P,good,7);Z=REL[yr==y]
        for _,r in p.iterrows():
            z=Z.loc[Z.index.month==r.m,r.sym].dropna();v+=list(z.items())
    s=pd.Series([x for _,x in v],index=[d for d,_ in v]);g=s.groupby(level=0).mean();ho=s[s.index>='2024-07-01']
    print(f"ROLLING {'ACHHA' if good else 'BURA'} (10 saal->agla saal, 2015-26): ghatna {len(s)} ausat {s.mean()*100:+.2f}% jeet {(s>0).mean():.0%} t {g.mean()/g.std()*len(g)**.5:.1f} | holdout n{len(ho)} {ho.mean()*100:+.2f}% jeet {(ho>0).mean():.0%}")
# aaj ki soochi (poora itihaas), sirf aaj liquid (aakhri rank<=500) share
last=RK.iloc[-1];live=last[last<=500].index
A=pick(REL,True,10);B=pick(REL,False,10);A=A[A.sym.isin(live)];B=B[B.sym.isin(live)]
A['type']='ACHHA';B['type']='BURA';S=pd.concat([A,B]).sort_values(['m','type','mu'],ascending=[True,True,False]);S['mu']=(S.mu*100).round(1);S['hit']=(S.hit*100).round(0)
S.to_csv(H+'/r337c_mausam_soochi.csv',index=False);print('\nmausam soochi (aaj liquid top-500, >=10 saal):',len(S),'joda; Dec/Jan:');print(S[S.m.isin([12,1,2])].to_string(index=False))
