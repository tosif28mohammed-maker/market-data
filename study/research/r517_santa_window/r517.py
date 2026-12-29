"""r517 (29 Dec 2026) i447 'Santa window' India. NIYAM PEHLE: saal ke aakhri 5 kaarobari din + Jan ke pehle 2 din (7 din, close->close, khidki se pehle wale din ke close se).
Karan (economic): videshi desk chhutti par (FII kam), Dec-quarter window dressing (MF/DII), naye saal ka naya paisa. Tulna: usi saal ke baaki sab 7-din non-overlap khidkiyon ka ausat (excess), t, jeet%.
Chance: har saal ek random 7-din khidki 2000x. Dev: Sensex 1980..2023 + Nifty 1996..2023; holdout: Dec2024 & Dec2025 windows (sirf dikhana). Kharch 0.2% round-trip (ETF). 
Plus portfolio: 'sirf Santa me Nifty, baaki cash 6%' vs buy-hold nahi (bahut kam samay) -> sirf jaankari; asli sawal: champion ka saalana rebalance is khidki se pehle/baad?"""
import numpy as np,pandas as pd
rd=lambda p:pd.read_csv('/home/claude/market-data/data/'+p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
for nm,s in [('SENSEX',rd('global/IN_SENSEX.csv')),('NIFTY',rd('NIFTY.csv'))]:
    s=s[s>0];r=np.log(s).diff().dropna();out=[];base=[];rng=np.random.default_rng(0);R=[]
    for y in range(s.index[0].year+1,2026):
        d=s.index;lastdec=d[(d.year==y)&(d.month==12)];jan=d[(d.year==y+1)&(d.month==1)]
        if len(lastdec)<6 or len(jan)<2: continue
        a=d.get_loc(lastdec[-6]);b=d.get_loc(jan[1]);w=np.log(s.iloc[b]/s.iloc[a])
        yy=s[(d>=f'{y}-01-01')&(d<f'{y}-12-15')];ys=np.log(yy).diff().dropna();k=len(ys)//7;bw=ys.values[:k*7].reshape(k,7).sum(1)
        out.append(dict(y=y,santa=w,base=bw.mean(),ex=w-bw.mean()));R.append(bw)
    T=pd.DataFrame(out).set_index('y');dev=T[T.index<=2023];h=T[T.index>=2024]
    x=dev.ex-0.002;print(nm,'dev saal',len(dev),'Santa ausat %.2f%% baaki-7din %.2f%% excess(kharch baad) %.2f%% t %.2f jeet(Santa>0) %.0f%% excess>0 %.0f%%'%(dev.santa.mean()*100,dev.base.mean()*100,x.mean()*100,x.mean()/x.std()*np.sqrt(len(x)),(dev.santa>0).mean()*100,(dev.ex>0).mean()*100))
    for e,a,b in [('<=1999',0,1999),('2000-11',2000,2011),('2012-23',2012,2023)]:
        z=dev[(dev.index>=a)&(dev.index<=b)];print('   ',e,'n',len(z),'excess %.2f%%'%(z.ex.mean()*100),'jeet %.0f%%'%((z.santa>0).mean()*100))
    Rd=[R[i] for i in range(len(T)) if T.index[i]<=2023];sim=[np.mean([rng.choice(b)-b.mean() for b in Rd]) for _ in range(2000)];print('    chance: random khidki excess 95pct %.2f%%, asli pct %.3f'%(np.percentile(sim,95)*100,np.mean(np.array(sim)<dev.ex.mean())))
    print('    holdout (sirf dikhana):',{int(k):round(v*100,2) for k,v in h.santa.items()},'excess',{int(k):round(v*100,2) for k,v in h.ex.items()})
