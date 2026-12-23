"""r396 (23 Dec 2026 deep, i330): Defence PSU budget-din girte hain? Phir budget-din close par kharid -> 5/20 satra waapsi ya aur girawat?
Tokri (us din trade hue): HAL BEL BEML BDL MAZDOCK COCHINSHIP GRSE MIDHANI. Benchmark top-500 turnover EW (aur Nifty). Budget soochi data/events_friend/budget.csv (interim bhi, alag).
PEHLE LIKHA: dip-kharid PASS = d0 close -> +20 satra tokri-EW farq >= +2 aur >=70% budget +, t>=2. Agle saal (1 Feb 2027) ke liye sirf jaankari bhi."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study/champion');import surv_panel as SP
R,TV,ON=SP.load();R=R.clip(-.5,1);T=TV.where(ON).rolling(126,min_periods=60).median()
B=['HAL','BEL','BEML','BDL','MAZDOCK','COCHINSHIP','GRSE','MIDHANI']
bud=pd.read_csv('/home/claude/market-data/data/events_friend/budget.csv',parse_dates=['date'])
nf=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
D=R.index;rows=[]
for _,x in bud.iterrows():
    if x.date not in D: print('panel me din nahi',x.date.date());continue
    i=D.get_loc(x.date);b=[s for s in B if s in R and ON.iat[i,R.columns.get_loc(s)]]
    if len(b)<2: continue
    u=T.iloc[i-1].dropna().nlargest(500).index
    def cum(cols,a,z): return ((1+R.iloc[a+1:z+1][cols].fillna(0)).prod()-1).mean()*100
    o=dict(d=x.date.date(),type=x.type,n=len(b),pre5=cum(b,i-6,i-1)-cum(u,i-6,i-1),d0=cum(b,i-1,i)-cum(u,i-1,i))
    for h in (5,20,60):
        if i+h<len(D): o[f'x{h}']=cum(b,i,i+h)-cum(u,i,i+h)
    rows.append(o)
z=pd.DataFrame(rows);print(z.round(2).to_string())
for lab,q in (('sab',z),('full',z[z.type=='full']),('2017+ (Feb-1 daur)',z[pd.to_datetime(z.d)>='2017-01-01'])):
    print(f"\n{lab}: n{len(q)} | d0 {q.d0.mean():+.2f} (neeche {(q.d0<0).mean()*100:.0f}%) | pre5 {q.pre5.mean():+.2f}",end='')
    for h in (5,20,60):
        c=q[f'x{h}'].dropna();print(f" | x{h} {c.mean():+.2f} med {c.median():+.2f} +{(c>0).mean()*100:.0f}% t {c.mean()/c.std()*len(c)**.5:+.1f}",end='')
print()
z.to_csv('r396_table.csv',index=False)
