# r173b: live paper GAPFADE trades 3 Nov-4 Dec 2026 tagged by headline match (news files d-1 evening .. d morning).
import pandas as pd, numpy as np, glob, re, os
R0='/home/claude/market-data'
j=pd.read_csv(R0+'/paper/journal.csv'); j=j[(j.strategy=='INTRA_GAPFADE')&(j.entry_date>='2026-11-03')].copy()
L1=pd.read_csv('/home/claude/u500/u1000/list1000.csv')[['symbol','company']]
L2=pd.read_csv('/home/claude/u500/u2000/list_extra.csv')[['symbol','company']]
NM=pd.concat([L1,L2]).drop_duplicates('symbol').set_index('symbol').company.to_dict()
STOP={'india','indian','the','limited','ltd','industries','international','bharat','national','power','global','tata','adani','jindal','bank','steel','first','new','general','united','gujarat','hindustan','asian','city','capital','finance','energy','systems','technologies','solutions','products','engineering','paras'}
news={}
for f in glob.glob(R0+'/data/news/2026-*.csv'):
    d=os.path.basename(f)[:10]
    try: z=pd.read_csv(f)
    except Exception: continue
    news[d]=' || '.join(z.title.astype(str)).lower()
days=sorted(news)
def keys(sym):
    k=[sym.lower()]
    c=str(NM.get(sym,'')).lower()
    w=[x for x in re.findall(r'[a-z]+',c) if len(x)>=4 and x not in STOP]
    if w: k.append(w[0])
    if c: k.append(' '.join(re.findall(r'[a-z]+',c)[:2]))  # first two words e.g. 'paras defence','ksh international'
    return [x for x in k if len(x)>=4]
rows=[]
for r in j.itertuples():
    d=r.entry_date; prev=[x for x in days if x<d][-1:] ; txt=' '.join(news.get(x,'') for x in prev+[d])
    ks=keys(r.symbol); hit=any(re.search(r'\b'+re.escape(k)+r'\b',txt) for k in ks)
    gap=re.search(r'gap ([\d.]+)%',str(r.note)); gap=float(gap.group(1)) if gap else np.nan
    pct=(r.entry_price/r.exit_price-1)*100-0.1
    rows.append(dict(date=d,sym=r.symbol,gap=gap,news=hit,keys='/'.join(ks),pnl=r.pnl_rs,pct=pct,stop=str(r.exit_reason).startswith('SL')))
X=pd.DataFrame(rows); X.to_csv(os.path.dirname(os.path.abspath(__file__))+'/live_tagged.csv',index=False)
print('live trades',len(X),X.date.min(),X.date.max())
for k,x in X.groupby('news'): print('news' if k else 'no-news',len(x),'mean%',round(x.pct.mean(),3),'win%',round((x.pct>0).mean()*100,1),'stop%',round(x.stop.mean()*100,1),'Rs',int(x.pnl.sum()))
print(X[X.news][['date','sym','gap','pct','stop']].to_string())
rng=np.random.default_rng(3); a=X[X.news].pct.values; v=X.pct.values; m=X.news.values
real=a.mean()-X[~X.news].pct.mean(); sims=[v[p].mean()-v[~p].mean() for p in (rng.permutation(m) for _ in range(5000))]
print('diff',round(real,3),'p',np.mean(np.abs(sims)>=abs(real)))
