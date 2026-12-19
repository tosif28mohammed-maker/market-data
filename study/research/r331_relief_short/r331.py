"""r331 (19 Dec 2026) — i376: S&P ki raahat-teji (+1% wala din, par S&P 5 din <=-3%) ke agle din BankNifty/Nifty short 9:15->15:15, SL 1%. r314 me post-hoc mila (n33 +1.29).
 KARAN: girte bazaar me raahat ki teji par India zyada upar khulta, phir bikwali. NIYAM PEHLE: khoj wale daur se alag karke jaancho: crisis (2008-01..2009-06, 2020-02-15..2020-06) bahar; dev 2007..2024-06; PASS: crisis ke bina n>=20, ausat >0.20%, t>=2, median>0, shuffle p<0.05, aur seema badalne par (5d <=-2/-3/-4) ek disha.
 Saath: 18 Dec ka haal (S&P 50DMA neeche + badi teji >=2%) alag tokri."""
import pandas as pd,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__));T=pd.read_csv(H+'/../r314_usfade_circumstances/r314_trades.csv',parse_dates=['date']);T=T[(T.side==-1)];rng=np.random.default_rng(3)
T['sp5']=T.sp5.astype(float);cr=((T.date>='2008-01-01')&(T.date<'2009-07-01'))|((T.date>='2020-02-15')&(T.date<'2020-07-01'));b50=~T.sp_ma50.astype(str).eq('True')
def s(X,base):
    r=X.ret.values
    if len(r)<3: return f'n{len(r)}'
    a=np.array([rng.choice(base.ret.values,len(r),replace=False).mean() for _ in range(3000)]);return f"n{len(r)} ausat {r.mean():+.2f} median {np.median(r):+.2f} jeet {(r>0).mean()*100:.0f}% t{r.mean()/r.std(ddof=1)*len(r)**.5:.1f} p{(a>=r.mean()).mean():.3f}"
for sy in ('BANKNIFTY','NIFTY'):
    for lab,m in (('dev sab',T.date<'2024-07-01'),('dev crisis-bina',(T.date<'2024-07-01')&~cr)):
        B=T[(T.sym==sy)&m];mm=lambda q:q.reindex(B.index);print(sy,lab,'| sab short',s(B,B))
        for nm,c in (('5d<=-2',T.sp5<=-2),('5d<=-3',T.sp5<=-3),('5d<=-4',T.sp5<=-4),('50DMA neeche',b50),('50DMA neeche & S&P>=+2',b50&(T.us>=2)),('50DMA upar',~b50)): print('   ',nm,s(B[mm(c)],B))
sp=pd.read_csv(H+'/../../../data/global/US_SP500.csv',parse_dates=['date']).set_index('date').close;print('17 Dec S&P 5 din',round((sp.pct_change(5)*100).loc['2026-12-17'],2))
