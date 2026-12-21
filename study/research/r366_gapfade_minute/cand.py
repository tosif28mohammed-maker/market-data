import pandas as pd,numpy as np,pyarrow.parquet as pq,pyarrow as pa,time,os,sys
H='/home/claude/hf/';s=pd.read_csv(H+'symbols.csv');eq=set(s[s.type=='EQ'].symbol)
d=pd.read_parquet(H+'day.parquet',columns=['symbol','timestamp','open','high','low','close','volume']);d=d[d.symbol.isin(eq)&(d.timestamp>='2021-06-01')]
d['d']=(d.timestamp.dt.tz_convert('Asia/Kolkata')).dt.tz_localize(None).dt.normalize();d=d.drop_duplicates(['symbol','d']).sort_values(['symbol','d'])
g=d.groupby('symbol');d['pc']=g.close.shift();d['tv']=d.close.astype(float)*d.volume/1e7;d['T60']=g.tv.transform(lambda x:x.shift().rolling(60,min_periods=40).median());d['gap']=d.open/d.pc-1
d['ovn20']=d.groupby('symbol').gap.transform(lambda x:x.shift().rolling(20).mean())
d['r20']=d.pc/g.close.shift(21)-1
c=d[(d.d>='2022-01-03')&(d.gap>=.02)&(d.gap<.21)&(d.T60>=TH)&(d.pc>=20)].copy() if (TH:=float(sys.argv[1])) else None
c['rk']=c.groupby('d').gap.rank(ascending=False,method='first');c['n']=c.groupby('d').gap.transform('size');c=c[c.rk<=15];c.to_parquet(H+'cand.parquet');print(len(c),c.d.nunique(),c.groupby(c.d.dt.year).size().to_dict(),flush=True)
K=set(zip(c.symbol,c.d));S=set(c.symbol);out=[]
for i in range(10):
    f=H+f'm{i}.parquet'
    while not (os.path.exists(H+f'm{i+1}.parquet') or os.path.exists(H+'dl.ok')): time.sleep(5)
    F=pq.ParquetFile(f)
    for r in range(F.metadata.num_row_groups):
        t=F.read_row_group(r,columns=['symbol','timestamp','open','high','low','close']).to_pandas()
        t=t[t.symbol.isin(S)]
        if not len(t): continue
        x=t.timestamp.dt.tz_convert('Asia/Kolkata').dt.tz_localize(None);t['d']=x.dt.normalize();t['m']=(x.dt.hour*60+x.dt.minute-555).astype('int16')
        t=t.merge(c[['symbol','d']],on=['symbol','d']);out.append(t.drop(columns='timestamp'))
    print(i,sum(map(len,out)),flush=True);os.remove(f)
pd.concat(out).to_parquet(H+'gapmin.parquet');print('ok')
