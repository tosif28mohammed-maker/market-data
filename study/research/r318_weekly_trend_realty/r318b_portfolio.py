"""r318b — portfolio-star jaanch (method_v2 niyam 1): r318 ke SUCCESS niyam ko asli portfolio ki tarah chalao.
Har Shukravaar close: naye signal wale share (MID+SMALL = turnover rank 101..600) kharido agle hafte ke close bhaav par (1 hafta deri = asli jaisa),
equal weight, max K jagah, H hafte baad becho (ya stop: entry se -X% neeche weekly close). Kharch 0.5% aana-jaana.
Benchmark: EW MID+SMALL (same survivorship bias), Nifty. Period: DISC 2005-16 / VAL 2017-24H1 / HOLDOUT 2024H2+ (locked, sirf report).
Variants: B52 (52w high), B26, B52+SECTOR (N1), ROC20 top (T1_ROCRANK_20)."""
import os, numpy as np, pandas as pd, glob, json, warnings; warnings.filterwarnings('ignore')
U=os.environ.get('U500','/home/claude/u500'); R=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(f'{R}/../../..')
bad=set()
try:
    liq=pd.read_csv(f'{REPO}/study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
except Exception: pass
L=pd.read_csv(f'{U}/u1000/list1000.csv').set_index('symbol'); ind=L['industry'].dropna()
cl={}; vo={}
for f in sorted(glob.glob(f'{U}/u1000/daily/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    if s in bad: continue
    d=pd.read_csv(f,parse_dates=['date'],usecols=['date','close','adj','volume']).drop_duplicates('date').set_index('date').sort_index()
    d=d[d.index>='2003-01-01']
    if len(d)<300: continue
    cl[s]=d['adj'].where(d['adj']>0); vo[s]=d['volume']*d['close']
C=pd.DataFrame(cl).sort_index(); TV=pd.DataFrame(vo).reindex(C.index)
Cw=C.resample('W-FRI').last(); Cw=Cw[Cw.index<=C.index.max()]; TVw=TV.resample('W-FRI').sum().reindex(Cw.index)
r=Cw.pct_change(fill_method=None); r=r.where(r.abs()<0.5); Cw=Cw.where(r.notna()|Cw.shift().isna())
turn=TVw.rolling(26,min_periods=8).median(); rk=turn.rank(axis=1,ascending=False)
ok=Cw.notna()&turn.notna(); univ=ok&(rk>100)&(rk<=600)
nif=pd.read_csv(f'{REPO}/data/NIFTY.csv',parse_dates=['date']).set_index('date')['close'].resample('W-FRI').last().reindex(Cw.index).ffill()
def donch(N): hh=Cw.shift(1).rolling(N,min_periods=int(N*0.8)).max(); return (Cw>hh)&(Cw.shift(1)<=hh.shift(1))
secsig=pd.DataFrame(False,index=Cw.index,columns=Cw.columns)
for i,grp in ind.groupby(ind):
    cols=[c for c in grp.index if c in Cw.columns]
    if len(cols)<8: continue
    idx=(r[cols].where(ok[cols]).mean(axis=1).fillna(0)+1).cumprod(); near=(idx>=0.95*idx.rolling(26).max()).values
    secsig.loc[:,cols]=np.repeat(near[:,None],len(cols),axis=1)
q20=(Cw/Cw.shift(20)).where(univ).rank(axis=1,pct=True)
SIG={'B52':donch(52),'B26':donch(26),'B52+SECTOR':donch(52)&secsig,'ROC20top':(q20>0.9)&(q20.shift(1)<=0.9)}
rets=r.fillna(0).values; idxs=Cw.index
def sim(sig,K=20,H=13,stop=None,cost=0.5):
    sig=(sig&univ).values; nW,nS=sig.shape; pos={}; eq=[1.0]; held=[]
    for t in range(1,nW):
        # 1) pichhle hafte ka return
        if pos:
            pr=np.mean([rets[t,s] for s in pos]) ; slots=len(pos)
            port_r=pr*slots/K   # khali jagah = nakad (0%)
        else: port_r=0.0
        out=[];
        for s,(t0,px) in list(pos.items()):
            if t-t0>=H: out.append(s)
            elif stop is not None:
                c=Cw.iat[t,s]
                if c==c and c<px*(1-stop/100): out.append(s)
        port_r-=len(out)*cost/100/2/K
        for s in out: pos.pop(s,None)
        # 2) pichhle hafte ke signal par is hafte close par kharid
        new=[s for s in np.where(sig[t-1])[0] if s not in pos and Cw.iat[t,s]==Cw.iat[t,s]]
        if new:
            # sabse zyada turnover pehle (liquid)
            new=sorted(new,key=lambda s:-(turn.iat[t-1,s] if turn.iat[t-1,s]==turn.iat[t-1,s] else 0))
            for s in new:
                if len(pos)>=K: break
                pos[s]=(t,Cw.iat[t,s]); port_r-=cost/100/2/K
        eq.append(eq[-1]*(1+port_r)); held.append(len(pos))
    return pd.Series(eq,index=idxs), np.mean(held)
def met(e,a,b):
    e=e[(e.index>=a)&(e.index<=b)]
    if len(e)<10: return {}
    e=e/e.iloc[0]; yrs=(e.index[-1]-e.index[0]).days/365.25; wr=e.pct_change().dropna()
    return dict(CAGR=round((e.iloc[-1]**(1/yrs)-1)*100,1),maxDD=round(((e/e.cummax())-1).min()*100,1),
                Sharpe=round(wr.mean()/wr.std()*np.sqrt(52),2),worstYr=round(e.resample('YE').last().pct_change().min()*100,1) if yrs>1.5 else None)
PER=[('ALL','2005-01-01','2030-01-01'),('DISC','2005-01-01','2016-12-31'),('VAL','2017-01-01','2024-06-30'),('HOLD','2024-07-01','2030-01-01')]
ew=(r.where(univ).mean(axis=1).fillna(0)+1).cumprod()
res={'EW_MIDSMALL':{p:met(ew,a,b) for p,a,b in PER},'NIFTY':{p:met(nif.dropna(),a,b) for p,a,b in PER}}
grid=[]
for name,sig in SIG.items():
    for K in [10,20]:
        for H in [8,13,26]:
            for stop in [None,15]:
                e,avg=sim(sig,K,H,stop); key=f'{name}|K{K}|H{H}|SL{stop}'
                res[key]={p:met(e,a,b) for p,a,b in PER}; res[key]['avg_held']=round(avg,1)
                grid.append(dict(cfg=key,**{f'{p}_{m}':v for p,d in res[key].items() if isinstance(d,dict) for m,v in d.items()}))
G=pd.DataFrame(grid); G.to_csv(f'{R}/r318b_grid.csv',index=False)
json.dump({k:res[k] for k in ['EW_MIDSMALL','NIFTY']},open(f'{R}/r318b_bench.json','w'),indent=1)
pd.set_option('display.width',250)
print(pd.DataFrame({k:{f'{p}_{m}':v for p,d in res[k].items() if isinstance(d,dict) for m,v in d.items()} for k in ['EW_MIDSMALL','NIFTY']}).T.to_string())
print(G.sort_values('VAL_Sharpe',ascending=False)[['cfg','ALL_CAGR','ALL_maxDD','DISC_CAGR','VAL_CAGR','VAL_Sharpe','HOLD_CAGR','HOLD_maxDD']].to_string())
# aaj ke signal (paper ke liye)
last=Cw.index[-1]; out={}
for name,sig in SIG.items():
    s=(sig&univ).loc[last]; out[name]=sorted(s[s].index.tolist())
json.dump({'week':str(last.date()),'signals':out},open(f'{R}/r318_signals_latest.json','w'),indent=1)
print(last, {k:len(v) for k,v in out.items()})
