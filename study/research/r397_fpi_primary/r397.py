"""r397 (23 Dec 2026 deep, i423): mahine ka FPI equity 'Primary market & others' paisa bada (IPO/QIP supply) -> agle mahine mid/small bazaar kamzor?
Data NSDL daily (survfree fpi_daily_nsdl 2016-01..2026-10). Mahina jod: PRI = Equity primary net, EXC = Equity stock-exchange net.
Signal (PIT): PRI ka expanding percentile (pichhle sab mahine, min 24) >= 2/3 = 'bhaari supply'. Aur roop: PRI share = PRI/(PRI+max(EXC,0)) >= 0.5.
Natija agle mahina: EW rank 101-500 aur 501-1000 (126d turnover) minus Nifty; aur EW 101-1000 absolute.
PEHLE LIKHA: AVOID PASS = bhaari-supply mahine ke baad small(501-1000) - Nifty farq (vs baaki mahine) <= -1%/mah aur t<=-2, DEV (signal mahina < 2024-06). Warna बेकार/analysis."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as SP
f=pd.read_csv('/home/claude/survfree/adj/fpi_daily_nsdl.csv.gz',parse_dates=['DATE']);f=f[f.ASSET.str.contains('Equity',case=False)]
f['m']=f.DATE.dt.to_period('M');pv=f.pivot_table(index='m',columns='ROUTE',values='NET_INR_CR',aggfunc='sum')
print(pv.columns.tolist())
PRI=pv[[c for c in pv if c.lower().startswith('primary')][0]];EXC=pv[[c for c in pv if c.lower().startswith('stock')][0]]
R,TV,ON=SP.load();R=R.clip(-.5,1);T=TV.where(ON).rolling(126,min_periods=60).median()
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
D=R.index;me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month];rows=[]
for a,b in zip(me[:-1],me[1:]):
    m=D[a].to_period('M')
    if m not in PRI.index: continue
    k=T.iloc[a].dropna().rank(ascending=False);g=lambda lo,hi:((1+R.iloc[a+1:b+1][k.index[(k>lo)&(k<=hi)]].fillna(0)).prod()-1).mean()*100
    n=(nf.asof(D[b])/nf.asof(D[a])-1)*100;rows.append(dict(m=m,pri=PRI[m],exc=EXC[m],mid=g(100,500)-n,small=g(500,1000)-n,ew=g(100,1000),nifty=n))
z=pd.DataFrame(rows).set_index('m')
z['pct']=[ (z.pri.iloc[:i]<z.pri.iloc[i]).mean() if i>=24 else np.nan for i in range(len(z))]
z['share']=z.pri/(z.pri+z.exc.clip(lower=0))
z['S1']=z.pct>=2/3;z['S2']=(z.share>=.5)&(z.pri>0)
def rep(q,lab):
    for sig in ('S1','S2'):
        y=q.dropna(subset=['pct']);a=y[y[sig]];b=y[~y[sig]]
        for c in ('small','mid','ew','nifty'):
            d=a[c].mean()-b[c].mean();se=(a[c].var()/len(a)+b[c].var()/len(b))**.5
            print(f"{lab:5s} {sig} n {len(a)}/{len(b)} {c:5s}: signal {a[c].mean():+.2f} baaki {b[c].mean():+.2f} farq {d:+.2f} t {d/se:+.1f} | signal-mahine neeche {(a[c]<0).mean()*100:.0f}%")
rep(z[z.index<pd.Period('2024-06','M')],'DEV');rep(z[z.index>=pd.Period('2024-06','M')],'HOLD')
print(z.tail(8).round(2).to_string());z.to_csv('r397_months.csv')
