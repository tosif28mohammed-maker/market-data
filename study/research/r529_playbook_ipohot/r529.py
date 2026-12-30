"""r529 (30 Dec 2026 raat, Budhvaar deep) — i439: IPO supply HOT (pichhle 3 mahine issue / 36 mahine avg x3, r511) par PLAYBOOK mid/small kitaab cash me.
r511: HOT>=2 par small−Nifty 3m dev −1.8 (chance 0.30), holdout −8.7 (chance 0.00); sensitivity >=2.5/3.0 par lagataar kamzor -> POST-HOC, saavdhaan.
NIYAM PEHLE LIKHA: PLAYBOOK r346 (N15, MID 101-500 / SMALL 501-1000, tax, kharch), 4 din-offset. Rebalance din par ratio (us din tak ke listed IPO, poora pichhla mahina) >=TH -> sleeve poora cash (6%) us mahine; warna normal.
 TH = 2.5 (mukhya, i439) aur 2.0 (sensitivity). DEV 2017-24H1 (guard) aur 2007-24H1 (bina guard). Holdout band.
 Apnao agar MILI farq >=+1%/saal dono daur, t>=2, Sharpe >=3/4 offset; warna nahi."""
import sys,os;sys.argv=['x'];HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r346_playbook_exact/r346.py';__file__=os.path.abspath(SRC);exec(open(SRC).read().split("if __name__=='__main__':")[0])
d0=pd.read_csv(RT+'/study/ai/ipo_kaggle/cg_issue.csv.gz',low_memory=False)
d0['ld']=pd.to_datetime(d0.ListingDate.str[:10],errors='coerce');d0['amt']=pd.to_numeric(d0['Total Issue Amount (Incl.Firm reservations) (Rs.cr.)'],errors='coerce');d0=d0.dropna(subset=['ld','amt'])
m=d0.groupby(d0.ld.dt.to_period('M')).amt.sum();m=m.reindex(pd.period_range('2005-03','2026-12',freq='M'),fill_value=0)
ratio=(m.rolling(3).sum()/(m.shift(3).rolling(36,min_periods=24).mean()*3)).replace(np.inf,np.nan)
HS=str(HO.date())
def f2(off,th):
    z=pd.Series(True,index=D)
    for i in range(len(D)):
        p=(D[i]-pd.Timedelta(days=int(off*1.5))).to_period('M') if off else D[i].to_period('M')
        if p in ratio.index and ratio[p]==ratio[p] and ratio[p]>=th: z.iloc[i]=False
    return z
for start,A,gd in (('2016-12-01','2017-01-01',True),('2006-12-01','2007-01-01',False)):
    NV={};print(f"\n### DEV {A}..2024-06 guard={gd} | NIFTYBEES {met(NB,A,HS)}",flush=True)
    for nm,(lo,hi,gu,cst) in SL.items():
        V.COST=cst
        for o in OFF:
            P=signals(o,lo,hi,gu and gd,start);NV[nm,o,'base']=V.sim(P,'CR',15,0,0)[0]
            for th in (2.5,2.0):
                fl=f2(o,th);q,t=V.sim({**P,'f2':fl},'CR',15,1,0);NV[nm,o,th]=q
                hot=np.mean([not fl.iloc[i] for i in P['me'] if D[i]<HO])
            print(f"{nm:5s} off{o:2d} base {met(NV[nm,o,'base'],A,HS)} | HOT2.5 {met(NV[nm,o,2.5],A,HS)} | HOT2.0 {met(NV[nm,o,2.0],A,HS)} | HOT2.0 mahine-hissa {hot:.2f}",flush=True)
    for th in (2.5,2.0):
        for nm in list(SL)+['MILI']:
            fn=(lambda o,t:mix({'m':NV['MID',o,t],'s':NV['SMALL',o,t]},(.5,.5))) if nm=='MILI' else (lambda o,t,nm=nm:NV[nm,o,t])
            cut=lambda a:a[(a.index>=A)&(a.index<HS)].dropna();a=cut(sum(mo(fn(o,th))-mo(fn(o,'base')) for o in OFF)/4)
            sh=sum(met(fn(o,th),A,HS)['Sh']>=met(fn(o,'base'),A,HS)['Sh'] for o in OFF);dd=np.mean([met(fn(o,th),A,HS)['DD']-met(fn(o,'base'),A,HS)['DD'] for o in OFF])
            print(f"  TH{th} {nm}: farq {a.mean()*1200:+.2f}%/saal t {a.mean()/a.std()*len(a)**.5:.2f} Sharpe>= {sh}/4 DD farq {dd:+.1f}",flush=True)
