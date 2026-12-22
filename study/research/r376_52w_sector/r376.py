"""r376 (22 Dec 2026) — '52 hafte ki nayi oonchai' har sector par (clean robot me sirf Metals & Mining group PASS; sandeh-jaanch).
Pehle likha: survfree OHLC (delisted sahit, 'on' din), turnover rank <=1000. Ghatna: close > pichhle L din ka sabse ooncha close (L=200/250/300),
pichhle 20 din me pehli baar; circuit-band din (close>=high*0.999 & +4.5%) chhodo. Kharid agle din open, H=20/40/60 din baad close.
Farq = share return - usi sector ke sab share ka EW (same din); kharch size se 0.3/0.5/0.8%. t mahine-cluster. DEV 2005..2024-06, HOLD 2024-07+.
Metals ke liye: PASS tab jab L250 H40 dono daur +, t>=2, aur pados (L200/300, H20/60) me zyadatar +. Baaki sector tulna ke liye."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_ohlc
P=surv_ohlc.load();C,O,Hh,V,ON=P['c'],P['o'],P['h'],P['v'],P['on']
R='/home/claude/market-data'
L=pd.read_csv('/home/claude/universe500/u1000/list1000.csv').set_index('symbol').industry
x=pd.concat([pd.read_csv(f'{R}/data/fund/dead_sector_ai.csv')[['symbol','sector']],pd.read_csv(f'{R}/data/fund/info.csv')[['symbol','sector']]]).dropna().drop_duplicates('symbol',keep='last').set_index('symbol').sector
L=pd.concat([L.dropna(),x[~x.index.isin(L.dropna().index)]])
cols=[c for c in C.columns if c in L.index];C,O,Hh,V,ON=C[cols],O[cols],Hh[cols],V[cols],ON[cols]
sec=L.reindex(cols)
turn=(C*V).rolling(120,min_periods=60).median();rk=turn.rank(axis=1,ascending=False)
uni=(rk<=1000)&ON
cost=np.where(rk<=100,0.3,np.where(rk<=250,0.5,0.8))
lock=(C>=Hh*0.999)&(C.pct_change()>=0.045)
r1=C.pct_change().where(ON)
idx=C.index;HO=pd.Timestamp('2024-07-01')
res=[]
for Lb in (200,250,300):
    hi=C.shift(1).rolling(Lb,min_periods=int(Lb*0.9)).max()
    brk=(C>hi)&uni&~lock
    fresh=brk&~(brk.shift(1).rolling(20,min_periods=1).max().astype(bool))
    for H in (20,40,60):
        fwd=O.shift(-1);fut=C.shift(-H)
        ret=(fut/fwd-1)*100
        # sector EW same window
        lr=np.log1p(r1.fillna(0));cum=lr.cumsum()
        win=(cum.shift(-H)-cum)  # t -> t+H (approx open t+1 ~ close t)
        rows=[]
        for s,g in sec.groupby(sec):
            cs=list(g.index)
            if len(cs)<8: continue
            ew=np.expm1(win[cs].where(uni[cs]).mean(axis=1))*100
            ev=fresh[cs].stack();ev=ev[ev]
            if not len(ev): continue
            d=ev.index.get_level_values(0);c=ev.index.get_level_values(1)
            rr=ret[cs].stack().reindex(ev.index).values
            ex=rr-ew.reindex(d).values-pd.DataFrame(cost,index=idx,columns=cols)[cs].stack().reindex(ev.index).values
            df=pd.DataFrame({'d':d,'sec':s,'ex':ex}).dropna()
            for nm,z in (('DEV',df[df.d<HO]),('HOLD',df[df.d>=HO])):
                if len(z)<15: continue
                m=z.groupby(z.d.dt.to_period('M')).ex.mean()
                rows.append(dict(L=Lb,H=H,sec=s,part=nm,n=len(z),ex=z.ex.mean(),t=m.mean()/m.std()*np.sqrt(len(m)) if len(m)>2 else np.nan))
        res+=rows
        print('done',Lb,H,flush=True)
D=pd.DataFrame(res).round(2);D.to_csv('r376_grid.csv',index=False)
pv=D.pivot_table(index=['sec','L','H'],columns='part',values=['ex','t'])
pv.columns=[f'{a}_{b}' for a,b in pv.columns];pv=pv.reset_index()
print(pv[pv.sec.str.contains('Metal|Basic',na=False)].to_string())
base=pv[(pv.L==250)&(pv.H==40)].sort_values('t_DEV',ascending=False)
print('\nL250 H40 sab sector:\n',base.to_string())
