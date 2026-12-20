"""r350 (20 Dec 2026) — is hafte pharma +4.8% (US: generic par shulk nahi). Sector ka bada hafta (EW top-500, sab se excess >=+3%) ke baad 1/4/12 hafte aage bhi chalta hai?
KARAN: khabar dheere-dheere daam me (underreaction) vs ek hi din me poora. NIYAM PEHLE LIKHA: 11 yfinance sector, survfree top-500 turnover, 2007-24H1; ghatna ke baad 12 hafte usi sector ki nayi ghatna nahi.
PASS: 4 hafte excess t>=3 (hafta-cluster), teeno daur +, aur aam hafte se zyada. Ulta: <=-3% hafta bhi dekho. Healthcare alag (jaankari). 6 jaanch. Holdout band."""
import numpy as np,pandas as pd
H='/home/claude/market-data/';src=open(H+'study/research/r349_sector_cap/r349.py').read();exec(src[src.index("m={'Information"):src.index('CAP=[99]')].replace('RT+',"H+"))
R,TV,ON=pd.read_pickle('/tmp/surv_panel.pkl');k=R.index<'2024-07-01';R,TV,ON=R[k].clip(-.95,1),TV[k],ON[k];T=TV.rolling(125,min_periods=80).median().shift();U=(T.where(ON).rank(axis=1,ascending=False)<=500)
X=R.where(U);M=X.mean(axis=1).fillna(0);S=pd.DataFrame({s:X[[c for c in R if SEC.get(c)==s]].mean(axis=1) for s in sorted(set(SEC.values()))}).fillna(0)
nn=pd.DataFrame({s:X[[c for c in R if SEC.get(c)==s]].notna().sum(axis=1) for s in S});w=lambda z:(1+z).resample('W-FRI').prod()-1
W=w(S).sub(w(M),axis=0).loc['2007':]*100;nn=nn.resample('W-FRI').last().reindex(W.index);W=W.where(nn>=8)
for nm,f in (('>=+3%',W>=3),('<=-3%',W<=-3)):
    for h in (1,4,12):
        F=W.rolling(h).sum().shift(-h);ev=[]
        for s in W:
            last=-99
            for i in np.where(f[s].values)[0]:
                if i-last>12 and F[s].iat[i]==F[s].iat[i]: ev.append((W.index[i],s,F[s].iat[i]-F[s].mean()));last=i
        E=pd.DataFrame(ev,columns=['d','s','x']);g=E.groupby('d').x.mean();hc=E[E.s=='Healthcare'].x
        print(nm,h,'hafte n',len(E),'farq %.2f t %.1f'%(g.mean(),g.mean()/g.std()*len(g)**.5),'upar %.0f%%'%((E.x>0).mean()*100),'daur',[round(E[(E.d>=a)&(E.d<z)].x.mean(),2) for a,z in (('2007','2013'),('2013','2020'),('2020','2025'))],'| Healthcare n',len(hc),round(hc.mean(),2))
print('--- ulta hissa (<=-x%) ki sandeh-jaanch: timahi-cluster t, seema badal kar, idhar-udhar placebo (har sector ki ghatna ko random hafte par), pehle se kamzor (12 hafte) ya mazboot')
rg=np.random.default_rng(0);P12=W.rolling(12).sum().shift(1)
def evs(th,h,rnd=False):
    F=W.rolling(h).sum().shift(-h);ev=[]
    for s in W:
        idx=np.where((W[s]<=th).values)[0]
        if rnd: idx=np.sort(rg.choice(np.where(W[s].notna())[0],len(idx),replace=False))
        last=-99
        for i in idx:
            if i-last>12 and F[s].iat[i]==F[s].iat[i]: ev.append((W.index[i],s,F[s].iat[i]-F[s].mean(),P12[s].iat[i]));last=i
    return pd.DataFrame(ev,columns=['d','s','x','p'])
for th in (-2,-2.5,-3,-4):
    for h in (4,12):
        E=evs(th,h);g=E.groupby(E.d.dt.to_period('Q')).x.mean();q=[evs(th,h,True).x.mean() for _ in range(200)]
        print(th,h,'n',len(E),'farq %.2f timahi-t %.1f'%(E.x.mean(),g.mean()/g.std()*len(g)**.5),'placebo 5%% %.2f'%np.percentile(q,5),'| pehle kamzor %.2f (n%d) pehle mazboot %.2f (n%d)'%(E[E.p<0].x.mean(),(E.p<0).sum(),E[E.p>=0].x.mean(),(E.p>=0).sum()),'daur',[round(float(E[(E.d>=a)&(E.d<z)].x.mean()),2) for a,z in (('2007','2013'),('2013','2020'),('2020','2025'))])
print(evs(-3,12).groupby('s').x.agg(['count','mean']).round(2).T.to_string())
