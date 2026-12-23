"""r393 (23 Dec 2026 deep, todo PEAD-NEG): PLAYBOOK me guardrail — pichhle 60 din me aaya nateeja bahut kharab (SUE_EPS apne pichhle 365 din ke sab nateejon me neeche 20%, filing ke agle din se) to share bahar.
r328: aise share 60d -2.8% (t -2.1). PEHLE LIKHA: guardrail apnao (d06 prastaav) agar 50/50 kitaab farq >= +1%/saal, t>=1.5, DD bura nahi, 3/4 offset +. DEV 2018-09..2024-06 (SUE data 2018-08 se). Holdout sirf tab.
Roop: G20 (neeche 20%), G10 (neeche 10%), REV (EPS aur revenue dono neeche 30%)."""
"""r392 (23 Dec 2026 deep, r387 se): sirf MOM12-1 + 52w-high (r387 ka sabse achha roop) vs PLAYBOOK (MOM+LV+RESMOM) — usi r346 mashin me (N15, tax, kharch, delivery guard SMALL).
PEHLE LIKHA: PLAYBOOK ki jagah tabhi jab 50/50 kitaab ka mahina-farq t>=2, Sharpe >=3/4 offset behtar, DD <=3 ank bura (2017-24H1 aur 2007-24H1 dono me disha same). Holdout sirf tab.
"""
"""r391 (23 Dec 2026 Wed deep, HISSA 4 + Quantpedia "Don't mix value & momentum"): PLAYBOOK + quality/value (r329 QV = rank(EY)+rank(STAB)+rank(GROW), filing ke agle din se).
ROOP (pehle likhe): QV1 = score + 1*rank(QV) (fundamentals na ho to 0.5 neutral); QV2 = +2*rank(QV); LOSS = TTM ghaate wale bahar (EY<=0); ALAG = 50% PLAYBOOK + 50% sirf-QV kitaab (har sleeve N15).
PEHLE LIKHA: badlo sirf agar (a) MID aur SMALL dono me Sharpe >=3/4 offset me behtar, (b) DD <=3 ank bura, (c) 50/50 kitaab ka PLAYBOOK se mahina-farq t>=2 (DEV 2017-24H1). Holdout sirf tab.
---- r346: (20 Dec 2026) — PLAYBOOK paper kitaab jaisi likhi hai THEEK waisi (N15, buffer 30) kabhi jaanchi nahi gayi thi (r342 = N30). Wahi jaanch + rebalance-din ki kismat (timing luck) + Nifty/gold ke saath mishran.
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 Sleeve: MID = CR rank 101-500 kharch 0.40%/taraf; SMALL = CR rank 501-1000 kam-delivery 20% bahar, 0.80%/taraf. N in 10,15,20,30 (buffer 2N). Signal din = mahine ka ant + 0/5/10/15 kaarobaari din. Tax lot-war, dividend 1.2%.
 DEV 2017-01..2024-06 (delivery data 2016+); MID/SMALL bina-delivery 2007-01..2024-06 alag. Holdout 2024-07+.
 A) N badlega (15 -> dusra) sirf agar Sharpe DONO sleeve me aur >=3/4 din-offset me behtar, aur DD bura na ho.
 B) Tranche (paisa 2 ya 4 hisse me, alag-alag hafte rebalance) apnao agar offset ka CAGR-phailav >3 pp/saal ho (aur tranche ka DD ausat offset se bura na ho).
 C) Holdout SIRF EK BAAR, sirf A/B se chuni ek hi kitaab ke liye, aur tabhi jab DEV me mili kitaab (50/50) ka Nifty se mahina-farq t>=2 aur Sharpe > Nifty. Holdout PASS = NIFTYBEES se net CAGR zyada aur DD 10 pp se zyada bura nahi.
 D) r347: CHAMPION-3 (1/3 Nifty,1/3 COMBO20 F&O,1/3 gold) ke COMBO ki jagah PLAYBOOK: badlo sirf agar mahina-farq t>=2 aur DD bura nahi.
 Saaf baat: factor-star holdout r337/r341 me dekha ja chuka -> poora saaf nahi. Delist hue share ka aakhri ghaata panel me 0 maana jata hai (thodi hawa)."""
