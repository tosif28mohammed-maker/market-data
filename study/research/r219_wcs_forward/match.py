import pandas as pd,re,difflib,json,os
d=pd.read_csv('wcs_lists.csv'); nm=pd.read_csv('/home/claude/market-data/data/fund/names.csv')
def norm(s):
    s=s.lower().replace('&',' and ')
    rep={'hind.':'hindustan','inds.':'industries','inds':'industries','ind.':'india','intl.':'international','tech.':'technologies','techno.':'technologies','fin.':'finance','corp.':'corporation','corpn.':'corporation','labs':'laboratories','lab.':'laboratories','pharma.':'pharmaceuticals','pharma':'pharmaceuticals','motors':'motors','bk':'bank','engg.':'engineering','engg':'engineering','chem.':'chemicals','ent.':'enterprises','svcs':'services','serv.':'services','hsg':'housing','inv.':'investment','invest.':'investment','mfg':'manufacturing','petro.':'petroleum','cons.':'consumer','prod.':'products','pvt':'','ltd':'','limited':'','the ':''}
    s=re.sub(r"[^a-z0-9. ]"," ",s)
    w=[rep.get(t,t) for t in s.split()]
    return ' '.join(x.replace('.','') for x in w if x)
nm['n']=nm.company.map(norm); names=nm.n.tolist()
sym_set=set(nm.symbol)
res={}
for x in sorted(d.name.unique()):
    n=norm(x); u=x.upper().replace(' ','').replace('.','').replace("'","")
    if u in sym_set: res[x]=(u,1.0,'sym'); continue
    m=difflib.get_close_matches(n,names,n=1,cutoff=0)
    sc=difflib.SequenceMatcher(None,n,m[0]).ratio() if m else 0
    # prefix match
    pre=[i for i,v in enumerate(names) if v.startswith(n+' ') or v==n]
    if pre: res[x]=(nm.symbol[pre[0]],0.99,'prefix'); continue
    res[x]=(nm.symbol[names.index(m[0])],round(sc,2),'fuzzy')
R=pd.DataFrame([(k,)+v for k,v in res.items()],columns=['name','symbol','score','how'])
R['company']=R.symbol.map(nm.set_index('symbol').company)
R.to_csv('auto_map.csv',index=False)
print((R.score>=0.9).sum(),len(R))
