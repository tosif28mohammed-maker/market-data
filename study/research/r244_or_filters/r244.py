"""r244: Nifty intraday breakout-filter batch (test_queue), Kaggle 1-min 2015-May 2026, 5-min bars, cost 2 pts, exit 15:15.
BASE: opening range 9:15-9:45; first 5m close beyond OR (9:45-13:00) -> enter at that close, stop = other side of OR.
Filters/variants (test_queue IDs):
 RETEST AI-E7095C/AI-88DB8C: after breakout, wait for bar touching OR level and closing back beyond it -> enter there
 CONFIRM AI-9D8B03: next bar closes beyond breakout bar extreme -> enter there
 BUILDUP AI-F60BB8: 3 higher highs (long) / lower lows (short) into breakout bar
 EXHAUST AI-8698CD: breakout bar range > 2x avg 5m range AND next bar closes back inside -> fade (stop = breakout bar extreme)
 NOISE AI-5A7CB0: prior 30-min range top quintile (vs that day's earlier bars) or VIX>20 -> skip
 EXT52 AI-59C0B5: prev close within 1% of 252d high/low -> skip
 ALIGN4H AI-530CF7/AI-6C3DBA: hourly close vs hourly EMA20 (4h-ish trend proxy: EMA80 of 15m) aligned vs against
 WEEKDAY AI-49B81F: Wed/Thu vs others ; FRIPM AI-BDAB05: 13:00-14:30 move >0.4% -> continue to 15:15, Friday vs others
 EURO AI-AA1706: 13:00-14:00 direction -> 14:00-15:15 continuation ; MON1H AI-16158A: Monday first-hour range breakout
 OPENLOC AI-E3B807: open > PDH / < PDL / inside -> open->15:15 drift
 ADXCALM AI-C9A644: 15m ADX at 10:45 <20 & falling -> |11:00->13:15 move| vs other days (option-seller wants small)"""
import numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
m5=m.set_index('time')[['open','high','low','close']].resample('5min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
m15=m.set_index('time')[['open','high','low','close']].resample('15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
# 15m EMA80 (~ 4h EMA20) continuous across days
m15['ema']=m15.close.ewm(span=80,adjust=False).mean()
# 15m ADX14 continuous
pc=m15.close.shift(1); tr=np.maximum(np.maximum(m15.high-m15.low,(m15.high-pc).abs()),(m15.low-pc).abs())
um=m15.high.diff(); dm=-m15.low.diff(); pdm=um.where((um>dm)&(um>0),0.0); mdm=dm.where((dm>um)&(dm>0),0.0)
at=tr.ewm(alpha=1/14,adjust=False).mean(); pdi=100*pdm.ewm(alpha=1/14,adjust=False).mean()/at; mdi=100*mdm.ewm(alpha=1/14,adjust=False).mean()/at
m15['adx']=(100*(pdi-mdi).abs()/(pdi+mdi)).ewm(alpha=1/14,adjust=False).mean()
dly=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).set_index('date')
dly['hi252']=dly.close.rolling(252).max(); dly['lo252']=dly.close.rolling(252).min()
vix=pd.read_csv(f'{R}/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
m5['d']=m5.index.normalize(); m15['d']=m15.index.normalize()
days=sorted(m5.d.unique()); rows=[]; ctx=[]
g15=dict(tuple(m15.groupby('d')))
prev=None
for d,z in m5.groupby('d'):
    if len(z)<70 or z.index[0].strftime('%H%M')!='0915': prev=z; continue
    hm=(z.index.hour*100+z.index.minute).values; O,H,L,C=z.open.values,z.high.values,z.low.values,z.close.values
    y=d.year; wd=d.weekday()
    pdd=dly.index[dly.index<d]
    if len(pdd)==0 or prev is None: prev=z; continue
    pd0=dly.loc[pdd[-1]]; vx=vix.loc[:pdd[-1]].iloc[-1] if len(vix.loc[:pdd[-1]]) else np.nan
    PDH,PDL,PDC=prev.high.max(),prev.low.min(),prev.close.iloc[-1]
    i1515=min(np.searchsorted(hm,1515),len(C)-1); c1515=C[i1515]
    def walk(s,e,stop,k0):
        for k in range(k0,len(C)):
            if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return s*(stop-e)-2
            if hm[k]>=1515: return s*(C[k]-e)-2
        return s*(C[-1]-e)-2
    # context rows
    def at_(t): i=np.searchsorted(hm,t); return C[i-1]
    ctx.append(dict(d=d,y=y,wd=wd,open=O[0],c1515=c1515,PDH=PDH,PDL=PDL,PDC=PDC,
        c1300=at_(1300),c1400=at_(1400),c1430=at_(1430),c1100=at_(1100),c1315=at_(1315),
        rng=H[:i1515+1].max()-L[:i1515+1].min(),
        h1h=H[hm<1015].max(),l1h=L[hm<1015].min(),hm=hm,H=H,L=L,C=C))
    orh,orl=H[hm<945].max(),L[hm<945].min(); avgr=np.mean(H[hm<945]-L[hm<945])
    for i in range(len(C)):
        if hm[i]<945 or hm[i]>1300: continue
        s=1 if C[i]>orh else (-1 if C[i]<orl else 0)
        if s==0: continue
        lev=orh if s==1 else orl; stop=orl if s==1 else orh
        r=dict(y=y,wd=wd,s=s,base=walk(s,C[i],stop,i+1))
        # retest
        r['retest']=np.nan
        for k in range(i+1,len(C)):
            if hm[k]>1400: break
            if (s==1 and L[k]<=lev and C[k]>lev) or (s==-1 and H[k]>=lev and C[k]<lev): r['retest']=walk(s,C[k],stop,k+1); break
            if (s==1 and C[k]<stop) or (s==-1 and C[k]>stop): break
        # confirm
        r['confirm']=np.nan
        if i+1<len(C) and ((s==1 and C[i+1]>H[i]) or (s==-1 and C[i+1]<L[i])): r['confirm']=walk(s,C[i+1],stop,i+2)
        r['buildup']= (i>=3) and all((H[i-k]>H[i-k-1]) if s==1 else (L[i-k]<L[i-k-1]) for k in range(3))
        big=(H[i]-L[i])>2*np.mean(H[max(0,i-12):i]-L[max(0,i-12):i])
        back= i+1<len(C) and ((s==1 and C[i+1]<lev) or (s==-1 and C[i+1]>lev))
        r['exhaust']=bool(big and back)
        r['fade']=walk(-s,C[i+1],H[i] if s==1 else L[i],i+2)-0 if (big and back) else np.nan
        pr=H[max(0,i-6):i].max()-L[max(0,i-6):i].min(); allr=[H[max(0,k-6):k].max()-L[max(0,k-6):k].min() for k in range(6,i+1)]
        r['noise']= pr>=np.quantile(allr,0.8) if len(allr)>3 else False
        r['vix20']= vx>20
        r['ext52']= (pd0.close>=0.99*pd0.hi252) or (pd0.close<=1.01*pd0.lo252)
        t=z.index[i]; q=m15.loc[:t-pd.Timedelta(minutes=10)]
        r['align']= (np.sign(q.close.iloc[-1]-q.ema.iloc[-1])==s) if len(q) else np.nan
        rows.append(r); break
    prev=z
T=pd.DataFrame(rows); X=pd.DataFrame(ctx)
def summ(p,y,lab):
    p=pd.Series(p).astype(float); y=pd.Series(y); k=p.notna(); p=p[k]; y=y[k]
    if len(p)<20: print(f'{lab:44s} n{len(p)}'); return
    w=p[p>0]; lo=p[p<=0]
    print(f"{lab:44s} n{len(p):5d} avg {p.mean():+6.2f} win {len(w)/len(p)*100:3.0f}% ratio {w.mean()/-lo.mean():.2f} t {p.mean()/p.std()*np.sqrt(len(p)):+.2f} | "+' '.join(f"{a}-{b%100:02d}:{p[(y>=a)&(y<=b)].mean():+.1f}" for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))))
