"""r399 (23 Dec 2026 deep, r389 sabak): PLAYBOOK/r346 sim har kitaab ko flat 1.2%/saal dividend deta hai (V.DIV). Asli: PLAYBOOK ke top-15 share ka trailing-12m dividend yield kitna? (survfree DIV_AMOUNT, adj). NIFTYBEES ko bhi 1.2 milta hai.
Agar PLAYBOOK picks ka yield ~0.5% ho to Nifty se farq ~0.7 ank/saal kam maano."""
import sys,glob,numpy as np,pandas as pd
sys.argv=['x'];sys.path.insert(0,'/home/claude/market-data/study/research/r393_pead_guard');import r393 as M
print('V.DIV =',M.V.DIV,'(roz)' if M.V.DIV<.01 else '')
b=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','CLOSE_RAW','DIV_AMOUNT']) for f in sorted(glob.glob('/home/claude/survfree/adj/prices_*.parquet'))]);b['DATE']=pd.to_datetime(b.DATE)
b=b[b.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
P=lambda c:b.pivot(index='DATE',columns='SYMBOL',values=c).astype(float)
C,CR,DV=P('CLOSE_ADJ'),P('CLOSE_RAW'),P('DIV_AMOUNT').fillna(0);Y=(DV*C/CR).fillna(0).rolling(252,min_periods=200).sum()/C*100
M.MODE='PB';out=[]
for nm,(lo,hi,gu,c) in M.SL.items():
    S=M.signals(0,lo,hi,gu,'2016-12-01')
    for i in S['me']:
        d=M.D[i];top=S['S'][i]['CR'].index[:15];k=Y.index.searchsorted(d,side='right')-1
        if k<0: continue
        y=Y.iloc[k].reindex(top);uni=Y.iloc[k].reindex(S['S'][i]['CR'].index)
        out.append(dict(d=d,sl=nm,pick=y.mean(),uni=uni.mean()))
z=pd.DataFrame(out).dropna();z=z[z.d>='2017-06-01']
print(z.groupby('sl')[['pick','uni']].mean().round(2));print(z.groupby([z.sl,z.d.dt.year]).pick.mean().unstack(0).round(2).T.to_string())
