"""r534 (30 Dec 2026 raat, Budhvaar deep) — i427 AVOID kharch-audit: r336 insider BIKRI (AVOID dawe) ev_lib me cost 0.5 ke saath gine gaye the (r406 sabak: AVOID ke liye cost=0).
Wahi ghatna, cost=0 aur 0.5 dono; verdict badla ya nahi. Koi naya niyam nahi."""
import sys;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
p=P();H=(20,60,120,250)
i=pd.read_csv('/home/claude/survfree/adj/insider_trades.csv.gz',low_memory=False,usecols=['EVENT_DATE','SYMBOL','PERSON_GROUP','CLASS','SIDE','VALUE_CLEAN','VALUE_FLAG']);i=i[(i.CLASS=='MARKET')&(i.VALUE_FLAG!='unverified')];i['d']=pd.to_datetime(i.EVENT_DATE)
def cool(z):
    o=[];last={}
    for s,d in z.sort_values('d')[['SYMBOL','d']].itertuples(index=False):
        if s not in last or (d-last[s]).days>60: o.append((s,d));last[s]=d
    return o
def agg(g,side,mn): z=i[i.PERSON_GROUP.isin(g)&(i.SIDE==side)].groupby(['SYMBOL','d']).VALUE_CLEAN.sum().reset_index();return z[z.VALUE_CLEAN>=mn]
pb=agg(['PROMOTER'],1,1e6);pb['n30']=[0]*len(pb)
pb=pb.sort_values(['SYMBOL','d']);g=pb.groupby('SYMBOL').d;pb['n30']=(g.diff(2).dt.days<=30)
I={'promoter buy >=1cr':agg(['PROMOTER'],1,1e7),'promoter buy >=5cr':agg(['PROMOTER'],1,5e7),'promoter buy 3 din/30':pb[pb.n30],'dir+KMP buy >=25L':agg(['DIRECTOR','KMP'],1,2.5e6),'dir+KMP sell >=5cr':agg(['DIRECTOR','KMP'],-1,5e7),'dir+KMP sell >=1cr':agg(['DIRECTOR','KMP'],-1,1e7),'promoter sell >=5cr':agg(['PROMOTER'],-1,5e7)}
for k,z in I.items():
    if 'sell' not in k: continue
    e=cool(z)
    for cst in (0.5,0.):
        p.ev(e,H,lab=f'{k} cost{cst}',cost=cst)
        for a in (('2016','2020-04'),('2020-04','2024-07')): p.ev(e,(60,),lab=f'  {k} cost{cst} {a[0]}-',per=a,cost=cst)
