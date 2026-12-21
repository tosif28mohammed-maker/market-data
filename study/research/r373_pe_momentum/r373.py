"""r373 (21 Dec 2026) — Quant India: P/E ka star nahi, uski 1/3-mahine ki RAFTAR agle mahine ki girawat batati hai (PE momentum tez -> kamzor).
KARAN: kamai se tez bhaav badhna = mehnga, waapsi. Par 1-3 mahine me E lagbhag sthir hai, isliye PE-raftar ~ bhaav-raftar; asli sawaal: bhaav-raftar ke aage kuch naya?
NIYAM PEHLE LIKHA: Nifty 50, Next 50, Midcap/Smallcap, Bank (index_valuation.csv). Mahine ka ant; agla mahina. (a) corr/beta t; (b) upar ka tihai (PE 1m/3m, sirf pichhle >=36 mahine ka quantile) par cash; (c) bhaav-raftar hatane ke baad bacha asar = E-raftar.
 PASS: Nifty me |t|>=3 aur >=4/5 index usi disha + cash-niyam Sharpe>hold. DEV <2024-07. Sankatkaal Mar 2021 standalone->consolidated PE badlav (Nifty PE achanak gira): +-10% ka farq (PE vs bhaav) wale mahine hatao."""
import pandas as pd,numpy as np,os
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')
d=pd.read_csv(RT+'/data/indices/index_valuation.csv',low_memory=False);d['date']=pd.to_datetime(d.date);d['k']=d['index'].str.lower().str.strip()
for x in ('close','pe'): d[x]=pd.to_numeric(d[x],errors='coerce')
def ols(y,X):
    X=np.column_stack([np.ones(len(X)),X]);b,*_=np.linalg.lstsq(X,y,rcond=None);e=y-X@b;s=np.sqrt(np.diag(np.linalg.inv(X.T@X))*(e@e)/(len(y)-X.shape[1]));return b[1:],b[1:]/s[1:]
for k in ('nifty 50','nifty next 50','nifty midcap 50','nifty midcap 100','nifty smallcap 100','nifty bank','nifty 500'):
    q=d[d.k==k].drop_duplicates('date').set_index('date').sort_index();m=q[['close','pe']].resample('ME').last().dropna()
    m=m[m.index<'2024-07-01']
    if len(m)<60: print(k,'mahine',len(m),'kam');continue
    r=np.log(m.close).diff();p=np.log(m.pe).diff();bad=(p-r).abs()>.10
    p1=p.where(~bad);p3=p1.rolling(3).sum();r3=r.rolling(3).sum();fw=(m.close.shift(-1)/m.close-1);out=[k,f'{m.index[0].date()} n{len(m)} hataye {int(bad.sum())}']
    for nm,s,rr in (('1m',p1,r),('3m',p3,r3)):
        z=pd.DataFrame({'y':fw*100,'p':s*100,'r':rr*100}).dropna();b,t=ols(z.y.values,z[['p']].values);b2,t2=ols(z.y.values,z[['p','r']].values)
        lim=s.expanding(36).quantile(2/3).shift();on=(s<=lim).where(lim.notna()).dropna();w=pd.DataFrame({'on':on.astype(float),'f':fw}).dropna();st=w.on*w.f+(1-w.on)*.005-w.on.diff().abs().fillna(0)*.001;sh=lambda x:(x.mean()*12-.06)/(x.std()*12**.5)
        g=pd.DataFrame({'dn':(fw<-.02).astype(float),'s':s}).dropna();hi=g.s>g.s.quantile(2/3)
        out.append(f"| {nm} beta {b[0]:+.3f} t{t[0]:.1f}; bhaav ke saath PE t{t2[0]:.1f} bhaav t{t2[1]:.1f}; girawat(<-2%) upar tihai {g.dn[hi].mean():.0%} baaki {g.dn[~hi].mean():.0%}; cash-niyam Sh {sh(st):.2f} vs hold {sh(w.f):.2f} (n{len(w)})")
    print(*out)
