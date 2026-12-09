"""r219 (P19): Motilal WCS 17-29 lists (Biggest / Fastest 100) -> list publish (Dec of end-year) ke baad entry 1st trading day Jan, EW buy-and-hold 1/3/5 saal.
Price: u500 adj (dividend incl.); na ho to nse_hist F&O futures close; merger -> successor shares ratio se splice; DHFL/Gitanjali/Ruchi Soya wipe-out = -100% (horizon me ho to).
Benchmarks: Nifty (price + 1.3%/yr div), EW of u500 panel (sab liquid survivors jo entry par the).  Missing symbols reported (coverage)."""
import sys,glob,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); A=P['a']; C=P['c']; V=P['v']
F=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
FO=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index()
SUCC={'HDFC':('HDFCBANK',1.68),'INGVYSYABK':('KOTAKBANK',0.725),'MINDTREE':('LTIM',0.73),'SHRIRAMCIT':('SHRIRAMFIN',1.55),'GSKCONS':('HINDUNILVR',4.39),
 'BHARATFIN':('INDUSINDBK',0.639),'CAIRN':('VEDL',1.0),'ABIRLANUVO':('GRASIM',0.70),'ALBK':('INDIANB',0.1155),'GRUH':('BANDHANBNK',0.568),'IDFC':('IDFCFIRSTB',1.55)}
WIPE={'DHFL':'2019-06-01','GITANJALI':'2018-02-20','RUCHISOYA':'2018-01-01'}
def series(s):
    if s in A.columns: x=A[s].dropna()
    elif s in FO.columns: x=FO[s].dropna()
    else: return None
    if s in SUCC:
        t,k=SUCC[s]; y=series(t)
        if y is not None:
            y=y[y.index>x.index[-1]]
            if len(y): 
                # value of 1 old share after merge = k*successor price; scale so continuous at successor's first post-date (approx: use last old price -> k*succ next)
                x=pd.concat([x, y*k*(x.iloc[-1]/(k*y.iloc[0])) if False else y*k])
    return x
nifty=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date').close
L=pd.read_csv('wcs_lists.csv'); M=pd.read_csv('final_map.csv').set_index('name').sym
L['sym']=L.name.map(M)
ret1=A.pct_change(fill_method=None); ret1=ret1.where(ret1.abs()<0.5)
liq=((C*V).rolling(60,min_periods=20).mean()>1e7)
rows=[];det=[]
def tr(x,d0,d1):
    a=x[(x.index>=d0)]; 
    if not len(a): return np.nan
    p0=a.iloc[0]; b=x[x.index<=d1]
    return b.iloc[-1]/p0-1
for (w,lst),g in L.groupby(['wcs','list']):
    end=g.end.iloc[0]; d0=pd.Timestamp(f'{end+1}-01-01')
    syms=g.sym.unique()
    for H in (1,3,5):
        d1=pd.Timestamp(f'{end+1+H}-01-01')
        if d1>pd.Timestamp('2026-12-01'): continue
        r=[];miss=0
        for s in syms:
            x=series(s)
            if x is None or x.index[-1]<d0 or x.index[0]>d0+pd.Timedelta(days=40): miss+=1; continue
            if s in WIPE and pd.Timestamp(WIPE[s])<d1: r.append(-1.0); continue
            v=tr(x,d0,d1)
            if np.isnan(v): miss+=1; continue
            r.append(v)
        r=np.array(r)
        nf=tr(nifty,d0,d1); nf=(1+nf)*(1.013**H)-1
        # EW panel of liquid stocks at entry, buy-hold
        i0=A.index.searchsorted(d0); i1=A.index.searchsorted(d1)-1
        el=liq.iloc[i0-1]; pan=(A.iloc[i1][el]/A.iloc[i0][el]-1).dropna()
        cagr=lambda v:((1+v)**(1/H)-1)*100
        rows.append(dict(wcs=w,list=lst,entry=d0.date(),H=H,n=len(r),miss=miss,ew_ret=round(r.mean()*100,1),median=round(np.median(r)*100,1),
            nifty_tr=round(nf*100,1),panel_ew=round(pan.mean()*100,1),cagr_list=round(cagr(r.mean()),2),cagr_nifty=round(cagr(nf),2),cagr_panel=round(cagr(pan.mean()),2),
            beat_nifty_pct=round((r>nf).mean()*100,1)))
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.to_string(index=False)); R.to_csv('r219_results.csv',index=False)
for lst in ('biggest','fastest'):
    for H in (1,3,5):
        X=R[(R.list==lst)&(R.H==H)]
        print(f"{lst:8s} H{H} cohorts {len(X):2d}: avg CAGR list {X.cagr_list.mean():.2f} | Nifty {X.cagr_nifty.mean():.2f} | panel EW {X.cagr_panel.mean():.2f} | list>Nifty {int((X.cagr_list>X.cagr_nifty).sum())}/{len(X)} | list>panel {int((X.cagr_list>X.cagr_panel).sum())}/{len(X)} | avg beat% {X.beat_nifty_pct.mean():.0f}")
