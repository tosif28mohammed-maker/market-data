"""r366c — karne_layak.py ki GALTI theek: wahan stop pehle bhar chuka ho tab bhi din-ant ka poora UC ghaata gina gaya tha (bahut sakht). Sahi: stop chhua -> pehli aisi minute jo jam NAHI (high>low ya high<din ka tab tak ka high) me max(stop, us minute ka open) par bharo; aage koi khuli minute na ho -> UC me phanse = din-ant bhaav + 3% jurmana. Baaki sab shartein karne_layak.py wali hi (dev din-t>=3 warna holdout band)."""
import sys;exec(open('karne_layak.py').read().split("for th in (5,25,100):")[0].replace("import sys;HOLDF","HOLDF",1).split('"""',2)[2])
def fill(q,e,st0,pen):
    m,o,h,l,c=q;k=(m>=5)&(m<365);o,h,l,c=o[k],h[k],l[k],c[k];hh=np.maximum.accumulate(np.r_[h_first(q),h])[1:];jam=(h==l)&(h>=hh*.9999)
    j=np.flatnonzero(h>=st0)
    if len(j):
        g=np.flatnonzero(~jam[j[0]:])
        if len(g): return max(st0,float(o[j[0]+g[0]])),'SL'
        return float(c[-1])*(1+pen/100),'JAM'
    return (float(c[-1])*(1+pen/100),'JAM') if jam[-5:].all() else (float(c[-1]),'band')
h_first=lambda q:float(q[2][q[0]<5].max())
def KK(th,stp='A',pen=3.,x=0.,lock_skip=True,top=5):
    L=T[(T.T60>=th)&(~T.lk if lock_skip else True)].copy();L['k']=L.groupby('d').cumcount();L=L[L.k<top];v=[];w=[]
    for s,d in zip(L.sym,L.d):
        q=G[(s,d)];e=float(q[4][q[0]<5][-1]);ex,t=fill(q,e,h_first(q)*1.005 if stp=='A' else e*1.02,pen);v.append((e-ex)/e*100);w.append(t)
    sl=np.select([L.T60<25,L.T60<100],[.12,.07],.04)*2+.12+x;L['V']=np.array(v)-sl;L['wV']=w;return L
if not HOLDF:
    for th in (1,5,25,100):
        for s in 'AB': L=KK(th,s);print(f'K{th} stop {s}:',st(L,'V',0),'|',kit(L) if 'kit' in globals() else '')
    L=KK(5)
    for y,g in L.groupby(L.d.dt.year): print('  K5 A',y,st(g,'V',0))
    for p,x in ((0,0),(8,0),(3,.2)): print('  sakhti: jurmana',p,'kharch +',x,st(KK(5,'A',p,x),'V',0))
    X=T[(T.T60>=5)&T.lk];print('9:19 par jam share (chhode gaye): n',len(X),'kachcha A',round(X.A.mean(),3),'UC me band',f'{X.uc.mean():.0%}')
    U=KK(5);print('phanse saude ka ausat',round(U[U.wV=="JAM"].V.mean(),2),'baaki',round(U[U.wV!="JAM"].V.mean(),2))
