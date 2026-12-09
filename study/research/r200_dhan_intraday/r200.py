"""r200: Dhan YouTube intraday rules on Kaggle 1-min 2015-May 2026.
A) DHAN-10 BankNifty 1-min 200EMA pullback + candle confirmation (trend side only).
   Trend: close>EMA200 and EMA200 > EMA200 30 bars ago (long; mirror short). Touch: bar low<=EMA (long) after >=10 bars all closing above EMA.
   Confirm: within next 3 bars, a bar closes above previous bar's high (bullish) while close>EMA. Entry = that close. Stop = min low since touch - 0.02%.
   Target 2R, else 15:15. Window 9:45-14:30, max 2/day. Cost 3 pts. Placebo: same trend condition, random bar (no touch), same stop distance distribution.
B) DHAN-06 Nifty 5-min zones: upper = [min(R1,PDH),max(R1,PDH)], lower = [min(S1,PDL),max(S1,PDL)] (classic pivot from prev day H/L/C).
   B1 breakout: 5m close > upper top -> long, stop upper bottom; mirror. B2 rejection: high enters upper zone, 5m close back below zone bottom -> short, stop zone top+... ; mirror.
   Target 2R / 15:15. 9:20-14:30, first signal per type per day. Cost 2 pts. Width buckets."""
import os,numpy as np,pandas as pd
R='/home/claude/market-data'; out=os.path.dirname(os.path.abspath(__file__))
def ld(f):
    m=pd.read_csv(f'{R}/data/intraday_long/{f}',parse_dates=['date']).rename(columns={'date':'time'})
    m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; return m[(m.hm>=915)&(m.hm<1530)].reset_index(drop=True)
def st(x):
    x=pd.Series(x).dropna(); w=x[x>0]; l=x[x<=0]
    return dict(n=len(x),avgR=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-l.mean() if len(l) and len(w) else np.nan,t=x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan)
def walk(s,e,stop,tp,H,L,C,HM,j0,cost):
    risk=abs(e-stop)
    for k in range(j0,len(H)):
        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return (-risk-cost)/risk
        if tp is not None and ((s==1 and H[k]>=tp) or (s==-1 and L[k]<=tp)): return (abs(tp-e)-cost)/risk
        if HM[k]>=1515: return (s*(C[k]-e)-cost)/risk
    return (s*(C[-1]-e)-cost)/risk
# ---------------- A
b=ld('BANKNIFTY_1min_2015_2026.csv.gz'); b['ema']=b.close.ewm(span=200,adjust=False).mean(); b['slope']=b.ema-b.ema.shift(30)
b['above']=(b.close>b.ema).astype(int); b['ab10']=b.above.rolling(10).sum().shift(1); b['be10']=(1-b.above).rolling(10).sum().shift(1)
rng=np.random.default_rng(7); A=[]; PL=[]
for d,z in b.groupby('d'):
    if len(z)<300: continue
    H,L,C,O,HM,E,SL,AB,BE=(z[c].values for c in ('high','low','close','open','hm','ema','slope','ab10','be10'))
    n=0; k=0
    while k<len(z)-4 and n<2:
        if not (945<=HM[k]<=1430): k+=1; continue
        s=0
        if SL[k]>0 and AB[k]==10 and L[k]<=E[k] and C[k]>=E[k]*0.999: s=1
        elif SL[k]<0 and BE[k]==10 and H[k]>=E[k] and C[k]<=E[k]*1.001: s=-1
        if not s: k+=1; continue
        ent=None
        for q in range(k+1,min(k+4,len(z))):
            if s==1 and C[q]>H[q-1] and C[q]>E[q]: ent=q; break
            if s==-1 and C[q]<L[q-1] and C[q]<E[q]: ent=q; break
        if ent is None: k+=1; continue
        e=C[ent]; stop=(L[k:ent+1].min()*(1-0.0002)) if s==1 else (H[k:ent+1].max()*(1+0.0002)); risk=abs(e-stop)
        if risk<=0: k+=1; continue
        for tg in (1,2,3,None):
            A.append(dict(d=d,s=s,tg=str(tg),risk=risk,R=walk(s,e,stop,(e+s*tg*risk) if tg else None,H,L,C,HM,ent+1,3.0)))
        # placebo: random bar same day same trend side, same risk
        cand=[q for q in range(len(z)) if 945<=HM[q]<=1430 and ((s==1 and SL[q]>0 and C[q]>E[q]) or (s==-1 and SL[q]<0 and C[q]<E[q]))]
        if cand:
            q=rng.choice(cand); e2=C[q]; st2=e2-s*risk
            for tg in (1,2,3,None): PL.append(dict(d=d,s=s,tg=str(tg),R=walk(s,e2,st2,(e2+s*tg*risk) if tg else None,H,L,C,HM,q+1,3.0)))
        n+=1; k=ent+1
