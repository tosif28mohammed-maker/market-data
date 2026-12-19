"""r336 (19 Dec 2026) — todo HISSA 2: purane survivor-panel ke 'analysis/kaam ka' niyam ASLI survivorship-free panel par, plus loss-maker filter (AI-596834).
PEHLE LIKHA: (a) r123/r137: month-end close > ab tak ka har close, pichhla high >=60 mah purana (>=60 mah itihaas). Control: pichhla high <=12 mah. Exit -10/+20, 120/250 din.
(b) r312 insider, ab MODE pata (Market Purchase/Sale, ESOP alag): promoter kharid >=1cr / >=5cr / 30 din me 3+ din; director+KMP kharid >=25 lakh; director+KMP bikri >=5cr, >=1cr; promoter bikri >=5cr. Ek share me 60 din me ek hi ghatna. Broadcast ke agle din ke bhi baad.
(c) loss-maker: pichhli 4 timahi ka jod < 0 (filing ke agle din se), har mahine; rank 101-500 aur 501-1000 me ghaata vs munafa share ka agla mahina.
PASS: |t|>=3, median usi disha me, 2 daur me usi disha; kharid-niyam ke liye portfolio NIFTYBEES +3pp -> tab hi holdout. Jaanch 4+7+4=15 -> BH."""
import sys;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
p=P();H=(20,60,120,250)
print('(a) ATH base')
me=p.X.resample('ME').last();dm=pd.Series(p.D,p.D).resample('ME').last();E={'base>=60':[],'base 24-59':[],'fresh<=12':[]};V=me.values
for j,s in enumerate(me.columns):
    v=V[:,j];ok=~np.isnan(v)
    if ok.sum()<61: continue
    i0=ok.argmax();mx=v[i0];at=i0
    for i in range(i0+1,len(v)):
        if np.isnan(v[i]): continue
        if v[i]>mx:
            b=i-at
            if i-i0>=60:
                k='base>=60' if b>=60 else 'base 24-59' if b>=24 else 'fresh<=12' if b<=12 else None
                if k: E[k].append((s,dm.iloc[i]))
            mx=v[i];at=i
for k,e in E.items():
    p.ev(e,H,lab=k)
    for a in (('2008','2014'),('2014','2019'),('2019','2024-07')): p.ev(e,(120,250),lab=f'  {k} {a[0]}-{a[1]}',per=a)
    p.trade(e,.1,.2,250,lab=k)
for h,sl in ((120,None),(250,None),(250,.1)): p.port(E['base>=60'],h,K=20,sl=sl,a='2008-06-01',lab='ATH base>=60')
print('(b) insider')
i=pd.read_csv('/home/claude/survfree/adj/insider_trades.csv.gz',low_memory=False,usecols=['EVENT_DATE','SYMBOL','PERSON_GROUP','CLASS','SIDE','VALUE_CLEAN','VALUE_FLAG']);i=i[(i.CLASS=='MARKET')&(i.VALUE_FLAG!='unverified')];i['d']=pd.to_datetime(i.EVENT_DATE)
def cool(z):
    o=[];last={}
    for s,d in z.sort_values('d')[['SYMBOL','d']].itertuples(index=False):
        if s not in last or (d-last[s]).days>60: o.append((s,d));last[s]=d
    return o
def agg(g,side,mn): z=i[i.PERSON_GROUP.isin(g)&(i.SIDE==side)].groupby(['SYMBOL','d']).VALUE_CLEAN.sum().reset_index();return z[z.VALUE_CLEAN>=mn]
pb=agg(['PROMOTER'],1,1e6);pb['n30']=[0]*len(pb)
pb=pb.sort_values(['SYMBOL','d']);g=pb.groupby('SYMBOL').d;pb['n30']=(g.diff(2).dt.days<=30)
I={'promoter buy >=1cr':agg(['PROMOTER'],1,1e7),'promoter buy >=5cr':agg(['PROMOTER'],1,5e7),'promoter buy 3 din/30':pb[pb.n30],'dir+KMP buy >=25L':agg(['DIRECTOR','KMP'],1,2.5e6),'dir+KMP sell >=5cr':agg(['DIRECTOR','KMP'],-1,5e7),'dir+KMP sell >=1cr':agg(['DIRECTOR','KMP'],-1,1e7),'promoter sell >=5cr':agg(['PROMOTER'],-1,5e7)}
for k,z in I.items():
    e=cool(z);p.ev(e,H,lab=k)
    for a in (('2016','2020-04'),('2020-04','2024-07')): p.ev(e,(60,),lab=f'  {k} {a[0]}-',per=a)
    if 'buy' in k: p.port(e,60,K=30,a='2016-03-01',lab=k);p.port(e,250,K=30,a='2016-03-01',lab=k)
