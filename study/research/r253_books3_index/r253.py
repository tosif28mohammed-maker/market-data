"""r253: Harper 'Psychology of Speculation' (1926) + Duguid 'The Stock Exchange' (1913) index-level rules.
PSY-01 junk leadership: Nifty>200DMA & 20d return of bottom-quintile (1y losers, u500 liquid) beats top quintile by >=3pp -> Nifty next 60/120d
PSY-02 24m windows high/low >=1.3 ; buy bottom-20% of trailing 24m range, sell top-20% vs buy&hold (Nifty, cost 0.1%/trade)
PSY-03 Nifty >=25% below peak and decline >=6 months -> next 6/12/24m
PSY-04 bear legs give back what fraction of prior bull (20% swings, Sensex 1997-26)
TSE-05 Nifty near-month futures premium over carry (fut - spot*(1+r*days/365)) top 10% -> next 10/20d (nse_hist fo NIFTY 2010-26)
TSE-08 afternoon (13:00-15:30) vs morning drift/vol (1-min)"""
import sys,numpy as np,pandas as pd,glob
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
R='/home/claude/market-data/data/'
nf=pd.read_csv(R+'NIFTY.csv',parse_dates=['date']).set_index('date').close
sx=pd.read_csv(R+'global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close
fw=lambda s,h:(s.shift(-h)/s-1)*100
print('=== PSY-02 rolling 24m (500d) Nifty high/low')
hl=(nf.rolling(500).max()/nf.rolling(500).min()).dropna()
print(f"share of 24m windows with high/low>=1.3: {(hl>=1.3).mean()*100:.0f}%, >=1.5: {(hl>=1.5).mean()*100:.0f}%")
pos=0; cash=1.0; units=0; eq=[]
lo=nf.rolling(500).min(); hi=nf.rolling(500).max(); pr=(nf-lo)/(hi-lo)
val=1.0; inm=False; ntr=0
r=nf.pct_change().fillna(0)
st=[]
for t in range(1,len(nf)):
    if inm: val*=1+r.iloc[t]
    p=pr.iloc[t]
    if not inm and p<=0.2: inm=True; val*=0.999; ntr+=1
    elif inm and p>=0.8: inm=False; val*=0.999
    st.append(val)
S=pd.Series(st,index=nf.index[1:]).loc['2009':]; bh=nf.loc['2009':]/nf.loc['2009':].iloc[0]
yrs=(S.index[-1]-S.index[0]).days/365
print(f"range timing 2009-26 CAGR {(S.iloc[-1]/S.iloc[0])**(1/yrs)*100-100:.1f}% (entries {ntr}) vs buy&hold {(bh.iloc[-1])**(1/yrs)*100-100:.1f}% ; maxDD timing {((S/S.cummax()-1).min()*100):.0f}% vs B&H {((bh/bh.cummax()-1).min()*100):.0f}%")
print('\n=== PSY-03 Sensex >=25% below peak & >=6m since peak -> forward (first day each episode)')
pk=sx.cummax(); dd=sx/pk-1; since=pd.Series(np.nan,index=sx.index)
pkd=sx.index.to_series().where(sx>=pk).ffill(); age=(sx.index.to_series()-pkd).dt.days
k=(dd<=-0.25)&(age>=182); k=k&~k.shift(1,fill_value=False)
ev=[];last=None
for t in k[k].index:
    if last is None or (t-last).days>365: ev.append(t); last=t
E=pd.DataFrame({h:fw(sx,d).reindex(ev) for h,d in (('6m',126),('12m',250),('24m',500))}).round(1)
print(E.to_string()); print('all days:',{h:round(fw(sx,d).mean(),1) for h,d in (('6m',126),('12m',250),('24m',500))})
print('\n=== PSY-04 Sensex 20% swings: bear loss as % of prior bull gain')
z=sx.values; piv=[0]; dirn=0; ext=0
for i in range(1,len(z)):
    if dirn==0:
        if z[i]/z[0]-1>=0.2: dirn=1; ext=i
        elif z[i]/z[0]-1<=-0.2: dirn=-1; ext=i
        continue
    if dirn==1:
        if z[i]>z[ext]: ext=i
        elif z[i]/z[ext]-1<=-0.2: piv.append(ext); dirn=-1; ext=i
    else:
        if z[i]<z[ext]: ext=i
        elif z[i]/z[ext]-1>=0.2: piv.append(ext); dirn=1; ext=i
piv.append(ext)
for a,b_,c in zip(piv[:-2],piv[1:-1],piv[2:]):
    if z[b_]>z[a] and z[c]<z[b_]:
        print(f"bull {sx.index[a].date()}->{sx.index[b_].date()} +{(z[b_]/z[a]-1)*100:.0f}%, bear to {sx.index[c].date()} {(z[c]/z[b_]-1)*100:.0f}% = gave back {(z[b_]-z[c])/(z[b_]-z[a])*100:.0f}% of the rise")
print('\n=== PSY-01 junk leadership')
P=N.load(); a=P['a']; c=P['c']; v=P['v']
liq=((c*v).rolling(20).mean()>2e7)
r250=(a/a.shift(250)-1).where(liq); r20f=a/a.shift(20)-1
q=r250.rank(axis=1,pct=True)
junk=r20f.where(q<=0.2).mean(axis=1); best=r20f.where(q.shift(20)>=0.8).mean(axis=1)
junk=r20f.where(q.shift(20)<=0.2).mean(axis=1)
sp=((junk-best)*100).reindex(nf.index)
up=nf>nf.rolling(200).mean()
for thr in (3,5):
    k=(sp>=thr)&up; k=k&~k.shift(1,fill_value=False)
    ev=[];last=None
    for t in k[k].index:
        if last is None or (t-last).days>40: ev.append(t); last=t
    f60=fw(nf,60).reindex(ev); f120=fw(nf,120).reindex(ev)
    base60=fw(nf,60)[up].mean(); base120=fw(nf,120)[up].mean()
    print(f"junk beats leaders by >={thr}pp in 20d (Nifty>200DMA): n{len(ev)} Nifty 60d {f60.mean():+.2f} (up {(f60>0).mean()*100:.0f}%) 120d {f120.mean():+.2f} | uptrend base 60d {base60:+.2f} 120d {base120:+.2f}")
print('\n=== TSE-05 Nifty futures premium over carry')
fo=pd.concat([pd.read_csv(f,parse_dates=['date']) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))])
fu=fo[fo.symbol=='NIFTY'].set_index('date').fut_close
rp=pd.read_csv(R+'macro/rbi_policy_rate_daily.csv',parse_dates=[0]).set_index(pd.read_csv(R+'macro/rbi_policy_rate_daily.csv',nrows=0).columns[0]).iloc[:,0]
X=pd.concat([fu.rename('f'),nf.rename('s'),rp.rename('r')],axis=1,sort=True).ffill().dropna().loc[:'2026-11-06']
# days to last Thursday/Tuesday of month approx: use 15 days avg carry -> premium% minus r*15/365
X['prem']=(X.f/X.s-1)*100-X.r*15/365
X['pz']=X.prem-X.prem.rolling(250).median()
X['f10']=fw(X.s,10); X['f20']=fw(X.s,20)
for lab,k in (('premium top10%',X.pz>=X.pz.quantile(0.9)),('premium bottom10%',X.pz<=X.pz.quantile(0.1)),('all',X.pz.notna())):
    print(f"{lab:18s} n{k.sum():4d} Nifty 10d {X.f10[k].mean():+.2f} 20d {X.f20[k].mean():+.2f} (up {(X.f20[k]>0).mean()*100:.0f}%)")
print('\n=== TSE-08 Nifty morning vs afternoon (1-min 2015-26)')
m=pd.read_csv(R+'intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute; m['d']=m.date.dt.normalize()
o=m.groupby('d').open.first(); p13=m[m.hm<=1300].groupby('d').close.last(); cl=m.groupby('d').close.last()
am=(p13/o-1)*100; pm=(cl/p13-1)*100
print(f"morning 9:15-13:00 mean {am.mean():+.3f}% sd {am.std():.3f} up {(am>0).mean()*100:.0f}% | afternoon 13:00-close mean {pm.mean():+.3f}% sd {pm.std():.3f} up {(pm>0).mean()*100:.0f}%")
