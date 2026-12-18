"""r320b: COMBO (momentum+lowvol) ki sandeh-jaanch: placebo random, alpha, plateau, purani-vs-nayi safai, haalat (scenario), aur NSE ka apna Alpha Low-Vol 30 index (swatantra gawah)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
import champion_v2_survfree as V
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod()
av=P['PX'].shift().notna()&P['PX'].notna();EW=(1+P['R'].where(av).mean(axis=1).fillna(0)+V.DIV).cumprod();G=P['g']/P['g'].iloc[0]
def ols(n,b,lo=None,hi=None):
    m=pd.DataFrame({'y':n.resample('ME').last().pct_change(),'x':b.resample('ME').last().pct_change()}).dropna()-.005
    if lo:m=m[m.index>=lo]
    if hi:m=m[m.index<hi]
    X=np.c_[np.ones(len(m)),m.x];b_=np.linalg.lstsq(X,m.y,rcond=None)[0];e=m.y-X@b_;s2=e@e/(len(m)-2);se=np.sqrt(s2*np.linalg.inv(X.T@X)[0,0]);d=m.y-m.x
    return f"alpha {b_[0]*1200:+.1f}%/yr t {b_[0]/se:.2f} beta {b_[1]:.2f} | excess {d.mean()*1200:+.1f} t {d.mean()/d.std()*len(d)**.5:.2f}"
c,to=V.sim(P,'COMBO',20,0,0);cg,_=V.sim(P,'COMBO',20,0,0)
raw,_=V.sim(P,'COMBO',20,0,0,tax=False)
print('COMBO20 net dev',V.met(c[c.index<HO]),'hold',V.met(c[c.index>=HO]),'turn',round(to,2));print('COMBO20 bina tax dev',V.met(raw[raw.index<HO]),'hold',V.met(raw[raw.index>=HO]))
nbt=NB[NB.index>=c.index[0]];
for k,b in [('Nifty',NB),('EW F&O',EW)]: print('net vs',k,'DEV',ols(c,b,hi=HO),'|| HOLD',ols(c,b,lo=HO)); print('  bina tax',ols(raw,b,hi=HO))
rng=np.random.default_rng(1);Q=[]
for t in range(200):
    n,_=V.sim(P,'COMBO',20,0,0,rng=rng);a=V.met(n[n.index<HO]);b=V.met(n[n.index>=HO]);Q.append((a['CAGR'],a['Sh'],a['DD'],b['CAGR']))
# note random = buffer bekaar -> turnover zyada -> tax/kharch zyada; isliye bina-tax bhi
Q=pd.DataFrame(Q,columns=['cagr','sh','dd','hcagr']);print('placebo net (random N, poora turnover) median',Q.median().round(2).to_dict(),'pct95',Q.quantile(.95).round(2).to_dict())
# uchit placebo: har share ko sthir random ank -> turnover kam
Q2=[]
S0=P['S']
for t in range(200):
    z=pd.Series(rng.random(P['PX'].shape[1]),index=P['PX'].columns)
    P['S']={i:{'RND':z.reindex(S0[i]['COMBO'].index).sort_values(ascending=False)} for i in S0};n,tt=V.sim(P,'RND',20,0,0);a=V.met(n[n.index<HO]);b=V.met(n[n.index>=HO]);Q2.append((a['CAGR'],a['Sh'],a['DD'],b['CAGR'],tt))
P['S']=S0;Q2=pd.DataFrame(Q2,columns=['cagr','sh','dd','hcagr','turn']);print('placebo sthir-random median',Q2.median().round(2).to_dict(),'95',Q2.quantile(.95).round(2).to_dict())
mc=V.met(c[c.index<HO]);mh=V.met(c[c.index>=HO]);print('COMBO pctile CAGR',(Q2.cagr<mc['CAGR']).mean(),'Sharpe',(Q2.sh<mc['Sh']).mean(),'DD',(Q2.dd<mc['DD']).mean(),'HOLD CAGR',(Q2.hcagr<mh['CAGR']).mean())
print('--plateau: lookback x N x skip (dev net CAGR/Sharpe/DD | hold CAGR)')
PX,R,D=P['PX'],P['R'],P['D'];I=(1+R).cumprod().where(PX.notna()).ffill()
for lv in (120,250):
  vol=R.where(PX.notna()).rolling(lv,min_periods=int(lv*.9)).std()
  for lb in (125,188,250):
    P['S']={}
    for i in P['me']:
        x=S0[i]['COMBO'].index;m=I.iloc[i-21][x]/I.iloc[i-lb][x]-1;P['S'][i]={'Z':(m.rank(pct=True)+(-vol.iloc[i][x]).rank(pct=True)).dropna().sort_values(ascending=False)}
    print(f'vol{lv} mom{lb}:',' '.join('N%d %.1f/%.2f/%.0f|%.1f'%(N,*(lambda a,b:(a['CAGR'],a['Sh'],a['DD'],b['CAGR']))(*(lambda n:(V.met(n[n.index<HO]),V.met(n[n.index>=HO])))(V.sim(P,'Z',N,0,0)[0]))) for N in (10,15,20,30,50)))
P['S']=S0
print('--saal-war');Y=pd.DataFrame({'COMBO net':c.resample('YE').last().pct_change(),'Nifty':nbt.resample('YE').last().pct_change(),'EW':EW[EW.index>=c.index[0]].resample('YE').last().pct_change(),'Gold':G[G.index>=c.index[0]].resample('YE').last().pct_change()})*100;print(Y.round(1).to_string())
print('--haalat (bina tax, maasik excess vs Nifty %)');m=pd.DataFrame({'c':raw.resample('ME').last().pct_change(),'n':NB.resample('ME').last().pct_change(),'e':EW.resample('ME').last().pct_change()}).dropna()*100;vx=V.rd('data/INDIAVIX.csv').resample('ME').last().reindex(m.index).shift();n2=V.rd('data/NIFTY.csv');up=(n2/n2.rolling(200).mean()-1).resample('ME').last().reindex(m.index).shift()
for era,q in [('dev',m[m.index<HO]),('hold',m[m.index>=HO])]:
    for nm,cond in [('Nifty <=-3',q.n<=-3),('-3..+3',q.n.abs()<3),('Nifty >=+3',q.n>=3),('pichhla VIX<15',vx.reindex(q.index)<15),('VIX15-20',vx.reindex(q.index).between(15,20)),('VIX>20',vx.reindex(q.index)>20),('Nifty>200DMA',up.reindex(q.index)>0),('<200DMA',up.reindex(q.index)<=0)]:
        z=(q.c-q.n)[cond];w=(q.c-q.e)[cond];print(era,nm,'n',len(z),'vsNifty %.2f t %.1f'%(z.mean(),z.mean()/z.std()*len(z)**.5 if len(z)>2 else 0),'vsEW %.2f t %.1f'%(w.mean(),w.mean()/w.std()*len(w)**.5 if len(w)>2 else 0))
print('--purani safai (|r|>25%->0) vs nayi, dono net');O=V.prep(old=True)
for sg in ['MOM12','LOWVOL','COMBO']:
    a=V.sim(O,sg,20,0,0)[0];b=V.sim(P,sg,20,0,0)[0];print(sg,'purani',V.met(a[a.index<HO]),'| nayi',V.met(b[b.index<HO]))
ao=O['PX'].shift().notna()&O['PX'].notna();EO=(1+O['R'].where(ao).mean(axis=1).fillna(0)+V.DIV).cumprod();x=c.index[0];print('EW purani',V.met(EO[(EO.index>=x)&(EO.index<HO)]),'nayi',V.met(EW[(EW.index>=x)&(EW.index<HO)]))
print('--NSE ke apne factor index (price, investable ETF; live data)');d=pd.read_csv(f'{V.ROOT}/data/indices/index_valuation.csv',low_memory=False,parse_dates=['date'])
Z=d.pivot_table(index='date',columns='index',values='close',aggfunc='last');Z=Z.apply(pd.to_numeric,errors='coerce')
Z['Alpha50full']=Z['CNX Alpha Index'].combine_first(Z['Nifty Alpha 50']);Z['LowVol50full']=Z['CNX Low Volatility'].combine_first(Z['Nifty Low Volatility 50']);Z['N50']=V.rd('data/NIFTY.csv').reindex(Z.index)
for k,st in [('NIFTY Alpha Low-Volatility 30','2017-07-15'),('NIFTY Quality Low-Volatility 30','2017-07-15'),('NIFTY Alpha Quality Low-Volatility 30','2017-07-15'),('NIFTY Alpha Quality Value Low-Volatility 30','2017-07-15'),('LowVol50full','2012-11-19'),('Alpha50full','2012-12-31'),('Nifty200 Momentum 30','2020-08-25'),('NIFTY200 Quality 30','2018-04-20'),('NIFTY500 Value 50','2018-10-25')]:
    z=Z[[k,'N50']].dropna();z=z[z.index>=st];g=z[k].index.to_series().diff().dt.days.max();a=z[z.index<HO];b=z[z.index>=HO]
    print(f'{k:42s} {z.index[0].date()} gap{g}',V.met(a[k]),'N50',V.met(a.N50),'|HOLD',V.met(b[k]),'N50',V.met(b.N50));print('    ',ols(z[k],z.N50,hi=HO),'|| HOLD',ols(z[k],z.N50,lo=HO))