A=pd.DataFrame(A); PL=pd.DataFrame(PL)
for X in (A,PL): X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
rows=[]
for lab,X in (('DHAN10',A),('placebo',PL)):
    for tg in ('1','2','3','None'):
        for era in ['ALL','15-18','19-21','22-24','25-26']:
            x=X[(X.tg==tg)&((X.era==era) if era!='ALL' else True)].R; r=st(x); r.update(test=lab,tg=tg,era=era); rows.append(r)
SA=pd.DataFrame(rows).round(3); pd.set_option('display.width',200)
print(SA.pivot_table(index=['test','tg'],columns='era',values='avgR').round(3).to_string())
print(SA[SA.era=='ALL'].to_string(index=False))
print('DHAN10 median risk pts',A.risk.median())
SA.to_csv(f'{out}/r200a_dhan10.csv',index=False)
# ---------------- B
n=ld('NIFTY50_1min_2015_2026.csv.gz')
dly=n.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last'))
pv=(dly.H+dly.L+dly.C)/3; dly['R1']=2*pv-dly.L; dly['S1']=2*pv-dly.H; prev=dly.shift(1)
B=[]
for d,z in n.groupby('d'):
    if d not in prev.index or pd.isna(prev.loc[d,'R1']) or len(z)<300: continue
    p=prev.loc[d]; ut,ub=max(p.R1,p.H),min(p.R1,p.H); lt,lb=max(p.S1,p.L),min(p.S1,p.L)
    z5=z[(z.time.dt.minute%5)==4]  # 5-min closes
    H,L,C,HM=z.high.values,z.low.values,z.close.values,z.hm.values
    idx5=z5.index-z.index[0]
    seen=set(); touched_u=touched_l=False; maxh=-1e9; minl=1e9
    for j in idx5:
        hm=HM[j]; maxh=max(maxh,H[:j+1].max()); minl=min(minl,L[:j+1].min())
        if hm<919 or hm>1430: continue
        c=C[j]; w=(ut-ub)/c*100
        if 'bo' not in seen and c>ut: e=c; stop=ub; seen.add('bo'); B.append(dict(d=d,typ='breakout',s=1,w=w,R=walk(1,e,stop,e+2*(e-stop),H,L,C,HM,j+1,2.0),R15=walk(1,e,stop,None,H,L,C,HM,j+1,2.0)))
        if 'bd' not in seen and c<lb: e=c; stop=lt; seen.add('bd'); B.append(dict(d=d,typ='breakout',s=-1,w=(lt-lb)/c*100,R=walk(-1,e,stop,e-2*(stop-e),H,L,C,HM,j+1,2.0),R15=walk(-1,e,stop,None,H,L,C,HM,j+1,2.0)))
        if 'ru' not in seen and maxh>=ub and c<ub and maxh<=ut*1.001: e=c; stop=ut; seen.add('ru'); B.append(dict(d=d,typ='rejection',s=-1,w=w,R=walk(-1,e,stop,e-2*(stop-e),H,L,C,HM,j+1,2.0),R15=walk(-1,e,stop,None,H,L,C,HM,j+1,2.0)))
        if 'rl' not in seen and minl<=lt and c>lt and minl>=lb*0.999: e=c; stop=lb; seen.add('rl'); B.append(dict(d=d,typ='rejection',s=1,w=(lt-lb)/c*100,R=walk(1,e,stop,e+2*(e-stop),H,L,C,HM,j+1,2.0),R15=walk(1,e,stop,None,H,L,C,HM,j+1,2.0)))
B=pd.DataFrame(B); B=B[np.isfinite(B.R)]; B['era']=pd.cut(B.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
B['wb']=pd.qcut(B.w,3,labels=['narrow','mid','wide'])
rows=[]
for typ in ('breakout','rejection'):
    for col in ('R','R15'):
        for era in ['ALL','15-18','19-21','22-24','25-26']:
            x=B[(B.typ==typ)&((B.era==era) if era!='ALL' else True)][col]; r=st(x.clip(-5,20)); r.update(typ=typ,exit=col,era=era); rows.append(r)
SB=pd.DataFrame(rows).round(3); print(SB.to_string(index=False))
print(B.groupby(['typ','wb'],observed=True).R.agg(['count','mean']).round(3).to_string())
SB.to_csv(f'{out}/r200b_dhan06.csv',index=False)
