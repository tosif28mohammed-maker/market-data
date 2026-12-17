"""r318 (17 Dec 2026) — Claude ki khud ki data-scientist jaanch, robot nateejon se:
indicator_lab me 2 theme baar-baar positive aaye (DISC + VAL + HOLD):
  T1 = weekly TREND (Donchian N-week high breakout / ROC-rank top) — khaas kar SIZE_MID
  T2 = Realty weekly oversold REVERT (Keltner/RSI/Donchian low) — poora parivar ek disha (plateau)
Sandeh-jaanch: parameter grid (N 20..260 bareek), hold 4/8/13/26 hafte, har group (TOP50, LARGE, MID, SMALL, har industry),
har share (placebo = signal circular-shift), DISC 2005-16 / VAL 2017-24H1 / LOCKED HOLDOUT 2024H2+.
Naye niyam (khud banaye, aarthik kaaran ke saath):
  N1 breakout + apna sector bhi 26w high ke paas (sector momentum confirm) — kaaran: industry momentum (Moskowitz-Grinblatt)
  N2 breakout + kam volatility (52w vol niche ke aadhe) — kaaran: 'shant' breakout = institutional accumulation, kam noise
  N3 Realty revert sirf jab Nifty 40w MA ke upar — kaaran: bull market me sector dip = ghabrahat, bear me asli kamzori
  N4 har sector par oversold-revert (Realty jaisa aur kahan?) — BH correction ke saath
Outcome: h hafte ka return minus usi group ka EW (aam chaal hata ke) minus kharch 0.3%. t = date-cluster.
Usage: python r318.py  (env U500)"""
import os, numpy as np, pandas as pd, glob, json, warnings; warnings.filterwarnings('ignore')
U=os.environ.get('U500','/home/claude/u500'); R=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(f'{R}/../../..')
COST=0.3; PER=[('DISC','2005-01-01','2016-12-31'),('VAL','2017-01-01','2024-06-30'),('HOLD','2024-07-01','2030-01-01')]
rng=np.random.default_rng(7)
# ---------- data ----------
bad=set()
try:
    liq=pd.read_csv(f'{REPO}/study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
except Exception: pass
L=pd.read_csv(f'{U}/u1000/list1000.csv').set_index('symbol')
cl={}; vo={}
for f in sorted(glob.glob(f'{U}/u1000/daily/*.csv.gz')):
    s=os.path.basename(f)[:-7]
    if s in bad: continue
    d=pd.read_csv(f,parse_dates=['date'],usecols=['date','close','adj','volume']).drop_duplicates('date').set_index('date').sort_index()
    d=d[d.index>='2003-01-01']
    if len(d)<300: continue
    cl[s]=d['adj'].where(d['adj']>0); vo[s]=d['volume']*d['close']
C=pd.DataFrame(cl).sort_index(); TV=pd.DataFrame(vo).reindex(C.index)
Cw=C.resample('W-FRI').last(); TVw=TV.resample('W-FRI').sum(); Cw=Cw[Cw.index<=C.index.max()]
TVw=TVw.reindex(Cw.index)
r=Cw.pct_change(fill_method=None); Cw=Cw.where(~(r.abs()>0.5))   # split-galti hatao
turn=TVw.rolling(26,min_periods=8).median()
rk=turn.rank(axis=1,ascending=False)
nif=pd.read_csv(f'{REPO}/data/NIFTY.csv',parse_dates=['date']).set_index('date')['close'].resample('W-FRI').last().reindex(Cw.index).ffill()
ok=Cw.notna()&turn.notna()
G={'ALL':ok,'TOP50':ok&(rk<=50),'LARGE':ok&(rk<=100),'MID':ok&(rk>100)&(rk<=250),'SMALL':ok&(rk>250)&(rk<=600)}
ind=L['industry'].dropna()
for i,grp in ind.groupby(ind):
    cols=[c for c in grp.index if c in Cw.columns]
    if len(cols)>=8:
        m=pd.DataFrame(False,index=Cw.index,columns=Cw.columns); m[cols]=True; G['IND:'+i[:22]]=ok&m
HZ=[4,8,13,26]
fwd={h:(Cw.shift(-h)/Cw-1)*100 for h in HZ}
EX={}
def ex(g,h):
    if (g,h) not in EX:
        f=fwd[h].where(G[g]); EX[(g,h)]=f.sub(f.mean(axis=1),axis=0)-COST
    return EX[(g,h)]
def stats(sig,g,h):
    e=ex(g,h).where(sig&G[g]); out={}
    for p,a,b in PER:
        x=e[(e.index>=a)&(e.index<=b)]; dm=x.mean(axis=1).dropna(); v=x.stack().dropna()
        out[p+'_n']=int(v.size); out[p+'_avg']=round(float(v.mean()),2) if v.size else np.nan
        out[p+'_hit']=round(float((v>0).mean()*100),1) if v.size else np.nan
        out[p+'_t']=round(float(dm.mean()/dm.std()*np.sqrt(len(dm))),2) if len(dm)>5 and dm.std()>0 else np.nan
    return out
def pershare(sig,h,nplac=20):
    """har share: DISC+VAL dono me edge>0 aur dono me >=5 signal -> 'chala'. Placebo = signal ko 26..300 hafte circular shift."""
    e=ex('ALL',h)
    def cnt(s):
        d=e.where(s&(e.index<='2016-12-31')[:,None]); v=e.where(s&((e.index>='2017-01-01')&(e.index<='2024-06-30'))[:,None])
        dn,vn=d.notna().sum(),v.notna().sum(); dm,vm=d.mean(),v.mean()
        good=(dn>=5)&(vn>=5)&(dm>0)&(vm>0); return good,dm,vm,dn,vn
    good,dm,vm,dn,vn=cnt(sig)
    pl=[]
    for _ in range(nplac):
        k=int(rng.integers(26,300)); s2=pd.DataFrame(np.roll(sig.values,k,axis=0),index=sig.index,columns=sig.columns)&ok
        pl.append(int(cnt(s2)[0].sum()))
    ho=e.where(sig&(e.index>='2024-07-01')[:,None])
    df=pd.DataFrame({'disc_n':dn,'disc':dm.round(2),'val_n':vn,'val':vm.round(2),'hold_n':ho.notna().sum(),'hold':ho.mean().round(2)})[good]
    return df, int(good.sum()), float(np.mean(pl)), float(np.std(pl))
# ---------- signals ----------
def donch(N): hh=Cw.shift(1).rolling(N,min_periods=int(N*0.8)).max(); return (Cw>hh)&(Cw.shift(1)<=hh.shift(1))
def rocrank(n): q=(Cw/Cw.shift(n)).where(ok).rank(axis=1,pct=True); return (q>0.9)&(q.shift(1)<=0.9)
def rsi(n):
    d=Cw.diff(); up=d.clip(lower=0).ewm(alpha=1/n,adjust=False).mean(); dn=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False).mean()
    return 100-100/(1+up/dn)
