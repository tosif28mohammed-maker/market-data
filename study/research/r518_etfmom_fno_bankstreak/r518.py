# r518 (29 Dec 2026 source run). Data: data/indices/index_valuation.csv, nse_hist fo/, universe500 u1000/u2000 adj.
# T1 AI-8620DE/AI-2DD212 (Trading Chanakya): rank ETFs by avg of 1/3/6/12m return, hold top 2 (or top 6) EW, monthly review.
# T2 AI-D00476 (CNBC-TV18): buy stock on F&O-inclusion announcement (proxy: first F&O day E, announcement ~E-22d).
# T3 AI-A36E01 (Hector Chamizo): buy bank stocks after long losing streaks (>=7/8/10 consecutive down closes).
import glob, os, numpy as np, pandas as pd
R='/home/claude/market-data/'; U='/home/claude/u500'; HO=pd.Timestamp('2024-07-01'); C=0.0025
rng=np.random.default_rng(5); L=[]
def P(*a): L.append(' '.join(str(x) for x in a))
def perf(st,lab):
    for nm,m in [('DEV',st.index<HO),('HOLD',st.index>=HO)]:
        s=st[m]; eq=(1+s).cumprod(); y=len(s)/250
        yr=s.groupby(s.index.year).apply(lambda v:(1+v).prod()-1)
        P(f"  {lab} {nm}: CAGR {(eq.iloc[-1]**(1/y)-1)*100:.1f}% DD {(eq/eq.cummax()-1).min()*100:.1f}% worst-yr {yr.min()*100:.1f}%")
# ---------------- T1
iv=pd.read_csv(R+'data/indices/index_valuation.csv',parse_dates=['date'],low_memory=False)
cnt=iv.groupby('index').date.agg(['min','max','count'])
keep=cnt[(cnt['min']<='2016-07-31')&(cnt['max']>='2026-12-01')&(cnt['count']>2000)].index
X=iv[iv['index'].isin(keep)].pivot_table(index='date',columns='index',values='close').sort_index().ffill().loc['2016-07-07':]
X=X.dropna(axis=1,thresh=int(len(X)*.95)).ffill()
P('T1 universe',X.shape[1],'indices',X.index[0].date(),X.index[-1].date())
dr=X.pct_change().fillna(0); nifty=dr['Nifty 50']
score=sum(X/X.shift(k)-1 for k in (21,63,126,252))/4
me=X.groupby(X.index.to_period('M')).apply(lambda d:d.index[-1]).values
def book(k,rand=False,eq_all=False):
    w=pd.DataFrame(0.0,index=X.index,columns=X.columns); last=None; tc=pd.Series(0.0,index=X.index)
    for d in me:
        s=score.loc[d].dropna()
        if len(s)<10: continue
        if eq_all: pick=list(s.index)
        elif rand: pick=list(rng.choice(s.index,k,replace=False))
        else: pick=list(s.sort_values(ascending=False).index[:k])
        nw=pd.Series(0.0,index=X.columns); nw[pick]=1/len(pick)
        i=X.index.get_loc(d)
        if i+1<len(X):
            tc.iloc[i+1]=(nw-(last if last is not None else 0)).abs().sum()*C/2
            w.iloc[i+1:]=nw.values; last=nw
    st=(w*dr).sum(axis=1)-tc
    return st[w.sum(axis=1)>0]
for k in (2,6):
    st=book(k); perf(st,f'TOP{k}')
    ex=(st-nifty.reindex(st.index)).resample('ME').sum()
    for nm,m in [('DEV',ex.index<HO),('HOLD',ex.index>=HO)]:
        e=ex[m]; P(f"  TOP{k} {nm} monthly excess vs Nifty {e.mean()*100:+.2f}% t {e.mean()/e.std()*np.sqrt(len(e)):.1f} n{len(e)}")
    pl=[ (lambda s:(1+s[s.index<HO]).prod()**(250/len(s[s.index<HO]))-1)(book(k,rand=True)) for _ in range(100)]
    dv=(1+st[st.index<HO]).prod()**(250/len(st[st.index<HO]))-1
    P(f"  TOP{k} placebo random-{k} DEV CAGR mean {np.mean(pl)*100:.1f}% signal pctile {np.mean(np.array(pl)<dv)*100:.0f}")
