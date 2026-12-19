"""r332 (19 Dec 2026) — i322 + i64: kachche maal ka bhaav -> kampaniyon ka margin aur share. Data: survfree results_financials (asli ghoshna tareekh, 2015-26) — SHUDDH margin (gross margin uplabdh nahi). NIYAM PEHLE:
 dC = INR commodity ka timahi-ausat, saal-dar-saal % badlaav (log). dM = net margin saal-dar-saal badlaav (ank). Jodi: copper->cable/wire, Brent->paint, Brent->tyre, aluminium->NALCO/HINDALCO type utpaadak (ulta ishara, jaanch ke liye: + aana chahiye).
 (1) dM ka dC(usi timahi) aur dC(1 timahi pehle) se rishta: timahi-star ausat basket, corr + t (n timahi; overlap ke liye Newey-West 4).
 (2) Paise wala sawal: timahi khatam hone ke agle din dC pata hota hai; agle 60 din basket ka excess (Nifty500-jaisa EW top500) dC se? PASS |t|>=3; 1.5-3 analysis."""
import sys,os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=H+'/../../..';sys.path.insert(0,RT+'/study/champion')
import surv_panel as SP
rd=lambda p:pd.read_csv(f'{RT}/data/global/{p}.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
fx=rd('FX_USDINR');f=pd.read_csv(SP.S+'/adj/results_financials.csv.gz',low_memory=False,parse_dates=['QUARTER_END']);f=f[(f.REVENUE>0)&f.NET_PROFIT.notna()]
f['m']=(f.NET_PROFIT/f.REVENUE*100).clip(-30,40);f['Q']=f.QUARTER_END.dt.to_period('Q')
R,TV,ON=SP.load();R=R[R.index>='2015-01-01'].clip(-.95,1);TV=TV.reindex(R.index);U=TV.rolling(60,min_periods=40).median().rank(axis=1,ascending=False)<=500;ew=R.where(U.shift(1,fill_value=False)).mean(axis=1).fillna(0)
def nw(x,y,L=4):
    d=pd.concat([x,y],axis=1).dropna();a=d.iloc[:,0];b=d.iloc[:,1]
    if len(d)<12: return 'n kam'
    X=np.column_stack([np.ones(len(d)),a]);be=np.linalg.solve(X.T@X,X.T@b.values);e=b.values-X@be;S=(X*e[:,None]).T@(X*e[:,None])
    for l in range(1,L+1): G=(X[l:]*e[l:,None]).T@(X[:-l]*e[:-l,None]);S+=(1-l/(L+1))*(G+G.T)
    V=np.linalg.inv(X.T@X)@S@np.linalg.inv(X.T@X);return f"corr {a.corr(b):+.2f} t{be[1]/V[1,1]**.5:+.1f} n{len(d)} (+10% par {be[1]*np.log(1.1):+.2f})"
B={'copper->cable/wire':('CMD_COPPER',['POLYCAB','KEI','FINCABLES','RRKABEL','HAVELLS','APARINDS','UNIVCABLES','PRECWIRE','RAMRAT']),'Brent->paint':('CMD_BRENT',['ASIANPAINT','BERGEPAINT','KANSAINER','AKZOINDIA','INDIGOPNTS','SHALPAINTS']),
 'Brent->tyre':('CMD_BRENT',['MRF','APOLLOTYRE','CEATLTD','JKTYRE','BALKRISIND','TVSSRICHAK','GOODYEAR']),'aluminium->utpaadak':('CMD_ALUMINIUM',['NATIONALUM','HINDALCO','VEDL']),'copper->utpaadak':('CMD_COPPER',['HINDCOPPER'])}
for k,(c,s) in B.items():
    p=rd(c);p=(p*fx.reindex(p.index).ffill()).dropna();q=np.log(p.resample('QE').mean());q.index=q.index.to_period('Q');dC=q.diff(4);dq=q.diff();z=[]
    for x in s:
        g=f[f.SYMBOL==x]
        if not len(g): continue
        bs='consolidated' if (g.BASIS=='consolidated').sum()>=(g.BASIS=='standalone').sum()*.7 else 'standalone';z.append(g[g.BASIS==bs].drop_duplicates('Q',keep='last').set_index('Q').m.sort_index().reindex(pd.period_range('2015Q1','2026Q3',freq='Q')).diff(4).rename(x))
    Z=pd.concat(z,axis=1);M=Z.mean(axis=1).where(Z.notna().sum(axis=1)>=min(3,len(s)));cs=[x for x in s if x in R];bx=R[cs].mean(axis=1).fillna(0)-ew;cu=bx.cumsum();fw={};bk={}
    for per in dC.index:
        e=R.index.searchsorted(per.end_time.normalize(),side='right')
        if 60<=e<len(R)-61: fw[per]=(cu.iloc[e+60]-cu.iloc[e])*100;bk[per]=(cu.iloc[e-1]-cu.iloc[e-61])*100
    fw=pd.Series(fw);bk=pd.Series(bk);de=fw[fw.index<'2024Q2']
    print(f"\n{k} [{', '.join(x.name for x in z)}]\n  margin(ank) ~ dC usi timahi: {nw(dC,M)}\n  margin ~ dC 1 timahi pehle: {nw(dC.shift(1),M)}\n  margin ~ dC 2 timahi pehle: {nw(dC.shift(2),M)}\n  share usi timahi(60d) ~ dq: {nw(dq,bk)}\n  share AGLE 60d ~ dq: dev {nw(dq,de)}\n  share AGLE 60d ~ dC yoy: dev {nw(dC,de)}")
    print('  dC abhi (yoy, 2026Q4 ab tak): %.0f%%; q/q %.0f%%'%((np.exp(dC.iloc[-1])-1)*100,(np.exp(dq.iloc[-1])-1)*100))