def oversold(n,lvl=30): x=rsi(n); return (x<lvl)&(x.shift(1)>=lvl)
vol52=r.rolling(52,min_periods=40).std()
# sector strength: industry EW index 26w high ke 5% andar
secsig=pd.DataFrame(False,index=Cw.index,columns=Cw.columns)
for g,m in G.items():
    if not g.startswith('IND:'): continue
    idx=(r.where(m).mean(axis=1).fillna(0)+1).cumprod(); near=idx>=0.95*idx.rolling(26).max()
    cols=m.columns[m.any()]; secsig.loc[:,cols]=np.repeat(near.values[:,None],len(cols),axis=1)
bull=(nif>nif.rolling(40).mean()).reindex(Cw.index).fillna(False)
bullM=pd.DataFrame(np.repeat(bull.values[:,None],Cw.shape[1],axis=1),index=Cw.index,columns=Cw.columns)
rows=[]
def run(name,sig,groups,hz=HZ):
    sig=sig.fillna(False).astype(bool)&ok
    for g in groups:
        for h in hz: rows.append(dict(rule=name,group=g,h=h,**stats(sig,g,h)))
SIZE=['ALL','TOP50','LARGE','MID','SMALL']; INDS=[g for g in G if g.startswith('IND:')]
# T1 grid
for N in [13,20,26,30,40,45,50,52,55,60,80,100,130,156,200,250]: run(f'T1_DONCH_{N}',donch(N),SIZE+INDS,[8,13,26])
for n in [4,8,10,13,20,26,39,52]: run(f'T1_ROCRANK_{n}',rocrank(n),SIZE+INDS,[8,13,26])
# N1/N2
D52=donch(52)
run('N1_DONCH52+SECTOR',D52&secsig,SIZE,[8,13,26])
run('N2_DONCH52+LOWVOL',D52&(vol52.rank(axis=1,pct=True)<0.5),SIZE,[8,13,26])
run('N1N2_DONCH52+SECTOR+LOWVOL',D52&secsig&(vol52.rank(axis=1,pct=True)<0.5),SIZE,[8,13,26])
# T2 / N3 / N4 oversold revert har sector
for n in [5,9,14,21]:
    for lvl in [25,30,35]:
        run(f'T2_RSI{n}<{lvl}',oversold(n,lvl),SIZE+INDS,[4,8,13])
