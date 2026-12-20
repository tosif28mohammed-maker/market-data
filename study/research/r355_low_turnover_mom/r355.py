"""r355 (20 Dec 2026, FF-01 freefincal 27 Mar 2026) — 'momentum ka fayda kam-turnover (turnover/mcap) wale aadhe hisse me hai: 19.4% vs 8.5%, 2006-25, Nifty200 Mom30'.
KARAN: zyada churn = shor/bheed ki nazar -> mehnga (Lee-Swaminathan 2000), kam churn wale winner abhi 'khoje' nahi gaye. PLAYBOOK me seedha guardrail ban sakta hai.
NIYAM PEHLE LIKHA: r346 ki kitaab (N15, CR, MID 101-500, SMALL 501-1000 + delivery guard), 4 din-offset, 2017-24H1, kharch+tax; holdout band.
 STO = 125 din median turnover / mcap (SHARES filing se, sirf BROADCAST ke baad; split-theek). Gayab STO = rakho.
 Mukhya: group me STO ke upar ke 50% BAHAR (D50). Aas-paas: upar 33% (D33), 20% (D20). Ulta: sirf upar ke 50% (H50). Placebo: random 50% bahar x20 (off0).
 Apnao agar D50 DONO sleeve me Sharpe >=3/4 offset zyada, DD bura nahi, D33 & D20 usi disha, mili farq t>=2, H50 saaf bura. t 1-2 = analysis."""
import sys,os;sys.argv=['x'];HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r346_playbook_exact/r346.py';__file__=os.path.abspath(SRC);exec(open(SRC).read().split("if __name__=='__main__':")[0])
HS=str(HO.date());A='2017-01-01'
p=pd.concat([pd.read_parquet(f,columns=['DATE','SYMBOL','SERIES','CLOSE_ADJ','CLOSE_RAW','CUM_FACTOR']) for f in sorted(glob.glob(SP.S+'/adj/prices_*.parquet'))]);p['DATE']=pd.to_datetime(p.DATE);p=p[(p.DATE<HO)&p.SERIES.isin(['EQ','BE','BZ'])].sort_values('SERIES').drop_duplicates(['DATE','SYMBOL'],keep='last')
CA=p.pivot(index='DATE',columns='SYMBOL',values='CLOSE_ADJ').astype('float64');F=(CA/p.pivot(index='DATE',columns='SYMBOL',values='CLOSE_RAW').astype('float64')).ffill().bfill()   # adj/raw
f=pd.read_csv(SP.S+'/adj/results_financials.csv.gz',usecols=['SYMBOL','QUARTER_END','BROADCAST_DT','SHARES'],low_memory=False);f['b']=pd.to_datetime(f.BROADCAST_DT,errors='coerce').dt.normalize();f['q']=pd.to_datetime(f.QUARTER_END,errors='coerce');f=f[(f.SHARES>1e5)&(f.SHARES<5e11)&(f.b<HO)&f.SYMBOL.isin(CA.columns)].dropna(subset=['b','q']).sort_values('b')
ci={s:j for j,s in enumerate(CA.columns)};qi=np.minimum(CA.index.searchsorted(f.b),len(CA)-1);f['sa']=f.SHARES.values/F.values[qi,[ci[s] for s in f.SYMBOL]]    # aaj ke (adj) share
sh=f.groupby(['b','SYMBOL']).sa.median().unstack().rolling(6,min_periods=1).median() if False else f.assign(sa=f.groupby('SYMBOL').sa.transform(lambda x:x.rolling(5,min_periods=1).median())).groupby(['b','SYMBOL']).sa.last().unstack()
full=sh.index.union(CA.index);MC=(CA*sh.reindex(full).ffill().reindex(CA.index).shift(1)/1e7).reindex(index=D,columns=cols).ffill(limit=5);STO=(T125/MC).where(MC>10)
for s in ('RELIANCE','TCS','SUZLON','IRCTC'): print(s,{y:round(float(MC[s][:str(y)].dropna().iloc[-1])) if MC[s][:str(y)].notna().any() else None for y in (2018,2020,2023)},end=' ')
print('\n(asli mcap Rs cr andaza: RELIANCE 2018 ~7.1 lakh, TCS 2023 ~13.9 lakh)')
P0={(nm,o):signals(o,lo,hi,gu,'2016-12-01') for nm,(lo,hi,gu,c) in SL.items() for o in OFF};NV={};rg=np.random.default_rng(0)
def filt(P,mode,x,nm):
    lo,hi=SL[nm][:2];S={}
    for i,v in P['S'].items():
        z=v['CR'];q=STO.iloc[i].reindex(z.index);r=q.rank(pct=True)
        if mode=='D': k=~(r>1-x)
        elif mode=='H': k=(r>1-x)|r.isna()
        else: k=pd.Series(rg.random(len(z))>x,index=z.index)
        S[i]={'CR':z[k]}
    return {**P,'S':S}
