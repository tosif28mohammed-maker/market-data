"""r514 / i442 — CHAMPION-3 ke teen hisse (N=NIFTYBEES, C=COMBO20 survfree net-tax, G=gold INR) ka RISK PARITY vs barabar 1/3.
NIYAM PEHLE LIKHA (28 Dec 2026, nateeja dekhne se pehle):
 Aarthik kaaran: barabar paisa != barabar jokhim; COMBO/Nifty ka jokhim gold se ~1.5x -> portfolio par equity ka jokhim hawi. ERC har hisse ko
 barabar jokhim deta hai (low-vol asset ka risk premium, Asness-Frazzini-Pedersen 2012). Ulta khatra: gold zyada -> equity premium kam.
 Configs (pehle se tay, 4): ERC window 60/120/250 din, mahine ke ant (agle din se lagu); + baseline 1/3 MASIK (rebal asar alag karne ko).
 Mukhya = ERC120. Kharch 0.15% turnover par. Tulna CHAMPION-3 (1/3 saalana).
 PASS (sirf dev ..2024-06): Sharpe >= +0.05, DD bura nahi, mahina-excess t>=2.5 (4 test Bonferroni ~), worst-year bura nahi.
 Holdout (2024-07..) sirf aakhri jaanch: CAGR CHAMPION-3 se 1pp se zyada kam nahi.
 Scenario: excess ko daur (2011-15/16-20/21-24H1), equity bull/bear (Nifty>200DMA), gold trend me baanto."""
import sys,os;sys.path.insert(0,'/home/claude/market-data/study/champion')
import numpy as np,pandas as pd,json,champion_v2_survfree as V
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0)
R=pd.DataFrame({'N':NB,'C':c,'G':P['g']}).dropna().pct_change().dropna();R.to_pickle('/tmp/r514_R.pkl')
from scipy.optimize import minimize
def erc(S):
    n=len(S);f=lambda y:.5*y@S@y-np.log(y).sum();g=lambda y:S@y-1/y
    y=minimize(f,np.ones(n)/np.sqrt(np.diag(S)),jac=g,bounds=[(1e-9,None)]*n,method='L-BFGS-B').x;return y/y.sum()
def run(mode,win=120):
    X=R.values;D=R.index;v=np.ones(3)/3;o=[];W=[];t=v.copy()
    for i,d in enumerate(D):
        if i>0 and D[i-1].month!=d.month:  # pichhle mahine ke ant ka faisla, aaj se
            if mode=='erc' and i>win: t=erc(np.cov(X[i-win:i].T))
            elif mode=='erc': t=np.ones(3)/3
            elif mode=='eqm': t=np.ones(3)/3
            if mode=='eqy' and D[i-1].year==d.year: pass
            else:
                s=v.sum();tr=np.abs(t*s-v).sum();v=t*(s-tr*.0015)
        v=v*(1+X[i]);o.append(v.sum());W.append(v/v.sum())
    return pd.Series(o,index=D),pd.DataFrame(W,index=D,columns=list('NCG'))
E={'CHAMPION-3 (1/3 saal)':run('eqy'),'1/3 masik':run('eqm'),'ERC60':run('erc',60),'ERC120':run('erc',120),'ERC250':run('erc',250)}
mo=lambda n:n.resample('ME').last().pct_change().dropna();res={}
base=E['CHAMPION-3 (1/3 saal)'][0]
for k,(n,W) in E.items():
    x=mo(n)-mo(base);xd=x[x.index<HO]
    res[k]=dict(dev=V.met(n[n.index<HO]),hold=V.met(n[n.index>=HO]),ex_dev=round(xd.mean()*1200,2),t=round(xd.mean()/xd.std()*len(xd)**.5,2) if xd.std()>0 else None,
               w_avg=W.mean().round(2).to_dict(),w_now=W.iloc[-1].round(2).to_dict())
    print(k,res[k])
# scenario: ERC120 - base mahina excess
x=(mo(E['ERC120'][0])-mo(base));x=x[x.index<HO]
nf=P['nf'];up=(nf>nf.rolling(200).mean()).resample('ME').last().shift(1).reindex(x.index)
g=P['g'];gt=(g/g.shift(126)-1).resample('ME').last().shift(1).reindex(x.index)
print('daur:',{str(a):round(b.mean()*1200,2) for a,b in x.groupby(pd.cut(x.index.year,[2010,2015,2020,2025]))})
print('Nifty>200DMA:',{bool(a):(round(b.mean()*1200,2),len(b)) for a,b in x.groupby(up.fillna(False))})
print('gold 6m trend >0:',{bool(a):(round(b.mean()*1200,2),len(b)) for a,b in x.groupby(gt>0)})
json.dump(res,open('/home/claude/market-data/study/research/r514_risk_parity/result.json','w'),indent=1,default=str)