import sys,os,pickle,numpy as np,pandas as pd,warnings,glob;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;MODE='PB';HOLD='--hold' in sys.argv;R,TV,ON=SP.load()
bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
R=R.drop(columns=bad);TV=TV[R.columns];ON=ON[R.columns]
if not HOLD: k=R.index<HO;R=R[k];TV=TV[k];ON=ON[k]     # holdout ka data memory me bhi nahi
D=R.index;cols=R.columns;RR=R.clip(-.95,1).fillna(0).astype('float64');I=(1+RR).cumprod();If=I.where(ON).ffill();X=I.where(ON).ffill(limit=5)
T125=TV.rolling(125,min_periods=80).median();vol=RR.where(ON).rolling(250,min_periods=230).std();cnt=ON.rolling(251).sum()
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','DELIV_PER']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last');DL=b.pivot(index='DATE',columns='SYMBOL',values='DELIV_PER').reindex(index=D,columns=cols).astype('float64');DL=DL.where(ON&(DL>0)&(DL<=100));D63=DL.rolling(63,min_periods=40).mean()
nf=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;nf=nf.reindex(D.union(nf.index)).ffill().reindex(D);NB=(1+nf.pct_change().fillna(0)+V.DIV).cumprod()
g=(V.rd('data/global/CMD_GOLD.csv')*V.rd('data/global/FX_USDINR.csv').reindex(V.rd('data/global/CMD_GOLD.csv').index).ffill());g=g.reindex(D.union(g.index)).ffill().reindex(D);GR=g.pct_change().fillna(0)
def met(n,a,z):
    n=n[(n.index>=a)&(n.index<z)].dropna();y=(n.index[-1]-n.index[0]).days/365.25;x=n.resample('W').last().pct_change().dropna();yy=n.resample('YE').last().pct_change().dropna()
    return dict(C=round(((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100,1),DD=round((n/n.cummax()-1).min()*100),Sh=round((x.mean()*52-.06)/(x.std()*52**.5),2),bura=round(yy.min()*100))
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a,z): x=(mo(n)-mo(b)).dropna();x=x[(x.index>=a)&(x.index<z)];return f"{x.mean()*1200:+.1f} t{x.mean()/x.std()*len(x)**.5:.1f}"
pr=lambda z:z.rank(pct=True);me0=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month]
def signals(off,lo,hi,guard,start):
    me=[i+off for i in me0 if i+off<len(D)-1];CMv=(X.iloc[me]/X.iloc[me].shift()-1).values;S={};mm=[]
    for k,i in enumerate(me):
        if D[i]<pd.Timestamp(start) or k<36: continue
        ok=ON.iloc[i]&(cnt.iloc[i]>=235);rk=T125.iloc[i][ok].rank(ascending=False);c=rk.index[(rk>lo)&(rk<=hi)];ci=cols.get_indexer(c)
        m=If.iloc[i-21][c]/If.iloc[i-250][c]-1;v=vol.iloc[i][c];Y=CMv[k-35:k+1][:,ci];mk=np.nanmean(CMv[k-35:k+1],axis=1)
        F=np.isfinite(Y)&np.isfinite(mk)[:,None];n=F.sum(0);Y0=np.where(F,Y,0);M=np.where(F,mk[:,None],0);mx=M.sum(0)/np.maximum(n,1);my=Y0.sum(0)/np.maximum(n,1)
        be=((M-mx)*(Y0-my)*F).sum(0)/np.maximum(((M-mx)**2*F).sum(0),1e-12);E=np.where(F,Y0-(my+be*(M-mx)),np.nan)[-12:-1];nz=np.isfinite(E).sum(0)
        with np.errstate(all='ignore'): res=np.where((n>=24)&(nz>=8),np.nansum(E,axis=0)/np.nanstd(E,axis=0),np.nan)
        sc=pr(m)+pr(-v)+pr(pd.Series(res,index=c))
        if MODE in ('G20','G10','REV'): sc=sc[~sc.index.isin(badset(D[i],MODE))]
        if MODE=='M52': sc=(pr(m)+pr(If.iloc[i][c]/If.iloc[i-250:i+1][c].max())).dropna()
        elif MODE=='M52LV': sc=(pr(m)+pr(-v)+pr(If.iloc[i][c]/If.iloc[i-250:i+1][c].max())).dropna()
        if MODE not in ('PB','M52','M52LV'):
            Q=qvf(c,D[i])
            if MODE=='QV1': sc=sc+pr(Q.qv).reindex(sc.index).fillna(.5)
            elif MODE=='QV2': sc=sc+2*pr(Q.qv).reindex(sc.index).fillna(.5)
            elif MODE=='LOSS': sc=sc[~(Q.EY.reindex(sc.index)<=0)]
            elif MODE=='QVONLY': sc=pr(Q.qv).dropna()
        if guard: lv=D63.iloc[i][c];low=pr(lv.fillna(lv.median()))<=.2;sc=sc[~low.reindex(sc.index).fillna(False)]
        S[i]={'CR':sc.dropna().sort_values(ascending=False)};mm.append(i)
    return dict(R=RR,D=D,me=mm,S=S,g=pd.Series(1.,index=D),f2=pd.Series(True,index=D))
