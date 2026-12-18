"""r321: sirf EK pehle-se-tay mel, koi tuning nahi: 1/3 NIFTYBEES + 1/3 COMBO20 (r320, survivorship-free, net tax) + 1/3 gold INR; saal me ek baar barabar.
Tulna: NIFTYBEES, 50/50 Nifty+gold, 2/3 Nifty+1/3 gold (COMBO hatakar = COMBO ka asli yogdaan). PASS: dev me Sharpe aur DD dono NIFTYBEES se behtar, dev excess COMBO-yogdaan >0, holdout CAGR>=NIFTYBEES.
Plus: COMBO ka abhi ka sookha itihaas me kitna aam? (rolling 28 mahine excess) aur block-bootstrap."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,pandas as pd,json,champion_v2_survfree as V
P=V.prep();HO=V.HO;NB=(1+P['nf'].pct_change().fillna(0)+V.DIV).cumprod();c,_=V.sim(P,'COMBO',20,0,0);G=P['g'];R=pd.DataFrame({'N':NB,'C':c,'G':G}).dropna().pct_change().dropna()
def mix(w,R=R):
    v=np.array([w.get(k,0) for k in 'NCG'],float);t=v.copy();o=[];y=R.index[0].year;X=R.values
    for d,r in zip(R.index,X):
        if d.year!=y: s=v.sum();tr=np.abs(t*s-v).sum();v=t*(s-tr*.0015-.125*max(0,0));y=d.year
        v=v*(1+r);o.append(v.sum())
    return pd.Series(o,index=R.index)
M={'NIFTYBEES':{'N':1},'COMBO20':{'C':1},'50/50 Nifty+gold':{'N':.5,'G':.5},'2/3 Nifty+1/3 gold':{'N':2/3,'G':1/3},'2/3 COMBO+1/3 gold':{'C':2/3,'G':1/3},'TEEN-TIHAI N+C+G':{'N':1/3,'C':1/3,'G':1/3}}
E={k:mix(w) for k,w in M.items()};f=lambda m:{k:float(v) for k,v in m.items()};res={}
for k,n in E.items(): res[k]=dict(dev=f(V.met(n[n.index<HO])),hold=f(V.met(n[n.index>=HO])),poora=f(V.met(n)));print(f'{k:20s}',res[k])
mo=lambda n:n.resample('ME').last().pct_change().dropna()
x=(mo(E['TEEN-TIHAI N+C+G'])-mo(E['2/3 Nifty+1/3 gold']));
for nm,z in [('dev',x[x.index<HO]),('hold',x[x.index>=HO]),('poora',x)]: print('COMBO ka yogdaan',nm,'%/yr',round(z.mean()*1200,2),'t',round(z.mean()/z.std()*len(z)**.5,2))
d=np.log1p(mo(E['COMBO20']))-np.log1p(mo(E['NIFTYBEES']));h=d[d.index>=HO];r=d[d.index<HO].rolling(len(h)).sum().dropna();print('holdout mahine',len(h),'COMBO-Nifty jod %.1f%%'%(h.sum()*100),'| dev me itni hi lambi khidki: sabse bura %.1f%%'%(r.min()*100),'median %.1f%%'%(r.median()*100),'holdout se bura hissa %.3f'%(r<=h.sum()).mean())
rng=np.random.default_rng(0);dv=d[d.index<HO].values
def bb(a,n,B=5000,L=6):
    s=rng.integers(0,len(a)-L,(B,int(np.ceil(n/L))));return np.array([np.concatenate([a[i:i+L] for i in q])[:n].sum() for q in s])
print('bootstrap: dev jaisi duniya me itna bura sookha aane ki sambhavna %.3f'%(bb(dv,len(h))<=h.sum()).mean());a=d.values;b=bb(a,len(a))/len(a)*1200;print('poora 2011-26 COMBO-Nifty net %.1f%%/yr, 90%% range %.1f..%.1f, P(<=0) %.3f'%(a.mean()*1200,*np.percentile(b,[5,95]),(b<=0).mean()))
roll={k:(n.shift(-750)/n)**(1/3)-1 for k,n in E.items()};print('3-saal khidki: sabse bura / median CAGR');[print(f'  {k:20s} {z.min()*100:.1f} / {z.median()*100:.1f}') for k,z in roll.items()]
json.dump(res,open(os.path.dirname(os.path.abspath(__file__))+'/champion_v3.json','w'),indent=1)
i=P['me'][-1];print('aakhri suchi',P['D'][i].date(),list(P['S'][i]['COMBO'].index[:20]))
