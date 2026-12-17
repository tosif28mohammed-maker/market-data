"""# ROBOT — Champion system v1 (Tosif 17 Dec 2026: data scientist ki tarah, portfolio-star par, kaam ki cheezein jodo).
Mahine ke aakhir me rebalance. Universe: u1000+u2000 (liquidity D hata), >=260 din history, daam >= Rs 20.
Signals: MOM12 (12-1 mahine), MOM6 (6-1), LOWVOL (252d), COMBO (MOM12 rank + LOWVOL rank).
Config grid: signal x topN (10/20/30) x market filter (none / EW universe 200DMA / Nifty 200DMA) x gold sleeve (0/30/50%, gold INR).
Filter OFF hone par equity hissa -> gold (gold sleeve>0) ya cash 6%/saal.
Kharcha: 0.30% x turnover (delivery STT+charges+slippage). Benchmark = Sensex price + 1.3%/saal dividend.
Metrics: CAGR, max DD, Sharpe(rf 6%), sabse bura saal; daur 2005-12/2013-20/2021-24H1; LOCKED holdout 2024-07..aaj alag.
WALK-FORWARD: har saal Y ke liye config = Y se pehle ke data par sabse achha Sharpe (min 3 saal) -> Y me chalao. Ye asli-jaisa number hai.
SURVIVORSHIP: list aaj ki -> stock results phoole hue; isliye 'EW universe' (same bias) se excess bhi dikhaya."""
import os,glob,numpy as np,pandas as pd,itertools,json
U=os.environ.get('U500','/home/claude/u500'); R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(R,'study','champion'); COST=0.003
bad=set()
try:
    liq=pd.read_csv(f'{R}/study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
except Exception: pass
try: bad|=set(open(f'{R}/paper/avoid_liquidity_D.txt').read().split())
except Exception: pass
px={}
for f in glob.glob(f'{U}/u1000/daily/*.csv.gz')+glob.glob(f'{U}/u2000/daily/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if s in bad or s in px: continue
    d=pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    p=d['adj'].where(d['adj']>0,d['close']); r=p.pct_change()
    p=p[~(r.abs()>=0.4)]; px[s]=p
P=pd.DataFrame(px).sort_index(); P=P[P.index>='2003-01-01']
raw=pd.DataFrame({s:pd.read_csv(f,parse_dates=['date']).drop_duplicates('date').set_index('date').close for s,f in []})
R1=P.pct_change(fill_method=None).clip(-0.4,0.4)
def rd(p): d=pd.read_csv(p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index(); return d['close']
nifty=rd(f'{R}/data/global/IN_SENSEX.csv');   # Sensex 1997+ (Nifty file 2007 se hi)
gold=(rd(f'{R}/data/global/CMD_GOLD.csv')*rd(f'{R}/data/global/FX_USDINR.csv').reindex(rd(f'{R}/data/global/CMD_GOLD.csv').index).ffill()).dropna()
ME=P.resample('ME').last().index; ME=[P.index[P.index<=m][-1] for m in ME if (P.index<=m).any()]
ME=[m for m in ME if m>=pd.Timestamp('2004-12-31')]
ew=(1+R1.mean(axis=1).fillna(0)).cumprod(); ew200=ew>ew.rolling(200).mean(); n200=nifty>nifty.rolling(200).mean()
vol=R1.rolling(252,min_periods=200).std()
def picks(m,sig,n):
    i=P.index.get_loc(m); 
    if i<260: return []
    c=P.iloc[i]; ok=P.iloc[i-252:i+1].notna().sum()>=240; ok&=c>=20
    if sig=='MOM12': sc=P.iloc[i-21]/P.iloc[i-252]-1
    elif sig=='MOM6': sc=P.iloc[i-21]/P.iloc[i-126]-1
    elif sig=='LOWVOL': sc=-vol.iloc[i]
    else: sc=(P.iloc[i-21]/P.iloc[i-252]-1).rank(pct=True)+(-vol.iloc[i]).rank(pct=True)
    sc=sc[ok].dropna(); return list(sc.sort_values(ascending=False).index[:n])
cache={}
def month_ret(m0,m1,names):
    if not names: return 0.0
    a=P.loc[m0,names]; b=P.loc[m1,names]; r=(b/a-1).clip(-0.9,3).fillna(0); return float(r.mean())
def gret(m0,m1):
    g=gold[:m1]; g0=gold[:m0]; return float(g.iloc[-1]/g0.iloc[-1]-1) if len(g) and len(g0) else 0.0
rows=[]
for sig,n in itertools.product(['MOM12','MOM6','LOWVOL','COMBO'],[10,20,30]):
    prev=set(); seq=[]
    for k in range(len(ME)-1):
        m0,m1=ME[k],ME[k+1]; pk=picks(m0,sig,n); s=set(pk); to=(len(s^prev)/max(len(s),1))/2 if prev else 1.0; prev=s
        seq.append(dict(m=m1,eqr=month_ret(m0,m1,pk)-COST*to,g=gret(m0,m1),ew=float(ew[:m1].iloc[-1]/ew[:m0].iloc[-1]-1),
                        nf=float(nifty[:m1].iloc[-1]/nifty[:m0].iloc[-1]-1)+0.013/12,f_ew=bool(ew200[:m0].iloc[-1]),f_n=bool(n200[:m0].iloc[-1])))
    cache[(sig,n)]=pd.DataFrame(seq).set_index('m')
CONF=[]
for (sig,n),S in cache.items():
    for flt in ['none','ew200','sx200']:
        for gw in [0,0.3,0.5]:
            on=S.f_ew if flt=='ew200' else (S.f_n if flt=='sx200' else pd.Series(True,index=S.index))
            off=gw>0 and 1 or 0
            eqpart=np.where(on,S.eqr,(S.g if gw>0 else 0.06/12)) - np.where(on!=on.shift(1).fillna(on.iloc[0]),COST,0)
            r=(1-gw)*eqpart+gw*S.g
            CONF.append(((sig,n,flt,gw),pd.Series(r,index=S.index)))
B=cache[('MOM12',10)][['ew','nf','g']]
def met(r):
    r=r.dropna(); 
    if len(r)<12: return {}
    eq=(1+r).cumprod(); yrs=len(r)/12; cagr=eq.iloc[-1]**(1/yrs)-1; dd=(eq/eq.cummax()-1).min()
    sh=((r-0.06/12).mean()/r.std())*np.sqrt(12); yr=(1+r).groupby(r.index.year).prod()-1
    return dict(CAGR=round(cagr*100,1),maxDD=round(dd*100,1),Sharpe=round(sh,2),worstYr=round(yr.min()*100,1))
HO=pd.Timestamp('2024-07-01')
ERA=[('2005-12','2005-01-01','2012-12-31'),('2013-20','2013-01-01','2020-12-31'),('2021-24H1','2021-01-01','2024-06-30'),('HOLDOUT 2024H2-now','2024-07-01','2030-01-01')]
res=[]
for name,r in [(('Sensex (+1.3% div)',),B.nf),(('EW universe (same bias)',),B.ew),(('Gold INR',),B.g),(('50/50 Sensex+gold',),0.5*B.nf+0.5*B.g)]+CONF:
    row=dict(config=' | '.join(map(str,name)),**{f'all_{k}':v for k,v in met(r[r.index<HO]).items()})
    for e,a,b in ERA: row.update({f'{e}_{k}':v for k,v in met(r[(r.index>=a)&(r.index<=b)]).items() if k in('CAGR','maxDD')})
    res.append(row)
T=pd.DataFrame(res); T.to_csv(f'{OUT}/champion_v1_grid.csv',index=False)
# walk-forward (holdout ke bahar chuna; holdout par bhi wahi rule)
allr=pd.DataFrame({' | '.join(map(str,k)):v for k,v in CONF}); wf=[]; chosen={}
for y in range(2008,pd.Timestamp.today().year+1):
    past=allr[allr.index<pd.Timestamp(f'{y}-01-01')]
    if len(past)<36: continue
    sh=((past-0.005).mean()/past.std()); best=sh.idxmax(); chosen[y]=best
    wf.append(allr.loc[allr.index.year==y,best])
WF=pd.concat(wf)
lines=['# Champion system v1 — robot result ('+str(pd.Timestamp.today().date())+')','',
 'Survivorship: stock list aaj ki hai -> stock configs phoole hue (EW universe me bhi same bias). Holdout = 2024-07 se, khoj me use nahi.','',
 '## Walk-forward (har saal pichhle data par best Sharpe config) — asli-jaisa number',
 f"- poora {WF.index[0].date()}..: {met(WF)}", f"- holdout 2024H2-aaj: {met(WF[WF.index>=HO])}",
 f"- Sensex same period: {met(B.nf[B.nf.index>=WF.index[0]])} | holdout: {met(B.nf[B.nf.index>=HO])}",
 f"- EW universe same period: {met(B.ew[B.ew.index>=WF.index[0]])}",
 '- chune gaye config saal-war: '+json.dumps({str(k):v for k,v in chosen.items()},ensure_ascii=False),'',
 '## Top 15 config (2005-2024H1 Sharpe se; holdout alag column)','']
cols=['config','all_CAGR','all_maxDD','all_Sharpe','all_worstYr','2005-12_CAGR','2013-20_CAGR','2021-24H1_CAGR','HOLDOUT 2024H2-now_CAGR','HOLDOUT 2024H2-now_maxDD']
top=pd.concat([T.iloc[:4],T.iloc[4:].sort_values('all_Sharpe',ascending=False).head(15)])[cols]
lines.append(top.to_markdown(index=False) if hasattr(top,'to_markdown') else top.to_string(index=False))
open(f'{OUT}/champion_v1.md','w').write('\n'.join(lines)+'\n'); print('\n'.join(lines))
