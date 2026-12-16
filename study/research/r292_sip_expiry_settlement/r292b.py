import pandas as pd, numpy as np, sys, io, contextlib
sys.path.insert(0,'/home/claude/market-data/study')
with contextlib.redirect_stdout(io.StringIO()):
    from sideways import monthly_expiry_dates
for p in ['data/NIFTY.csv','data/global/IN_SENSEX.csv']:
    c=pd.read_csv('/home/claude/market-data/'+p,parse_dates=['date']).set_index('date').close.dropna()
    c=c[c>0].loc['2013':]
    idx=c.index; e=monthly_expiry_dates(idx)
    f3=(c.shift(-3)/c-1)*100; m17=(c/c.shift(17)-1)*100
    ev=[idx[idx.get_loc(d)-3] for d in e if idx.get_loc(d)>20]
    ev=pd.DatetimeIndex(ev)
    x=f3[ev][m17[ev]<=-3].dropna(); allm=f3[m17<=-3].dropna()
    xs=x.std()
    print(p, 'expiry-3 & M<=-3: mean %.2f n%d t %.2f win %.0f%%' % (x.mean(),len(x),x.mean()/xs*np.sqrt(len(x)),(x>0).mean()*100),
      '| any day M<=-3: %.2f n%d | any day all %.2f' % (allm.mean(),len(allm),f3.mean()))
    print('  by year', x.groupby(x.index.year).mean().round(2).to_dict())
