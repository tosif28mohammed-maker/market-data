"""r243: todo 'Video saar' (a)-(c) on u500 daily 2003-26 (survivors; liq >= Rs2cr/day; close entry; excess vs EW; thinned 20d).
A Chanakya accumulation breakout: vol >= 2x 30d avg + close > EMA20 & EMA50 + close > prior 10d high. Trade: SL 6% / T 18% / max 60d.
B 1:3:9 MA (SMA5>SMA15>SMA50) + StochRSI(14,14,3,3) K cross up D from <20 + ADX14 rising (> 5d ago). Trade: SL 5d low, 2R, 30d.
C MTF screener: EMA20>EMA50, close>Supertrend(10,3), ADX>20 & rising, RSI14 55-70, 12d ret >= +5%. Hold 5/10d.
Placebo: liquid days with close>EMA50 (uptrend) thinned the same."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(5,10,20,60)); a=P['a']; c=P['c']; v=P['v']; h=P['h']; l=P['l']; o=P['o']
liq=((c*v).rolling(20).mean()>2e7)
ema=lambda x,n: x.ewm(span=n,adjust=False,min_periods=n).mean()
def rsi(x,n=14):
    d=x.diff(); up=d.clip(lower=0).ewm(alpha=1/n,adjust=False,min_periods=n).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False,min_periods=n).mean()
    return 100-100/(1+up/dn)
pc=a.shift(1)
tr=pd.concat([h-l,(h-pc).abs(),(l-pc).abs()]).groupby(level=0).max()
tr=np.maximum(np.maximum(h-l,(h-pc).abs()),(l-pc).abs())
def adx(n=14):
    um=h.diff(); dm=-l.diff()
    pdm=um.where((um>dm)&(um>0),0.0); mdm=dm.where((dm>um)&(dm>0),0.0)
    at=tr.ewm(alpha=1/n,adjust=False,min_periods=n).mean()
    pdi=100*pdm.ewm(alpha=1/n,adjust=False,min_periods=n).mean()/at; mdi=100*mdm.ewm(alpha=1/n,adjust=False,min_periods=n).mean()/at
    dx=100*(pdi-mdi).abs()/(pdi+mdi)
    return dx.ewm(alpha=1/n,adjust=False,min_periods=n).mean()
ADX=adx(); R14=rsi(a)
e20,e50=ema(a,20),ema(a,50)
# A
A=(v>=2*v.rolling(30).mean().shift(1))&(a>e20)&(a>e50)&(a>h.rolling(10).max().shift(1))&liq
# B
s5,s15,s50=a.rolling(5).mean(),a.rolling(15).mean(),a.rolling(50).mean()
rr=R14; st=(rr-rr.rolling(14).min())/(rr.rolling(14).max()-rr.rolling(14).min())*100
K=st.rolling(3).mean(); D=K.rolling(3).mean()
B=(s5>s15)&(s15>s50)&(K>D)&(K.shift(1)<=D.shift(1))&(K.shift(1)<20)&(ADX>ADX.shift(5))&liq
# C supertrend(10,3)
at10=tr.ewm(alpha=1/10,adjust=False,min_periods=10).mean(); mid=(h+l)/2
ub=(mid+3*at10).values; lb=(mid-3*at10).values; cl=a.values
fu=ub.copy(); fl=lb.copy(); trend=np.ones_like(cl)
for i in range(1,len(cl)):
    fu[i]=np.where((ub[i]<fu[i-1])|(cl[i-1]>fu[i-1]),ub[i],fu[i-1])
    fl[i]=np.where((lb[i]>fl[i-1])|(cl[i-1]<fl[i-1]),lb[i],fl[i-1])
    trend[i]=np.where(cl[i]>fu[i-1],1,np.where(cl[i]<fl[i-1],-1,trend[i-1]))
ST=pd.DataFrame(trend,index=a.index,columns=a.columns)==1
C=(e20>e50)&ST&(ADX>20)&(ADX>ADX.shift(1))&(R14>=55)&(R14<=70)&(a/a.shift(12)-1>=0.05)&liq
PL=(a>e50)&liq
rows=[]
for nm,ev in (('A accum breakout',A),('B 1:3:9+StochRSI+ADX',B),('C MTF screener',C)):
    rows+=N.evaluate(N.thin(ev.fillna(False),20),F,nm,hs=(5,10,20,60),placebo=N.thin(PL.fillna(False),20))
R=pd.DataFrame(rows); R=R[R.era.isin(['2003-12','2013-20','2021-26','Nov23-now','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','raw_net','t_dates']].to_string(index=False))
R.to_csv('r243.csv',index=False)
# trade sims (raw, net of 0.25% cost) + same exits on placebo
H=h.values; Lw=l.values; Av=a.values
def sim(ev,mode):
    out=[]
    for i,j in zip(*np.nonzero(N.thin(ev.fillna(False),20).values)):
        e=Av[i,j]
        if not e>0: continue
        if mode=='A': stp,tgt,mx=e*0.94,e*1.18,60
        else:
            stp=np.nanmin(Lw[max(0,i-4):i+1,j]); 
            if not(e>stp>0) or (e-stp)/e>0.10: continue
            tgt,mx=e+2*(e-stp),30
        r=None
        for k in range(i+1,min(i+1+mx,len(Av))):
            if np.isnan(Av[k,j]): break
            if Lw[k,j]<=stp: r=stp/e-1; break
            if H[k,j]>=tgt: r=tgt/e-1; break
        else:
            k=min(i+mx,len(Av)-1); r=Av[k,j]/e-1 if not np.isnan(Av[k,j]) else None
        if r is None: continue
        out.append((a.index[i],r*100-0.25))
    s=pd.DataFrame(out,columns=['d','r']).set_index('d').sort_index(); return s
for nm,ev,md in (('A',A,'A'),('A placebo',PL,'A'),('B',B,'B'),('B placebo',PL,'B')):
    s=sim(ev,md)
    for era,a0,b0 in (('ALL','2003','2027'),('2003-12','2003','2012'),('2013-20','2013','2020'),('2021-26','2021','2027'),('2y','2024-11','2027')):
        x=s.loc[a0:b0].r
        if len(x)<20: continue
        w=x[x>0]; ls=x[x<=0]
        print(f'SIM {nm:10s} {era:8s} n={len(x):5d} hit={len(w)/len(x)*100:4.1f}% avg={x.mean():+.2f}% avgW={w.mean():+.2f} avgL={ls.mean():+.2f} ratio={-w.mean()/ls.mean():.2f}')
