# r502 (24 Dec 2026): 2-din palat (reversal + confirmation) naye 20-din low par, dollar mazboot.
# RULE (pehle likha): din A: intraday low = pichhle 20 din ka sabse neecha low (naya 20d low) AUR close > pichhla close.
# din B (agla din): close > din A close. Entry din B close. Forward 5/20/60 din.
# Variant D: din B par DXY apne 250-din high ke 1% andar. Chance = sab din. Eras 2000-14 / 2015-26. USD, INR, KWD.
import pandas as pd, numpy as np
def ld(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); return d[~d.index.duplicated(keep='last')]
G='data/global/'
dx=ld(G+'FX_DOLLAR_INDEX.csv')['close']; inr=ld(G+'FX_USDINR.csv')['close']; kwd=ld(G+'FX_USDKWD.csv')['close']
out=[]
for m in ['GOLD','SILVER']:
    d=ld(G+f'CMD_{m}.csv'); d=d[(d.high>d.low)|(d.index>'2003')]  # early flat bars
    lo20=d.low.rolling(10).min().shift(1)
    A=(d.low<=lo20)&(d.close>d.close.shift(1))&(d.high>d.low)
    B=A.shift(1,fill_value=False)&(d.close>d.close.shift(1))
    dxa=dx.reindex(d.index).ffill(); near=dxa>=dxa.rolling(250).max()*0.99
    for cur,fx in [('USD',None),('INR',inr),('KWD',kwd)]:
        px=d.close if fx is None else d.close*fx.reindex(d.index).ffill()
        for h in [5,20,60]:
            fr=(px.shift(-h)/px-1)*100
            for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
                f=fr[a:b]
                for nm,sig in [('B',B),('B+DXYhigh',B&near)]:
                    s=f[sig[a:b]].dropna(); ch=f.dropna()
                    if len(s)==0: out.append([m,cur,h,era,nm,0,None,round(ch.mean(),2),None,None]); continue
                    rng=np.random.default_rng(1); sims=[rng.choice(ch.values,len(s)).mean() for _ in range(2000)]
                    p=(np.array(sims)>=s.mean()).mean()
                    out.append([m,cur,h,era,nm,len(s),round(s.mean(),2),round(ch.mean(),2),round((s>0).mean()*100),round(p,3)])
    print(m,'last B dates:',list(d.index[B][-6:].strftime('%Y-%m-%d')),' B&DXY:',list(d.index[B&near][-4:].strftime('%Y-%m-%d')))
r=pd.DataFrame(out,columns=['metal','cur','h','era','sig','n','avg','chance','win%','p'])
r.to_csv('study/research/r502_reversal_confirm/result_10d.csv',index=False)
print(r[r.cur=='USD'].to_string(index=False)); print(r[(r.cur!='USD')&(r.h==20)].to_string(index=False))
