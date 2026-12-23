"""r383 (23 Dec 2026) — i417: paper OPT_BUY_EXP aur FUT_EXP asli bhaav par.
PEHLE LIKHA NIYAM (nateeje se pehle):
 FUT_EXP: weekly expiry din (Thu; 1 Sep 2025 se Tue; chhutti ho to pichhla din) ke close par Nifty long, agle din close par band.
   Future ~ spot (daily). Kharch 0.02% round-trip. Mukabla: baaki sab din (placebo) + shuffle 2000.
 OPT_BUY_EXP: expiry din 15:15 par ATM CE kharid, agle kaarobaari din 15:15 par usi strike ko bech.
   Asli paper agle HAFTE ka weekly CE leta hai; HF data me expiry din par sirf expire hone wala weekly hai,
   isliye PROXY = MONTHLY ATM CE (6-27 din baaki; theta weekly se kam -> proxy paper se ACHHA dikhega, ulta nahi).
   Mahine ki expiry wala din chhoda (monthly khud 0DTE). Kharch 1.5 pt round-trip. Gayab sauda gine (r379 sabak).
   Mukabla: wahi sauda baaki sab din.
 DEV = 2019-02..2024-06 (weekly) / 2021-01..2024-06 (option). HOLD 2024-07..2025-12 sirf aakhri jaanch.
 PASS: DEV ausat >0 kharch ke baad, t>=2, placebo se behtar; HOLD same disha. Warna FAIL -> paper se nayi entry band (d06)."""
import glob,numpy as np,pandas as pd
RT='/home/claude/md2';H='/home/claude/hf/opt0/NIFTY/MONTH/'
rng=np.random.default_rng(7)
n=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).set_index('date');n=n[~n.index.duplicated(keep='last')]
c=n.close;ix=c.index;nxt=(c.shift(-1)/c-1)
V=pd.read_csv(RT+'/data/INDIAVIX.csv',parse_dates=['date']).set_index('date').close
def weekly_exp(a,b):
    out=set()
    for d in pd.date_range(a,b):
        wd=1 if d>=pd.Timestamp('2025-09-01') else 3
        if d.weekday()==wd:
            t=ix[ix<=d]
            if len(t) and (d-t[-1]).days<4: out.add(t[-1])
    return sorted(out)
E=weekly_exp('2019-02-14','2026-12-22')
Es=set(E)
def tt(x): x=pd.Series(x).dropna();return x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
print('== A) FUT_EXP (spot, 0.02% kharch) ==')
for nm,a,b in (('DEV 2019-02..2024-06','2019-02-01','2024-07-01'),('HOLD 2024-07..2025-12','2024-07-01','2026-01-01'),('2026 (paper daur)','2026-01-01','2027-01-01')):
    sel=[d for d in E if pd.Timestamp(a)<=d<pd.Timestamp(b)];r=nxt.reindex(sel).dropna()-0.0002
    al=nxt[(ix>=a)&(ix<b)].dropna();oth=al[~al.index.isin(Es)]-0.0002
    sh=[rng.choice(al.values,len(r)).mean()-0.0002 for _ in range(2000)];p=np.mean(np.array(sh)>=r.mean())
    print(f'{nm}: n{len(r)} ausat {r.mean()*100:+.3f}% jeet {(r>0).mean():.0%} t {tt(r):+.2f} | baaki din {oth.mean()*100:+.3f}% | shuffle p {p:.2f}')
    if nm.startswith('DEV'):
        er=(c/c.shift(1)-1).reindex(sel);vv=V.reindex(sel)
        for lab,m in (('expiry din gira',er<0),('expiry din chadha',er>=0),('VIX<14',vv<14),('VIX 14-18',(vv>=14)&(vv<18)),('VIX>=18',vv>=18)):
            x=r.reindex([d for d,k in zip(sel,m) if k]).dropna();print(f'   {lab:18s} n{len(x):3d} {x.mean()*100:+.3f}% t {tt(x):+.2f}')
# monthly expiry 2008-2019 (purana daur, alag namoona)
M=[]
for (y,m),g in pd.Series(ix[(ix>='2008-01-01')&(ix<'2019-02-01')]).groupby([ix[(ix>='2008-01-01')&(ix<'2019-02-01')].year,ix[(ix>='2008-01-01')&(ix<'2019-02-01')].month]):
    th=[d for d in pd.date_range(f'{y}-{m:02d}-01',periods=31) if d.month==m and d.weekday()==3][-1];t=ix[ix<=th];M.append(t[-1])
