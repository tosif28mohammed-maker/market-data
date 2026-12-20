"""r354b — gold 15 Dec->25 Jan (r354 B) ki sandeh-jaanch. NIYAM PEHLE: (1) poore saal ki 52 hafta-khidki (41 calendar din) me asli ka rank aur max-t placebo (saal ke andar ghuma kar); (2) tareekh 1-31 Dec x 5 Jan-10 Feb plateau;
(3) USD/INR/GOLDBEES, silver; (4) 1975-2000 alag data (mahina-ausat bhaav, datasets/gold-prices) — asli bahar-namoona: Dec->Jan aur Dec->Feb badhat; (5) portfolio: 'sirf us khidki me gold' vs 'hamesha'. KAAM KA sirf agar 1 me max-t p<0.05 AUR 4 me bhi t>=2."""
import numpy as np,pandas as pd,os
RT='/home/claude/market-data/data/';rd=lambda f:pd.read_csv(RT+'global/'+f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
g=rd('CMD_GOLD.csv');g=g[g>0];fx=rd('FX_USDINR.csv').reindex(g.index).ffill();s=rd('CMD_SILVER.csv');s=s[s>0];gb=rd('IN_GOLDBEES.csv')
DEV=pd.Timestamp('2024-07-01')
def w(p,m1,d1,m2,d2,z=DEV):
    o={}
    for y in range(2000,2027):
        a=pd.Timestamp(y,m1,d1);b=pd.Timestamp(y+(m2<m1),m2,d2);i,j=p.index.searchsorted(a),p.index.searchsorted(b)
        if j<len(p) and b<z and (p.index[i]-a).days<6: o[b.year]=(p.iloc[j]/p.iloc[i]-1)*100
    return pd.Series(o)
t=lambda x:(round(x.mean(),2),round(x.mean()/x.std()*len(x)**.5,2),len(x),round((x>0).mean(),2))
for n,p in (('USD gold',g),('INR gold',(g*fx).dropna()),('GOLDBEES',gb),('silver',s)): x=w(p,12,15,1,25);print(n,t(x),'2001-12',t(x[x.index<=2012]),'2013-24',t(x[x.index>2012]))
print('plateau t:',{(a,f'{m}/{b}'):t(w(g,12,a,m,b))[1] for a in (1,8,15,22,30) for m,b in ((1,5),(1,15),(1,25),(2,10))})
lg=np.log(g[g.index<DEV]);dr=lg.diff().dropna();dr=dr-dr.mean()     # saal ke ausat badhav ko hata kar
doy=dr.index.dayofyear;yr=dr.index.year
def alt(r):
    M=pd.DataFrame({'y':yr,'d':doy,'r':r}).pivot_table(index='y',columns='d',values='r',aggfunc='sum').reindex(columns=range(1,367)).fillna(0);Z=np.hstack([M.values[:-1],M.values[1:]]);c=np.cumsum(np.hstack([np.zeros((len(Z),1)),Z]),axis=1)
    st=np.arange(0,364,7);W=c[:,st+42]-c[:,st];return W.mean(0)/W.std(0,ddof=1)*len(W)**.5,st
T,st=alt(dr.values);k=np.argsort(-T)[:6];print('6-hafta khidki sabse upar (shuru din-no, t):',[(int(st[i]),round(T[i],1)) for i in k],'| 15 Dec(349):',round(T[np.abs(st-350).argmin()],1))
rg=np.random.default_rng(0);mx=[];v=dr.values
for _ in range(1000):   # har saal ko alag random kadam ghumao: mausam toote, utaar-chadhav bache
    r=v.copy()
    for y in np.unique(yr): q=np.where(yr==y)[0];r[q]=np.roll(v[q],rg.integers(len(q)))
    mx.append(alt(r)[0].max())
print('max-t placebo 95%% %.2f ; asli max %.2f p %.3f ; 15Dec khidki p %.3f'%(np.percentile(mx,95),T.max(),np.mean(np.array(mx)>=T.max()),np.mean(np.array(mx)>=T[np.abs(st-350).argmin()])))
m=pd.read_csv(os.path.dirname(os.path.abspath(__file__))+'/gold_monthly_hist.csv');m.columns=['d','p'];m['d']=pd.to_datetime(m.d);m=m.set_index('d').p;r=np.log(m).diff()*100
for a,z in (('1975','2000'),('2001','2024-06')):
    q=r[a:z];ex=q-q.mean();print('mahina-ausat bhaav',a,z,{k:(round(ex[ex.index.month==k].mean(),1),round(ex[ex.index.month==k].mean()/ex[ex.index.month==k].std()*(ex.index.month==k).sum()**.5,1)) for k in range(1,13)})
    f=(np.log(m).shift(-2)-np.log(m))*100;f=f[a:z];d=f[f.index.month==12].dropna();print('   Dec->Feb ausat',t(d),'kisi bhi 2 mahine',round(f.mean(),2))
