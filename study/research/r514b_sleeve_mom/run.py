"""r514b / i443 — CHAMPION-3 hisson (N,C,G) par SLEEVE MOMENTUM (Moskowitz-Ooi-Pedersen 2012 TSMOM; Asness 'Value and Momentum Everywhere').
NIYAM PEHLE LIKHA (28 Dec 2026): aarthik kaaran — bade kharidar dheere chalte hain (PBoC 25 mahine lagaatar gold, FPI mahino tak ek disha) -> asset-star trend tikta hai.
 Mahine ke ant faisla, agle din se, kharch 0.15% turnover; mahina rebal.
 T1 RANK: pichhle 12-1 mahine return se best 50% / beech 30% / worst 20%.
 T2 TREND: jis hisse ka 12m return <0 uska 1/3 cash (4.5%/saal); baaki 1/3.
 Tulna CHAMPION-3 (1/3 saalana). PASS (dev ..2024-06): Sharpe >=+0.05, DD bura nahi, mahina-excess t>=2.5, worstY bura nahi; holdout sirf aakhri jaanch."""
import sys;sys.path.insert(0,'/home/claude/market-data/study/champion')
import numpy as np,pandas as pd,champion_v2_survfree as V
R=pd.read_pickle('/tmp/r514_R.pkl');R['K']=V.CASH;HO=V.HO;L=(1+R).cumprod()
def run(mode):
    X=R.values;D=R.index;v=np.array([1/3,1/3,1/3,0]);o=[];W=[]
    for i,d in enumerate(D):
        if i>0 and D[i-1].month!=d.month:
            t=None
            if mode=='eqy':
                if D[i-1].year!=d.year: t=np.array([1/3,1/3,1/3,0])
            elif i>252:
                m=(L.iloc[i-22].values[:3]/L.iloc[i-253].values[:3]-1)
                if mode=='rank': r=np.argsort(-m);t=np.zeros(4);t[r]=[.5,.3,.2]
                if mode=='trend': t=np.append(np.where(m>0,1/3,0),0);t[3]=1-t.sum()
            if t is not None: s=v.sum();tr=np.abs(t*s-v).sum();v=t*(s-tr*.0015)
        v=v*(1+X[i]);o.append(v.sum());W.append(v/v.sum())
    return pd.Series(o,index=D),pd.DataFrame(W,index=D,columns=list('NCGK'))
E={m:run(m) for m in ['eqy','rank','trend']};mo=lambda n:n.resample('ME').last().pct_change().dropna();b=E['eqy'][0]
for k,(n,W) in E.items():
    x=(mo(n)-mo(b));xd=x[x.index<HO];t=xd.mean()/xd.std()*len(xd)**.5 if xd.std()>0 else 0
    print(k,'dev',V.met(n[n.index<HO]),'hold',V.met(n[n.index>=HO]),'ex_dev %.2f t %.2f'%(xd.mean()*1200,t),'w_avg',W.mean().round(2).to_dict(),'w_now',W.iloc[-1].round(2).to_dict())
    if k!='eqy':
        print('  daur:',{str(a):round(c.mean()*1200,2) for a,c in xd.groupby(pd.cut(xd.index.year,[2010,2015,2020,2025]))})
