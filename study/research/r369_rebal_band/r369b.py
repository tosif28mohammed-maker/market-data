"""r369b — jaanch: r365 ka 1/3 gold DD -40 kya sirf January/December rebalance ki kismat hai? Mahina-war."""
import os;s=open(os.path.dirname(os.path.abspath(__file__))+'/r369.py').read().split("for nm,w in MX.items():")[0]
exec(s)
for nm in ('M1 PB67/G33','M2 PB80/G20'):
    print(nm)
    for m in range(1,13):
        n,_,_=sim(MX[nm],('yr',m));dd=n/n.cummax()-1;print('  mahine',m,'ke ant',{k:float(v) for k,v in ms(n).items()},'gaddha',dd.idxmin().date(),'| 2008 khidki %.0f%%'%((n[:'2009-03-09'].iloc[-1]/n[:'2008-01-07'].iloc[-1]-1)*100))
r=RT_;print('roz barabar (seema) DD',round(((1+r.pb*2/3+r.g/3).cumprod().pipe(lambda n:n/n.cummax()-1)).min()*100))
