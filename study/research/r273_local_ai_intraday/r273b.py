"""r273b: robustness of A HMA20/50 + B ST60m: entry delayed by 1 bar (signal at bar close, fill at next bar close), and cost x2."""
exec(open('r273.py').read().split('for IDX,f in FILES.items():')[0])
for IDX,f in FILES.items():
    m=pd.read_csv(R+f,parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)].set_index('date')
    last=m.index.max()
    h1=m[['open','high','low','close']].resample('60min',offset='15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    C=h1.close.values; idx=h1.index
    print(f"\n===== {IDX} delay1 + cost x2 =====")
    for n in [20,50]:
        hm=hma(h1.close,n); pos=pd.Series(np.where(h1.close>hm,1,-1),index=idx); pos[hm.isna()]=0; pos=pos.shift(1).fillna(0)
        report(f'A HMA{n} L/S d1 c2',pos_trades(C,idx,pos,2*COST[IDX]),C,2*COST[IDX],last)
        report(f'A HMA{n} long d1 c2',pos_trades(C,idx,pos,2*COST[IDX],True),C,2*COST[IDX],last)
    st=supertrend(h1.high,h1.low,h1.close,11,2.9).shift(1).fillna(1)
    report('B ST60 L/S d1 c2',pos_trades(C,idx,st,2*COST[IDX]),C,2*COST[IDX],last)
    # yearly sum for HMA50 L/S (no delay, base cost)
    hm=hma(h1.close,50); pos=pd.Series(np.where(h1.close>hm,1,-1),index=idx); pos[hm.isna()]=0
    tr=pos_trades(C,idx,pos,COST[IDX]); print('  HMA50 L/S yearly pts:',tr.groupby(tr.t.dt.year).pts.sum().round(0).to_dict())
    print('  buy-hold yearly pts:',h1.close.groupby(h1.index.year).agg(lambda s:s.iloc[-1]-s.iloc[0]).round(0).to_dict())
