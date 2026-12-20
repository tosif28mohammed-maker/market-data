"""r348 (20 Dec 2026, i80) — FPI ka ROZ ka shuddh cash-paisa (NSDL 2016-24H1) → Nifty/BankNifty aage 1/5/20 din.
KARAN: bade fund kai din me khareedte hain (flow me lagatarpan) → daam par dabaav aage bhi; ya ulta: dabaav hatne par waapsi.
NIYAM PEHLE LIKHA: Z1 = us din ka net / pichhle 250 din ka std; Z5, Z20 = 5/20 din ka jod waise hi; RES = Z1 me se usi din ke Nifty return ka hissa hatakar (chhupa paisa).
 10 signal: Z1>=1, Z1<=-1, Z5>=1, Z5<=-1, Z20>=1, Z20<=-1, 5+ din lagataar kharid, 5+ din lagataar bikri, RES>=1, RES<=-1. Entry signal pata chalne ke AGLE close par, 1/5/20 din. x 2 index = 60 jaanch.
 PASS: |t| (aam dino se farq, HAC) >=3 AUR teeno daur (16-18,19-21,22-24H1) ek disha, kharch 0.05% ke baad +. Warna FAIL. Portfolio: Z20>0 to Nifty, warna cash 4.5% vs NIFTYBEES.
 Holdout (2024-07+) band, sirf PASS par."""
import numpy as np,pandas as pd
S='/home/claude/survfree/adj/';R='/home/claude/market-data/data/'
f=pd.read_csv(S+'fpi_daily_nsdl.csv.gz',parse_dates=['DATE']);f=f[(f.ASSET=='Equity')&(f.ROUTE=='Stock Exchange')].set_index('DATE').NET_INR_CR.sort_index()
rd=lambda s:pd.read_csv(R+s+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
N=rd('NIFTY').close;B=rd('BANKNIFTY').close;HO=pd.Timestamp('2024-07-01');D=N.index[(N.index>='2015-12-01')&(N.index<HO)]
f=f[f.index<HO];N=N.reindex(D);B=B.reindex(D).ffill();r=N.pct_change();x=f.reindex(D)
print('report-din milaan: corr(flow[T], Nifty ret[T-k])',{k:round(x.corr(r.shift(k)),2) for k in (-1,0,1,2)},'gayab din',int(x.isna().sum()))
lag=max((0,1),key=lambda k:x.corr(r.shift(k)));print('flow report T = sauda T-%d'%lag)
x=x.fillna(0);sd=lambda s:s/s.rolling(250,min_periods=120).std().shift()
Z1,Z5,Z20=sd(x),sd(x.rolling(5).sum()),sd(x.rolling(20).sum());rt=r.shift(lag);be=(Z1.rolling(250,min_periods=120).cov(rt)/rt.rolling(250,min_periods=120).var()).shift();RES=Z1-be*rt
sg=np.sign(x);st=sg.groupby((sg!=sg.shift()).cumsum()).cumcount()+1
G={'Z1>=1':Z1>=1,'Z1<=-1':Z1<=-1,'Z5>=1':Z5>=1,'Z5<=-1':Z5<=-1,'Z20>=1':Z20>=1,'Z20<=-1':Z20<=-1,'kharid5+':(sg>0)&(st>=5),'bikri5+':(sg<0)&(st>=5),'RES>=1':RES>=1,'RES<=-1':RES<=-1}
print('flow autocorr',[round(x.autocorr(k),2) for k in (1,2,5,20)])
def hac(y,d,L):
    k=y.notna();y=y[k].values;d=d[k].values.astype(float);X=np.c_[np.ones(len(y)),d];b=np.linalg.lstsq(X,y,rcond=None)[0];u=(y-X@b)[:,None]*X;Q=u.T@u
    for l in range(1,L+1): g=u[l:].T@u[:-l];Q+=(1-l/(L+1))*(g+g.T)
    i=np.linalg.inv(X.T@X);return b[1],b[1]/np.sqrt((i@Q@i)[1,1])
rows=[];ok=Z20.notna()&Z1.notna()
for nm,P in (('NIFTY',N),('BANKNIFTY',B)):
    for h in (1,5,20):
        y=(P.shift(-1-h)/P.shift(-1)-1)*100;y=y.where(ok)
        for g,d in G.items():
            b,t=hac(y,d,max(h,1));e=[round(y[d&(y.index>=a)&(y.index<z)].mean()-y[(y.index>=a)&(y.index<z)].mean(),2) for a,z in (('2016','2019'),('2019','2022'),('2022','2025'))]
            rows.append(dict(idx=nm,h=h,sig=g,n=int(d[y.notna()].sum()),farq=round(b,2),t=round(t,2),daur=e,ek_disha=len(set(np.sign(e)))==1))
T=pd.DataFrame(rows);T.to_csv('/home/claude/market-data/study/research/r348_fpi_daily/table.csv',index=False);print(T.reindex(T.t.abs().sort_values(ascending=False).index).head(14).to_string());print('|t|>=2:',(T.t.abs()>=2).sum(),'/',len(T),' |t|>=3:',(T.t.abs()>=3).sum())
for nm,z in (('Z20>0',Z20>0),('Z20<=0 (ulta)',Z20<=0),('Z5>0',Z5>0)):
    k=ok[ok].index;p=z.shift(2).reindex(k).fillna(False).astype(bool);c=p.astype(int).diff().abs().fillna(0)*.0005;s=np.where(p,r.reindex(k)+.012/250,.045/250)-c;n=(1+pd.Series(s,k)).cumprod();q=(1+r.reindex(k).fillna(0)+.012/250).cumprod()
    m=lambda n:f"{((n.iloc[-1]/n.iloc[0])**(365.25/(n.index[-1]-n.index[0]).days)-1)*100:.1f}%/DD{(n/n.cummax()-1).min()*100:.0f}/Sh{(n.pct_change().mean()*250-.06)/(n.pct_change().std()*250**.5):.2f}"
    print(nm,m(n),'badlaav',int((c>0).sum()),'| NIFTYBEES',m(q))
# placebo: Z20>0 jaisi hi lambi-chhoti pakad, par samay ghuma kar (circular shift) 1000 baar; aur 2020 hata kar
k=ok[ok].index;p=(Z20>0).shift(2).reindex(k).fillna(False).values;rr=r.reindex(k).fillna(0).values;rg=np.random.default_rng(1)
def sh(p,mask=None):
    c=np.r_[0,np.abs(np.diff(p.astype(int)))]*.0005;s=np.where(p,rr+.012/250,.045/250)-c;s=s if mask is None else s[mask];return (s.mean()*250-.06)/(s.std()*250**.5)
m20=~((k>='2020-02-15')&(k<='2020-06-30'));q=np.array([[sh(np.roll(p,j)),sh(np.roll(p,j),m20)] for j in rg.integers(60,len(p)-60,1000)]);a=sh(p),sh(p,m20);bh=np.ones(len(p),bool)
print('Z20>0 Sharpe',np.round(a,2),'placebo se upar %',[round((q[:,i]<a[i]).mean()*100) for i in (0,1)],'| Nifty Sharpe (poora, 2020-crash hata kar)',round(sh(bh),2),round(sh(bh,m20),2))