perf(book(0,eq_all=True),'EQ-ALL control'); perf(nifty.loc[book(2).index],'NIFTY50 B&H')
# ---------------- T2 F&O inclusion
F=pd.concat([pd.read_csv(f,usecols=['symbol','date']) for f in sorted(glob.glob('/home/claude/nseh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
days=np.sort(F.date.unique()); first={}
for s,g in F.groupby('symbol'):
    d=np.sort(g.date.unique()); starts=[d[0]]+[d[i] for i in range(1,len(d)) if (d[i]-d[i-1]).astype('timedelta64[D]').astype(int)>90]
    first[s]=[x for x in starts if x>np.datetime64('2010-06-01')]
liq=pd.read_csv(R+'study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
N=pd.read_csv(R+'data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close
def adj(s):
    for d in ('u1000','u2000'):
        f=f'{U}/{d}/daily/{s}.csv.gz'
        if os.path.exists(f): return pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').adj
ev=[]
for s,lst in first.items():
    if s in bad or not lst: continue
    a=adj(s)
    if a is None: continue
    for E in lst:
        E=pd.Timestamp(E); 
        if E not in a.index: continue
        i=a.index.get_loc(E)
        if i<300 or i+120>=len(a): continue
        n=N.reindex(a.index).ffill()
        def ex(p,q): return (a.iloc[i+q]/a.iloc[i+p]-1)-(n.iloc[i+q]/n.iloc[i+p]-1)
        ev.append(dict(sym=s,E=E,pre=ex(-22,-1),pre5=ex(-6,-1),post20=ex(0,20),post60=ex(0,60),post120=ex(0,120)))
ev=pd.DataFrame(ev); P('T2 inclusion events',len(ev),'(re-entries after >90d gap counted; missing price files skipped)')
for col in ['pre','pre5','post20','post60','post120']:
    for nm,m in [('DEV',ev.E<HO),('HOLD',ev.E>=HO)]:
        x=ev[m][col]; x2=x-(C if col=='pre' else 0)
        P(f"  {col:7s} {nm}: n{len(x)} excess {x.mean()*100:+.2f}% med {x.median()*100:+.2f} t {x.mean()/x.std()*np.sqrt(len(x)):.1f} hit>0 {(x>0).mean()*100:.0f}%"+(f" after-cost {x2.mean()*100:+.2f}%" if col=='pre' else ''))
for a_,b_ in [('2010','2014'),('2015','2019'),('2020','2024-06-30')]:
    x=ev[(ev.E>=a_)&(ev.E<=(b_ if '-' in b_ else b_+'-12-31'))]
    P(f"   era {a_}-{b_}: n{len(x)} pre {x.pre.mean()*100:+.2f} post60 {x.post60.mean()*100:+.2f} post120 {x.post120.mean()*100:+.2f}")
ev.to_csv(R+'study/research/r518_etfmom_fno_bankstreak/fno_inclusion_events.csv',index=False)
# ---------------- T3 bank losing streak
BK=['HDFCBANK','ICICIBANK','SBIN','AXISBANK','KOTAKBANK','INDUSINDBK','BANKBARODA','PNB','CANBK','FEDERALBNK','IDFCFIRSTB','AUBANK','BANDHANBNK','UNIONBANK','BANKINDIA','INDIANB','YESBANK','RBLBANK','IOB','CENTRALBK','UCOBANK','MAHABANK','J&KBANK','KARURVYSYA','CUB','SOUTHBANK','DCBBANK','BAJFINANCE','CHOLAFIN','SHRIRAMFIN','MUTHOOTFIN','LICHSGFIN','PFC','RECLTD','M&MFIN']
syms=[os.path.basename(f)[:-7] for f in glob.glob(U+'/u1000/daily/*.csv.gz')]
A={s:adj(s) for s in syms if s not in bad}; A={k:v for k,v in A.items() if v is not None}
PX=pd.DataFrame(A).loc['2005':].ffill(limit=3); r=PX.pct_change(fill_method=None); dn=(r<0).astype(int)
streak=dn.groupby((dn!=dn.shift()).cumsum().where(dn==1)).cumsum() if False else None
# streak length computed per column
def runlen(c):
    v=c.values; out=np.zeros(len(v)); k=0
    for i,x in enumerate(v): k=k+1 if x==1 else 0; out[i]=k
    return out
S=pd.DataFrame({c:runlen(dn[c]) for c in dn.columns},index=dn.index)
EW=r.mean(axis=1)
for h in (5,10,20):
    fw=(PX.shift(-h)/PX-1).sub((1+EW).rolling(h).apply(np.prod,raw=True).shift(-h)-1,axis=0)
    for n in (7,8,10):
        sig=(S==n)  # first day the streak reaches n
        for grp,cols in [('BANK/FIN',[c for c in BK if c in PX]),('ALL-other',[c for c in PX if c not in BK])]:
            v=fw[cols].where(sig[cols]).stack().dropna()
            for nm,m in [('DEV',v.index.get_level_values(0)<HO),('HOLD',v.index.get_level_values(0)>=HO)]:
                x=v[m]-C
                if len(x)<5: P(f"  T3 h{h} streak{n} {grp} {nm}: n{len(x)}"); continue
                P(f"  T3 h{h} streak{n} {grp:9s} {nm}: n{len(x)} excess-after-cost {x.mean()*100:+.2f}% t {x.mean()/x.std()*np.sqrt(len(x)):.1f} hit {(x>0).mean()*100:.0f}%")
open(R+'study/research/r518_etfmom_fno_bankstreak/r518_out.txt','w').write('\n'.join(L)); print('\n'.join(L))
