"""r385p (23 Dec 2026) — portfolio-star jaanch: r385 lower-circuit AVOID ko PLAYBOOK kitaab (r346: N15, MID 101-500 / SMALL 501-1000) me lagao.
NIYAM PEHLE LIKHA: rebalance din se pichhle 5 satra me kisi bhi din 'lagatar >=2 circuit-jaisa din' (r385 --noflat: return<=-4.8%, close=low, h>l) -> us din CR soochi se bahar
 (nayi kharid nahi; pehle se ho to bik jaata hai — sim ka niyam). 4 din-offset. DEV 2017-24H1 (delivery guard) aur 2007-24H1 (bina guard, 2008 sahit). Holdout band.
 Apnao (guardrail) agar MILI (50/50) me farq >=0 dono daur, Sharpe >=3/4 offset me behtar ya barabar, DD bura nahi. Sirf chhota farq ho to bhi guardrail rakh sakte (nuksaan nahi) — par 'fayda' tabhi jab t>=2."""
import sys,os;sys.argv=['x'];HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r346_playbook_exact/r346.py';__file__=os.path.abspath(SRC);exec(open(SRC).read().split("if __name__=='__main__':")[0])
import surv_ohlc as O
Q=O.load();c,h,l,on=[Q[k].reindex(index=D,columns=cols) for k in ('c','h','l','on')];on=on.fillna(False).astype(bool)
r=c.pct_change(fill_method=None);hit=(on&(r<=-0.048)&(c<=l*1.002)&(h>l*1.0001)).values
S=np.zeros(hit.shape,np.int16)
for i in range(1,len(S)): S[i]=np.where(hit[i],S[i-1]+1,0)
LC=pd.DataFrame(S>=2,index=D,columns=cols).rolling(5,min_periods=1).max().astype(bool)
HS=str(HO.date());NX={'n':0,'tot':0}
def filt(P):
    Sx={}
    for i,v in P['S'].items():
        z=v['CR'];bad=LC.iloc[i].reindex(z.index).fillna(False).values;NX['n']+=int(bad[:30].sum());NX['tot']+=min(30,len(z));Sx[i]={'CR':z[~bad]}
    return {**P,'S':Sx}
for start,A,gd in (('2016-12-01','2017-01-01',True),('2006-12-01','2007-01-01',False)):
    NV={}
    print(f"\n### DEV {A}..2024-06 guard={gd} | NIFTYBEES {met(NB,A,HS)}",flush=True)
    for nm,(lo,hi,gu,cst) in SL.items():
        V.COST=cst
        for o in OFF:
            P=signals(o,lo,hi,gu and gd,start)
            for tag,PP in (('base',P),('LC',filt(P))):
                q,t=V.sim(PP,'CR',15,0,0);NV[nm,o,tag]=q
                print(f"{tag:4s} {nm:5s} off{o:2d} {met(q,A,HS)} turn {t:.1f}",flush=True)
    for nm in list(SL)+['MILI']:
        fn=(lambda o,t:mix({'m':NV['MID',o,t],'s':NV['SMALL',o,t]},(.5,.5))) if nm=='MILI' else (lambda o,t,nm=nm:NV[nm,o,t])
        cut=lambda a:a[(a.index>=A)&(a.index<HS)].dropna()
        a=cut(sum(mo(fn(o,'LC'))-mo(fn(o,'base')) for o in OFF)/4)
        sh=sum(met(fn(o,'LC'),A,HS)['Sh']>=met(fn(o,'base'),A,HS)['Sh'] for o in OFF);dd=np.mean([met(fn(o,'LC'),A,HS)['DD']-met(fn(o,'base'),A,HS)['DD'] for o in OFF]);cg=np.mean([met(fn(o,'LC'),A,HS)['C']-met(fn(o,'base'),A,HS)['C'] for o in OFF])
        print(f"  LC {nm}: farq {a.mean()*1200:+.2f}%/saal t {a.mean()/a.std()*len(a)**.5:.2f} CAGR {cg:+.2f} Sharpe>= {sh}/4 DD farq {dd:+.1f}",flush=True)
    print('top-30 soochi me se bahar kiye (sab offset/sleeve):',NX,flush=True)
