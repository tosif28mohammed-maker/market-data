"""# ROBOT — Indicator Lab v1 (Tosif 17 Dec 2026): "200 DMA hi nahi — 170..230, har tarah ka average, har indicator, har chart,
har timeframe, har group (Nifty50, sector, market-cap), sab shares par robot se jaancho; PASS ko aise hi mat hatao."
Data-scientist niyam (r00-plan method_v2): har (indicator, parameter, timeframe, group, rule) ke liye:
  DISCOVERY 2005-2016 | VALIDATION 2017-2024H1 | LOCKED HOLDOUT 2024-07..aaj (sirf report, chunav me use nahi).
  Outcome = signal ke baad 5 / 20 candle ka excess return vs same group ka EW (aam chaal hata ke), kharch 0.25% ghata.
  Overlap: har tarikh ka average pehle, phir t (date-cluster).
  PLATEAU (asli edge ki pehchaan): ek parameter tabhi 'pakka' jab uske aas-paas ke parameter (jaise 190..210) bhi usi disha me hon.
  Per-share 'favourite MA' (koi 100 follow karta, koi 150): discovery me har share ka best length -> validation me wahi length
  chance (random length) se behtar? -> persistence score.
Rules (har indicator par 2 standard): TREND = signal on hote hi kharid (cross up / breakout); REVERT = bahut neeche/oversold par kharid.
Families: MA types SMA EMA WMA HMA DEMA TEMA KAMA VWMA (len 5..300), RSI, Stoch, Williams%R, CCI, MFI, ROC, Bollinger %B, Donchian, Keltner,
 Supertrend, Aroon, ADX/DI, MACD (3 sets), OBV trend, Heikin-Ashi colour badla, Renko(ATR) disha badli.
Timeframes: 1D, 1W (+ 1M); intraday (5m/15m/30m/40m/1H) v2 me intraday_hist branch se.
Groups: ALL, NIFTY50-jaise top100 turnover, sector (list1000 industry), size (turnover tertile).
Usage: python lab.py <family|ALL> [TF]   env U500, OUT"""
import os,sys,glob,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
U=os.environ.get('U500','/home/claude/u500'); R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.environ.get('OUT',os.path.join(R,'study','indicator_lab','out')); os.makedirs(OUT,exist_ok=True)
FAM=sys.argv[1] if len(sys.argv)>1 else 'MA'; TF=sys.argv[2] if len(sys.argv)>2 else '1D'
MAXS=int(os.environ.get('MAXS','0'))
COST=0.25; HZ=[5,20] if TF=='1D' else [2,8] if TF=='1W' else [1,3]
PER=[('DISC','2005-01-01','2016-12-31'),('VAL','2017-01-01','2024-06-30'),('HOLD','2024-07-01','2030-01-01')]
# ---------- data ----------
bad=set()
try: liq=pd.read_csv(f'{R}/study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
except Exception: pass
L=pd.read_csv(f'{U}/u1000/list1000.csv').set_index('symbol') if os.path.exists(f'{U}/u1000/list1000.csv') else pd.DataFrame()
fr={k:{} for k in 'ohlcv'}
fl=sorted(glob.glob(f'{U}/u1000/daily/*.csv.gz'))
if MAXS: fl=fl[:MAXS]
for f in fl:
    s=os.path.basename(f)[:-7]
    if s in bad: continue
    d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    d=d[d.index>='2003-01-01']
    if len(d)<300: continue
    k=(d['adj']/d['close']).where((d['adj']>0)&(d['close']>0),1.0)
    for a,c in zip('ohlc',['open','high','low','close']): fr[a][s]=d[c]*k
    fr['v'][s]=d['volume']
O,H,Lo,C,V=[pd.DataFrame(fr[a]).sort_index() for a in 'ohlcv']
if TF!='1D':
    rs='W-FRI' if TF=='1W' else 'ME'
    O=O.resample(rs).first();H=H.resample(rs).max();Lo=Lo.resample(rs).min();C=C.resample(rs).last();V=V.resample(rs).sum()
    ok=C.notna(); O,H,Lo,V=O[ok],H[ok],Lo[ok],V[ok]
ret=C.pct_change(fill_method=None); ret=ret.where(ret.abs()<0.4)
C=C.where(~(ret.abs()>=0.4).shift(-0).fillna(False))
turn=(C*V).rolling(60 if TF=='1D' else 12).median()
# groups
def groups():
    g={'ALL':pd.DataFrame(True,index=C.index,columns=C.columns)}
    rk=turn.rank(axis=1,ascending=False); g['TOP100']=rk<=100
    q=turn.rank(axis=1,pct=True); g['SIZE_HI']=q>2/3; g['SIZE_MID']=(q>1/3)&(q<=2/3); g['SIZE_LO']=q<=1/3
    if len(L):
        for ind,grp in L.groupby('industry'):
            cols=[c for c in grp.index if c in C.columns]
            if len(cols)>=8: g['IND:'+ind[:20]]=pd.DataFrame(False,index=C.index,columns=C.columns).assign(**{c:True for c in cols})[C.columns]
    return g
G=groups()
fwd={h:(C.shift(-h)/C-1)*100 for h in HZ}
exf={}
for gname,gm in G.items():
    for h in HZ:
        f=fwd[h].where(gm); exf[(gname,h)]=f.sub(f.mean(axis=1),axis=0)
# ---------- indicators (vectorised over all shares) ----------
def sma(x,n): return x.rolling(n,min_periods=n).mean()
def ema(x,n): return x.ewm(span=n,adjust=False,min_periods=n).mean()
def wma(x,n):
    tot=sum(range(1,n+1)); acc=0
    for i in range(n): acc=acc+x.shift(i)*(n-i)
    return acc/tot
def hma(x,n): return wma(2*wma(x,max(n//2,1))-wma(x,n),max(int(np.sqrt(n)),1))
def dema(x,n): e=ema(x,n); return 2*e-ema(e,n)
def tema(x,n): e=ema(x,n); e2=ema(e,n); return 3*e-3*e2+ema(e2,n)
def kama(x,n,f=2,s=30):
    ch=(x-x.shift(n)).abs(); vo=x.diff().abs().rolling(n).sum(); er=(ch/vo).fillna(0)
    sc=(er*(2/(f+1)-2/(s+1))+2/(s+1))**2; out=x.copy()*np.nan; prev=x.iloc[n].copy()
    for i in range(n,len(x)):
        cur=prev+sc.iloc[i]*(x.iloc[i]-prev); cur=cur.fillna(x.iloc[i]); out.iloc[i]=cur; prev=cur
    return out
def vwma(x,n): return (x*V).rolling(n).sum()/V.rolling(n).sum()
MAF={'SMA':sma,'EMA':ema,'WMA':wma,'HMA':hma,'DEMA':dema,'TEMA':tema,'KAMA':kama,'VWMA':vwma}
def rsi(n):
    d=C.diff(); up=d.clip(lower=0).ewm(alpha=1/n,adjust=False).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False).mean(); return 100-100/(1+up/dn)
def atr(n): tr=pd.concat([H-Lo,(H-C.shift()).abs(),(Lo-C.shift()).abs()]).groupby(level=0).max(); return tr.rolling(n).mean()
def cross_up(a,b): return (a>b)&(a.shift()<=b.shift())
def specs():
    """yield (family, param_label, param_num, rule, signal_panel)"""
    if FAM in('MA','ALL'):
        lens=[5,8,10,13,15,20,25,30,34,40,50,60,75,89,100,120,144,150,170,180,190,195,198,200,202,205,210,220,230,250,300]
        for t,fn in MAF.items():
            ll=lens if t not in('WMA','HMA','KAMA') else [l for l in lens if l in(10,20,30,50,100,150,200,250)]
            for n in ll:
                m=fn(C,n); dist=C/m-1
                yield ('MA_'+t,f'{n}',n,'TREND',cross_up(C,m))
                thr=dist.rolling(250 if TF=='1D' else 52,min_periods=60 if TF=='1D' else 40).quantile(0.1)
                yield ('MA_'+t,f'{n}',n,'REVERT',(dist<thr)&(dist.shift()>=thr.shift()))
    if FAM in('OSC','ALL'):
        for n in [2,3,5,7,9,14,21,28]:
            r=rsi(n); yield ('RSI',f'{n}',n,'REVERT',(r<30)&(r.shift()>=30)); yield ('RSI',f'{n}',n,'TREND',cross_up(r,pd.DataFrame(60,index=r.index,columns=r.columns)))
        for n in [5,9,14,21]:
            ll=Lo.rolling(n).min(); hh=H.rolling(n).max(); k=(C-ll)/(hh-ll)*100
            yield ('STOCH',f'{n}',n,'REVERT',(k<20)&(k.shift()>=20)); yield ('WILLR',f'{n}',n,'TREND',(k>80)&(k.shift()<=80))
            tp=(H+Lo+C)/3; cci=(tp-sma(tp,n))/(0.015*0.8*tp.rolling(n).std())   # mean-dev ~ 0.8*std (tez)
            yield ('CCI',f'{n}',n,'REVERT',(cci<-100)&(cci.shift()>=-100)); yield ('CCI',f'{n}',n,'TREND',cross_up(cci,pd.DataFrame(100,index=cci.index,columns=cci.columns)))
            mf=tp*V; pos=mf.where(tp>tp.shift(),0).rolling(n).sum(); neg=mf.where(tp<tp.shift(),0).rolling(n).sum(); mfi=100-100/(1+pos/neg)
            yield ('MFI',f'{n}',n,'REVERT',(mfi<20)&(mfi.shift()>=20))
        for n in [5,10,20,60,120,250]:
            roc=C.pct_change(n,fill_method=None); q=roc.rank(axis=1,pct=True)
            yield ('ROC_rank',f'{n}',n,'TREND',(q>0.9)&(q.shift()<=0.9)); yield ('ROC_rank',f'{n}',n,'REVERT',(q<0.1)&(q.shift()>=0.1))
    if FAM in('BAND','ALL'):
        for n in [10,20,50]:
            for k in [1.5,2,2.5,3]:
                m=sma(C,n); sd=C.rolling(n).std(); lo=m-k*sd; hi=m+k*sd
                yield ('BB',f'{n}x{k}',n,'REVERT',cross_up(lo,C)); yield ('BB',f'{n}x{k}',n,'TREND',cross_up(C,hi))
        for n in [10,20,55,100,250]:
            hh=H.rolling(n).max().shift(); ll=Lo.rolling(n).min().shift()
            yield ('DONCHIAN',f'{n}',n,'TREND',cross_up(C,hh)); yield ('DONCHIAN',f'{n}',n,'REVERT',(C<ll)&(C.shift()>=ll.shift()))
        for n in [10,20]:
            for k in [1.5,2,3]:
                m=ema(C,n); a=atr(n); yield ('KELTNER',f'{n}x{k}',n,'TREND',cross_up(C,m+k*a)); yield ('KELTNER',f'{n}x{k}',n,'REVERT',cross_up(m-k*a,C))
    if FAM in('TRENDIND','ALL'):
        for n,k in [(7,2),(10,3),(11,2.9),(14,3),(20,4)]:
            a=atr(n); mid=(H+Lo)/2; up=mid-k*a; st=C>up.rolling(3).max()   # simple supertrend proxy
            yield ('SUPERTREND',f'{n}x{k}',n,'TREND',st&~st.shift().fillna(False).astype(bool))
        for n in [14,25,50]:
            au=H.rolling(n+1).apply(np.argmax,raw=True)/n*100; ad=Lo.rolling(n+1).apply(np.argmin,raw=True)/n*100
            yield ('AROON',f'{n}',n,'TREND',cross_up(au,ad))
        for f_,s_,g_ in [(12,26,9),(5,35,5),(8,17,9),(19,39,9)]:
            m=ema(C,f_)-ema(C,s_); sg=ema(m,g_); yield ('MACD',f'{f_}-{s_}-{g_}',f_,'TREND',cross_up(m,sg)); yield ('MACD',f'{f_}-{s_}-{g_}',f_,'REVERT',cross_up(m,sg)&(m<0))
        obv=(np.sign(C.diff())*V).cumsum()
        for n in [10,20,50]: yield ('OBV',f'{n}',n,'TREND',cross_up(obv,sma(obv,n)))
    if FAM in('CHART','ALL'):
        hc=(O+H+Lo+C)/4; ho=hc.copy()*np.nan; ho.iloc[0]=(O.iloc[0]+C.iloc[0])/2
        for i in range(1,len(ho)): ho.iloc[i]=((ho.iloc[i-1]+hc.iloc[i-1])/2).fillna((O.iloc[i]+C.iloc[i])/2)
        green=hc>ho
        for n in [1,2,3,5]:
            stk=green.rolling(n).sum()==n; red_before=~green.shift(n).fillna(True).astype(bool)
            yield ('HEIKINASHI',f'{n}green',n,'TREND',stk&red_before)
            rstk=(~green).rolling(n).sum()==n; yield ('HEIKINASHI',f'{n}red',n,'REVERT',rstk&green.shift(n).fillna(False).astype(bool))
        for k in [0.5,1,2]:
            a=atr(14)*k; base=C.copy()*np.nan; dirn=C.copy()*0; b=C.iloc[0].copy(); dd=pd.Series(0,index=C.columns)
            for i in range(len(C)):
                c=C.iloc[i]; up=c>=b+a.iloc[i]; dn=c<=b-a.iloc[i]
                b=np.where(up|dn,c,b); b=pd.Series(b,index=C.columns).fillna(c); dd=pd.Series(np.where(up,1,np.where(dn,-1,dd)),index=C.columns); dirn.iloc[i]=dd
            yield ('RENKO',f'ATRx{k}',k,'TREND',(dirn==1)&(dirn.shift()==-1)); yield ('RENKO',f'ATRx{k}',k,'REVERT',(dirn==-1)&(dirn.shift()==1)&(C<sma(C,200)))
rows=[]; perstock=[]
for fam,lab,num,rule,sig in specs():
    sig=sig.fillna(False).astype(bool)&C.notna()
    for gname,gm in G.items():
        s=sig&gm
        for h in HZ:
            ex=exf[(gname,h)].where(s)-COST
            dm=ex.mean(axis=1).dropna()      # date-cluster
            row=dict(fam=fam,param=lab,pnum=num,rule=rule,tf=TF,group=gname,h=h)
            for p,a,b in PER:
                x=dm[(dm.index>=a)&(dm.index<=b)]; e=ex[(ex.index>=a)&(ex.index<=b)].stack()
                row[f'{p}_n']=int(e.notna().sum()); row[f'{p}_avg']=round(float(e.mean()),3) if len(e) else np.nan
                row[f'{p}_win']=round(float((e>0).mean()*100),1) if len(e) else np.nan
                row[f'{p}_t']=round(float(x.mean()/x.std()*np.sqrt(len(x))),2) if len(x)>5 and x.std()>0 else np.nan
            rows.append(row)
    if fam.startswith('MA_') and h==HZ[-1]:
        e=exf[('ALL',HZ[-1])].where(sig)
        d=e[e.index<='2016-12-31'].mean(); v=e[(e.index>='2017-01-01')&(e.index<='2024-06-30')].mean()
        perstock.append(pd.DataFrame({'fam':fam,'rule':rule,'pnum':num,'disc':d,'val':v}))
T=pd.DataFrame(rows)
# plateau: same fam/rule/group/h, neighbour params (sorted) same sign in DISC & VAL
def plateau(g):
    g=g.sort_values('pnum'); s=np.sign(g.DISC_avg.values); v=np.sign(g.VAL_avg.values); out=[]
    for i in range(len(g)):
        nb=[j for j in (i-2,i-1,i+1,i+2) if 0<=j<len(g)]
        out.append(round(np.mean([(s[j]==s[i])&(v[j]==v[i]) for j in nb]) if nb else np.nan,2))
    g['plateau']=out; return g
T=pd.concat([plateau(g.copy()) for _,g in T.groupby(['fam','rule','group','h'])],ignore_index=True)
T['robust']=(T.DISC_t.abs()>=3)&(np.sign(T.DISC_avg)==np.sign(T.VAL_avg))&(T.VAL_t.abs()>=2)&(T.plateau>=0.75)
fn=f'{OUT}/lab_{FAM}_{TF}.csv'; T.to_csv(fn,index=False)
# per-stock favourite-MA persistence
if perstock:
    P=pd.concat(perstock).dropna(); res=[]
    for (fam,rule),g in P.groupby(['fam','rule']):
        piv_d=g.pivot_table(index=g.index,columns='pnum',values='disc'); piv_v=g.pivot_table(index=g.index,columns='pnum',values='val')
        piv_d,piv_v=piv_d.align(piv_v,join='inner'); 
        if piv_d.shape[1]<3: continue
        best=piv_d.idxmax(axis=1); got=np.array([piv_v.loc[s,b] for s,b in best.items()])
        rnd=np.nanmean(piv_v.values,axis=1)
        res.append(dict(fam=fam,rule=rule,stocks=len(best),val_of_best=round(np.nanmean(got),3),val_random=round(np.nanmean(rnd),3),
                        best_beats_random_pct=round(np.nanmean(got>rnd)*100,1)))
    pd.DataFrame(res).to_csv(f'{OUT}/perstock_{FAM}_{TF}.csv',index=False); print(pd.DataFrame(res).to_string(index=False))
rb=T[T.robust].sort_values('VAL_t',key=abs,ascending=False)
print(f'{fn}: {len(T)} rows, robust {len(rb)}'); print(rb.head(25)[['fam','param','rule','group','h','DISC_avg','DISC_t','VAL_avg','VAL_t','HOLD_avg','HOLD_n','plateau']].to_string(index=False))