run('N3_RSI9<30+NIFTYBULL',oversold(9,30)&bullM,SIZE+INDS,[4,8,13])
run('N3b_RSI9<30+NIFTYBEAR',oversold(9,30)&~bullM,SIZE+INDS,[4,8,13])
T=pd.DataFrame(rows)
# plateau (T1 DONCH grid): har group/h me padosi N ki disha
def plat(df):
    df=df.copy(); df['pn']=df.rule.str.extract(r'_(\d+)$').astype(float)
    out=[]
    for _,g in df.groupby(['group','h']):
        g=g.sort_values('pn'); s=np.sign(g.DISC_avg.values)+np.sign(g.VAL_avg.values)
        for i in range(len(g)):
            nb=[s[j] for j in (i-1,i+1) if 0<=j<len(g)]; out.append((g.index[i],np.mean([x==s[i] for x in nb]) if nb else np.nan))
    return pd.Series(dict(out))
for fam in ['T1_DONCH_','T1_ROCRANK_']:
    m=T.rule.str.startswith(fam); T.loc[m,'plateau']=plat(T[m])
T['verdict']=np.where((T.DISC_avg>0)&(T.VAL_avg>0)&(T.DISC_t>=2)&(T.VAL_t>=2)&(T.HOLD_avg>0),'SUCCESS',
             np.where((T.DISC_avg>0)&(T.VAL_avg>0)&(T.DISC_t>=1.5)&(T.VAL_t>=1.5),'SANDEH-JAANCH',
             np.where((T.DISC_avg<0)&(T.VAL_avg<0)&(T.DISC_t<=-2)&(T.VAL_t<=-2),'AVOID(ulta)','FAIL')))
T.to_csv(f'{R}/r318_all.csv',index=False)
# per-share for main candidates
PS={}
for name,sig,h in [('T1_DONCH_52',donch(52),13),('T1_DONCH_26',donch(26),13),('T1_ROCRANK_20',rocrank(20),8),
                   ('N1N2_DONCH52+SECTOR+LOWVOL',D52&secsig&(vol52.rank(axis=1,pct=True)<0.5),13),('T2_RSI9<30',oversold(9,30),8)]:
    df,n,pm,ps=pershare(sig.fillna(False)&ok,h); df['industry']=ind.reindex(df.index); df.insert(0,'rule',name)
    PS[name]=dict(shares_chale=n,placebo_avg=round(pm,1),placebo_sd=round(ps,1),z=round((n-pm)/ps,2) if ps>0 else None,
                  hold_positive=int((df.hold>0).sum()),hold_n=int((df.hold_n>0).sum()))
    df.to_csv(f'{R}/pershare_{name.replace("+","_").replace("<","lt")}.csv')
json.dump(PS,open(f'{R}/r318_pershare.json','w'),indent=1)
print(T.verdict.value_counts()); print(json.dumps(PS,indent=1))
print('last week',Cw.index.max())
