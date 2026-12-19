"""r335b — r335 A (listing-close ke upar pehla close, 120 din ke andar) ki SANDEH-JAANCH (portfolio K10 H120 t3.2 nikla, par median excess -1.8; 15+ roop me se ek). Holdout band.
Sawal: K x H ka pathaar? top-3 share hatakar? random IPO (usi umar) se behtar? liquidity >=5 cr? IPO basket (E) se behtar? saal-war?"""
import sys,pickle;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
p=P('2015-06-01');G=pickle.load(open('/tmp/r335_G.pkl','rb'));A=G['A'];a0='2016-06-01';f=dict(G['E'])
nb=(1+p.N.pct_change().fillna(0)+.013/250).cumprod()
def c(q): y=(q.index[-1]-q.index[0]).days/365.25;n=nb[q.index];x=(q.resample('ME').last().pct_change()-n.resample('ME').last().pct_change()).dropna();return f"{((q.iloc[-1]/q.iloc[0])**(1/y)-1)*100:.1f}/DD{(q/q.cummax()-1).min()*100:.0f}/t{x.mean()/x.std()*len(x)**.5:.1f}"
for K in (5,10,20,30): print('K',K,{h:c(p.port(A,h,K=K,a=a0,quiet=True)) for h in (40,60,90,120,180,250)},flush=True)
print('minT>=5cr',{h:c(p.port(A,h,K=10,a=a0,minT=5,quiet=True)) for h in (60,120,250)},'kharch 1%',c(p.port(A,120,K=10,a=a0,cost=1,quiet=True)))
F,B=p.fwd(120);w=sorted([(F[i,p.pos[s]],s) for s,d in A if (i:=p.D.searchsorted(d,side='right'))+120<len(p.D) and p.D[i]<HOLD and F[i,p.pos[s]]==F[i,p.pos[s]]],reverse=True);print('top',[(s,round(x*100)) for x,s in w[:6]])
t3={s for _,s in w[:3]};t5={s for _,s in w[:5]};print('top3 bina',c(p.port([e for e in A if e[0] not in t3],120,K=10,a=a0,quiet=True)),'top5 bina',c(p.port([e for e in A if e[0] not in t5],120,K=10,a=a0,quiet=True)))
# placebo: usi umar par koi bhi IPO (aas-paas 1 saal me listed)
rng=np.random.default_rng(1);age=[(s,(p.ON[s].loc[f[s]:d]).sum(),f[s]) for s,d in A];al=list(f.items());R=[]
for k in range(100):
    e=[]
    for s,n,l in age:
        z=[(x,y) for x,y in al if abs((y-l).days)<=120];x,y=z[rng.integers(len(z))];i=p.D.searchsorted(y)+int(n)-1
        if i<len(p.D): e.append((x,p.D[i]))
    q=p.port(e,120,K=10,a=a0,quiet=True);R.append(((q.iloc[-1]/q.iloc[0])**(365.25/(q.index[-1]-q.index[0]).days)-1)*100)
q=p.port(A,120,K=10,a=a0,quiet=True);me=((q.iloc[-1]/q.iloc[0])**(365.25/(q.index[-1]-q.index[0]).days)-1)*100
print('random IPO usi umar: med/90/95',np.percentile(R,[50,90,95]).round(1),'asli',round(me,1),'pct',np.mean(np.array(R)<me))
y=q.resample('YE').last().pct_change().dropna();n=nb[q.index].resample('YE').last().pct_change().dropna();print('saal',{k.year:(round(y[k]*100),round(n[k]*100)) for k in y.index})
