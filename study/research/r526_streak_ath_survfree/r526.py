"""r526 (30 Dec 2026 raat, Budhvaar deep) — i446: r515 T2 (CNBC '6 hafte lagataar tezi + all-time high -> kharid') ko survivorship-free sab-NSE panel par.
r515 u1000 (aaj ke zinda) par tha: streak+ATH 60d excess DEV +3.0 vs ATH-bina-streak +2.35 -> farq chhota, portfolio 49% hawa.
NIYAM PEHLE LIKHA: weekly close; ATH = panel itihaas (2003+) ka sabse ooncha weekly close >=, kam se kam 104 hafte itihaas; streak = 6 hafte har hafta close upar.
 Universe = 26-hafte median turnover rank 1-600 (liquidity D bahar). Event ke baad 20 din se pehle wahi share dobara nahi (thin 4 hafte).
 Forward 4 / 12 hafte (agle hafte ke close se, 1 hafta deri nahi — signal hafte ke close par, kharid agle din ~ wahi), excess = share − universe EW.
 i446 PASS: (streak+ATH) − (ATH bina streak) 12-hafta excess farq: hafta-clustered t>=3 DEV (2005..HO) AUR HOLD same disha. Tabhi champion filter jaanch.
 Saath me: ATH-bina-streak khud (ATH effect survfree par) aur 'streak bina ATH'."""
import sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));RT=os.path.abspath(H+'/../../..');sys.path.insert(0,RT+'/study/champion')
import champion_v2_survfree as V,surv_panel as SP
HO=V.HO;R,TV,ON=SP.load();R=R[R.index>='2003-01-01'];TV=TV.reindex(R.index);ON=ON.reindex(R.index)
et=[c for c in R if any(k in c for k in ('BEES','ETF','LIQUID','GOLD1','NIFTY','SENSEX'))];R=R.drop(columns=et);TV=TV[R.columns];ON=ON[R.columns]
I=(1+R.clip(-.95,1).fillna(0)).cumprod().where(ON)
Cw=I.resample('W-FRI').last();ok=Cw.notna();TW=TV.resample('W-FRI').sum().where(ok);rk=TW.rolling(26,min_periods=8).median().rank(axis=1,ascending=False);U=ok&(rk<=600)
age=ok.cumsum()>=104;up=(Cw.diff()>0);streak=up.rolling(6).sum()==6
ath=(Cw>=Cw.cummax().shift(1))&age
Cf=Cw.ffill(limit=8)
def fwd(h): return (Cf.shift(-h)/Cf-1).clip(-.95,5)
F={h:fwd(h) for h in (4,12)};EW={h:F[h].where(U).mean(axis=1) for h in F}
def thin(ev,k=4):
    v=ev.values.copy();last=np.full(v.shape[1],-99)
    for t in range(v.shape[0]):
        m=v[t]&(t-last<k);v[t]=v[t]&~m;last[v[t]]=t
    return pd.DataFrame(v,index=ev.index,columns=ev.columns)
G={'STREAK+ATH':thin(streak&ath&U),'ATH bina streak':thin(ath&~streak&U),'STREAK bina ATH':thin(streak&~ath&U)}
A0=pd.Timestamp('2005-01-01');E=pd.Timestamp('2026-07-01')
out={}
for nm,ev in G.items():
    for h in (4,12):
        x=F[h].sub(EW[h],axis=0).where(ev);wk=x.mean(axis=1)
        for per,a,z in (('DEV',A0,HO),('HOLD',HO,E)):
            s=x[(x.index>=a)&(x.index<z)].stack().dropna();w=wk[(wk.index>=a)&(wk.index<z)].dropna()
            print(f'{nm:16s} h{h:2d} {per}: n{len(s)} excess {100*s.mean():+.2f}% med {100*s.median():+.2f} jeet {100*(s>0).mean():.0f}% | hafta-t {w.mean()/w.std()*len(w)**.5:.1f}',flush=True)
        out[(nm,h)]=wk
for h in (4,12):
    d=(out[('STREAK+ATH',h)]-out[('ATH bina streak',h)]).dropna()
    for per,a,z in (('DEV',A0,HO),('HOLD',HO,E)):
        w=d[(d.index>=a)&(d.index<z)]
        # overlap h hafte -> Newey-West jaisa: har h-va hafta
        ws=w.iloc[::h]
        print(f'FARQ streak+ATH − ATH h{h} {per}: {100*w.mean():+.2f}% hafte {len(w)} t(sab) {w.mean()/w.std()*len(w)**.5:.1f} t(non-overlap) {ws.mean()/ws.std()*len(ws)**.5:.1f}',flush=True)
# daur
d=(out[('STREAK+ATH',12)]-out[('ATH bina streak',12)]).dropna()
print('daur farq h12:',{f'{a}-{b}':round(100*d[(d.index>=a)&(d.index<b)].mean(),2) for a,b in (('2005','2011'),('2011','2017'),('2017','2024-07'),('2024-07','2026-07'))})
pd.to_pickle(out,'/tmp/r526.pkl')
# KYON: fail_why STREAK+ATH saude (DEV) 12 hafte excess
sys.path.insert(0,RT+'/scripts');import fail_why_lib as fw
x=F[12].sub(EW[12],axis=0).where(G['STREAK+ATH']).stack().dropna().reset_index();x.columns=['entry_date','s','ret'];x=x[x.entry_date<HO];x['exit_date']=x.entry_date+pd.Timedelta(weeks=12);x['ret']*=100;x=x.groupby('entry_date',as_index=False).agg(ret=('ret','mean'),exit_date=('exit_date','first'))   # hafta-ausat (fw ko unique tareekh)
print(fw.check(x,'r526 STREAK+ATH 12w DEV')['text'])
