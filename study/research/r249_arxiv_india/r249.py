"""r249: Indian-market arXiv papers (subagent read 4 papers; claims list in README).
MS-01/03 (2509.00697) Nifty P/E band -> 1y loss prob (our P/E 2012-26; Apr-2021 consolidated-EPS break)
MS-04/05/06 descriptive baselines on our Nifty 2007-26
EF-01 (1510.03704) monthly lag-1 autocorr small/mid > large -> trade 'small up last month -> long' (u500 EW by turnover rank)
EF-02 monthly lag 11-14 negative autocorr (1y reversal)
EF2-01/02 (2012.01160) daily sign continuation / lag-1 ACF Nifty & BankNifty 2010-19 then 2019-26 OOS + always-in rule after cost
SP-02 (2111.04976) 94-99% LSTM direction accuracy -> falsification: best simple 1-day sign predictors on 70 big stocks"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
pd.set_option('display.width',250)
R='/home/claude/market-data/data/'
nf=pd.read_csv(R+'NIFTY.csv',parse_dates=['date']).set_index('date').close
bn=pd.read_csv(R+'BANKNIFTY.csv',parse_dates=['date']).set_index('date').close
v=pd.read_csv(R+'indices/index_valuation.csv',parse_dates=['date'],low_memory=False)
pe=v[v['index'].isin(['S&P CNX Nifty','CNX Nifty','Nifty 50'])].sort_values('date').drop_duplicates('date').set_index('date').pe.astype(float)
print('P/E rows',len(pe),pe.index.min().date(),pe.index.max().date(), 'gaps: daily-ness', round(len(pe)/((pe.index.max()-pe.index.min()).days/365*248),2))
f1=(nf.shift(-250)/nf-1)*100
X=pd.concat([pe.rename('pe'),f1.rename('f1')],axis=1,sort=True).dropna()
print('\n=== MS-01/03 P/E band -> Nifty next-250d (our data, overlapping)')
X['band']=pd.cut(X.pe,[0,18,20,22,24,26,40])
print(X.groupby('band',observed=True).f1.agg(n='count',mean='mean',loss_pct=lambda s:(s<0).mean()*100,years=lambda s:s.index.year.nunique()).round(1).to_string())
for lab,k in (('pre-Apr2021 (standalone EPS)',X.index<'2021-04-01'),('Apr2021+ (consolidated)',X.index>='2021-04-01')):
    print(lab,'pe median',round(X.pe[k].median(),1),'range',round(X.pe[k].min(),1),round(X.pe[k].max(),1))
print('\n=== MS-04/05/06 Nifty 2007-26 baselines')
r=nf.pct_change().dropna()
print(f"up days {(r>0).mean()*100:.1f}% ; sum+/sum|-| {r[r>0].sum()/-r[r<0].sum():.2f} ; 1y fwd positive {(f1.dropna()>0).mean()*100:.0f}% median {f1.median():.1f}%")
for Y in (3,5,7,10):
    cg=((nf.shift(-250*Y)/nf)**(1/Y)-1).dropna()*100; print(f"  {Y}y CAGR min {cg.min():+.1f} median {cg.median():.1f} (<0 in {(cg<0).mean()*100:.0f}%)")
print('\n=== EF-01/02 monthly autocorrelation (u500 EW by monthly turnover rank; liquid only)')
P=N.load(); a=P['a']; c=P['c']; vv=P['v']
me=a.resample('ME').last(); tvm=(c*vv).resample('ME').mean()
rm=me.pct_change(fill_method=None).clip(-0.9,3)
rk=tvm.rank(axis=1,ascending=False)
liq=tvm>2e7
grp={'large(top100)':rk<=100,'mid(101-300)':(rk>100)&(rk<=300),'small(301+ liquid)':(rk>300)&liq}
G={}
for g,m in grp.items(): G[g]=rm.where(m.shift(1)).mean(axis=1)
G['Nifty']=nf.resample('ME').last().pct_change()
G=pd.DataFrame(G).loc['2003-02':'2026-11']
for g in G:
    s=G[g].dropna(); n=len(s); se=1/np.sqrt(n)
    ac={L:s.autocorr(L) for L in (1,2,3,11,12,13,14)}
    print(f"{g:18s} n{n} SE {se:.3f} | "+' '.join(f"lag{L} {v_:+.3f}" for L,v_ in ac.items()))
    for a0,b0 in (('2003','2014'),('2015','2026')):
        ss=s[a0:b0]; print(f"      {a0}-{b0}: lag1 {ss.autocorr(1):+.3f} (SE {1/np.sqrt(len(ss)):.3f}) lag12 {ss.autocorr(12):+.3f}")
sm=G['small(301+ liquid)']-G['large(top100)']
print('rule: hold small-minus-large next month if small beat large last month:', end=' ')
pos=np.sign(sm.shift(1)); pr=(pos*sm).dropna()*100
print(f"avg {pr.mean():+.2f}%/m t {pr.mean()/pr.std()*np.sqrt(len(pr)):+.2f}")
s=G['small(301+ liquid)']; lo=(s.shift(1)>0); x=(s-G['large(top100)'])*100
print(f"small up last month -> small-large next {x[lo].mean():+.2f}%/m vs small down last {x[~lo].mean():+.2f}")
print('\n=== EF2-01/02 daily sign continuation')
for nm,ser in (('Nifty',nf),('BankNifty',bn)):
    rr=ser.pct_change().dropna()
    for a0,b0 in (('2010-04','2019-03'),('2019-04','2026-12'),('2007','2026')):
        x=rr[a0:b0]; sg=np.sign(x); same=(sg==sg.shift(1))[1:].mean()*100
        pu=(sg>0).mean(); exp=(pu**2+(1-pu)**2)*100
        rule=(np.sign(x.shift(1))*x).dropna()
        net=rule-0.0003*(np.sign(x.shift(1))!=np.sign(x.shift(2))).astype(float).reindex(rule.index)*2
        print(f"{nm:9s} {a0}..{b0}: same-sign {same:.1f}% vs expected {exp:.1f}% | lag1 ACF {x.autocorr(1):+.3f} | follow-yesterday {rule.mean()*100*250:+.1f}%/yr gross, net {net.mean()*100*250:+.1f}%/yr")
print('\n=== SP-02 falsification: next-day direction accuracy of simple rules on 70 big stocks (top turnover 2021), 2010-21')
top=(c*vv).loc['2021'].mean().sort_values(ascending=False).index[:70]
rr=a[top].loc['2010':'2021-08'].pct_change(fill_method=None)
for lab,pred in (('yesterday sign',np.sign(rr.shift(1))),('opposite yesterday',-np.sign(rr.shift(1))),('5d momentum',np.sign(a[top].loc['2010':'2021-08'].pct_change(5,fill_method=None).shift(1))),('always up',np.sign(rr*0+1))):
    ok=(pred==np.sign(rr)).where(rr.notna()&(rr!=0)&pred.notna())
    print(f"{lab:20s} accuracy {ok.stack().mean()*100:.1f}%")