r=nxt.reindex(M).dropna()-0.0002;print(f'monthly expiry 2008-2019: n{len(r)} ausat {r.mean()*100:+.3f}% t {tt(r):+.2f} (baaki din {nxt[(ix>="2008")&(ix<"2019-02")].mean()*100:+.3f}%)')

print('\n== B) OPT_BUY_EXP proxy: MONTHLY ATM CE, 15:15 -> agla din 15:15, 1.5pt kharch ==')
P=pd.concat([pd.read_parquet(f,columns=['datetime','close','strike_price','spot','iv']) for f in sorted(glob.glob(H+'ATM*_CE.parquet'))])
P['t']=P.datetime+pd.Timedelta(hours=5,minutes=30);P['d']=P.t.dt.normalize();P['hm']=P.t.dt.hour*100+P.t.dt.minute
P=P[P.hm<=1515].drop_duplicates(['t','strike_price']).sort_values('t')
L=P.groupby(['d','strike_price']).close.last();S=P.groupby('d').spot.last();IVa=P.groupby(['d','strike_price']).iv.last()
days=sorted(P.d.unique())
monthexp={}  # mahine ki aakhri weekly expiry
for d in E: monthexp[(d.year,d.month)]=d
MEXP=set(monthexp.values())
rows=[]
for i,d in enumerate(days[:-1]):
    d1=days[i+1]
    if d in MEXP: continue           # monthly 0DTE
    if (d1-d).days>5: continue
    sp=S.get(d);
    if sp is None or np.isnan(sp): continue
    k=round(sp/50)*50
    try: p0=float(L.loc[(d,k)])
    except KeyError: continue
    try: p1=float(L.loc[(d1,k)]);miss=False
    except KeyError: p1=np.nan;miss=True
    rows.append(dict(d=d,d1=d1,exp=d in Es,k=k,p0=p0,p1=p1,miss=miss,ds=S.get(d1)/sp-1,iv=IVa.get((d,k),np.nan)))
R=pd.DataFrame(rows);R['pnl']=R.p1-R.p0-1.5;R['pct']=R.pnl/R.p0
R.to_csv(RT+'/study/research/r383_expiry_buy/r383_opt.csv',index=False)
for nm,a,b in (('DEV 2021..2024-06','2020-12-01','2024-07-01'),('HOLD 2024-07..2025-12','2024-07-01','2026-01-01')):
    m=(R.d>=a)&(R.d<b)
    for lab,q in (('expiry din (OPT_BUY_EXP)',m&R.exp),('baaki din (placebo)',m&~R.exp)):
        x=R[q];ok=x.dropna(subset=['p1'])
        print(f'{nm} {lab:26s} n{len(x)} gayab {x.miss.sum()} | ausat {ok.pnl.mean():+6.1f}pt ({ok.pct.mean()*100:+.1f}% premium) jeet {(ok.pnl>0).mean():.0%} t {tt(ok.pnl):+.2f} | spot agla din {ok.ds.mean()*100:+.3f}%')
x=R[(R.d<'2024-07-01')&R.exp].dropna(subset=['p1'])
x=R[(R.d<'2024-07-01')&R.exp].dropna(subset=['p1'])
print(f"DEV expiry: jeet ke din spot {x[x.pnl>0].ds.mean()*100:+.2f}%, haar ke din {x[x.pnl<=0].ds.mean()*100:+.2f}%")
print('\n== C) FUT_EXP sirf MAHINE ki expiry (weekly daur me bhi?) ==')
ME=sorted(MEXP)
for nm,a,b in (('DEV 2019-02..2024-06','2019-02-01','2024-07-01'),('HOLD 2024-07..2025-12','2024-07-01','2026-01-01'),('2026','2026-01-01','2027-01-01')):
    sel=[d for d in ME if pd.Timestamp(a)<=d<pd.Timestamp(b)];r=nxt.reindex(sel).dropna()-0.0002
    wk=nxt.reindex([d for d in E if pd.Timestamp(a)<=d<pd.Timestamp(b) and d not in MEXP]).dropna()-0.0002
    print(f'{nm}: mahina-expiry n{len(r)} {r.mean()*100:+.3f}% jeet {(r>0).mean():.0%} t {tt(r):+.2f} | baaki weekly n{len(wk)} {wk.mean()*100:+.3f}% t {tt(wk):+.2f}')
xo=R[R.exp].copy();xo['me']=False
