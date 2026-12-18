"""r322: F&O v3 pehla roop — Nifty/BankNifty intraday (open->close) feature MODEL, walk-forward. NIYAM PEHLE:
Features (9:15 se pehle pakke): gap, kal ka return, 5d, 20d, kal ka IBS (close range me kahan), kal ka open->close, 200DMA doori, kal VIX, VIX 5d badlaav, raat ka S&P, SOX, Brent(kal tak), DXY, USDINR kal, US VIX, haft-din (Mon..Fri), FO PCR kal, futures OI badlaav — sirf jo bhaav India open se pehle band hue.
US tareekh < India tareekh. Model: ridge (z-score, alpha 100*...) aur HistGradientBoosting (chhota), har saal pichhle saare saal par train (2008-), 2013 se test. Sauda: sign(pred) jab |pred|> train ki |pred| ka 67 pctile (tihai din). Kharch 0.07% (future round trip + slippage).
PASS: dev 2013..2024-06 net avg t>=3 aur Sharpe>0.8, dono index, shuffle-y placebo se upar; tabhi holdout kholo."""
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from sklearn.linear_model import Ridge;from sklearn.ensemble import HistGradientBoostingRegressor as H
R='/home/claude/market-data/data/';rd=lambda p:pd.read_csv(R+p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
HO='2024-07-01';vx=rd('INDIAVIX.csv').close
def prevk(s,idx,n=1):  # idx din se PEHLE ki aakhri value ka n-din badlaav
    r=s.pct_change(n);p=r.index.searchsorted(idx)-1;return pd.Series(np.where(p>=0,r.values[np.maximum(p,0)],np.nan),index=idx)
def feats(nm):
    d=rd(nm+'.csv');d=d[(d.open>0)&(d.high>=d.low)];c,o=d.close,d.open;pc=c.shift();X=pd.DataFrame(index=d.index)
    X['gap']=o/pc-1;X['r1']=c.pct_change().shift();X['r5']=c.pct_change(5).shift();X['r20']=c.pct_change(20).shift();X['ibs']=((c-d.low)/(d.high-d.low).replace(0,np.nan)).shift();X['oc1']=(c/o-1).shift();X['d200']=(c/c.rolling(200).mean()-1).shift()
    v=vx.reindex(d.index).ffill();X['vix']=v.shift();X['vix5']=v.pct_change(5).shift()
    for k,f in dict(sp='US_SP500',sox='US_SOX',br='CMD_BRENT',dxy='FX_DOLLAR_INDEX',inr='FX_USDINR',uvix='US_VIX').items():
        s=rd(f'global/{f}.csv').close;X[k]=prevk(s,d.index)
        if k=='sp':X['sp5']=prevk(s,d.index,5)
    for w in range(5):X[f'wd{w}']=(d.index.dayofweek==w)*1.
    X['absgap_vix']=X.gap.abs()*X.vix;X['gap_sp']=X.gap-X.sp
    return X,(c/o-1),d
def run(nm,kind,y_shuf=None,end=HO):
    X,y,d=feats(nm);ok=X.notna().all(axis=1)&(y.abs()<.12)&(o_ok(d));X,y=X[ok],y[ok]
    if y_shuf is not None:y=pd.Series(y_shuf.permutation(y.values),index=y.index)
    out=[]
    for yr in range(2013,2027):
        tr=X.index<f'{yr}-01-01';te=(X.index.year==yr)&(X.index<end);
        if te.sum()==0:continue
        mu,sd=X[tr].mean(),X[tr].std().replace(0,1);A=((X[tr]-mu)/sd).clip(-4,4);B=((X[te]-mu)/sd).clip(-4,4);yt=y[tr].clip(-.03,.03)
        m=Ridge(alpha=300) if kind=='ridge' else H(max_depth=3,max_iter=60,learning_rate=.05,min_samples_leaf=80,l2_regularization=10,random_state=0);m.fit(A,yt);pt=m.predict(A);p=m.predict(B);b=yt.mean()*0
        pos=np.where(np.abs(p-b)>np.quantile(np.abs(pt-b),.67),np.sign(p-b),0);out.append(pd.DataFrame({'pos':pos,'y':y[te],'p':p},index=X.index[te]))
    return pd.concat(out)
def o_ok(d): return (d.open-d.close.shift()).abs()>1e-9   # nakli open hatao
def rep(t,cost=.0007):
    n=(t.pos*t.y-cost*t.pos.abs());z=n[t.pos!=0];return dict(sauda=len(z),gross=round((t.pos*t.y)[t.pos!=0].mean()*100,3),net=round(z.mean()*100,3),t=round(z.mean()/z.std()*len(z)**.5,2),win=round((z>0).mean()*100),Sh=round(n.mean()/n.std()*250**.5,2),DD=round(((1+n).cumprod()/(1+n).cumprod().cummax()-1).min()*100,1),IC=round(np.corrcoef(t.p,t.y)[0,1],3))
if __name__=='__main__':
    for nm in ['NIFTY','BANKNIFTY']:
        for k in ['ridge','gbm']:
            t=run(nm,k);print(nm,k,rep(t),'|daur',{e:rep(t[(t.index>=a)&(t.index<b)])['net'] for e,a,b in [('13-16','2013','2017'),('17-20','2017','2021'),('21-24H1','2021','2024-07')]},'L/S net',*[round((t.pos*t.y)[t.pos==q].mean()*100-.07,3) for q in (1,-1)])
            rng=np.random.default_rng(3);S=[rep(run(nm,k,rng))['Sh'] for _ in range(60 if k=='ridge' else 15)];print('   shuffle Sharpe 95pct',round(np.percentile(S,95),2),'pctile',np.mean(np.array(S)<rep(t)['Sh']))
