"""r196b: GAPFADE long history on u500 daily (2004-2026): gap-up >=2% -> short at OPEN, exit close, stop open*(1+s) via daily high.
(no target, so daily bars are exact for stop-vs-close). Top-5 gaps/day, turnover20 >= Rs 1.5 cr (A/B proxy), cost 0.12%. Survivorship: panel = today's names (bias)."""
import os,sys,numpy as np,pandas as pd
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from ni_common import load
P=load(); o,h,l,a,c,v=P['o'],P['h'],P['l'],P['a'],P['c'],P['v']
pa=a.shift(1); gap=o/pa-1
to=(c*v).rolling(20).mean().shift(1)/1e7
ok=(gap>=0.02)&(gap<0.20)&(to>=1.5)&(h>l)
nif=pd.read_csv('data/NIFTY.csv',parse_dates=['date']).set_index('date'); ng=(nif.open/nif.close.shift(1)-1); noc=nif.close/nif.open-1
rows=[]
G=gap.where(ok)
rk=G.rank(axis=1,ascending=False)
sel=(rk<=5)
st=sel.stack(); st=st[st]
idx=st.index
df=pd.DataFrame({'date':idx.get_level_values(0),'sym':idx.get_level_values(1)})
for k,M in (('gap',gap),('o',o),('h',h),('l',l),('a',a),('to',to)):
    df[k]=M.stack().reindex(idx).values
df['close']=df.a  # adj scale same as o/h/l
df['ng']=ng.reindex(df.date).values; df['noc']=noc.reindex(df.date).values
df['ncand']=ok.sum(axis=1).reindex(df.date).values
COST=0.12
for s in (0.01,0.02,0.03,0.05,None):
    stop=df.o*(1+s) if s else np.inf
    hit=df.h>=stop if s else pd.Series(False,index=df.index)
    ex=np.where(hit,stop if s else 0,df.close)
    df[f'r_{s}']=(df.o-ex)/df.o*100-COST
df['year']=df.date.dt.year
def stats(x):
    w=x[x>0]; L=x[x<=0]
    return pd.Series(dict(n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-L.mean() if len(L) else np.nan,worst=x.min()))
out=[]
for s in (0.01,0.02,0.03,0.05,None):
    col=f'r_{s}'
    for era,(a0,b0) in {'2004-12':('2004','2012'),'2013-20':('2013','2020'),'2021-26':('2021','2026'),'2025-26':('2025','2026')}.items():
        m=(df.year>=int(a0))&(df.year<=int(b0)); r=stats(df.loc[m,col]); r['stop']=str(s); r['era']=era; out.append(r)
O=pd.DataFrame(out).round(2); print(O.to_string(index=False))
d=os.path.dirname(os.path.abspath(__file__)); O.to_csv(os.path.join(d,'r196b_daily.csv'),index=False)
# market filters with 2% stop
df['ngb']=pd.cut(df.ng,[-1,-0.003,0.003,1]); df['candb']=pd.cut(df.ncand,[0,10,30,60,2000])
df['gapb']=pd.cut(df.gap,[0.02,0.03,0.05,0.08,0.2])
df['era']=np.where(df.year>=2021,'2021-26',np.where(df.year>=2013,'2013-20','2004-12'))
for col in ('ngb','candb','gapb'):
    print(df.groupby([col,'era'],observed=True)['r_0.02'].agg(['count','mean']).round(3).unstack().to_string())
print(df.groupby('year')[['r_0.02','r_None']].mean().round(2).T.to_string())
