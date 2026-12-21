"""r371 (21 Dec 2026) — aaj PSU bank index -4.3% ek din me (Nifty -0.65%). Ek sector ka akela ek-din ka crash: agle 5/20/60 din? (r350 = hafte wala, aage kamzor.)
KARAN: khabar ek din me poori nahi bikti (bade fund dheere nikalte) -> aage kamzor; ya ghabrahat -> waapsi.
NIYAM PEHLE LIKHA: PSU BANK tokri (barabar, us din trade hue sarkari bank) aur bade sector (r349 label, top-500, >=8 share). Ghatna = sector ka din minus baaki top-500 <= -x% (x=2,2.5,3,4), pichhle 20 din me pehli. PSU bank ki seema 3% mukhya; sab sector 2.5% mukhya.
 Agle din band se naap (sauda agle din band par), sector minus bazaar. Placebo: random din x2000 usi sector me. Timahi-cluster t. PASS: |t|>=3 aur aas-paas seema usi disha, teeno daur. DEV <2024-07; holdout band. 2 mukhya jaanch x 3 avadhi."""
import sys,os
HH=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(HH+'/../../..');sys.path.insert(0,RT+'/study/champion')
import pandas as pd,numpy as np,surv_panel as SP
R,TV,ON=SP.load();HO=pd.Timestamp('2024-07-01');k=R.index<HO;R=R[k].clip(-.95,1);TV=TV[k];ON=ON[k]
src=open(RT+'/study/research/r349_sector_cap/r349.py').read();exec('m='+src.split("\nm=")[1].split("\n")[0]);SEC={}
for f in ('fo_exits_sector_fate.csv','dead_sector_ai.csv','info.csv'):
    d=pd.read_csv(RT+'/data/fund/'+f)
    for s,x in zip(d.symbol,d.sector):
        if isinstance(x,str) and x not in ('UNKNOWN',''): SEC[s]=m.get(x,x)
PSB='SBIN PNB BANKBARODA BANKINDIA CANBK UNIONBANK INDIANB CENTRALBK IOB UCOBANK MAHABANK PSB ALBK ANDHRABANK CORPBANK DENABANK ORIENTBANK SYNDIBANK UNITEDBNK VIJAYABANK SBT SBBJ MYSOREBANK IDBI'.split()
rk=TV.rolling(125,min_periods=80).median().shift().rank(axis=1,ascending=False);X=R.where(ON&(rk<=500));M=X.mean(axis=1)
Z={'PSU BANK':R[[s for s in PSB if s in R]].where(ON).mean(axis=1)}
for s in sorted(set(SEC.values())):
    c=[x for x in R if SEC.get(x)==s];y=X[c]
    if y.notna().sum(axis=1).median()>=8: Z[s]=y.mean(axis=1)
Z=pd.DataFrame(Z).sub(M,axis=0)[lambda q:q.index>='2004-01-01'];CS=(1+Z.fillna(0)).cumprod();rng=np.random.default_rng(371)
def fw(n): return (CS.shift(-n-1)/CS.shift(-1)-1)*100
F={n:fw(n) for n in (5,20,60)}
def ev(cols,x):
    o=[]
    for s in cols:
        h=(Z[s]<=-x/100);h=h&~(h.shift().fillna(False).rolling(20,min_periods=1).max().astype(bool));o+=[(s,d) for d in Z.index[h]]
    return o
for lab,cols in (('PSU BANK',['PSU BANK']),('SAB SECTOR',[c for c in Z if c!='PSU BANK'])):
    for x in (2,2.5,3,4):
        e=ev(cols,x);print(f'\n{lab} <=-{x}% n{len(e)}',end=' ')
        for n in F:
            q=pd.Series([F[n].at[d,s] for s,d in e],index=[d for s,d in e]).dropna()
            if len(q)<8: continue
            c=q.groupby(q.index.to_period('Q')).mean();pl=[np.nanmean([F[n][s].values[rng.integers(0,len(Z)-61)] for s,_ in e]) for _ in range(400)];er=[round(float(q[(q.index>=a)&(q.index<b)].mean()),1) for a,b in (('2004','2011'),('2011','2018'),('2018','2030'))]
            print(f'| {n}d {q.mean():+.2f} med {q.median():+.1f} t{c.mean()/c.std()*len(c)**.5:.1f} upar {(q>0).mean():.0%} pl%{np.mean([p<q.mean() for p in pl]):.2f} {er}',end=' ')
print()
