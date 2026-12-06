# r177 (i220, side idea from r173). RULE WRITTEN BEFORE RESULTS (6 Dec 2026):
# Q: In INTRA_GAPFADE (short the biggest 2%+ gap-ups of liquidity A/B, TOP5 per day), are BIG names
#    (Nifty500 member per list1000; also F&O flag from gap_universe; also turnover rank) worse to fade than small ones?
# Data A: r173 trades_tagged (r125 proxy, Nov23-Nov26; p1 = short 9:15 open stop +2%; p2 = short 10:15 close,
#    stop 1st-hour high+0.5%; 0.12% cost). Data B: paper/journal.csv INTRA_GAPFADE (actual engine on 5-min data,
#    Aug-Dec 2026, replay+live).
# Judge: TOP5 mean/win/avgW/avgL, halves H1/H2, permutation p BIG vs SMALL; scenarios (Nifty gap, day breadth,
#    gap size, own 20d trend); 'replacement' sim: skip BIG names, take the next-largest SMALL gaps to keep 5/day.
# Paper change only if BIG worse in BOTH proxies AND both halves AND journal agrees AND p<0.05 (d06 guardrail).
# Caveat: Nifty500/F&O flags are TODAY's lists (look-ahead/survivorship); turnover rank also today's.
import numpy as np, pandas as pd, os
R0='/home/claude/market-data'; OUT=os.path.dirname(os.path.abspath(__file__))
L=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol')
GU=pd.read_csv(R0+'/paper/gap_universe.csv').set_index('symbol')
T=pd.read_csv(R0+'/study/research/r173_newsgap_fade/trades_tagged.csv.gz',parse_dates=['day'])
T['n500']=T.sym.map(L.nifty500).fillna(False).astype(bool)
T['fo']=T.sym.map(GU.fo).fillna(0).astype(int)==1
T['big']=T.n500
out=[]; P=lambda *x: out.append(' '.join(str(y) for y in x))
def s(v):
    v=np.asarray(v,float); v=v[~np.isnan(v)]; w=v[v>0]; l=v[v<=0]
    if not len(v): return 'n0'
    return f"n{len(v):5d} mean{v.mean():+.3f} win{len(w)/len(v)*100:4.1f}% W{w.mean() if len(w) else 0:+.2f} L{l.mean() if len(l) else 0:+.2f}"
def perm(a,b,k=5000):
    a=a[~np.isnan(a)]; b=b[~np.isnan(b)]
    rng=np.random.default_rng(7); v=np.r_[a,b]; m=np.r_[np.ones(len(a),bool),np.zeros(len(b),bool)]
    real=a.mean()-b.mean(); sims=np.array([v[p].mean()-v[~p].mean() for p in (rng.permutation(m) for _ in range(k))])
    return round(real,3), round(float(np.mean(np.abs(sims)>=abs(real))),4)
TOP=T[T.top5]
P('Data A: trades',len(T),'TOP5',len(TOP),'big share in TOP5',round(TOP.big.mean()*100,1),'% ; fo share',round(TOP.fo.mean()*100,1))
for pc in ['p1','p2']:
  for flag in ['n500','fo']:
    P(f'\n## TOP5 {pc} split by {flag}')
    for b,x in TOP.groupby(flag): P('  ',flag,b,s(x[pc]),'| H1',round(x[x.half=="H1"][pc].mean(),3),'H2',round(x[x.half=="H2"][pc].mean(),3))
    P('   perm BIG-SMALL',perm(TOP[TOP[flag]][pc].values,TOP[~TOP[flag]][pc].values))
  P(f'## ALL trades {pc} by n500')
  for b,x in T.groupby('n500'): P('  ',b,s(x[pc]),'| H1',round(x[x.half=="H1"][pc].mean(),3),'H2',round(x[x.half=="H2"][pc].mean(),3))
  P('   perm',perm(T[T.n500][pc].values,T[~T.n500][pc].values))
