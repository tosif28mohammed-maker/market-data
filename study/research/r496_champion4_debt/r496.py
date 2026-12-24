"""r496 (24 Dec 2026, research run) — CHAMPION-4: champion-3 (1/3 NIFTYBEES + 1/3 COMBO20 + 1/3 gold) me ASLI debt sleeve jodna.
Aarthik kaaran: bond ka term premium + equity-gold se kam rishta -> girawat kam (r175/r495: 5-asset debt ke saath DD -11%).
NIYAM PEHLE LIKHA (nateeja se pehle):
 Sleeves: N=NIFTYBEES (Nifty + 1.2% div), C=COMBO20 (r320 survfree, kharch+tax ke baad), G=gold INR, B=NIFTY GS 10YR TR index (HF) - 0.15%/saal kharch.
 B_tax roop: B ki har saal ki kamai par 31.2% tax (slab, Apr-2023 ke baad ka niyam poore daur par = sakht andaza).
 CH3 = N,C,G 1/3 har ek; CH4 = N,C,G,B 1/4 har ek; CH4t = CH4 par B_tax. Saal me ek baar rebalance, kharch 0.15%.
 PASS (DEV ..2024-06): CH4t Sharpe >= CH3 + 0.05 AUR maxDD kam se kam 3 ank kam AUR CAGR ghaata <= 2 ank;
   block-bootstrap (6 mahine) me Sharpe farq > 0 ki sambhavna >= 90%. Holdout (2024-07..): CH4t Sharpe CH3 se 0.1 se zyada kam nahi.
 Ek hi mel test (koi tuning nahi) -> multiple-testing gin: 1."""
import sys,os;sys.path.insert(0,'/home/claude/market-data/study/champion')
import numpy as np,pandas as pd,json,champion_v2_survfree as V
OUT=os.path.dirname(os.path.abspath(__file__))
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0);G=P['g']
g=pd.read_parquet('/home/claude/hf/day.parquet',columns=['symbol','timestamp','close']);g=g[g.symbol=='NIFTY GS 10YR'].copy()
g['date']=g.timestamp.dt.tz_convert('Asia/Kolkata').dt.tz_localize(None).dt.normalize();g=g.drop_duplicates('date').set_index('date').close.sort_index()
r=g.pct_change().fillna(0);r[r.abs()>0.10]=0;print('GS10 din',len(g),g.index[0].date(),g.index[-1].date(),'CAGR %.2f'%(((1+r).prod())**(250/len(r))*100-100))
r=r-0.0015/250;B=(1+r).cumprod()
R=pd.DataFrame({'N':NB,'C':c,'G':G,'B':B}).dropna().pct_change().dropna()
# B_tax: saal ke ant me us saal ki B kamai ka 31.2% kaato -> din-war lagbhag: positive saal-return par
yb=(1+R.B).groupby(R.index.year).prod()-1;taxf=(1-0.312*yb.clip(lower=0)/ (1+yb)).to_dict()
R['Bt']=R.B.copy()
for y,f in taxf.items():
    last=R.index[R.index.year==y][-1];R.loc[last,'Bt']=(1+R.loc[last,'B'])*f-1
def mix(w,R=R):
    k=list(w);v=np.array([w[x] for x in k],float);t=v.copy();o=[];y=R.index[0].year;X=R[k].values
    for d,rr in zip(R.index,X):
        if d.year!=y: s=v.sum();tr=np.abs(t*s-v).sum();v=t*(s-tr*.0015);y=d.year
        v=v*(1+rr);o.append(v.sum())
    return pd.Series(o,index=R.index)
M={'NIFTYBEES':{'N':1},'50/50 Nifty+gold':{'N':.5,'G':.5},'CH3 N+C+G':{'N':1/3,'C':1/3,'G':1/3},'CH4 +debt':{'N':.25,'C':.25,'G':.25,'B':.25},'CH4t +debt(tax)':{'N':.25,'C':.25,'G':.25,'Bt':.25},'debt(tax) akela':{'Bt':1}}
E={k:mix(w) for k,w in M.items()};res={}
print('shuru',R.index[0].date(),'ant',R.index[-1].date())
for k,n in E.items():
    res[k]=dict(dev=V.met(n[n.index<HO]),hold=V.met(n[n.index>=HO]),poora=V.met(n));print(f'{k:18s} DEV {res[k]["dev"]} | HOLD {res[k]["hold"]}')
roll={k:(n.shift(-750)/n)**(1/3)-1 for k,n in E.items()}
for k,z in roll.items(): print(f'3-saal khidki {k:18s} sabse bura {z.min()*100:5.1f} median {z.median()*100:5.1f}')
mo=lambda n:n.resample('ME').last().pct_change().dropna()
a=mo(E['CH4t +debt(tax)']);b=mo(E['CH3 N+C+G']);a,b=a[a.index<HO],b[b.index<HO]
sh=lambda x:(x.mean()*12-.06)/(x.std()*12**.5)
rng=np.random.default_rng(1);L=6;n=len(a);A=a.values;Bv=b.values;ds=[]
for _ in range(5000):
    s=rng.integers(0,n-L,int(np.ceil(n/L)));ix=np.concatenate([np.arange(i,i+L) for i in s])[:n];ds.append(sh(pd.Series(A[ix]))-sh(pd.Series(Bv[ix])))
ds=np.array(ds);print('DEV mahina Sharpe CH4t-CH3 %.3f, bootstrap P(>0) %.3f, 90%% %.2f..%.2f'%(sh(a)-sh(b),(ds>0).mean(),*np.percentile(ds,[5,95])))
# halaat: Nifty ke bure saal/mahine me debt kya karta? (scenario)
mn=mo(E['NIFTYBEES']);md=mo(E['debt(tax) akela']);mg=mo(pd.Series(G).reindex(E['NIFTYBEES'].index).ffill())
J=pd.DataFrame({'n':mn,'d':md,'g':mg}).dropna()
for nm,m in [('Nifty mahina <=-5%',J.n<=-.05),('-5..0',(J.n>-.05)&(J.n<=0)),('>0',J.n>0)]:
    print(f'{nm:18s} n{m.sum():3d} debt {J.d[m].mean()*100:+.2f}% gold {J.g[m].mean()*100:+.2f}%')
print('rishta (mahina) debt-Nifty %.2f debt-gold %.2f'%(J.d.corr(J.n),J.d.corr(J.g)))
yy=pd.DataFrame({k:n.resample('YE').last().pct_change() for k,n in E.items()}).dropna().round(3)*100;print(yy[['NIFTYBEES','CH3 N+C+G','CH4t +debt(tax)']].to_string())
json.dump(res,open(OUT+'/r496.json','w'),indent=1)
