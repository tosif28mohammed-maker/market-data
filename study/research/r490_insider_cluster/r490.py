"""r490 (23 Dec 2026 Wed deep, P25 andaza-seekh KARUR): '5 din me 3+ alag insider (promoter/promoter-group/director/KMP) bechein -> agle 20 din share kamzor?'
Data: dost-Claude P26 Tickertape insider 2007-26 (413 naam = AAJ ke index member -> survivor bias). Bhaav: survfree panel (ev_lib).
Ghatna: cluster ki aakhri transaction + 2 trading din (disclosure der) ke close par 'kharid'; ek share par 60 din me ek ghatna.
Placebo: unhi 413 share ka har mahine 15 tareekh (survivor bias ka bench). Kharch 0.5%.
PEHLE LIKHA: AVOID PASS = 20d (aur 60d) excess - placebo <= -1.5, t <= -2, dono daur (2008-16 / 2017-24) minus, holdout (2024-07+) disha same.
Ulta (cluster KHARID) bhi dekha: kharid PASS = +1.5, t>=2, dono daur +."""
import sys,os,numpy as np,pandas as pd
RT='/home/claude/market-data';sys.path.insert(0,RT+'/study/champion');import ev_lib as EL
p=EL.P();D=p.D
d=pd.read_csv(RT+'/study/experts/friend_claude/inbox_2026-12-17/28330da9-07Dec_P26_insider.csv',low_memory=False)
d['date']=pd.to_datetime(d.date,errors='coerce');d=d.dropna(subset=['date']);d['value_cr']=pd.to_numeric(d.value_cr,errors='coerce').fillna(0)
d=d[d.symbol.isin(p.pos)]
print('rows',len(d),'naam',d.symbol.nunique())
INS=d.category.isin(['Promoter','Promoter Group','Director','KMP','Promoter & Director'])
d['ti']=D.searchsorted(d.date.values)
def clusters(sub,W,N,minv):
    E=[];last={}
    for s,g in sub.groupby('symbol'):
        g=g.sort_values('ti');ti=g.ti.values;pe=g.person.values;v=g.value_cr.values;lt=-999
        for k in range(len(g)):
            m=(ti>=ti[k]-W+1)&(ti<=ti[k])
            if len(set(pe[m]))>=N and v[m].sum()>=minv and ti[k]-lt>=60:
                j=min(ti[k]+1,len(D)-1);E.append((s,D[j]));lt=ti[k]
    return E
syms=sorted(d.symbol.unique());PL=[(s,x) for s in syms for x in pd.date_range('2008-01-15','2026-06-15',freq='MS')+pd.Timedelta(days=14)]
def show(E,lab):
    rr={}
    for part,per in (('dev',None),('dev',('2008-01-01','2017-01-01')),('dev',('2017-01-01','2024-07-01')),('hold',None)):
        o=p.ev(E,hs=(20,60),part=part,per=per,show=False);b=p.ev(PL,hs=(20,60),part=part,per=per,show=False)
        for a,c in zip(o,b):
            key=(part if not per else per[0][:4]),a['h'];rr[key]=(a['n'],a['ex']-c['ex'],a['t'],a['ex_med'],c['ex'])
    for (pt,h),(n,x,t,md,c) in sorted(rr.items(),key=lambda z:(z[0][1],z[0][0])):
        print(f"  {lab:30s} {pt:5s} h{h:<3d} n{n:<4d} excess-placebo {x:+6.2f} (t {t:+.1f}) med {md:+6.2f} placebo {c:+5.2f}",flush=True)
    return rr
R={}
S=d[INS&d.buy_sell.eq('sell')];B=d[INS&d.buy_sell.eq('buy')]
for W,N,mv in ((5,3,0),(5,3,1),(5,5,0),(10,3,1),(5,2,1),(1,1,10)):
    for nm,sub in (('SELL',S),('BUY',B)):
        E=clusters(sub,W,N,mv);lab=f'{nm} W{W} N{N}+ >={mv}cr';print(lab,'ghatna',len(E),flush=True);R[lab]=show(E,lab)
# sirf promoter-group cluster (KARUR jaisa)
PRS=d[d.category.isin(['Promoter','Promoter Group','Promoter & Director'])&d.buy_sell.eq('sell')]
E=clusters(PRS,5,3,0);print('PROMOTER-ONLY SELL W5 N3+',len(E));R['PRO']=show(E,'PROMOTER-only SELL W5 N3+')
rows=[dict(lab=k,part=a,h=h,n=v[0],ex_pl=v[1],t=v[2],med=v[3]) for k,r in R.items() for (a,h),v in r.items()]
pd.DataFrame(rows).round(2).to_csv(RT+'/study/research/r490_insider_cluster/r490_table.csv',index=False)