# scenarios inside TOP5 p2
P('\n## Scenarios TOP5 p2: BIG vs SMALL')
for nm,m in [('Ngap<=-0.3',TOP.ngap<=-0.3),('Ngap flat',TOP.ngap.abs()<0.3),('Ngap>=0.3',TOP.ngap>=0.3),
             ('N>200',TOP.a200==True),('N<200',TOP.a200==False),('breadth few',TOP.bt=='few'),('breadth mid',TOP.bt=='mid'),('breadth many',TOP.bt=='many'),
             ('gap 2-5',TOP.sz=='2-5'),('gap 5-10',TOP.sz=='5-10'),('gap 10+',TOP.sz=='10+'),('r20>10',TOP.r20>10),('r20<0',TOP.r20<0),
             ('peer OWN',TOP.pb=='OWN'),('peer MIX/SECTOR',TOP.pb.isin(['MIX','SECTOR']))]:
    x=TOP[m]; P(f'  {nm:15s} BIG',s(x[x.big].p2),' || SMALL',s(x[~x.big].p2))
# replacement sim
P('\n## Replacement sim: per day take 5 largest gaps among SMALL only vs current TOP5')
T['rk_s']=T[~T.big].groupby('day').gap.rank(ascending=False,method='first')
S5=T[(~T.big)&(T.rk_s<=5)]
for pc in ['p1','p2']:
    a=TOP.groupby('day')[pc].mean(); b=S5.groupby('day')[pc].mean()
    d=(b-a.reindex(b.index)).dropna()
    P(f'  {pc}: TOP5 day-avg {a.mean():+.3f}  SMALL5 day-avg {b.mean():+.3f}  diff {d.mean():+.3f} (days {len(d)}, diff>0 {np.mean(d>0)*100:.0f}%)',
      '| H1',round(d[d.index<'2025-05-15'].mean(),3),'H2',round(d[d.index>='2025-05-15'].mean(),3))
    # day-level chance: sign flip
    rng=np.random.default_rng(3); sims=[(d.values*rng.choice([-1,1],len(d))).mean() for _ in range(5000)]
    P('     sign-flip p',round(float(np.mean(np.abs(sims)>=abs(d.mean()))),4))
    # yearly
    P('     by year',{y:round(v,3) for y,v in d.groupby(d.index.year).mean().items()})
# Data B journal
J=pd.read_csv(R0+'/paper/journal.csv'); J=J[J.strategy=='INTRA_GAPFADE'].copy()
J['ret']=J.pnl_rs/(J.qty*J.entry_price)*100
J['big']=J.symbol.map(L.nifty500).fillna(False).astype(bool); J['fo']=J.symbol.map(GU.fo).fillna(0).astype(int)==1
J['stop']=J.exit_reason.str.startswith('SL')
P('\n## Data B journal (actual 5-min engine)',len(J))
for flag in ['big','fo']:
  for b,x in J.groupby(flag): P('  ',flag,b,s(x.ret),'stop%',round(x.stop.mean()*100,1),'Rs',int(x.pnl_rs.sum()),'| replay',round(x[x['mode']=='replay'].ret.mean(),3),'live',round(x[x['mode']=='live'].ret.mean(),3))
  P('   perm',perm(J[J[flag]].ret.values,J[~J[flag]].ret.values))
open(OUT+'/r177_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
# --- r177b (added after first results, labelled post-hoc): BIG name gapping ALONE vs WITH its sector/market
out=[]
B=TOP[TOP.big].copy(); B['alone']=(B.pb=='OWN')&(B.ngap.abs()<0.3)
for pc in ['p1','p2']:
    a=B[B.alone][pc].values; o=B[~B.alone][pc].values
    P(f'\n## post-hoc BIG alone (OWN & Nifty flat) vs rest, {pc}: alone',s(a),'| rest',s(o),'perm',perm(a,o),
      '| alone H1',round(B[B.alone&(B.half=="H1")][pc].mean(),3),'H2',round(B[B.alone&(B.half=="H2")][pc].mean(),3))
S=TOP[~TOP.big]; sa=(S.pb=='OWN')&(S.ngap.abs()<0.3)
P('   SMALL alone p2',s(S[sa].p2),'| SMALL rest p2',s(S[~sa].p2), '(note: small names mostly lack peer data -> pb NaN)')
open(OUT+'/r177b_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
