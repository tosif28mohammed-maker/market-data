"""r206: r176 AI-0E92B9 weekly box breakout re-test SURVIVORSHIP-FREE on F&O panel (nse_hist fo/, delisted incl., futures close only 2010-26).
Close-based: 8-week box of weekly closes (max/min) <= 15%; weekly close > box max -> entry next day close; stop = box mid (daily close check); target 2R (daily close); max 250d.
risk<=8%. Control: random day same stock same risk%. Cost 0.25%. Also survivors vs non-survivors split."""
import glob,os,numpy as np,pandas as pd
F=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
PX=F.pivot_table(index='date',columns='symbol',values='fut_close',aggfunc='last').sort_index()
PX=PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c],errors='ignore')
r=PX.pct_change(fill_method=None); r=r.where((r.abs()<=0.25)|r.isna(),0.0)
I=(1+r.fillna(0)).cumprod().where(PX.notna())
surv=set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
rng=np.random.default_rng(5); rows=[]
def run(c,i,e,stop,tp):
    for j in range(i+1,min(i+251,len(c))):
        x=c[j]
        if np.isnan(x): return (c[j-1]/e-1)*100-0.25 if not np.isnan(c[j-1]) else np.nan
        if x<=stop: return (x/e-1)*100-0.25
        if x>=tp: return (x/e-1)*100-0.25
    j=min(i+250,len(c)-1); return (c[j]/e-1)*100-0.25 if not np.isnan(c[j]) else np.nan
for s in I.columns:
    d=I[s].dropna()
    if len(d)<300: continue
    wk=d.resample('W-FRI').last().dropna(); hh=wk.rolling(8).max().shift(1); ll=wk.rolling(8).min().shift(1)
    c=d.values; idx=d.index; lastw=-99
    for w in range(9,len(wk)-1):
        if not(hh.iloc[w]/ll.iloc[w]-1<=0.15 and wk.iloc[w]>hh.iloc[w]) or w-lastw<8: continue
        i=idx.searchsorted(wk.index[w]+pd.Timedelta(days=1))
        if i>=len(idx)-1: continue
        e=c[i]; mid=(hh.iloc[w]+ll.iloc[w])/2; risk=e-mid
        if risk<=0 or risk/e>0.08: continue
        lastw=w
        res=run(c,i,e,mid,e+2*risk)
        j=int(rng.integers(60,len(c)-2)); e2=c[j]; rk=risk/e
        ctl=run(c,j,e2,e2*(1-rk),e2*(1+2*rk))
        rows.append(dict(s=s,d=idx[i],res=res,ctl=res if False else ctl,surv=s in surv))
X=pd.DataFrame(rows).dropna(); X['era']=pd.cut(X.d.dt.year,[2009,2015,2020,2027],labels=['2010-15','2016-20','2021-26'])
for lab,Y in (('all surv-free',X),('survivors',X[X.surv]),('non-survivors',X[~X.surv])):
    print(f"{lab:15s} n{len(Y):5d} avg {Y.res.mean():+.2f} hit2R {(Y.res>0).mean()*100:.0f}% | control {Y.ctl.mean():+.2f} ({(Y.ctl>0).mean()*100:.0f}%)")
print(X.groupby('era',observed=True)[['res','ctl']].agg(['count','mean']).round(2).to_string())
X.to_csv('/home/claude/market-data/study/research/r206_box_survfree/r206_signals.csv',index=False)
