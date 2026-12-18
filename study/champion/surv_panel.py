"""ASLI survivorship-free NSE cash panel 2003-26 (branch survfree; Kaggle timontunes CC BY-NC 4.0 2016+, mayookhlad CC0 2001-15). 18 Dec 2026, r327.
load() -> C (adj index, NaN jab trade nahi), R (roz return), TV (turnover Rs cr), O (gap ke liye open/pichhla close -1 nahi; alag se lena ho to raw dekho).
2016+: CLOSE_ADJ, EVENT_MASK wale din return 0 (demerger). 2001-15 kachcha: |r|>21% : F&O share -> fo_clean ka return; baaki -> 0, kyunki bina F&O share me 20% circuit hai, isse badi chaal = split/bonus/demerger
(apvaad: lambi rok ke baad khulna — gap>10 din: r<0 ho to asli ghaata mano, r>0 ho to 0). Chhote bonus (1:5) chhoot sakte hain. Naam badalna = purana band + naya shuru."""
import pandas as pd,numpy as np,glob,os,sys
S=os.environ.get('SURV','/home/claude/survfree');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def load(start='2003-01-01',cache='/tmp/surv_panel.pkl'):
    if cache and os.path.exists(cache): return pd.read_pickle(cache)
    a=pd.concat([pd.read_parquet(f,columns=['date','symbol','series','close','tottrdval']) for f in sorted(glob.glob(S+'/raw/*.parquet'))]);a=a[a.date>=start]
    a=a.sort_values(['date','symbol','series'],ascending=[True,True,False]).drop_duplicates(['date','symbol'],keep='last')   # EQ rakho (BE<EQ)
    C1=a.pivot(index='date',columns='symbol',values='close').astype('float64');T1=a.pivot(index='date',columns='symbol',values='tottrdval')/1e7
    b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','TURNOVER_CR','EVENT_MASK']) for f in sorted(glob.glob(S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
    b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
    C2,T2,M2=[b.pivot(index='DATE',columns='SYMBOL',values=c) for c in ('CLOSE_ADJ','TURNOVER_CR','EVENT_MASK')]
    from fo_clean import load as fl
    _,FR,_=fl(os.environ.get('NSEH','/home/claude/nse_hist'),os.environ.get('U500','/home/claude/universe500'))
    n=dict(fo=0,split0=0,gapneg=0,gappos=0);R1={}
    for s in C1:
        p=C1[s].dropna();p=p[p>0]
        if len(p)<2: continue
        r=p/p.shift()-1;g=p.index.to_series().diff().dt.days;big=r.abs()>.21
        for d in r[big].index:
            if s in FR and d in FR.index and FR.at[d,s]==FR.at[d,s]: r[d]=FR.at[d,s];n['fo']+=1
            elif g[d]>10 and r[d]<0: n['gapneg']+=1
            elif g[d]>10: r[d]=0.;n['gappos']+=1
            else: r[d]=0.;n['split0']+=1
        R1[s]=r
    R1=pd.DataFrame(R1).reindex(C1.index);R2={}
    for s in C2:
        p=C2[s].dropna()
        if len(p)<1: continue
        r=p/p.shift()-1
        if s in R1 and r.size:    # 2015->2016 jod: pehle din ka return kachche bhaav se nahi milta -> 0
            r.iloc[0]=0. if C1[s].last_valid_index() is not None and (p.index[0]-C1[s].last_valid_index()).days<15 else np.nan
        m=M2[s].reindex(p.index);r[(pd.to_numeric(m.map(lambda x:1 if x in (True,1,'True','1') else 0))>0)]=0.
        R2[s]=r
    R=pd.concat([R1,pd.DataFrame(R2).reindex(C2.index)]).astype('float32');TV=pd.concat([T1,T2]).reindex(columns=R.columns).astype('float32');ON=pd.concat([C1.notna(),C2.notna()]).reindex(columns=R.columns).fillna(False).astype(bool)
    print('kachche 2003-15 badi chaal:',n,'panel',R.shape)
    out=(R,TV,ON)
    if cache: pd.to_pickle(out,cache)
    return out
if __name__=='__main__':
    R,TV,ON=load();U=os.environ.get('U500','/home/claude/universe500');alive=ON.iloc[-30:].any()
    print('kul share',R.shape[1],'aaj zinda',int(alive.sum()),'| saal-war share',ON.groupby(ON.index.year).any().sum(axis=1).to_dict())
    # milaan: survivors ka adj vs hamara
    x=[]
    for f in glob.glob(U+'/u1000/daily/*.csv.gz'):
        s=os.path.basename(f)[:-7]
        if s not in R: continue
        a=pd.read_csv(f,parse_dates=['date'],usecols=['date','adj']).drop_duplicates('date').set_index('date').sort_index().adj;a=a[a>0];i=(1+R[s].clip(-.95).fillna(0)).cumprod().where(ON[s])
        z=pd.DataFrame({'a':a,'b':i}).dropna()   # bhaav-star ka milaan (Yahoo me kuch din gayab -> roz ke return jodna galat hota)
        for l,q in (('2003-15',z[z.index<'2016']),('2016+',z[z.index>='2016'])):
            if len(q)>500: lr=np.log(q).diff().dropna();x.append((l,lr.corr().iloc[0,1],(lr.b.sum()-lr.a.sum())/((q.index[-1]-q.index[0]).days/365.25)*100))
    x=pd.DataFrame(x,columns=['p','corr','antar%/saal']);print(x.groupby('p').describe(percentiles=[.05,.5,.95]).T.round(2).to_string())
