"""r324 (18 Dec 2026 raat) — 3 jaanch, F&O survivorship-free panel (fo_clean, delisted shamil), kharch+tax ke baad. NIYAM PEHLE LIKHA:
 A) i379: COMBO20 timahi rebalance (teeno phase: J/A/J/O, F/M/A/N, M/J/S/D) vs mahine. Karan: turnover/STCG tax kam, momentum 6-12 mahine chalta hai.
    PASS: dev (..2024-06) teeno phase ka ausat net CAGR >= mahine +1pp, DD 3pp se zyada kharab nahi, koi phase mahine se 0.5pp+ neeche nahi.
 B) i380: 12-1/vol momentum, sirf top-3 majboot sector (sector = apne F&O share ka median score, >=4 share) ke leaders, N 15/20; COMBO roop bhi.
    PASS: dev Sharpe > COMBO20, excess vs NIFTYBEES t>=3, aur random-3-sector placebo (100) ke 95 pct se upar.
 C) r318 paper niyam (52w breakout + apna sector 26w high ke 5% andar, K20 H13, 1 hafta deri, 0.5% kharch) F&O par; ALL aur 'top-50 OI-mulya hatakar'.
    PASS: dev CAGR EW se >=+3pp, t>=2, random-entry placebo (utne hi signal, 200) 95 pct se upar. Holdout r318 me khul chuka -> dikhao.
 A/B ka holdout sirf dev PASS par."""
import sys,os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V
HO=V.HO;P=V.prep();D=P['D'];NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod()
mo=lambda n:n.resample('ME').last().pct_change().dropna()
def ex(n,b,a=None,z=HO):
    x=(mo(n)-mo(b)).dropna();x=x[x.index<z] if a is None else x[x.index>=a];return round(x.mean()*1200,2),round(x.mean()/x.std()*len(x)**.5,2)
dv=lambda n:n[n.index<HO]
def eras(n): return [V.met(n[(n.index>=a)&(n.index<b)])['CAGR'] for a,b in [('2011','2016'),('2016','2021'),('2021','2024-07')]]
print('NIFTYBEES dev',V.met(dv(NB[NB.index>=D[P['me'][0]]])))
print('== A timahi rebalance');me=P['me'];keep={}
for s in ['COMBO','MOM12']:
    for tax in [True,False]:
        n,t=V.sim(P,s,20,0,0,tax=tax);keep[s,tax]=n;print(s,'mahine tax' if tax else 'mahine bina-tax',V.met(dv(n)),eras(n),'turn',round(t,1),'ex Nifty',ex(n,NB))
        for ph in range(3):
            Q=dict(P,me=me[ph::3]);q,t=V.sim(Q,s,20,0,0,tax=tax);keep[s,tax,ph]=q;print('   timahi phase',ph,V.met(dv(q)),eras(q),'turn',round(t/3,1),'vs mahine',ex(q,n))
# B
info=pd.read_csv(RT+'/data/fund/info.csv').set_index('symbol').sector
MAP={'Financial Services':'Financial Services','Information Technology':'Technology','Capital Goods':'Industrials','Oil, Gas & Consumable Fuels':'Energy','Metals & Mining':'Basic Materials','Consumer Services':'Consumer Cyclical','Fast Moving Consumer Goods':'Consumer Defensive','Automobile & Auto Components':'Consumer Cyclical','Healthcare':'Healthcare','Services':'Industrials','Construction':'Industrials','Chemicals':'Basic Materials','Construction Materials':'Basic Materials','Power':'Utilities','Realty':'Real Estate','Telecommunication':'Communication Services','Media, Entertainment & Publication':'Communication Services','Textiles':'Consumer Cyclical','Consumer Durables':'Consumer Cyclical','Diversified':'Industrials','Forest Materials':'Basic Materials'}
P31=pd.read_csv(RT+'/data/fund/fo_exits_sector_fate.csv').drop_duplicates('symbol').set_index('symbol').sector.map(MAP)
col=P['R'].columns;sec=info[~info.index.duplicated()].reindex(col).fillna(P31.reindex(col));print('== B sector leaders; sector pata',sec.notna().sum(),'/',len(col))
def secP(score,rng=None):
    S={}
    for i in P['me']:
        z=P['S'][i]['MOMVOL'];g=sec.reindex(z.index);m=z.groupby(g).median();c=z.groupby(g).size();m=m[c>=4].sort_values(ascending=False)
        top=set(m.index[:3]) if rng is None else set(rng.choice(m.index,3,replace=False)); x=P['S'][i][score];S[i]={'X':x[sec.reindex(x.index).isin(top).values]}
    return dict(P,S=S)
