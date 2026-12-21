"""r367b — E2 (US10Y 20 din me >=+0.40) -> BANKNIFTY 20 din: sandeh-jaanch. PEHLE LIKHA: plateau = 15 me >=12 padosi roop (window 10/20/30 x seema .3/.35/.4/.45/.5) me farq < -2 aur t<=-2; 2008 hata kar t<=-2; har-din wala roop (condition ON din vs OFF, Newey-West 20) t<=-2. Teeno sahi -> holdout EK baar: theek E2, 20 din, BankNifty: ausat farq <0. Phir portfolio: ON ke baad 20 din BankNifty/Nifty cash (0.05% har switch) vs hold."""
exec(open('/home/claude/market-data/study/research/r367_us10y_high/r367.py').read().split("rng=")[0]);import sys
END=pd.Timestamp('2024-07-01');nf=rd('data/NIFTY.csv');A['NIFTY']=nf
def ev(w,x): return first(Y-Y.shift(w)>=x)
def st(a,e,h,lo='1990',hi=END):
    s=A[a];s=s[s.index<pd.Timestamp(hi)];f=(s.shift(-h)/s-1).shift(-1).dropna()*100;ix=[f.index.searchsorted(z) for z in e if max(f.index[0],pd.Timestamp(lo))<=z<=f.index[-1]];v=pd.Series(f.values[ix],index=[f.index[i] for i in ix]);return v,f.mean()
v,m=st('BANKNIFTY',ev(20,.4),20);print('ghatnayen',{str(k.date()):round(x,1) for k,x in v.items()},'aam',round(m,2),'median',round(v.median(),2))
ok=0
for w in (10,20,30):
    for x in (.3,.35,.4,.45,.5):
        q,m=st('BANKNIFTY',ev(w,x),20);d=q-m;t=d.mean()/d.std()*len(d)**.5;ok+=(d.mean()<-2)&(t<=-2);n,mn=st('NIFTY',ev(w,x),20);print(f'  win{w} +{x}: n{len(q)} BN {d.mean():+.2f} t{t:+.1f} | NIFTY n{len(n)} {(n-mn).mean():+.2f} t{(n-mn).mean()/n.std()*len(n)**.5:+.1f}')
print('plateau',ok,'/15')
d=v[v.index.year!=2008]-m;v0,m0=st('BANKNIFTY',ev(20,.4),20);d=v0[v0.index.year!=2008]-m0;print('2008 bina: n',len(d),round(d.mean(),2),'t',round(d.mean()/d.std()*len(d)**.5,1))
for h in (5,10,20,30,40): q,m=st('BANKNIFTY',ev(20,.4),h);d=q-m;print('  h',h,round(d.mean(),2),'t',round(d.mean()/d.std()*len(d)**.5,1),end='')
print()
def daily(a,hi=END,lo='1990'):
    s=A[a];s=s[s.index<pd.Timestamp(hi)];r=s.pct_change().dropna();r=r[r.index>=lo];c=(Y-Y.shift(20)>=.4);c=c.reindex(r.index.union(c.index)).ffill().reindex(r.index).fillna(False);on=c.shift(2).fillna(False).astype(float)   # ek din ruk kar
    X=np.c_[np.ones(len(r)),on.values];b=np.linalg.lstsq(X,r.values,rcond=None)[0];u=(r.values-X@b)[:,None]*X;S=u.T@u
    for L in range(1,21): G=u[L:].T@u[:-L];S+=(1-L/21)*(G+G.T)
    XX=np.linalg.inv(X.T@X);se=(XX@S@XX)[1,1]**.5;return b[1]*1e4,b[1]/se,on.mean(),r
for a in ('BANKNIFTY','NIFTY','SENSEX'): b,t,o,_=daily(a);print(' har-din',a,f'ON-OFF {b:+.1f} bp/din, NW t {t:+.1f}, ON {o:.1%}')
def port(a,hi=END,lo='1990'):
    s=A[a];r=s.pct_change().dropna();r=r[(r.index<pd.Timestamp(hi))&(r.index>=lo)];w=pd.Series(1.,index=r.index)
    for e in ev(20,.4):
        i=r.index.searchsorted(e+pd.Timedelta(days=1));w.iloc[i+1:i+21]=0
    x=w*r+(1-w)*.045/250-w.diff().abs().fillna(0)*.0005
    for l,z in (('hold',r),('bachav',x)): n=(1+z).cumprod();print(f"   {a} {l}: {(n.iloc[-1]**(250/len(n))-1)*100:.1f}%/saal DD {(n/n.cummax()-1).min()*100:.0f} Sh {(z.mean()*250-.06)/(z.std()*250**.5):.2f}",end='')
    print()
for a in ('BANKNIFTY','NIFTY','SENSEX'): port(a)
dY=Y-Y.shift(20);print('aaj 18 Dec: 10Y',Y.iloc[-1],'20 din badlaav',round(dY.iloc[-1],2),'| 60 din me pehli?',[str(e.date()) for e in ev(20,.4)[-2:]],'| pichhle 30 din max',round(dY.iloc[-30:].max(),2))
if '--hold' in sys.argv:
    for a in ('BANKNIFTY','NIFTY','SENSEX'):
        v,m=st(a,ev(20,.4),20,'2024-07-01','2027');_,m=st(a,ev(20,.4),20,'1990',END);print('HOLDOUT',a,{str(k.date()):round(x,1) for k,x in v.items()},'dev-aam',round(m,2),'farq',round((v-m).mean(),2));b,t,o,_=daily(a,'2027','2024-07-01');print('   har-din',f'{b:+.1f} bp t {t:+.1f} ON {o:.1%}')
