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

"""r219b: list ke andar split -- sasta P/E aadha vs mehenga, high RoE vs low, tez price CAGR vs dheema (median per cohort); 3y/5y return vs Nifty TR."""
def tr(x,d0,d1):
    a=x[(x.index>=d0)]
    if not len(a): return np.nan
    b=x[x.index<=d1]; return b.iloc[-1]/a.iloc[0]-1
Q=pd.read_csv('wcs_pe.csv'); Q['sym']=Q.name.map(M)
out=[]
for w,g in Q.groupby('wcs'):
    end=g.end.iloc[0]; d0=pd.Timestamp(f'{end+1}-01-01')
    for H in (3,5):
        d1=pd.Timestamp(f'{end+1+H}-01-01')
        if d1>pd.Timestamp('2026-12-01'): continue
        nf=(1+tr(nifty,d0,d1))*(1.013**H)-1
        rr={}
        for _,z in g.iterrows():
            x=series(z.sym)
            if x is None or x.index[-1]<d0 or x.index[0]>d0+pd.Timedelta(days=40): continue
            rr[z.sym]=-1.0 if (z.sym in WIPE and pd.Timestamp(WIPE[z.sym])<d1) else tr(x,d0,d1)
        g2=g.assign(r=g.sym.map(rr)).dropna(subset=['r'])
        for col,lab in (('pe_end','PE'),('roe_end','RoE'),('price_cagr','pastCAGR')):
            h=g2.dropna(subset=[col]); med=h[col].median()
            lo=h[h[col]<=med].r.mean(); hi=h[h[col]>med].r.mean()
            c=lambda v:((1+v)**(1/H)-1)*100
            out.append(dict(wcs=w,entry=end+1,H=H,factor=lab,low_cagr=round(c(lo),2),high_cagr=round(c(hi),2),nifty=round(c(nf),2)))
R=pd.DataFrame(out); R['low_minus_high']=R.low_cagr-R.high_cagr
pd.set_option('display.width',200); print(R.to_string(index=False)); R.to_csv('r219b_split.csv',index=False)
print(R.groupby(['factor','H']).agg(low=('low_cagr','mean'),high=('high_cagr','mean'),nifty=('nifty','mean'),low_wins=('low_minus_high',lambda s:f"{(s>0).sum()}/{len(s)}")).round(2))
