"""r366b — 'karne layak' roop. jaanch.py me mila: 18% saude 15:15 par upper circuit me band the (cover namumkin) — mukhya gin-ti ne unhe 0% maana, yaani galat hawa.
HOLDOUT SE PEHLE LIKHA: roop K = us samay T60>=5 cr; 9:19 par UC me jam share CHHODO (aakhri minute high==low aur din ka high — us waqt dikhta hai); top-5 usi ke baad; stop A; baad me UC me phanse to 3% auction jurmana (SL lage par UC band: stop ki jagah wahi); kharch 0.12 + slippage 0.12/0.07/0.04 har taraf (T60 5-25/25-100/100+).
 Holdout SIRF tab khulega jab dev me K: din-t>=3, jeet>=35%, anupaat>=1.8, teeno saal +. K25/K100 (T60>=25/100) sirf dekhne ko."""
import sys;HOLDF='--hold' in sys.argv;sys.argv=['x']+(['--hold'] if HOLDF else [])
exec(open('r366.py').read().split("if __name__=='__main__':")[0])
def uc_end(q): k=(q[0]>=5)&(q[0]<365);h,l=q[2][k][-5:],q[3][k][-5:];return bool((h==l).all() and h.max()>=q[2][q[0]<365].max()*.9995)
def lock(q): f=q[0]<5;return bool(q[2][f][-1]==q[3][f][-1] and q[4][f][-1]>=q[2][f].max()*.9999)
T['lk']=[lock(G[(s,d)]) for s,d in zip(T.sym,T.d)];T['uc']=[uc_end(G[(s,d)]) for s,d in zip(T.sym,T.d)]
print('9:19 par jam',int(T.lk.sum()),'of',len(T))
def K(th,stp='A',pen=3.,x=0.):
    L=T[(T.T60>=th)&~T.lk].copy();L['k']=L.groupby('d').cumcount();L=L[L.k<5]
    sl=np.select([L.T60<25,L.T60<100],[.12,.07],.04)*2+.12+x;L['V']=np.where(L.uc,np.minimum(L[stp],L.ex*100)-pen,L[stp])-sl;L['wV']=L['w'+stp];return L
def kit(L):
    dd=(L.V/100).groupby(L.d).sum()/5;nv=(1+dd).cumprod();return f"kitaab jod/saal {dd.mean()*25000:.0f}% DD {(nv/nv.cummax()-1).min()*100:.1f} Sharpe {dd.mean()/dd.std()*250**.5:.2f}"
for th in (5,25,100):
    for s in 'AB': L=K(th,s);print(f'K{th} stop {s}:',st(L,'V',0),'| UC phanse',int(L.uc.sum()),'|',kit(L))
L=K(5)
for y,g in L.groupby(L.d.dt.year): print('  K5 A',y,st(g,'V',0))
for p,x in ((0,0),(5,0),(3,.2),(8,.2)): print('  sakhti: jurmana',p,'aur kharch +',x,st(K(5,'A',p,x),'V',0))
