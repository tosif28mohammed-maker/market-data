"""Survivorship-free OHLCV panel (20 Dec 2026, r340) — auto_tester / group_retest ke liye (env PANEL=survfree).
Close = surv_panel ka sahi kiya return index (delisted sahit, split/bonus/demerger saaf). Open/High/Low = us din ka (open/close) anupaat x adj close
 (2003-15 kachcha bhaav, 2016+ *_ADJ). Volume = turnover (Rs) / adj close. Universe: >=250 trade din aur kabhi bhi turnover-rank <=1500.
Share band hone ke baad close 60 din tak aakhri bhaav par (taaki chal rahe saude ka ghaata gine, 'data khatam -> NaN' wali hawa nahi); 'on' = us din sach me trade hua.
Kachcha data: branch survfree (Kaggle CC BY-NC 2016+, CC0 2001-15)."""
import os,glob,numpy as np,pandas as pd,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import surv_panel as SP
def load(start='2003-01-01',cache=os.environ.get('SURV_OHLC_CACHE','/tmp/surv_ohlc.pkl')):
    if cache and os.path.exists(cache): return pd.read_pickle(cache)
    R,TV,ON=SP.load();bad=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD','NIFTY','SENSEX','SILVER','CASE')) and c not in ('GOLDIAM','SKYGOLD')]
    R=R.drop(columns=bad);T125=TV[R.columns].rolling(125,min_periods=60).median().where(ON[R.columns]);me=T125.resample('ME').last().rank(axis=1,ascending=False)
    keep=[c for c in R.columns if ON[c].sum()>=250 and (me[c]<=1500).any()];R=R[keep];ON=ON[keep];TV=TV[keep];R=R[R.index>=start];ON=ON.reindex(R.index);TV=TV.reindex(R.index)
    I=(1+R.clip(-.95,1).fillna(0).astype('float64')).cumprod()
    a=pd.concat([pd.read_parquet(f,columns=['date','symbol','series','open','high','low','close']) for f in sorted(glob.glob(SP.S+'/raw/*.parquet'))]);a=a[(a.date>=start)&a.symbol.isin(keep)]
    a=a.sort_values(['date','symbol','series'],ascending=[True,True,False]).drop_duplicates(['date','symbol'],keep='last').rename(columns=str.upper).rename(columns={'DATE':'DATE','SYMBOL':'SYMBOL'})
    b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','OPEN_ADJ','HIGH_ADJ','LOW_ADJ','CLOSE_ADJ']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
    b=b[b.SERIES.isin(['EQ','BE','BZ'])&b.SYMBOL.isin(keep)].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last').rename(columns={'OPEN_ADJ':'OPEN','HIGH_ADJ':'HIGH','LOW_ADJ':'LOW','CLOSE_ADJ':'CLOSE'})
    x=pd.concat([a[['DATE','SYMBOL','OPEN','HIGH','LOW','CLOSE']],b[['DATE','SYMBOL','OPEN','HIGH','LOW','CLOSE']]]);x=x[x.CLOSE>0].drop_duplicates(['DATE','SYMBOL'],keep='last')
    out={}
    for k in ('OPEN','HIGH','LOW'):
        r=(x[k]/x.CLOSE).where(lambda s:(s>.5)&(s<2));x[k+'r']=r
    C=I.where(ON);lc=x.sort_values('DATE').drop_duplicates('SYMBOL',keep='last').set_index('SYMBOL').CLOSE   # aakhri asli bhaav se star (adj bhaav jaisa)
    li=C.ffill().iloc[-1];C=C*(lc.reindex(C.columns)/li).fillna(1.)
    for k,n in (('OPEN','o'),('HIGH','h'),('LOW','l')):
        rt=x.pivot(index='DATE',columns='SYMBOL',values=k+'r').reindex(index=C.index,columns=C.columns);out[n]=(C*rt.fillna(1.)).astype('float32')
    Cf=C.ffill(limit=60)
    for n in ('o','h','l'): out[n]=out[n].where(ON,Cf).astype('float32')   # band/rukne ke din: sab = aakhri close
    out['c']=Cf.astype('float32');out['v']=(TV*1e7/C).where(ON,0.).astype('float32');out['on']=ON.astype(bool)
    print('surv_ohlc',out['c'].shape,flush=True)
    if cache: pd.to_pickle(out,cache)
    return out
if __name__=='__main__':
    P=load();print({k:v.shape for k,v in P.items()});c=P['c'];print(c.iloc[-3:,:5])
