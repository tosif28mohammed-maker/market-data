"""r528 (30 Dec 2026 raat, Budhvaar deep) — i436: r505 T1 'B5' (pichhle 5 saal me ISI calendar mahine sabse kamzor 10% share) ko PLAYBOOK (r346 N15, MID 101-500 / SMALL 501-1000) me avoid-chhanni.
r505: B5 holdout −12.5%/saal (t −3.0) par DEV sirf −3.9 (t −1.2) -> post-hoc, saavdhaan.
NIYAM PEHLE LIKHA: signal din i par target mahina T = (D[i]+15 din) ka mahina; har share ka score = pichhle 5 saal (T−12..T−60) ke usi mahine ka (share − sab-share EW) return ausat (>=4 saal chahiye);
 CR umeedwar soochi me score ke neeche 10% -> bahar (nayi kharid nahi; pehle se ho to sim ke niyam se bik jaata). 4 din-offset. DEV 2017-24H1 (guard) aur 2007-24H1 (bina guard). Holdout band.
 Apnao agar MILI (50/50) farq >=0 dono daur, Sharpe >=3/4 offset me behtar/barabar, DD bura nahi; 'fayda' tabhi jab t>=2."""

import sys,os;sys.argv=['x'];HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r346_playbook_exact/r346.py';__file__=os.path.abspath(SRC);exec(open(SRC).read().split("if __name__=='__main__':")[0])
Mx=If.where(ON).resample('ME').last().pct_change(fill_method=None).clip(-.9,3);Ex=Mx.sub(Mx.mean(axis=1),axis=0);Ex.index=Ex.index.to_period('M')
cntE=sum(Ex.shift(12*k).notna().astype(int) for k in range(1,6));SCt=sum(Ex.shift(12*k).fillna(0) for k in range(1,6))/cntE.replace(0,np.nan);SCt=SCt.where(cntE>=4)
HS=str(HO.date());NX={'n':0,'tot':0}
def filt(P):
    Sx={}
    for i,v in P['S'].items():
        z=v['CR'];T=(D[i]+pd.Timedelta(days=15)).to_period('M');sc=SCt.loc[T].reindex(z.index) if T in SCt.index else pd.Series(np.nan,index=z.index);thr=sc.quantile(.10);bad=(sc<=thr).fillna(False).values;NX['n']+=int(bad[:30].sum());NX['tot']+=min(30,len(z));Sx[i]={'CR':z[~bad]}
    return {**P,'S':Sx}
for start,A,gd in (('2016-12-01','2017-01-01',True),('2006-12-01','2007-01-01',False)):
    NV={}
    print(f"\n### DEV {A}..2024-06 guard={gd} | NIFTYBEES {met(NB,A,HS)}",flush=True)
    for nm,(lo,hi,gu,cst) in SL.items():
        V.COST=cst
        for o in OFF:
            P=signals(o,lo,hi,gu and gd,start)
            for tag,PP in (('base',P),('B5',filt(P))):
                q,t=V.sim(PP,'CR',15,0,0);NV[nm,o,tag]=q
                print(f"{tag:4s} {nm:5s} off{o:2d} {met(q,A,HS)} turn {t:.1f}",flush=True)
    for nm in list(SL)+['MILI']:
        fn=(lambda o,t:mix({'m':NV['MID',o,t],'s':NV['SMALL',o,t]},(.5,.5))) if nm=='MILI' else (lambda o,t,nm=nm:NV[nm,o,t])
        cut=lambda a:a[(a.index>=A)&(a.index<HS)].dropna()
        a=cut(sum(mo(fn(o,'B5'))-mo(fn(o,'base')) for o in OFF)/4)
        sh=sum(met(fn(o,'B5'),A,HS)['Sh']>=met(fn(o,'base'),A,HS)['Sh'] for o in OFF);dd=np.mean([met(fn(o,'B5'),A,HS)['DD']-met(fn(o,'base'),A,HS)['DD'] for o in OFF]);cg=np.mean([met(fn(o,'B5'),A,HS)['C']-met(fn(o,'base'),A,HS)['C'] for o in OFF])
        print(f"  B5 {nm}: farq {a.mean()*1200:+.2f}%/saal t {a.mean()/a.std()*len(a)**.5:.2f} CAGR {cg:+.2f} Sharpe>= {sh}/4 DD farq {dd:+.1f}",flush=True)
    print('top-30 soochi me se bahar kiye (sab offset/sleeve):',NX,flush=True)
