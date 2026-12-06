# r178 (i83) JUGAAD small test. RULE WRITTEN BEFORE RESULTS (6 Dec 2026):
# Nifty-50 semi-annual changes (effective after last trading day of Mar/Sep; dates from public memory of NSE
# rejigs - small list, to be verified). Measure excess return vs NIFTY: PRE = t-20 -> t0 (announcement is ~t-20..t-25,
# so this is the 'run-up' window), POST = t0 -> t+20. Hypothesis (index-effect literature): ADD up in PRE, reverses in POST;
# DELETE down in PRE, rebounds in POST. Chance check: same stocks, random dates (2000 draws) 20d excess.
# n is tiny (~10 each) -> at best UNCLEAR; no paper rule from this.
import pandas as pd, numpy as np
U='/home/claude/u500/u1000/daily/'
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=[0]); N.columns=['date','open','high','low','close','adj','vol']
N=N.set_index('date').close.sort_index()
EV=[('2020-09-24','DIVISLAB','ADD'),('2020-09-24','SBILIFE','ADD'),('2020-09-24','ZEEL','DEL'),
    ('2021-03-31','TATACONSUM','ADD'),('2021-03-31','GAIL','DEL'),
    ('2022-03-30','APOLLOHOSP','ADD'),('2022-03-30','IOC','DEL'),
    ('2022-09-29','ADANIENT','ADD'),('2022-09-29','SHREECEM','DEL'),
    ('2024-03-27','SHRIRAMFIN','ADD'),('2024-03-27','UPL','DEL'),
    ('2024-09-27','TRENT','ADD'),('2024-09-27','BEL','ADD'),('2024-09-27','DIVISLAB','DEL'),
    ('2025-03-27','ETERNAL','ADD'),('2025-03-27','JIOFIN','ADD'),('2025-03-27','BRITANNIA','DEL'),('2025-03-27','BPCL','DEL'),
    ('2025-09-29','MAXHEALTH','ADD'),('2025-09-29','INDIGO','ADD'),('2025-09-29','HEROMOTOCO','DEL'),('2025-09-29','INDUSINDBK','DEL')]
def px(s):
    z=pd.read_csv(U+s+'.csv.gz',parse_dates=['date']).set_index('date').sort_index()
    p=z.adj.where(z.adj>0,z.close); return p
rows=[]; rng=np.random.default_rng(1); rnd={'PRE':[], 'POST':[]}
for d,s,t in EV:
    p=px(s); idx=p.index; t0=idx[idx<=pd.Timestamp(d)][-1]; i=idx.get_loc(t0)
    if i<20 or i+20>=len(idx): continue
    def ex(a,b): 
        da,db=idx[a],idx[b]; return (p.iloc[b]/p.iloc[a]-1 - (N.asof(db)/N.asof(da)-1))*100
    rows.append(dict(date=d,sym=s,type=t,PRE=ex(i-20,i),POST=ex(i,i+20),POST5=ex(i,i+5)))
    pp=p[p.index>='2010-01-01']; ii=np.arange(len(p)-len(pp)+21,len(p)-21)
    for k in rng.choice(ii,200): rnd['PRE'].append(ex(k-20,k))
R=pd.DataFrame(rows); print(R.round(2).to_string())
for t,x in R.groupby('type'):
    print(t,'n',len(x),'PRE mean %.2f med %.2f up%% %.0f | POST mean %.2f med %.2f up%% %.0f | POST5 %.2f'%(x.PRE.mean(),x.PRE.median(),(x.PRE>0).mean()*100,x.POST.mean(),x.POST.median(),(x.POST>0).mean()*100,x.POST5.mean()))
    for w in ['PRE','POST']:
        r=np.array(rnd['PRE']); sims=[rng.choice(r,len(x)).mean() for _ in range(5000)]
        print('   chance p(|random mean|>=|%s|)'%w, round(float(np.mean(np.abs(np.array(sims))>=abs(x[w].mean()))),3))
    for era,m in [('2020-22',x.date<'2023'),('2024-25',x.date>='2023')]:
        print('   ',era,'n',m.sum(),'PRE %.2f POST %.2f'%(x[m].PRE.mean(),x[m].POST.mean()))
R.to_csv('/home/claude/market-data/study/research/r178_index_rejig/r178_events.csv',index=False)
