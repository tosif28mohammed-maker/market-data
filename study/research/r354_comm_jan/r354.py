"""r354 (20 Dec 2026, AI-FBFAC5) — 'Gold mid-Dec se late-Jan tak kharido: Jan me commodity index rebalancing ki majboori kharid'.
KARAN (yantrik): BCOM/S&P GSCI har Jan ke 6-10ve kaarobaari din me hissa wapas target par laate hain: pichhle saal ka PITA commodity khareeda, CHADHA becha jata hai. Agar sach to pite hue ka Jan din 1-10 return chadhe hue se zyada.
NIYAM PEHLE LIKHA: 2001-2024 (Jan), gold silver platinum copper aluminium WTI brent natgas.
 A) pichhle saal ka return -> Jan 1..10 din: rank-corr (har saal) ausat, t>=2 aur placebo (wahi Feb..Dec mahine ke pehle 10 din) se alag; khidki 1-5, 6-10, 1-10, 15 Dec->5va din.
 B) gold 15 Dec -> 25 Jan: ausat vs kisi bhi 27-din khidki; pichhla saal nakaratmak hone par alag (n chhota). PASS t>=3. Gold 2025+ alag (jaankari)."""
import numpy as np,pandas as pd
H='/home/claude/market-data/data/global/CMD_';N=['GOLD','SILVER','PLATINUM','COPPER','ALUMINIUM','CRUDE_WTI','BRENT','NATGAS']
C=pd.DataFrame({n:pd.read_csv(H+n+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close for n in N});C=C[C.GOLD.notna()].ffill(limit=3).where(lambda z:z>0)
print(C.apply(lambda z:z.first_valid_index().year).to_dict(),C.index[-1].date());D=C.index
def first(y,m): return D.searchsorted(pd.Timestamp(y,m,1))
def win(y,m,a,b):   # a..b kaarobaari din (close a-1 se close b)
    i=first(y,m);return C.iloc[i+b-1]/C.iloc[i+a-2]-1 if i+b-1<len(D) else C.iloc[0]*np.nan
def t(x): x=pd.Series(x).dropna();return round(x.mean(),3),round(x.mean()/x.std()*len(x)**.5,1),len(x)
for a,b in ((1,5),(6,10),(1,10)):
    o={}
    for m in range(1,13):
        rc=[];sp=[]
        for y in range(2002,2025):
            i=first(y,m);py=C.iloc[i-1]/C.iloc[max(0,i-252)]-1;w=win(y,m,a,b);z=pd.DataFrame({'p':py,'w':w}).dropna()
            if len(z)<5: continue
            rc.append(z.p.rank().corr(z.w.rank()));z=z.sort_values('p');sp.append((z.w[:3].mean()-z.w[-3:].mean())*100)
        o[m]=(t(rc),t(sp))
    print(f"din {a}-{b}: JAN rank-corr {o[1][0]} pite3-chadhe3 % {o[1][1]} | baaki mahine pite-chadhe",{m:o[m][1][:2] for m in range(2,13)})
g=C.GOLD;rows=[]
for y in range(2001,2027):
    i,j=D.searchsorted(pd.Timestamp(y-1,12,15)),D.searchsorted(pd.Timestamp(y,1,25));
    if j<len(D) and i>0: rows.append((y,(g.iloc[j]/g.iloc[i]-1)*100,(g.iloc[i]/g.iloc[max(0,i-240)]-1)*100))
z=pd.DataFrame(rows,columns=['y','r','py']).set_index('y');k=27;al=((g.shift(-k)/g-1)*100)[:'2024'].dropna()
d=z.loc[:2024];print('gold 15Dec-25Jan',t(d.r),'jeet',(d.r>0).mean().round(2),'| koi bhi 27 din ausat %.2f jeet %.2f'%(al.mean(),(al>0).mean()),'| random 24-saal ausat se p',round(np.mean([np.random.default_rng(s).choice(al,len(d)).mean()>=d.r.mean() for s in range(3000)]),3))
print('pichhla saal nakaratmak:',d[d.py<0].round(1).to_dict('index'));print('2013 se',t(d.r.loc[2013:]),'2001-12',t(d.r.loc[:2012]));print('baad ke (jaankari)',z.loc[2025:].round(1).to_dict('index'))