print('--- OR(9:15-9:45) breakout -> 15:15, stop other side (pts, cost 2)')
summ(T.base,T.y,'BASE')
summ(T.retest,T.y,'RETEST entry (E7095C/88DB8C)'); summ(T.base[T.retest.notna()],T.y[T.retest.notna()],'  base on same days')
summ(T.confirm,T.y,'CONFIRM entry (9D8B03)'); summ(T.base[T.confirm.notna()],T.y[T.confirm.notna()],'  base on same days')
for f,lab in (('buildup','BUILDUP 3HH (F60BB8)'),('noise','NOISE prior30m top20% (5A7CB0)'),('vix20','VIX>20 (5A7CB0)'),('ext52','52w extreme 1% (59C0B5)'),('align','4h aligned (530CF7/6C3DBA)')):
    k=T[f].astype(bool); summ(T.base[k],T.y[k],lab+' YES'); summ(T.base[~k],T.y[~k],lab+' NO')
k=T.exhaust; summ(T.fade[k],T.y[k],'EXHAUST fade trade (8698CD)'); summ(T.base[k],T.y[k],'  base on exhaust days'); summ(T.base[~k],T.y[~k],'  base non-exhaust')
k=T.wd.isin([2,3]); summ(T.base[k],T.y[k],'Wed/Thu (49B81F)'); summ(T.base[~k],T.y[~k],'other days')
X['tr']=(X.c1515-X.open).abs()/X.rng
print('trendiness |o->c|/range by weekday:',X.groupby('wd').tr.mean().round(3).to_dict())
print('--- afternoon')
X['m1']=X.c1430/X.c1300-1; X['c2']=X.c1515-X.c1430; s=np.sign(X.m1)
big=X.m1.abs()>0.004
for lab,k in (('Friday',X.wd==4),('Mon-Thu',X.wd!=4)):
    summ((s*X.c2-2)[big&k],X.y[big&k],f'FRIPM 13:00-14:30 >0.4% follow, {lab}')
summ((np.sign(X.c1400-X.c1300)*(X.c1515-X.c1400)-2),X.y,'EURO 13-14 dir -> 14:00-15:15 (AA1706)')
print('--- Monday first hour breakout (16158A): first 5m close beyond 1h range after 10:15 -> 15:15, stop other side')
mo=[]
for _,r in X.iterrows():
    hm,H,L,C=r.hm,r.H,r.L,r.C
    for i in range(len(C)):
        if hm[i]<1015 or hm[i]>1300: continue
        s=1 if C[i]>r.h1h else (-1 if C[i]<r.l1h else 0)
        if s==0: continue
        stop=r.l1h if s==1 else r.h1h; p=np.nan
        for k in range(i+1,len(C)):
            if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): p=s*(stop-C[i])-2; break
            if hm[k]>=1515: p=s*(C[k]-C[i])-2; break
        mo.append(dict(y=r.y,wd=r.wd,p=p)); break
M=pd.DataFrame(mo)
summ(M.p[M.wd==0],M.y[M.wd==0],'1h breakout Monday'); summ(M.p[M.wd!=0],M.y[M.wd!=0],'1h breakout other days')
print('--- open location (E3B807): open->15:15 drift pts')
for lab,k in (('open>PDH',X.open>X.PDH),('open<PDL',X.open<X.PDL),('inside',(X.open<=X.PDH)&(X.open>=X.PDL))):
    summ((X.c1515-X.open)[k],X.y[k],lab+' long (raw, no cost)')
print('--- ADX calm (C9A644): |11:00->13:15| pts')
ad=m15[(m15.index.hour==10)&(m15.index.minute==30)][['d','adx']].set_index('d').adx
ad1=m15[(m15.index.hour==10)&(m15.index.minute==15)][['d','adx']].set_index('d').adx
X=X.set_index('d'); X['adx']=ad; X['adxf']=ad<ad1
X['mv']=(X.c1315-X.c1100).abs()
k=(X.adx<20)&X.adxf
print(f"ADX<20 falling n{k.sum()} |move| mean {X.mv[k].mean():.1f} median {X.mv[k].median():.1f}; other n{(~k).sum()} mean {X.mv[~k].mean():.1f} median {X.mv[~k].median():.1f}")
for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026)):
    kk=(X.y>=a)&(X.y<=b); print(f"  {a}-{b}: calm {X.mv[k&kk].mean():.1f} vs other {X.mv[~k&kk].mean():.1f}")