SL={'MID':(100,500,False,.004),'SMALL':(500,1000,True,.008)}
OFF=(0,5,10,15)
def mix(parts,w):  # har parts NAV; saal me ek baar barabar (Jan), tax chhoda (chhota)
    Q=pd.DataFrame(parts).dropna();r=Q.pct_change().fillna(0);v=np.array(w,float);out=[];y=Q.index[0].year
    for d,x in zip(r.index,r.values):
        if d.year!=y: v=v.sum()*np.array(w,float);y=d.year
        v=v*(1+x);out.append(v.sum())
    return pd.Series(out,index=Q.index)

sys.argv=['x'];sys.path.insert(0,RT+'/study/research/r329_quality_value');import r329 as Q9
FC={}
def qvf(c,d):
    rows={}
    for s in c:
        k=(s,d)
        if k not in FC: FC[k]=Q9.feat(s,d)
        if FC[k]: rows[s]=FC[k]
    x=pd.DataFrame(rows,index=['EY','STAB','GROW','MC']).T.astype(float)
    if len(x)==0: return pd.DataFrame(columns=['EY','qv'])
    x['qv']=pd.concat([pr(x.EY),pr(x.STAB),pr(x.GROW)],axis=1).mean(axis=1,skipna=False);return x

_s=pd.read_csv(SP.S+'/adj/results_sue.csv.gz',parse_dates=['BROADCAST_DT']).dropna(subset=['BROADCAST_DT']).sort_values('BROADCAST_DT');_s['av']=_s.BROADCAST_DT.dt.normalize()+pd.Timedelta(days=1)
def _pit(col):
    out=np.full(len(_s),np.nan);t=_s.av.values;v=_s[col].values
    for mth in pd.period_range(_s.av.min(),_s.av.max(),freq='M'):
        a=np.datetime64(mth.start_time);b=np.datetime64(mth.end_time);k=(t>=a)&(t<=b)
        ref=np.sort(v[(t<a)&(t>=a-np.timedelta64(365,'D'))&np.isfinite(v)])
        if len(ref)<200: continue
        out[k]=np.searchsorted(ref,v[k])/len(ref)
    return out
_s['pe']=_pit('SUE_EPS');_s['pr']=_pit('SUE_REV')
def badset(d,md):
    w=_s[(_s.av<=d)&(_s.av>d-pd.Timedelta(days=60))].drop_duplicates('SYMBOL',keep='last')
    if md=='G20': return set(w.SYMBOL[w.pe<=.2])
    if md=='G10': return set(w.SYMBOL[w.pe<=.1])
    return set(w.SYMBOL[(w.pe<=.3)&(w.pr<=.3)])
if __name__=='__main__':
    HS=str(HO.date());start,A,gd='2018-08-01','2018-09-01',True;Qb={}
    print(f"### DEV {A}..{HS} NIFTYBEES {met(NB,A,HS)}",flush=True)
    for md in ('PB','G20','G10','REV'):
        MODE=md;globals()['MODE']=md
        for nm,(lo,hi,gu,c) in SL.items():
            V.COST=c
            for o in OFF:
                P=signals(o,lo,hi,gu and gd,start);q,t=V.sim(P,'CR',15,0,0);Qb[md,nm,o]=q
                print(f"{md:4s} {nm:5s} off{o:2d} {met(q,A,HS)} turn {t:.1f}"+("" if md=='PB' else f" vs PB {ex(q,Qb['PB',nm,o],A,HS)}"),flush=True)
        if md!='PB':
            for o in OFF:
                b=mix({'m':Qb['PB','MID',o],'s':Qb['PB','SMALL',o]},(.5,.5));a=mix({'m':Qb[md,'MID',o],'s':Qb[md,'SMALL',o]},(.5,.5))
                print(f"  MILI {md} off{o}: {met(a,A,HS)} vs PB {met(b,A,HS)} farq {ex(a,b,A,HS)}",flush=True)
