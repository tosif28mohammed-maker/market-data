# r550b scenario: LAG/LEAD (20d) DEV events ko haalat me baanto: Nifty 200DMA upar/neeche, DXY 20d chadh/gir, VIX-proxy (Nifty 20d vol upar/neeche median)
exec(open('r550.py').read().split("print('aaj S20")[0])
dxy=px(G+'global/FX_DOLLAR_INDEX.csv').reindex(D.index).ffill()
ma=D['in'].rolling(200).mean(); vol=D['in'].pct_change().rolling(20).std(); vm=vol.expanding(250).median()
sp,ni=fwd(20); base=sp.dropna().mean()
for nm,m in (('LAG',S20<q10),('LEAD',S20>q90)):
    ev=events(m,20); ev=ev[(ev>='2004')&(ev<='2024-06-30')]
    for cn,c in (('Nifty>200DMA',D['in']>ma),('DXY20 chadha',dxy/dxy.shift(20)>1),('vol>median',vol>vm)):
        for val in (True,False):
            e=[d for d in ev if bool(c.get(d,False))==val]; a=sp.reindex(e).dropna()
            print(nm,cn,val,'n',len(a),'fwd20 spread',round(a.mean()*100,2) if len(a) else None,'up%',round((a>0).mean()*100) if len(a) else None)
print('aaj: Nifty>200DMA',bool(D['in'].iloc[-1]>ma.iloc[-1]),'DXY20',round((dxy.iloc[-1]/dxy.iloc[-21]-1)*100,2))
