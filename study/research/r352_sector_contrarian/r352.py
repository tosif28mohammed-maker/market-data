"""r352 (20 Dec 2026, AI-F731C1) — 'jo sector 3-4 saal se pichhda hai use kharido, 3-4 saal rakho'.
KARAN: paisa/nayi capacity pite sector se nikal jati hai -> supply ghatne par margin laut-ta hai (long-term reversal). Ulta: sector momentum.
NIYAM PEHLE LIKHA: survfree top-500 (turnover), 11 bade sector, EW sector return (>=8 share), 2003-. Har mahine pichhle 36/48 mahine ke excess par rank; sabse pichhde 3 sector (L) vs sab sector ka EW; hold 12 aur 36 mahine (overlapping tranche). Tulna: sabse aage 3 (W).
 PASS: L-EW mahina-farq t>=3 (Newey-West lag 12), 4 me >=3 roop +, teeno daur +. DEV ..2024-06, holdout band. 8 jaanch."""
import numpy as np,pandas as pd
H='/home/claude/market-data/';src=open(H+'study/research/r349_sector_cap/r349.py').read();exec(src[src.index("m={'Information"):src.index('CAP=[99]')].replace('RT+',"H+"))
R,TV,ON=pd.read_pickle('/tmp/surv_panel.pkl');k=R.index<'2024-07-01';R,TV,ON=R[k].clip(-.95,1),TV[k],ON[k];T=TV.rolling(125,min_periods=80).median().shift();U=(T.where(ON).rank(axis=1,ascending=False)<=500);X=R.where(U)
S={s:X[[c for c in R if SEC.get(c)==s]] for s in sorted(set(SEC.values()))};S={s:z for s,z in S.items() if z.notna().sum(axis=1)['2005':].median()>=8}
mo=lambda z:(1+z.fillna(0)).resample('ME').prod()-1
Q=pd.DataFrame({s:mo(z.mean(axis=1)) for s,z in S.items()}).loc['2003-07':];E=Q.sub(Q.mean(axis=1),axis=0)
print('sector',len(Q.columns),list(Q.columns),'label hissa %.0f%%'%(X.notna().values[:,[c in SEC for c in R]].sum()/X.notna().values.sum()*100))
def nw(x,L=12):
    x=x.dropna();u=x-x.mean();n=len(x);v=(u@u)/n+2*sum((1-j/(L+1))*(u.values[j:]@u.values[:-j])/n for j in range(1,L+1));return x.mean()/np.sqrt(v/n)
for F in (12,36,48):
    P=np.log1p(Q).rolling(F).sum();rk=P.rank(axis=1)
    for h in (12,36):
        for nm,sel in (('pichhde3',rk<=3),('aage3',rk>len(Q.columns)-3)):
            w=sel.where(P.notna()).astype(float).shift(1).rolling(h,min_periods=1).mean();w=w.div(w.sum(axis=1),axis=0);x=(w*E).sum(axis=1,min_count=1)*1200
            x=x[P.notna().all(axis=1).shift(1,fill_value=False)]
            print(f"dekho {F}m rakho {h}m {nm}: {x.mean():+.1f}%/saal nw-t {nw(x):.1f} | daur",[round(float(x[a:z].mean()),1) for a,z in (('2006','2012'),('2013','2018'),('2019','2024'))],f"n {len(x)}")
P=np.log1p(E).rolling(36).sum().iloc[-1].sort_values()*100;print('Jun 2024 tak 36m excess',P.round(0).to_dict())
