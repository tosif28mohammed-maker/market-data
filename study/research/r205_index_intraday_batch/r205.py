"""r205: test_queue index-intraday batch on Kaggle 1-min 2015-May 2026 (cost: Nifty 2 pts, BankNifty 4 pts per round trip).
A AI-F31BCC 60-min ORB breakout (entry 10:15-13:30 first 5m close outside, stop other side, 15:15); range-size terciles.
B AI-E4CEBC 30-min OR retest (break, then 1-min low touches broken edge within 60 min, entry at edge, stop range mid, 15:15).
C AI-55A7BE 5-min OR reversal (9:15-9:20 range; break then 5m close back inside before 10:30 -> fade, stop break extreme, target other edge / 15:15).
D AI-4FB3B2 BankNifty 14:20 candle: 14:25+ break high->long / low->short, stop other side, exit 15:25.
E AI-319288 Nifty high > prev-day high before 9:30 -> short 9:30 close, stop day high so far, 15:15.
F AI-2A8431 Nifty 60-min Donchian20 long-only (positional, hourly closes), vs time-in-market buy&hold.
G AI-12F0A4/FAD2BD 3-min SMMA11/21 cross with 15-min SMA21 filter, exit opposite cross or 15:15."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
def ld(f):
    m=pd.read_csv(f'{R}/data/intraday_long/{f}',parse_dates=['date']).rename(columns={'date':'time'})
    m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; return m[(m.hm>=915)&(m.hm<1530)].reset_index(drop=True)
N=ld('NIFTY50_1min_2015_2026.csv.gz'); B=ld('BANKNIFTY_1min_2015_2026.csv.gz')
out=[]
def rec(test,d,pts,risk=np.nan,**k): out.append(dict(test=test,d=d,pts=pts,risk=risk,**k))
def walk(s,e,stop,tp,H,L,C,HM,j0,cost,tend=1515):
    for k in range(j0,len(H)):
        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return s*(stop-e)-cost
        if tp is not None and ((s==1 and H[k]>=tp) or (s==-1 and L[k]<=tp)): return abs(tp-e)-cost
        if HM[k]>=tend: return s*(C[k]-e)-cost
    return s*(C[-1]-e)-cost
prevH=N.groupby('d').high.max().shift(1)
for d,z in N.groupby('d'):
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    H,L,C,HM,M=z.high.values,z.low.values,z.close.values,z.hm.values,z.time.dt.minute.values
    # A
    o=HM<1015; h60,l60=H[o].max(),L[o].min()
    for j in range(len(z)):
        if HM[j]<1019 or M[j]%5!=4: continue
        if HM[j]>1330: break
        if C[j]>h60: rec('A 60m ORB',d,walk(1,C[j],l60,None,H,L,C,HM,j+1,2),C[j]-l60,rng=(h60-l60)/C[j]*100); break
        if C[j]<l60: rec('A 60m ORB',d,walk(-1,C[j],h60,None,H,L,C,HM,j+1,2),h60-C[j],rng=(h60-l60)/C[j]*100); break
    # B
    o=HM<945; h30,l30=H[o].max(),L[o].min(); mid=(h30+l30)/2; brk=None
    for j in range(len(z)):
        if HM[j]<945: continue
        if brk is None:
            if HM[j]>1300: break
            if C[j]>h30: brk=(1,j)
            elif C[j]<l30: brk=(-1,j)
            continue
        s,jb=brk
        if j-jb>60: break
        if (s==1 and L[j]<=h30) or (s==-1 and H[j]>=l30):
            e=h30 if s==1 else l30; rec('B 30m OR retest',d,walk(s,e,mid,None,H,L,C,HM,j+1,2),abs(e-mid)); break
    # C
    o=HM<920; h5,l5=H[o].max(),L[o].min(); up=dn=False; ext_h=h5; ext_l=l5
    for j in range(len(z)):
        if HM[j]<920: continue
        if HM[j]>1030: break
        ext_h=max(ext_h,H[j]); ext_l=min(ext_l,L[j])
        if H[j]>h5: up=True
        if L[j]<l5: dn=True
        if M[j]%5!=4: continue
        if up and not dn and C[j]<h5: 
            rec('C 5m OR reversal (tgt other edge)',d,walk(-1,C[j],ext_h,l5,H,L,C,HM,j+1,2),ext_h-C[j]); rec('C 5m OR reversal (15:15)',d,walk(-1,C[j],ext_h,None,H,L,C,HM,j+1,2),ext_h-C[j]); break
        if dn and not up and C[j]>l5:
            rec('C 5m OR reversal (tgt other edge)',d,walk(1,C[j],ext_l,h5,H,L,C,HM,j+1,2),C[j]-ext_l); rec('C 5m OR reversal (15:15)',d,walk(1,C[j],ext_l,None,H,L,C,HM,j+1,2),C[j]-ext_l); break
    # E
    if d in prevH.index and np.isfinite(prevH[d]):
        o=HM<930
        if H[o].max()>prevH[d]:
            j=np.where(HM==929)[0]
            if len(j): j=j[0]; dh=H[:j+1].max(); rec('E high>PDH before 9:30 -> short',d,walk(-1,C[j],dh,None,H,L,C,HM,j+1,2),dh-C[j])
# D BankNifty
for d,z in B.groupby('d'):
    if len(z)<300: continue
    H,L,C,HM=z.high.values,z.low.values,z.close.values,z.hm.values
    o=(HM>=1420)&(HM<1425)
    if o.sum()<4: continue
    hh,ll=H[o].max(),L[o].min()
    for j in np.where(HM>=1425)[0]:
        if H[j]>hh: rec('D BankNifty 2:20',d,walk(1,hh,ll,None,H,L,C,HM,j+1,4,1525),hh-ll); break
        if L[j]<ll: rec('D BankNifty 2:20',d,walk(-1,ll,hh,None,H,L,C,HM,j+1,4,1525),hh-ll); break
X=pd.DataFrame(out); X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
def st(x):
    w=x[x>0];l=x[x<=0]; return pd.Series(dict(n=len(x),pts=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean(),t=x.mean()/x.std()*np.sqrt(len(x))))
pd.set_option('display.width',200)
print(X.groupby('test').pts.apply(st).unstack().round(2).to_string())
print(X.groupby(['test','era'],observed=True).pts.mean().round(2).unstack().to_string())
A=X[X.test=='A 60m ORB'].copy(); A['rq']=pd.qcut(A.rng,3,labels=['narrow','mid','wide']); print(A.groupby(['rq','era'],observed=True).pts.mean().round(1).unstack().to_string())
# F Donchian hourly
h=N.set_index('time').resample('60min',origin='start_day',offset='15min').agg({'high':'max','low':'min','close':'last'}).dropna()
dh=h.high.rolling(20).max().shift(1); dl=h.low.rolling(20).min().shift(1); pos=0; trades=[]; inm=0
for t,r in h.iterrows():
    if pos==0 and r.close>dh[t]: pos=1; e=r.close; t0=t
    elif pos==1 and r.close<dl[t]: trades.append(dict(d=t0,pts=r.close-e-2,bars=0,pct=(r.close/e-1)*100-0.01)); pos=0
F=pd.DataFrame(trades); F['era']=pd.cut(F.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
print('F Donchian trades',len(F),'avg %',F.pct.mean().round(3),'win',(F.pct>0).mean().round(2),'ratio',(F.pct[F.pct>0].mean()/-F.pct[F.pct<=0].mean()).round(2),'sum %',F.pct.sum().round(1))
print(F.groupby('era',observed=True).pct.agg(['count','mean','sum']).round(2).to_string())
bh=(h.close.iloc[-1]/h.close.iloc[0]-1)*100; print('Nifty B&H % same span',round(bh,1))
# G SMMA 3-min
m3=N.set_index('time').resample('3min',origin='start_day',offset='15min').agg({'high':'max','low':'min','close':'last'}).dropna().reset_index()
m3['d']=m3.time.dt.normalize(); m3['hm']=m3.time.dt.hour*100+m3.time.dt.minute
sm=lambda s,n: s.ewm(alpha=1/n,adjust=False).mean()
m3['a']=sm(m3.close,11); m3['b']=sm(m3.close,21)
m15=N.set_index('time').close.resample('15min',origin='start_day',offset='15min').last().dropna(); ma15=m15.rolling(21).mean()
m3['htf']=ma15.reindex(m3.time,method='ffill').shift(5).values  # last completed 15-min MA (approx, no lookahead)
G=[]
for d,z in m3.groupby('d'):
    A_,B_,C_,HM_,HT=z.a.values,z.b.values,z.close.values,z.hm.values,z.htf.values; pos=0
    for i in range(1,len(z)):
        cu=A_[i]>B_[i] and A_[i-1]<=B_[i-1]; cd=A_[i]<B_[i] and A_[i-1]>=B_[i-1]
        if pos and ((pos==1 and cd) or (pos==-1 and cu) or HM_[i]>=1515): G.append(dict(d=d,pts=pos*(C_[i]-e)-2)); pos=0
        if not pos and 930<=HM_[i]<1500:
            if cu and C_[i]>HT[i]: pos=1; e=C_[i]
            elif cd and C_[i]<HT[i]: pos=-1; e=C_[i]
G=pd.DataFrame(G); G['era']=pd.cut(G.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
print('G SMMA:',st(G.pts).round(2).to_dict()); print(G.groupby('era',observed=True).pts.mean().round(2).to_dict())
X.to_csv(f'{R}/study/research/r205_index_intraday_batch/r205_trades.csv',index=False)
