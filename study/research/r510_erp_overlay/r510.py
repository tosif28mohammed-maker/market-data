"""r510 (27 Dec 2026) CHAMPION-3 par 'Equity Risk Premium' (sasta/mehnga bazaar) tilt — NIYAM NATEEJE SE PEHLE LIKHA.
Aarthik kaaran: risk premium — jab share bond ke muqable saste (earnings/dividend yield - 10Y G-sec zyada), aage share ka return
zyada hota hai (Fed-model / ERP mean reversion); log darr me saste bechte, josh me mehnge khareedte (r381 todo: percentile, fixed level nahi).
Data: NSE Nifty 50 PE/DY roz (2012-02..), India 10Y G-sec mahina (FRED INDIRLTLT01STM, 1 mahina der se maana = look-ahead nahi).
Signal (har mahine aakhri din, sirf tab tak ka data):
  S1 = 100/PE - 10Y ;  S2 = DY - 10Y.
  pct = signal ka apne PICHHLE sab mahino me percentile (kam se kam 36 mahine itihaas; usse pehle = normal).
  CHEAP pct>=0.80 -> Nifty 40 / COMBO20 40 / gold 20 ; EXPENSIVE pct<=0.20 -> 25/25/50 ; baaki 1/3 each (champion-3).
Kharch 0.15% badle hisse par; tax overlay ke liye nahi gina (bias overlay ke paksh me).
PASS: dev (..2024-06) Sharpe > champion-3, DD kam ya barabar, CAGR >= champion -0.5; monthly farq t>=2.24 (2 variant Bonferroni);
holdout (2024-07..) CAGR champion se kam nahi.  Caveat: NSE ne ~2021 me PE consolidated EPS par badla (level toota) -> S1 par asar; S2 (DY) kam prabhavit.
Scenario: signal tercile vs agle 3 mahine (non-overlapping) Nifty/COMBO/gold; shuffle se chance."""
import sys;H='/home/claude/market-data/study/champion';sys.path.insert(0,H)
import numpy as np,pandas as pd,champion_v2_survfree as V
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0)
R=pd.DataFrame({'N':NB,'C':c,'G':P['g']}).dropna().pct_change().dropna()
d=pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv',low_memory=False)
d=d[d['index'].isin(['Nifty 50','CNX Nifty','S&P CNX Nifty'])].copy();d['date']=pd.to_datetime(d.date)
for k in ['pe','dy']: d[k]=pd.to_numeric(d[k],errors='coerce')
v=d.drop_duplicates('date').set_index('date').sort_index()[['pe','dy']].dropna().resample('ME').last()
g=pd.read_csv('/home/claude/market-data/data/macro/india_10y_gsec_pct.csv');g.columns=['date','y'];g['date']=pd.to_datetime(g.date)
g=g.set_index('date').y.resample('ME').last().shift(1)  # mahine ka avg agle mahine ant tak pata maana
v=v.join(g,how='left');v['y']=v.y.ffill()
v['S1']=100/v.pe-v.y; v['S2']=v.dy-v.y
def pct(s):
    o=pd.Series(np.nan,index=s.index)
    for i in range(36,len(s)): o.iloc[i]=(s.iloc[:i]<s.iloc[i]).mean()
    return o
for k in ['S1','S2']: v['p'+k]=pct(v[k])
print('signal itihaas',v.index[0].date(),v.index[-1].date(),'| aaj PE',v.pe.iloc[-1],'DY',v.dy.iloc[-1],'10Y',v.y.iloc[-1],'pS1',round(v.pS1.iloc[-1],2),'pS2',round(v.pS2.iloc[-1],2))
W={'CHEAP':np.array([.4,.4,.2]),'EXP':np.array([.25,.25,.5]),'N':np.array([1/3]*3)}
def state_series(k,hi=.8,lo=.2):
    p=v['p'+k];st=pd.Series('N',index=p.index);st[p>=hi]='CHEAP';st[p<=lo]='EXP'
    f=pd.Series(np.nan,index=R.index,dtype=object);me=R.index.to_series().groupby(R.index.to_period('M')).max()
    for per,dd in me.items():
        key=per.to_timestamp('M')
        if key in st.index: f[dd]=st[key]
    return f.shift(1).ffill().fillna('N')
def run(k,base=False,hi=.8,lo=.2):
    sh=state_series(k,hi,lo);vv=np.array([1/3]*3);o=[];yr=R.index[0].year;cur=None
    for dt,r in zip(R.index,R.values):
        tot=vv.sum();want='N' if base else sh[dt]
        if dt.year!=yr or want!=cur:
            nv=W[want]*tot;tr=np.abs(nv-vv).sum()/max(tot,1e-9);vv=nv*(1-.0015*tr);yr=dt.year;cur=want
        vv=vv*(1+r);o.append(vv.sum())
    return pd.Series(o,index=R.index)
b=run('S1',True);print('champion-3 dev',V.met(b[b.index<HO]),'hold',V.met(b[b.index>=HO]))
mo=lambda n:n.resample('ME').last().pct_change().dropna()
res={}
for k in ['S1','S2']:
    n=run(k);res[k]=n;print(k,'dev',V.met(n[n.index<HO]),'hold',V.met(n[n.index>=HO]))
    x=mo(n)-mo(b)
    for nm,z in [('dev',x[x.index<HO]),('hold',x[x.index>=HO])]: print('  ',nm,'farq %/saal',round(z.mean()*1200,2),'t',round(z.mean()/z.std()*len(z)**.5,2) if z.std()>0 else 0)
    st=state_series(k).resample('ME').last();print('  mahine CHEAP/EXP (dev):',int((st[st.index<HO]=='CHEAP').sum()),int((st[st.index<HO]=='EXP').sum()),'| hold:',int((st[st.index>=HO]=='CHEAP').sum()),int((st[st.index>=HO]=='EXP').sum()))
    print('  EXP mahine:',[str(x)[:7] for x in st[st=='EXP'].index][:40]);print('  CHEAP mahine:',[str(x)[:7] for x in st[st=='CHEAP'].index][:40])
# scenario: non-overlapping 3m agla return by tercile of pct, dev only, shuffle
Rm=(1+R).resample('ME').prod()-1;R3=(1+Rm).rolling(3).apply(np.prod,raw=True).shift(-3)-1
rng=np.random.default_rng(0)
for k in ['S1','S2']:
    p=v['p'+k].reindex(R3.index);df=pd.concat([p.rename('p'),R3],axis=1).dropna();df=df.iloc[::3]
    for nm,msk in [('dev',df.index<HO),('hold',df.index>=HO)]:
        z=df[msk]
        if len(z)<6: continue
        t=pd.cut(z.p,[-.01,1/3,2/3,1.01],labels=['mehnga','beech','sasta'])
        print(k,nm,'n',len(z),{c:{a:round(z[t==a][c].mean()*100,2) for a in ['mehnga','beech','sasta']} for c in 'NCG'})
        if nm=='dev':
            for c in 'NC':
                d0=z[t=='sasta'][c].mean()-z[t=='mehnga'][c].mean();tv=t.values
                pl=[z[c][rng.permutation(tv)=='sasta'].mean()-z[c][rng.permutation(tv)=='mehnga'].mean() for _ in range(2000)]
                print('   ',c,'sasta-mehnga',round(d0*100,2),'chance-pctile',round((np.array(pl)<d0).mean(),2))
for hi,lo in [(.7,.3),(.9,.1)]:
    for k in ['S1','S2']:
        n=run(k,False,hi,lo);print('sensitivity',hi,lo,k,'dev',V.met(n[n.index<HO]),'hold',V.met(n[n.index>=HO]))
