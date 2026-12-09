"""r235: kya Nifty/BankNifty intraday 2025-26 me kam 'trendy' hua? (1-min 2015-May 2026)
Per year: day efficiency |C-O|/(H-L); 30-min return autocorr (lag1, 9:45-15:15); morning(9:15-11:15) dir -> rest-of-day same-sign %; avg day range %."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
for nm in ('NIFTY50','BANKNIFTY'):
    m=pd.read_csv(f'{R}/data/intraday_long/{nm}_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
    m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
    rows=[]
    for d,z in m.groupby('d'):
        if len(z)<300: continue
        o,c,h,l=z.open.iloc[0],z.close.iloc[-1],z.high.max(),z.low.min()
        hm=z.hm.values; cl=z.close.values
        at=lambda t: cl[min(hm.searchsorted(t),len(cl)-1)]
        mor=at(1115)/o-1; rest=at(1515)/at(1115)-1
        s30=z.set_index('time').close.resample('30min',origin='start_day',offset='9h15min').last().dropna().pct_change().dropna().values
        ac=np.corrcoef(s30[:-1],s30[1:])[0,1] if len(s30)>4 else np.nan
        rows.append(dict(y=d.year,eff=abs(c-o)/(h-l) if h>l else np.nan,rng=(h-l)/o*100,same=np.sign(mor)==np.sign(rest),ac=ac,rest_signed=np.sign(mor)*rest*100))
    X=pd.DataFrame(rows); g=X.groupby('y').agg(days=('eff','size'),eff=('eff','mean'),range_pct=('rng','mean'),morning_cont_pct=('same','mean'),morning_cont_ret=('rest_signed','mean'),ac30=('ac','mean'))
    g['morning_cont_pct']*=100
    print(nm); print(g.round(3).to_string())
    g.to_csv(f'r235_{nm}.csv')
