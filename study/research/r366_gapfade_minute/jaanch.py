"""r366 jaanch: (1) UC me phansna, (2) outlier, (3) liquidity-wise kharch, (4) circuit-band share hatana, (5) aam share ka open->close (placebo), (6) tax ke baad kitaab, (7) paper ke asli saudon se milaan (Aug-Nov 2026)."""
import sys,numpy as np,pandas as pd;sys.argv=['x'];exec(open('r366.py').read().split("if __name__=='__main__':")[0])
last={k:(q[2][q[0]<365][-5:],q[3][q[0]<365][-5:],max(q[2])) for k,q in G.items()}
S['uc']=[bool((last[(s,d)][0]==last[(s,d)][1]).all() and last[(s,d)][0].max()>=last[(s,d)][2]*.9995) for s,d in zip(S.sym,S.d)]
S['dhi']=[last[(s,d)][2] for s,d in zip(S.sym,S.d)]
u=S[S.uc&(S.wA!='SL')];print('15:15 par UC me band (cover namumkin):',len(u),'A unka ausat',round(u.A.mean(),2),'| SL lagne ke baad UC band:',int((S.uc&(S.wA=='SL')).sum()))
S['A2']=np.where(S.uc&(S.wA!='SL'),S.A-3,S.A);S['wA2']=S.wA;print('phanse saude par 3% auction jurmana:',st(S,'A2',.22))
slip=np.select([S.T60<5,S.T60<25,S.T60<100],[.30,.12,.07],.04)*2+.12;S['An']=S.A2-slip;S['wAn']=S.wA;S['Bn']=S.B-slip;S['wBn']=S.wB
print('kharch liquidity se (T60<5cr .72%, <25 .36, <100 .26, else .20): A',st(S,'An',0),'\n   B',st(S,'Bn',0))
for a,b in ((0,5),(5,25),(25,1e9)): g=S[(S.T60>=a)&(S.T60<b)];print('  T60',a,b,st(g,'An',0))
q=S.An.clip(S.An.quantile(.01),S.An.quantile(.99));print('winsor 1%:',round(q.mean(),3),'| median',round(S.An.median(),3),'| top 10 share ka yogdaan',round(S.groupby('sym').An.sum().nlargest(10).sum()/S.An.sum(),2),'share',S.sym.nunique())
L=T[T.T60>=5].copy();L['k']=L.groupby('d').cumcount();L=L[L.k<5];L['An']=L.A-np.select([L.T60<25,L.T60<100],[.12,.07],.04)*2-.12;L['wAn']=L.wA;print('sirf T60>=5cr (us din top5):',st(L,'An',0))
for y,g in L.groupby(L.d.dt.year): print('   ',y,st(g,'An',0))
dd=(L.An/100).groupby(L.d).sum()/5;t=dd*np.where(dd>0,1,1);nv=(1+t).cumprod();yr=(nv.index[-1]-nv.index[0]).days/365.25;ann=dd.groupby(dd.index.year).sum()
print('  kitaab T60>=5: %/saal tax pehle',round((nv.iloc[-1]**(1/yr)-1)*100,1),'DD',round((nv/nv.cummax()-1).min()*100,1),'Sharpe',round(dd.mean()/dd.std()*250**.5,2),'| 31.2% tax ke baad saal-jod (bina chakravriddhi):',(ann*.688*100).round(1).to_dict())
D0=pd.read_parquet(H+'day.parquet',columns=['symbol','timestamp','open','close','volume']);D0=D0[D0.timestamp>='2021-09-01'];D0['d']=D0.timestamp.dt.tz_convert('Asia/Kolkata').dt.tz_localize(None).dt.normalize();D0=D0[D0.d<'2024-07-01'];D0=D0.sort_values(['symbol','d']);D0['gap']=D0.open/D0.groupby('symbol').close.shift()-1;D0['tv']=D0.close.astype(float)*D0.volume/1e7;D0['T60']=D0.groupby('symbol').tv.transform(lambda x:x.shift().rolling(60,min_periods=40).median());D0=D0[(D0.d>='2022')&(D0.T60>=1)];D0['oc']=(1-D0.close/D0.open)*100
print('placebo: short open->close (bina kharch) din-ausat, gap khaane:');print(D0.groupby(pd.cut(D0.gap,[-.2,-.02,-.005,.005,.01,.02,.03,.05,.08,.2])).oc.agg(['size','mean','median']).round(3).to_string())