rng=np.random.default_rng(1);PP=[secP('MOMVOL',rng) for _ in range(100)]
for s in ['MOMVOL','COMBO']:
    for N in [15,20]:
        n,t=V.sim(secP(s),'X',N,0,0);b,_=V.sim(P,s,N,0,0)
        print(s,N,'sector3',V.met(dv(n)),eras(n),'turn',round(t,1),'ex Nifty',ex(n,NB),'ex bina-sector',ex(n,b),'| bina-sector',V.met(dv(b)))
        if N==20 and s=='MOMVOL':
            pc=[V.met(dv(V.sim(q,'X',N,0,0)[0]))['CAGR'] for q in PP];print('   random-3-sector placebo CAGR median/95',np.percentile(pc,[50,95]).round(1),'pct',(np.array(pc)<V.met(dv(n))['CAGR']).mean())
# C
print('== C r318 B52+SECTOR F&O par')
R=P['R'].where(P['PX'].notna());I=(1+R.fillna(0)).cumprod().where(P['PX'].notna());Cw=I.resample('W-FRI').last();r=Cw.pct_change(fill_method=None)
import glob
F=pd.concat([pd.read_csv(f,usecols=['date','symbol','fut_close','fut_oi']) for f in sorted(glob.glob(V.NH+'/fo/*.csv.gz'))]);F['date']=pd.to_datetime(F.date);F['v']=F.fut_close*F.fut_oi
TV=F.pivot_table(index='date',columns='symbol',values='v',aggfunc='last').reindex(columns=col).resample('W-FRI').median().reindex(Cw.index);rk=TV.rolling(26,min_periods=8).median().rank(axis=1,ascending=False)
hh=Cw.shift(1).rolling(52,min_periods=42).max();b52=(Cw>hh)&(Cw.shift(1)<=hh.shift(1));ok=Cw.notna();ss=pd.DataFrame(False,index=Cw.index,columns=col)
for g,v in sec.dropna().groupby(sec.dropna()):
    c=list(v.index)
    if len(c)<8: continue
    ix=(r[c].mean(axis=1).fillna(0)+1).cumprod();nr=(ix>=.95*ix.rolling(26).max()).values;ss.loc[:,c]=np.repeat(nr[:,None],len(c),axis=1)
rv=r.fillna(0).values
def sim(sig,K=20,HH=13,stop=None,cost=.5,rng=None):
    sv=sig.values;pos={};eq=[1.];av=ok.values
    for t in range(1,len(sv)):
        pr=sum(rv[t,s] for s in pos)/K
        for s in list(pos):
            pos[s][1]*=1+rv[t,s]
            if t-pos[s][0]>=HH or not av[t,s] or (stop and pos[s][1]<1-stop/100): pos.pop(s);pr-=cost/200/K
        nw=[s for s in np.where(sv[t-1]&av[t])[0] if s not in pos]
        if rng is not None:
            c=np.setdiff1d(np.where(UN.values[t-1]&av[t])[0],list(pos));nw=list(rng.choice(c,min(len(nw),len(c)),replace=False))
        else: nw=sorted(nw,key=lambda s:rk.iat[t-1,s] if rk.iat[t-1,s]==rk.iat[t-1,s] else 999)
        for s in nw:
            if len(pos)>=K: break
            pos[s]=[t,1.];pr-=cost/200/K
        eq.append(eq[-1]*(1+pr))
    return pd.Series(eq,index=Cw.index)
def mw(n,a='2011',z=HO):
    n=n[(n.index>=a)&(n.index<z)];x=n.pct_change().dropna();y=(n.index[-1]-n.index[0]).days/365.25;return dict(CAGR=round(((n.iloc[-1]/n.iloc[0])**(1/y)-1)*100,1),DD=round((n/n.cummax()-1).min()*100,1),Sh=round(x.mean()/x.std()*52**.5,2))
for lab,UN in [('ALL',ok),('top50 hatakar',ok&(rk>50))]:
    ew=(r.where(UN.shift(1,fill_value=False)).mean(axis=1).fillna(0)+1).cumprod();print(lab,'EW dev',mw(ew),'hold',mw(ew,'2024-07','2030'))
    for nm,sg in [('B52',b52),('B52+SECTOR',b52&ss)]:
        for HH,st in [(13,None),(26,15)]:
            e=sim(sg&UN,HH=HH,stop=st);out=f"  {nm} H{HH} SL{st} dev {mw(e)} {[mw(e,a,b)['CAGR'] for a,b in [('2011','2016'),('2016','2021'),('2021',HO)]]} ex EW {ex(e[e.index>='2011'],ew)} hold {mw(e,'2024-07','2030')} ex {ex(e,ew,a=HO)}"
            if nm!='B52' : 
                q=np.array([mw(sim(sg&UN,HH=HH,stop=st,rng=np.random.default_rng(k)))['CAGR'] for k in range(100)]);out+=f" | random entry CAGR med/95 {np.percentile(q,[50,95]).round(1)} pct {(q<mw(e)['CAGR']).mean():.2f}"
            print(out)
