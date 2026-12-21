"""r365 (21 Dec 2026) — r364 ne dikhaya: mausam-switch se sthir gold hissa behtar. Par gold 2007-24 me khud ~11%/saal chadha. Agar aage gold kam de to kya gold hissa phir bhi bachata hai, aur kitna?
PEHLE LIKHA: PLAYBOOK (N15, 2007-02..2024-06, net) + gold hissa 0/20/33/50%, saal me ek baar barabar (rebalance par 0.8% kharch + badhe hisse par 12.5% tax maan kar ghataya). Gold ka roz ka return wahi, par ausat ghata kar 0/3/5%/saal aur asli.
 'Kaam ka' tabhi: gold 5%/saal maanne par bhi 33% hisse ka Sharpe >= 100% PLAYBOOK aur DD >=15 ank behtar, dono daur (2007-15, 2016-24H1) me Sharpe na gire >0.03. Naya signal nahi chuna; sirf hisse ka faisla. Holdout nahi chhua."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__));__file__=H+'/../r364_playbook_regime/r364.py';exec(open(__file__).read().split("if __name__=='__main__':\n    print('BASE'")[0])
p=z(BASE);gr=GR.reindex(p.index);yrs=(p.index[-1]-p.index[0]).days/365.25;act=(1+gr).prod()**(1/yrs)-1;print('gold INR asli %/saal',round(act*100,1),'PB-gold mahina corr',round(mo(p).corr(mo((1+gr).cumprod())),2))
def mx(gd,w):
    r=p.pct_change().fillna(0).values;g=gd.values;a,b=1-w,w;ca,cb=a,b;y=p.index[0].year;o=[]
    for d,x,u in zip(p.index,r,g):
        if d.year!=y and w>0:
            t=a+b;y=d.year;da=a-t*(1-w);v,bs=(da,ca/a) if da>0 else (-da,cb/b);fee=v*.008+max(0,v*(1-bs))*.125
            if da>0: ca*=(a-da)/a;cb+=da
            else: cb*=(b+da)/b;ca+=-da
            t-=fee;a,b=t*(1-w),t*w
        a*=1+x;b*=1+u;o.append(a+b)
    return pd.Series(o,index=p.index)
for lab,tgt in (('asli',None),('5%',.05),('3%',.03),('0%',0.)):
    gd=gr if tgt is None else (1+gr)*((1+tgt)/(1+act))**(yrs/len(gr))-1
    for w in (0,.2,1/3,.5): q=mx(gd,w);print(f'gold {lab:5s} hissa {w:.0%}',f(met(q,A,HS)),'| daur Sh',float(met(q,A,MID)['Sh']),float(met(q,MID,HS)['Sh']),'| vs Nifty',ex(q,NB,A,HS))
gw=(1+gr).cumprod();w08=[float(x[:'2009-03-09'].iloc[-1]/x[:'2008-01-07'].iloc[-1]-1) for x in (p,gw,z(NB))];print('2008 khidki PB/gold/Nifty',[round(x*100) for x in w08])
