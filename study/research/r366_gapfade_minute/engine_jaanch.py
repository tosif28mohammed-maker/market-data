"""engine ke GAPFADE saudon (data/gapday 5-min, Aug-Dec 2026) me kitne aise the jo 9:20 par ya 15:15 par upper circuit me jam the? Purana vs naya hisaab."""
import pandas as pd,glob,os
R='/home/claude/market-data';j=pd.read_csv(R+'/paper/journal.csv');j=j[j.strategy=='INTRA_GAPFADE'];o=[]
for d,g in j.groupby('entry_date'):
    f=f'{R}/data/gapday/{d}.csv.gz'
    if not os.path.exists(f): continue
    X=pd.read_csv(f,parse_dates=['time'])
    for x in g.itertuples():
        z=X[X.symbol==x.symbol].sort_values('time');z=z[z.time.dt.strftime('%H:%M')<='15:15']
        if len(z)<20: continue
        a=z.iloc[0];b=z.iloc[-2:];p=x.pnl_rs/(x.qty*x.entry_price)*100;o.append(dict(mode=x.mode,d=d,s=x.symbol,p=p,lock=a.high==a.low,stuck=bool((b.high==b.low).all() and b.high.max()>=z.high.max()*.9995) and 'SL' not in x.exit_reason))
o=pd.DataFrame(o);o['naya']=o.p-3*(o.stuck&~o['lock'])
for m,g in o.groupby('mode'): k=g[~g['lock']];print(m,'n',len(g),'din',g.d.nunique(),'purana',round(g.p.mean(),3),'| 9:20 jam',int(g['lock'].sum()),'unka ausat',round(g[g['lock']].p.mean(),2),'| 15:15 phanse',int(g.stuck.sum()),'| naya hisaab (jam chhodo, phanse -3%)',len(k),round(k.naya.mean(),3))
print(o[o['lock']|o.stuck].tail(12).to_string())
