# r173 (loss review 4 Dec: KSHINTL gap 13.2% on Rs1,850cr order, PARAS gap 6.7% on Airbus drone pact -> both GAPFADE stops).
# RULE WRITTEN BEFORE RESULTS (5 Dec 2026):
# Q: INTRA_GAPFADE short is worse when the gap is STOCK-SPECIFIC ("own news": order/contract/deal) than when the
#    whole sector/market gaps together? And is gap >=10% worse?
# Data A (3 yrs): r125 h1_trades.csv (37k liq A/B gaps >=2%, Nov23-Nov26; proxy p1 = short 9:15 open stop +2%,
#    p2 = short 10:15 close stop 1st-bar high+0.5%; both after 0.12% cost).
#   Peer gap = median open/prevclose gap of OTHER stocks in same industry (u1000 list1000, Nifty500 industries,
#   >=4 peers that day). OWN = peer median <0.5%; MIX 0.5-1.5; SECTOR >=1.5.
#   Day breadth = number of A/B stocks gapping >=2% that day (terciles).
#   Size buckets: 2-5, 5-10, >=10.
# Judge: mean, win%, avgW/avgL per bucket; halves (Nov23-May25 / May25-Nov26); permutation p OWN vs SECTOR;
#   TOP5-per-day (largest gap) subset too. Scenarios: Nifty gap / 200DMA / own r20.
# Paper change only if OWN is worse in BOTH proxies AND both halves AND p<0.05 (d06 guardrail); else checklist note only.
# Data B (live, direct news): paper/journal.csv INTRA_GAPFADE 3 Nov-4 Dec 2026 + data/news/sorted_*.csv:
#   'news' = symbol (or company first word) appears in a positive 'fact' headline dated d-1/d (title text match).
import glob, os, numpy as np, pandas as pd
R0='/home/claude/market-data'; U='/home/claude/u500/u1000/'
OUT=os.path.dirname(os.path.abspath(__file__))
L=pd.read_csv(U+'list1000.csv'); L=L[L.industry.notna()]
ind=dict(zip(L.symbol,L.industry))
g=[]
for s in L.symbol:
    f=U+'daily/'+s+'.csv.gz'
    if not os.path.exists(f): continue
    z=pd.read_csv(f,parse_dates=['date']); z=z[z.date>='2023-10-01']
    z['gap']=(z.open/z.close.shift(1)-1)*100
    z=z[z.gap.abs()<40]; z['sym']=s; z['ind']=ind[s]
    g.append(z[['date','sym','ind','gap']])
G=pd.concat(g).dropna()
# peer median excluding self: use sum/count trick via sorted list -> simple loop per (date,ind)
peer={}
for (d,i),x in G.groupby(['date','ind']):
    if len(x)<5: continue
    v=x.set_index('sym').gap
    for s in v.index:
        peer[(d,s)]=float(v.drop(s).median())
T=pd.read_csv(R0+'/study/research/r125_gap_bucket/h1_trades.csv',parse_dates=['day'])
T['peer']=[peer.get((d,s),np.nan) for d,s in zip(T.day,T.sym)]
N=pd.read_csv(R0+'/data/NIFTY.csv',parse_dates=[0]); N.columns=['date','open','high','low','close','adj','vol']
N=N.set_index('date').sort_index(); N['ngap']=(N.open/N.close.shift(1)-1)*100
N['a200']=N.close.shift(1)>N.close.rolling(200).mean().shift(1)
T['ngap']=T.day.map(N.ngap); T['a200']=T.day.map(N.a200)
T['breadth']=T.groupby('day').sym.transform('count')
T['bt']=pd.qcut(T.breadth,3,labels=['few','mid','many'])
T['pb']=pd.cut(T.peer,[-99,0.5,1.5,99],right=False,labels=['OWN','MIX','SECTOR'])
T['sz']=pd.cut(T.gap,[2,5,10,999],right=False,labels=['2-5','5-10','10+'])
T['half']=np.where(T.day<'2025-05-15','H1','H2')
T['rk']=T.groupby('day').gap.rank(ascending=False,method='first'); T['top5']=T.rk<=5
def s(v):
    w=v[v>0]; l=v[v<=0]
    return f"n{len(v):5d} mean{v.mean():+.3f} win{len(w)/max(len(v),1)*100:4.1f}% W{w.mean():+.2f} L{l.mean():+.2f}"
def perm(a,b,k=4000):
    rng=np.random.default_rng(5); v=np.r_[a,b]; m=np.r_[np.ones(len(a),bool),np.zeros(len(b),bool)]
    real=a.mean()-b.mean(); sims=np.array([v[p].mean()-v[~p].mean() for p in (rng.permutation(m) for _ in range(k))])
    return round(real,3), round(float(np.mean(np.abs(sims)>=abs(real))),4)
out=[]
P=lambda *x: out.append(' '.join(str(y) for y in x))
P('trades',len(T),'with peer',T.peer.notna().sum(), 'days',T.day.nunique())
for sel,TT in [('ALL',T),('TOP5',T[T.top5])]:
  for pc in ['p1','p2']:
    P(f'\n##### {sel} proxy {pc}')
    P(' by peer bucket (industry known)')
    for b,x in TT.groupby('pb',observed=True): P('  ',b,s(x[pc]),'| H1',round(x[x.half=="H1"][pc].mean(),3),'H2',round(x[x.half=="H2"][pc].mean(),3))
    o=TT[TT.pb=='OWN'][pc].values; se=TT[TT.pb=='SECTOR'][pc].values
    if len(o)>20 and len(se)>20: P('   perm OWN-SECTOR',perm(o,se))
    o=TT[TT.pb=='OWN'][pc].values; rest=TT[TT.pb.isin(['MIX','SECTOR'])][pc].values
    if len(o)>20: P('   perm OWN-(MIX+SECTOR)',perm(o,rest))
    P(' by day breadth')
    for b,x in TT.groupby('bt',observed=True): P('  ',b,f"(breadth {int(x.breadth.min())}-{int(x.breadth.max())})",s(x[pc]),'| H1',round(x[x.half=="H1"][pc].mean(),3),'H2',round(x[x.half=="H2"][pc].mean(),3))
    P(' by size')
    for b,x in TT.groupby('sz',observed=True): P('  ',b,s(x[pc]),'| H1',round(x[x.half=="H1"][pc].mean(),3),'H2',round(x[x.half=="H2"][pc].mean(),3))
    P(' OWN x size')
    for (b,z),x in TT[TT.pb=='OWN'].groupby(['sz','bt'],observed=True): 
        if len(x)>=15: P('  ',b,z,s(x[pc]))
    P(' OWN scenarios: Nifty gap / a200')
    x=TT[TT.pb=='OWN']
    for nm,m in [('Ngap<=-0.3',x.ngap<=-0.3),('Ngap flat',x.ngap.abs()<0.3),('Ngap>=0.3',x.ngap>=0.3),('N>200',x.a200==True),('N<200',x.a200==False),('r20>20',x.r20>20),('r20<0',x.r20<0)]:
        if m.sum()>=15: P('  ',nm,s(x[m][pc]))
open(OUT+'/r173_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
T.to_csv(OUT+'/trades_tagged.csv.gz',index=False)
