# r170 (4 Dec 2026): RBI hawkish SURPRISE (bigger/earlier hike than consensus) -> rate-sensitive sectors
# Trigger: 4 Dec 2026 RBI hiked 50bp to 6.00% vs ~80-90% polls expecting 25bp (Forbes India / Upstox liveblogs).
# RULE (written before results):
#  reaction day d0 = first NSE session after the announcement (evening/off-cycle -> next day).
#  groups (u1000, today's list, liquidity D removed): PSU banks, private banks, NBFC/HFC, Realty, Auto, Consumer Durables, IT (control)
#  measure: group EW return minus EW of all u1000 stocks ("excess"); d0 (close d0-1 -> d0), then f1/f5/f20 from d0 close (tradable)
#  scenarios: SURPRISE hikes (list from memory/press coverage, verify) vs EXPECTED hikes; inside surprises: d0 reaction strong vs mild,
#             Nifty above/below 200DMA.  chance: 5000 bootstrap draws of same-size random days (2004-2026).
#  stock level: each Realty / NBFC stock after SURPRISE, f20 excess >0 share.  caveat: survivorship (today's list), consensus from memory.
import pandas as pd, numpy as np, glob, os, json
U='/home/claude/u500/u1000/daily'; OUT=os.path.dirname(os.path.abspath(__file__))
lst=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol')
liq=pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.str[0]
A={}
for f in glob.glob(U+'/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if liq.get(s,'A')=='D': continue
    d=pd.read_csv(f,usecols=['date','close','adj'],index_col='date',parse_dates=True)
    d=d[~d.index.duplicated()]; d=d[d.index>='2003-06-01']
    if len(d)<300: continue
    A[s]=d.adj.where(d.adj>0)
A=pd.DataFrame(A).sort_index(); R=A.pct_change(fill_method=None); R=R.where(R.abs()<0.4)
EW=R.mean(axis=1)
name=lst.company.fillna('').str.lower(); ind=lst.industry.fillna('')
PSU=['SBIN','BANKBARODA','PNB','CANBK','UNIONBANK','BANKINDIA','INDIANB','CENTRALBK','IOB','UCOBANK','MAHABANK','PSB','J&KBANK']
bank=[s for s in lst.index if 'bank' in name[s] and ind[s]=='Financial Services']
psu=[s for s in bank if s in PSU]; pvt=[s for s in bank if s not in PSU]
nb=[s for s in lst.index if ind[s]=='Financial Services' and s not in bank and any(k in name[s] for k in ['financ','housing','capital','credit','fincorp','leasing'])
    and not any(k in name[s] for k in ['insurance','life','exchange','asset','amc','depository','securities','broking'])]
G={'PSU_bank':psu,'Pvt_bank':pvt,'NBFC_HFC':nb,'Realty':list(lst.index[ind=='Realty']),
   'Auto':list(lst.index[ind=='Automobile and Auto Components']),'Durables':list(lst.index[ind=='Consumer Durables']),
   'IT_control':list(lst.index[ind=='Information Technology'])}
X={};N={}
for g,m in G.items():
    m=[s for s in m if s in R.columns]; G[g]=m
    X[g]=(R[m].mean(axis=1)-EW).where(R[m].notna().sum(axis=1)>=3); N[g]=len(m)
X=pd.DataFrame(X)
nifty=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',index_col='date',parse_dates=True).close
nifty=nifty[~nifty.index.duplicated()].sort_index().reindex(A.index).ffill()
SUR=['2007-04-02','2008-06-12','2008-06-25','2008-07-29','2010-03-22','2010-07-05','2011-05-03','2011-07-26','2013-07-16',
     '2013-09-20','2014-01-28','2018-06-06','2022-05-04','2022-08-05']
EXP=['2010-04-20','2010-07-27','2010-09-16','2010-11-02','2011-01-25','2011-03-17','2011-06-16','2011-09-16','2011-10-25',
     '2013-10-29','2018-08-01','2022-06-08','2022-09-30','2022-12-07','2023-02-08','2026-10-07']
def snap(ds):
    out=[]
    for d in ds:
        d=pd.Timestamp(d); i=A.index.searchsorted(d); out.append(A.index[i])
    return pd.DatetimeIndex(out)
SUR=snap(SUR); EXP=snap(EXP)
def fwd(x,k): return (1+x.fillna(0)).rolling(k).apply(np.prod,raw=True).shift(-k)-1
F={0:X,1:fwd(X,1),5:fwd(X,5),20:fwd(X,20)}
Fn={0:nifty.pct_change(),1:nifty.pct_change().shift(-1),5:nifty.shift(-5)/nifty-1,20:nifty.shift(-20)/nifty-1}
okd=X.index[(X.index>='2004-01-01')&(X.index<='2026-10-28')]
rng=np.random.default_rng(11); res={}
def stat(ev,g,k,F=F):
    s=F[k][g] if g!='NIFTY' else Fn[k]
    v=s.reindex(ev).dropna(); base=s.reindex(okd).dropna().values
    if len(v)<3: return None
    bs=np.array([rng.choice(base,len(v)).mean() for _ in range(5000)])
    p=(bs<=v.mean()).mean()
    return dict(n=len(v),m=round(v.mean()*100,2),hit=round((v>0).mean()*100),p_low=round(p,3),base=round(base.mean()*100,2))
for lab,ev in (('SURPRISE',SUR),('EXPECTED',EXP)):
    res[lab]={g:{f'd{k}':stat(ev,g,k) for k in (0,1,5,20)} for g in list(G)+['NIFTY']}
# era split for surprises
res['SUR_eras']={g:{e:round(F[20][g].reindex(SUR[(SUR.year>=a)&(SUR.year<=b)]).mean()*100,2) for e,(a,b) in {'2007-11':(2007,2011),'2013-22':(2013,2022)}.items()} for g in G}
# scenario: d0 reaction of rate-sensitive basket (Realty+NBFC+PSU avg) strong (<=-1.5%) vs mild
RS=(X['Realty']+X['NBFC_HFC']+X['PSU_bank'])/3
d0=RS.reindex(SUR); strong=SUR[(d0<=-0.015).values]; mild=SUR[(d0>-0.015).values]
res['scen_d0']={'strong_dates':[str(d.date()) for d in strong],'mild_dates':[str(d.date()) for d in mild]}
for lab,ev in (('strong',strong),('mild',mild)):
    res['scen_d0'][lab]={g:(round(F[20][g].reindex(ev).mean()*100,2), round(F[5][g].reindex(ev).mean()*100,2)) for g in G}
dma=nifty/nifty.rolling(200).mean()-1
up=SUR[(dma.reindex(SUR)>0).values]; dn=SUR[(dma.reindex(SUR)<=0).values]
res['scen_200dma']={lab:{g:round(F[20][g].reindex(ev).mean()*100,2) for g in G} | {'n':len(ev)} for lab,ev in (('above',up),('below',dn))}
# per-event table
rows=[]
for d in SUR.append(EXP):
    r=dict(date=str(d.date()),type='SUR' if d in SUR else 'EXP',nifty_d0=round(Fn[0][d]*100,2),nifty_f20=round(Fn[20][d]*100,2) if pd.notna(Fn[20][d]) else None,dma200=round(dma[d]*100,1))
    for g in G: r[g+'_d0']=round(X[g][d]*100,2) if pd.notna(X[g][d]) else None; r[g+'_f20']=round(F[20][g][d]*100,2) if pd.notna(F[20][g][d]) else None
    rows.append(r)
pd.DataFrame(rows).to_csv(f'{OUT}/events.csv',index=False)
# stock level after surprise: realty + NBFC, 20d excess
st=[]
for g in ('Realty','NBFC_HFC','PSU_bank','Pvt_bank'):
    for s in G[g]:
        for d in SUR:
            i=A.index.get_loc(d)
            if i+20>=len(A) or pd.isna(A[s].iloc[i]) or pd.isna(A[s].iloc[i+20]): continue
            ex=(A[s].iloc[i+20]/A[s].iloc[i]-1)-((1+EW.iloc[i+1:i+21].fillna(0)).prod()-1)
            st.append(dict(group=g,sym=s,date=str(d.date()),x20=ex))
st=pd.DataFrame(st); res['stock_level']={g:dict(n=int(len(v)),mean=round(v.x20.mean()*100,2),median=round(v.x20.median()*100,2),pos=round((v.x20>0).mean()*100)) for g,v in st.groupby('group')}
res['group_sizes']=N
json.dump(res,open(f'{OUT}/summary.json','w'),indent=1,default=str)
print(json.dumps(res,indent=0,default=str))
