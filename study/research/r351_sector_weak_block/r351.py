"""r351 (20 Dec 2026, i396) — pite sector me nayi kharid rokna: kya PLAYBOOK kitaab behtar hoti hai?
KARAN: r350 me jis sector ka hafta baaki bazaar se <=-2.5% raha wo 12 hafte aur peeche raha (bade bechne wale ek hafte me nahi nikalte).
NIYAM PEHLE LIKHA: N15, buffer 30 (r346 jaisa). Mahine ke signal par NAYA share us sector se nahi jiska koi hafta pichhle 12 hafton me <=-2.5% (EW top-500 se antar). Rakhe hue share nahi bikte.
 Aas-paas: seema -2/-3 (12 hafte), khidki 8/4 hafte (-2.5). Placebo: wahi 'band' jhanda par sector ke naam ulte-pulte (20 baar, off0).
 Apnao agar: DONO sleeve me Sharpe >=3/4 din-offset par zyada, ausat DD bura nahi, aas-paas ke kam se kam 3/4 roop usi disha me, aur mili kitaab (4 offset ausat) ka mahina-farq t>=2. t 1-2 = analysis. DEV 2017-24H1; holdout band."""
import sys,inspect,os;sys.argv=['x']
HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r349_sector_cap/r349.py';__file__=os.path.abspath(SRC)
exec(open(SRC).read().split('CAP=[99]')[0])
HS=str(HO.date());A='2017-01-01'
XU=RR.where(ON&(T125.shift().where(ON).rank(axis=1,ascending=False)<=500));M=XU.mean(axis=1).fillna(0)
names=sorted(set(SEC.values()));S={s:XU[[c for c in cols if SEC.get(c)==s]] for s in names};names=[s for s in names if S[s].notna().sum(axis=1).median()>=8]
w=lambda z:(1+z.fillna(0)).resample('W-FRI').prod()-1
W=pd.DataFrame({s:w(S[s].mean(axis=1)) for s in names}).sub(w(M),axis=0)*100
CUR=[None];CNT=[0,0]
def pick(held,pos,rk,N):
    keep=[s for s in held if pos.get(s,1e9)<2*N][:N];b=BL[CUR[0]];out=list(keep)
    for s in rk:
        if len(out)>=N: break
        if s in keep: continue
        CNT[1]+=1
        if SEC.get(s) in b: CNT[0]+=1;continue
        out.append(s)
    return out
src=inspect.getsource(V.sim);old="keep=[s for s in held if pos.get(s,1e9)<(2*N)][:N];new=[s for s in rk if s not in keep][:N-len(keep)];held=keep+new"
assert old in src;src=src.replace(old,"CUR[0]=i;held=pick(held,pos,rk,N)").replace('def sim(','def simb(');ns=V.__dict__;ns['pick']=pick;ns['CUR']=CUR;exec(src,ns)
def blocks(th,wk,perm=None):
    wn=W.index;o={}
    nm=list(W.columns) if perm is None else list(np.array(W.columns)[perm]);V0=W.values<=th
    class Z(dict):
        def __missing__(z,i):
            k=wn.searchsorted(D[i],side='right')   # sirf poore hue hafte (Shukravaar <= signal din)
            z[i]=set(np.array(nm)[V0[max(0,k-wk):k].any(axis=0)]);return z[i]
    return Z()
NO=type('E',(dict,),{'__missing__':lambda s,i:set()})()
PS={(nm,o):signals(o,lo,hi,gu,'2016-12-01') for nm,(lo,hi,gu,c) in SL.items() for o in OFF};NV={}
def run(tag,B,offs=OFF,show=True):
    global BL;BL=B
    for nm,(lo,hi,gu,c) in SL.items():
        V.COST=c
        for o in offs:
            CNT[:]=[0,0];q,t=V.simb(PS[nm,o],'CR',15,0,0);NV[nm,o,tag]=q;m=met(q,A,HS)
            if show: print(f"{tag:10s} {nm:5s} off{o:2d} { {k:float(v) for k,v in m.items()} } turn {t:.1f} roke {CNT[0]}/{CNT[1]}",flush=True)
mi=lambda o,tag:mix({'m':NV['MID',o,tag],'s':NV['SMALL',o,tag]},(.5,.5))
print('band sector ka hissa (-2.5,12): %.0f%%'%(np.mean([(W.values<=-2.5)[max(0,i-12):i].any(axis=0).mean() for i in range(W.index.searchsorted(pd.Timestamp(A)),len(W))])*100))
run('base',NO);V4=[('b2.5_12',-2.5,12),('b2_12',-2,12),('b3_12',-3,12),('b2.5_8',-2.5,8),('b2.5_4',-2.5,4)]
def cmp(tag):
    a=sum(mo(mi(o,tag)) for o in OFF)/4-sum(mo(mi(o,'base')) for o in OFF)/4;a=a[(a.index>=A)&(a.index<HS)].dropna()
    r={nm:sum(met(NV[nm,o,tag],A,HS)['Sh']>met(NV[nm,o,'base'],A,HS)['Sh'] for o in OFF) for nm in SL}
    dd={nm:np.mean([met(NV[nm,o,tag],A,HS)['DD']-met(NV[nm,o,'base'],A,HS)['DD'] for o in OFF]) for nm in SL};cg=np.mean([met(mi(o,tag),A,HS)['C']-met(mi(o,'base'),A,HS)['C'] for o in OFF])
    print(f"MILI {tag}: farq {a.mean()*1200:+.2f}%/saal t {a.mean()/a.std()*len(a)**.5:.2f} | CAGR farq {cg:+.1f} | Sharpe behtar {r} /4 | DD farq {dd} | 17-19 {a[:'2019'].mean()*1200:+.1f} 20-21 {a['2020':'2021'].mean()*1200:+.1f} 22-24 {a['2022':].mean()*1200:+.1f}",flush=True)
for t,th,wk in V4: run(t,blocks(th,wk),show=t=='b2.5_12');cmp(t)
rg=np.random.default_rng(1);pl=[]
for j in range(20):
    run('pl',blocks(-2.5,12,rg.permutation(len(W.columns))),(0,),False);a=(mo(mi(0,'pl'))-mo(mi(0,'base')));pl.append(a[(a.index>=A)&(a.index<HS)].mean()*1200)
a=(mo(mi(0,'b2.5_12'))-mo(mi(0,'base')));print('placebo off0 farq ausat %.2f, 5-95%% %.1f..%.1f | asli off0 %.2f'%(np.mean(pl),*np.percentile(pl,[5,95]),a[(a.index>=A)&(a.index<HS)].mean()*1200))
