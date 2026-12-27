# r513 (27 Dec 2026): silver gold se aage nikle crash ke baad (ratio girna = "risk-on" metals bounce?)
# RULE (pehle likha): silver 5-din return - gold 5-din return >= +2 points AUR silver close 252-din high close se >=30% neeche.
# Event = pehla din, phir 10 din tak naya event nahi. Entry us din close. Forward 5/20/60 din: silver, gold, aur silver-gold fark.
# Chance = sab din (same era). Eras 2000-14 / 2015-26. USD, INR, KWD. Split: DXY 20d up vs down. Bootstrap p (hi).
import pandas as pd, numpy as np
def ld(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); return d[~d.index.duplicated(keep='last')]
G='data/global/'
dx=ld(G+'FX_DOLLAR_INDEX.csv')['close']; inr=ld(G+'FX_USDINR.csv')['close']; kwd=ld(G+'FX_USDKWD.csv')['close']
s=ld(G+'CMD_SILVER.csv')['close']; g=ld(G+'CMD_GOLD.csv')['close']
idx=s.index.intersection(g.index); s=s[idx]; g=g[idx]
rel=(s/s.shift(5)-g/g.shift(5))*100
dd=s/s.rolling(252).max()-1
raw=(rel>=2)&(dd<=-0.30)
ev=pd.Series(False,index=idx); last=None
for t in idx[raw.values]:
    if last is None or (idx.get_loc(t)-idx.get_loc(last))>10: ev[t]=True
    last=t if (last is None or (idx.get_loc(t)-idx.get_loc(last))>10) else last
dxu=(dx.reindex(idx).ffill().pct_change(20)>0)
out=[]
for cur,fx in [('USD',None),('INR',inr),('KWD',kwd)]:
    f_=1 if fx is None else fx.reindex(idx).ffill()
    S=s*f_; Gd=g*f_
    for h in [5,20,60]:
        fs=(S.shift(-h)/S-1)*100; fg=(Gd.shift(-h)/Gd-1)*100; sp=fs-fg
        for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
            for nm,fr in [('silver',fs),('gold',fg),('S-G',sp)]:
                for sub,mask in [('all',ev),('dxy_up',ev&dxu),('dxy_dn',ev&~dxu)]:
                    x=fr[a:b][mask[a:b]].dropna(); ch=fr[a:b].dropna()
                    if len(x)==0: out.append([cur,h,era,nm,sub,0,None,round(ch.mean(),2),None,None]); continue
                    rng=np.random.default_rng(1); sims=rng.choice(ch.values,(2000,len(x))).mean(1)
                    out.append([cur,h,era,nm,sub,len(x),round(x.mean(),2),round(ch.mean(),2),round((x>0).mean()*100),round((sims>=x.mean()).mean(),3)])
r=pd.DataFrame(out,columns=['cur','h','era','series','sub','n','avg','chance','win%','p_hi'])
r.to_csv('study/research/r513_silver_leads/result.csv',index=False)
print('last events:',list(idx[ev.values][-8:].strftime('%Y-%m-%d')))
print('today rel5',round(rel.iloc[-1],2),'dd',round(dd.iloc[-1]*100,1),'raw today',bool(raw.iloc[-1]),'recent raw',list(idx[raw.values][-5:].strftime('%Y-%m-%d')))
print(r[(r.cur=='USD')&(r['sub']=='all')].to_string(index=False))
print(r[(r.cur!='USD')&(r.h==20)&(r['sub']=='all')].to_string(index=False))
print(r[(r.cur=='USD')&(r.h==20)&(r['sub']!='all')].to_string(index=False))