for nm in SL: print(nm,'STO milne wale share: %s'%{y:round(np.mean([STO.iloc[i].reindex(P0[nm,0]['S'][i]['CR'].index).notna().mean() for i in P0[nm,0]['me'] if D[i].year==y])*100) for y in range(2017,2025)})
def run(tag,g,offs=OFF,show=True):
    for nm,(lo,hi,gu,c) in SL.items():
        V.COST=c
        for o in offs:
            q,t=V.sim(g(P0[nm,o],nm),'CR',15,0,0);NV[nm,o,tag]=q
            if show: print(f"{tag:5s} {nm:5s} off{o:2d} { {k:float(v) for k,v in met(q,A,HS).items()} } turn {t:.1f}",flush=True)
mi=lambda o,t:mix({'m':NV['MID',o,t],'s':NV['SMALL',o,t]},(.5,.5))
cut=lambda a:a[(a.index>=A)&(a.index<HS)].dropna()
def cmp(tag):
    for nm,fn in (('MID',lambda o,t:NV['MID',o,t]),('SMALL',lambda o,t:NV['SMALL',o,t]),('MILI',mi)):
        a=cut(sum(mo(fn(o,tag))-mo(fn(o,'base')) for o in OFF)/4);sh=sum(met(fn(o,tag),A,HS)['Sh']>met(fn(o,'base'),A,HS)['Sh'] for o in OFF);dd=np.mean([met(fn(o,tag),A,HS)['DD']-met(fn(o,'base'),A,HS)['DD'] for o in OFF]);cg=np.mean([met(fn(o,tag),A,HS)['C']-met(fn(o,'base'),A,HS)['C'] for o in OFF])
        print(f"  {tag} {nm}: farq {a.mean()*1200:+.1f}%/saal t {a.mean()/a.std()*len(a)**.5:.2f} CAGR {cg:+.1f} Sharpe behtar {sh}/4 DD farq {dd:+.1f} | 17-19 {a[:'2019'].mean()*1200:+.1f} 20-21 {a['2020':'2021'].mean()*1200:+.1f} 22-24 {a['2022':].mean()*1200:+.1f}",flush=True)
run('base',lambda P,n:P)
for t,m,x in (('D50','D',.5),('D33','D',.33),('D20','D',.2),('H50','H',.5)): run(t,lambda P,n:filt(P,m,x,n),show=t in('D50','H50'));cmp(t)
pl=[]
for j in range(20): run('pl',lambda P,n:filt(P,'R',.5,n),(0,),False);pl.append(cut(mo(mi(0,'pl'))-mo(mi(0,'base'))).mean()*1200)
print('placebo random 50%% bahar off0: ausat %.1f, 5-95%% %.1f..%.1f | D50 off0 %.1f'%(np.mean(pl),*np.percentile(pl,[5,95]),cut(mo(mi(0,'D50'))-mo(mi(0,'base'))).mean()*1200))
# factor star: STO 5-hissa agle mahine (group ke andar), kharch bina
me=[i for i in me0 if D[i]>=pd.Timestamp('2016-12-01')]
for nm,(lo,hi,gu,c) in SL.items():
    w=[];m5=[]
    for a,b in zip(me[:-1],me[1:]):
        z=P0[nm,0]['S'].get(a)
        if z is None: continue
        z=z['CR'];r=(If.iloc[min(b+1,len(D)-1)]/If.iloc[a+1]-1).reindex(z.index);q=STO.iloc[a].reindex(z.index).rank(pct=True);w.append([r[(q>k/5)&(q<=(k+1)/5)].mean()-r.mean() for k in range(5)]);t=z.index[:60];qt=STO.iloc[a].reindex(t).rank(pct=True);m5.append(r[t][qt<=.5].mean()-r[t][qt>.5].mean())
    w=np.array(w)*100;m5=np.array(m5)*100;print(nm,'STO 5-hissa (kam->zyada) mahina excess',w.mean(0).round(2),'t',(w.mean(0)/w.std(0)*len(w)**.5).round(1),'| top60 CR me kam-zyada %.2f t %.1f'%(np.nanmean(m5),np.nanmean(m5)/np.nanstd(m5)*len(m5)**.5))