print('(c) loss-makers')
r=pd.read_csv('/home/claude/survfree/adj/results_financials.csv.gz',low_memory=False,usecols=['SYMBOL','QUARTER_END','BASIS','EVENT_DATE','NET_PROFIT','REVENUE']);r['q']=pd.to_datetime(r.QUARTER_END);r['d']=pd.to_datetime(r.EVENT_DATE);r=r.dropna(subset=['NET_PROFIT','d'])
r['b']=(r.BASIS=='consolidated').astype(int);r=r.sort_values(['SYMBOL','q','b','d']);r=r.drop_duplicates(['SYMBOL','q'],keep='last')   # consolidated pehle
out=[];M=[k for k in range(len(p.D)-1) if p.D[k].month!=p.D[k+1].month and p.D[k]>=pd.Timestamp('2017-03-01') and p.D[k+1]<HOLD];by={s:z for s,z in r.groupby('SYMBOL')}
TT={}
for s,z in by.items():
    if s not in p.pos: continue
    q,d,n=z.q.values,z.d.values,z.NET_PROFIT.values
    TT[s]=(q,d,n)
for a,k in enumerate(M[:-1]):
    D=p.D[k];k2=M[a+1];rk=p.T60.iloc[k].where(p.ON.iloc[k]).rank(ascending=False);c=rk[rk<=1000].index;rows=[]
    for s in c:
        if s not in TT: continue
        q,d,n=TT[s];m=d<=np.datetime64(D)
        if m.sum()<4: continue
        q4,n4=q[m][-4:],n[m][-4:]
        if (np.datetime64(D)-q4[-1]).astype('timedelta64[D]').astype(int)>200 or (q4[-1]-q4[0]).astype('timedelta64[D]').astype(int)>300: continue
        rows.append((rk[s],n4.sum()<0,n4[-1]<0 and n4.sum()>=0,p.I[s].iat[k2]/p.I[s].iat[k+1]-1 if 0 else p.I.iat[k2,p.pos[s]]/p.I.iat[k,p.pos[s]]-1))
    z=pd.DataFrame(rows,columns=['rk','ttm','q1','f'])
    for l,lo,hi in (('101-500',100,500),('501-1000',500,1000)):
        u=z[(z.rk>lo)&(z.rk<=hi)]
        if u.ttm.sum()>=5: out.append((D,l,len(u),u.ttm.mean(),(u.f[u.ttm].mean()-u.f[~u.ttm].mean())*100,(u.f[u.ttm].median()-u.f[~u.ttm].median())*100,(u.f[u.q1].mean()-u.f[~u.q1&~u.ttm].mean())*100 if u.q1.sum()>4 else np.nan,(u.f[~u.ttm].mean()-u.f.mean())*100))
z=pd.DataFrame(out,columns=['d','l','n','hissa','farq','farq_med','q1_farq','hatane_se']);T=lambda x:f"{x.mean():+.2f} (t {x.mean()/x.std()*len(x)**.5:+.1f})"
for l,u in z.groupby('l'):
    print(l,'mahine',len(u),'share/mah',round(u.n.mean()),'loss hissa',round(u.hissa.mean(),2),'| loss-munafa %/mah',T(u.farq),'median',T(u.farq_med),'| sirf akhri timahi ghaata',T(u.q1_farq.dropna()),'| hatane se universe',T(u.hatane_se))
    for a,b in (('2017','2020'),('2020','2022'),('2022','2025')): w=u[(u.d>=a)&(u.d<b)];print('    ',a,b,T(w.farq),'med',T(w.farq_med))
