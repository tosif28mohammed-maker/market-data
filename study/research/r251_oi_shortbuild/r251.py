"""r251: Selden SEL-18 'short interest is largest at low prices' -> F&O stock futures short build-up near lows = cushion (bullish fwd).
Data: nse_hist fo/ (fut_close, total fut OI per symbol 2010-Nov 2026; point-in-time F&O list = survivorship-free).
Events (thinned 20d): A short build-up: 20d price <=-10% & 20d OI >= +30%; B long unwinding placebo: 20d price <=-10% & OI <=0;
C OI at 120d high while price 20d <0; fwd 20/60d excess vs EW F&O same dates (fut_close, ~roll noise)."""
import glob,numpy as np,pandas as pd
D=pd.concat([pd.read_csv(f,parse_dates=['date']) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))])
p=D.pivot_table(index='date',columns='symbol',values='fut_close'); oi=D.pivot_table(index='date',columns='symbol',values='fut_oi')
r1=p.pct_change(fill_method=None).where(lambda x:x.abs()<0.25)  # roll/corp-action guard
lp=np.log1p(r1.fillna(0)).cumsum(); mk=r1.mean(axis=1); lm=np.log1p(mk.fillna(0)).cumsum()
p20=np.expm1(lp-lp.shift(20)); o20=oi/oi.shift(20)-1
ok=p.notna()&p.shift(20).notna()&oi.shift(20).gt(0)
A=ok&(p20<=-0.10)&(o20>=0.30); B=ok&(p20<=-0.10)&(o20<=0); C=ok&(oi>=oi.rolling(120).max())&(p20<0)
def thin(ev,gap=20):
    arr=ev.values.copy()
    for j in range(arr.shape[1]):
        last=-999
        for i in np.flatnonzero(arr[:,j]):
            if i-last<gap: arr[i,j]=False
            else: last=i
    return pd.DataFrame(arr,index=ev.index,columns=ev.columns)
alive=p.notna()
for h in (20,60):
    fr=np.expm1(lp.shift(-h)-lp)*100; fm=np.expm1(lm.shift(-h)-lm)*100; ex=fr.sub(fm,axis=0).where(p.shift(-h).notna())
    for nm,ev in (('A short build-up',A),('B long unwind (placebo)',B),('C OI 120d high & price down',C),('all F&O',ok)):
        e=thin(ev) if nm!='all F&O' else ok
        x=ex.where(e)
        for era,a0,b0 in (('ALL','2010','2026'),('2010-15','2010','2015'),('2016-20','2016','2020'),('2021-26','2021','2026')):
            xx=x.loc[a0:b0]; v=xx.stack().dropna(); bd=xx.mean(axis=1).dropna()
            if len(v)<20: continue
            t=bd.mean()/bd.std()*np.sqrt(len(bd))
            print(f"h{h} {nm:30s} {era:8s} n{len(v):6d} excess {v.mean():+.2f} win {(v>0).mean()*100:.0f}% t {t:+.2f}")
