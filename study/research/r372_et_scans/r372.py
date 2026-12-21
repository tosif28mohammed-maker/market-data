"""r372 (21 Dec 2026) — ET Markets ke roz ke scan: (V) band VWAP se >=2% upar; (R) RSI14 50 ke neeche se upar + din >=+3.5% (Nifty500).
KARAN: din bhar kharidar haavi = bade fund ki kharid jaari; ya sirf ek din ki uttejna.
NIYAM PEHLE LIKHA: survfree, turnover rank 1-500 (aur 501-1000), 2016+ asli VWAP (adj file), RSI 2004+. Sauda AGLE din ke band par, 5/20 din, group EW se antar, kharch 0.25%.
 Upper-circuit jam (close=high aur >=4.9%) din alag. Control: usi din usi group me utna hi (din ka return +-1%) chadhe share jinme shart nahi. t = hafte-cluster.
 PASS: 20d net >0 t>=3 aur control se t>=2, teeno daur. DEV <2024-07, holdout band. 2 niyam x 2 group x 2 avadhi = 8 (BH)."""
import sys,os,glob,pandas as pd,numpy as np
RT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path.insert(0,RT+'/study/champion')
import surv_ohlc as O
P=O.load();c,h,on,v=[P[k] for k in ('c','h','on','v')];K=c.index<'2024-07-01';c,h,on,v=c[K],h[K],on[K],v[K]
r=c.where(on).pct_change(fill_method=None)*100;T=(c*v/1e7).where(on).rolling(125,min_periods=80).median();rk=T.shift().where(on&(c>5)).rank(axis=1,ascending=False)
d=c.diff();a=lambda x:x.ewm(alpha=1/14,min_periods=60,adjust=False).mean();rsi=100-100/(1+a(d.clip(lower=0))/a(-d.clip(upper=0)))
vw=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','VWAP_ADJ'] if 'VWAP_ADJ' in pd.read_parquet(f).columns else ['DATE','SYMBOL','SERIES','CLOSE','VWAP']).set_axis(['DATE','SYMBOL','SERIES','C','VW'],axis=1) for f in sorted(glob.glob('/home/claude/survfree/adj/prices_*.parquet'))])
vw['DATE']=pd.to_datetime(vw.DATE);vw=vw[vw.SERIES.isin(['EQ','BE'])].drop_duplicates(['DATE','SYMBOL']);vw['x']=vw.C/vw.VW-1;VX=vw.pivot(index='DATE',columns='SYMBOL',values='x').reindex(index=c.index,columns=c.columns)*100
lock=(c>=h*.9995)&(r>=4.9)
SG={'V vwap+2%':(VX>=2)&(VX<15),'R rsi50+3.5%':(rsi>50)&(rsi.shift()<50)&(r>=3.5)}
ST={'V vwap+2%':'2016-01-01','R rsi50+3.5%':'2004-01-01'}
F={n:((c.shift(-n-1)/c.shift(-1)-1)*100).clip(-100,300) for n in (5,20)};b=(r//1).where(r.abs()<25)
t=lambda x:(lambda m:m.mean()/m.std()*len(m)**.5)(x.groupby(x.index.to_period('M')).mean().dropna())
for g,(lo,hi) in {'1-500':(0,500),'501-1000':(500,1000)}.items():
    U=on&(rk>lo)&(rk<=hi)
    for nm,s in SG.items():
        S=s&U&~lock&(c.index.values[:,None]>=np.datetime64(ST[nm]))
        for n,f in F.items():
            ex=f.sub(f.where(U).mean(axis=1),axis=0);e=ex.where(S).stack().dropna();e.index=e.index.droplevel(1)
            o=pd.DataFrame({'x':f.where(U&~s&~lock).stack(),'b':b.where(U).stack()}).dropna();o['d']=o.index.get_level_values(0);cm=o.groupby(['d','b']).x.mean()
            q=pd.DataFrame({'x':f.where(S).stack(),'b':b.stack()}).dropna();q['d']=q.index.get_level_values(0);q=q.join(cm.rename('m'),on=['d','b']);k=(q.x-q.m).dropna();k.index=k.index.droplevel(1)
            er=[round(float(e[(e.index>=y)&(e.index<z)].mean()),2) for y,z in (('2004','2016'),('2016','2020'),('2020','2030'))]
            print(f"{g:9s}{nm:13s}{n:2d}d n{len(e):6d} farq {e.mean():+.2f} net {e.mean()-.25:+.2f} t(net) {t(e-.25):.1f} t(kaccha) {t(e):.1f} med {e.median():+.2f} | control se {k.mean():+.2f} t{t(k):.1f} | daur {er}",flush=True)
