"""r336b — director/KMP market-bikri >=1 cr guardrail (r312 + r336 dono me -): (1) holdout EK BAAR, (2) lagane se fayda? COMBO (12-1 momentum + kam-vol), rank 101-500, top 30, mahine-war:
 pichhle 60 din me dir/KMP bikri wale share hatakar (agla score wala bharo) vs bina hataye. PEHLE LIKHA: PASS = farq >0 aur t>=2 dev me, DD bura nahi; nahi to sirf jaankari. Placebo: utne hi random share hatana (50)."""
import sys;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
p=P();i=pd.read_csv('/home/claude/survfree/adj/insider_trades.csv.gz',low_memory=False,usecols=['EVENT_DATE','SYMBOL','PERSON_GROUP','CLASS','SIDE','VALUE_CLEAN','VALUE_FLAG']);i=i[(i.CLASS=='MARKET')&(i.VALUE_FLAG!='unverified')&(i.SIDE==-1)&i.PERSON_GROUP.isin(['DIRECTOR','KMP'])];i['d']=pd.to_datetime(i.EVENT_DATE)
z=i.groupby(['SYMBOL','d']).VALUE_CLEAN.sum().reset_index();z=z[z.VALUE_CLEAN>=1e7].sort_values('d');e=[];last={}
for s,d in z[['SYMBOL','d']].itertuples(index=False):
    if s not in last or (d-last[s]).days>60: e.append((s,d));last[s]=d
p.ev(e,(20,60,120),part='hold',lab='HOLDOUT dir+KMP sell >=1cr')
S={s:g.d.values for s,g in z.groupby('SYMBOL')};cnt=p.ON.rolling(251).sum();vol=p.R.where(p.ON).rolling(250,min_periods=230).std();T=p.TV.rolling(125,min_periods=80).median();I=p.I
M=[k for k in range(len(p.D)-1) if p.D[k].month!=p.D[k+1].month and p.D[k]>=pd.Timestamp('2016-02-25')]
rng=np.random.default_rng(0);O=[]
for a,k in enumerate(M[:-1]):
    ok=p.ON.iloc[k]&(cnt.iloc[k]>=235);r=T.iloc[k][ok].rank(ascending=False);c=r.index[(r>100)&(r<=500)];m=I.iloc[k-21][c]/I.iloc[k-250][c]-1;sc=(m.rank(pct=True)+(-vol.iloc[k][c]).rank(pct=True)).dropna().sort_values(ascending=False);D=np.datetime64(p.D[k])
    bad={s for s in sc.index if s in S and ((S[s]<=D)&(S[s]>D-np.timedelta64(60,'D'))).any()};f=I.iloc[M[a+1]]/I.iloc[k]-1;top=list(sc.index[:30]);new=[s for s in sc.index if s not in bad][:30];h=[s for s in top if s in bad]
    pl=[]
    for _ in range(50): x=set(rng.choice(sc.index[:60],min(len(bad&set(sc.index[:60])),60),replace=False));pl.append(f[[s for s in sc.index if s not in x][:30]].mean())
    O.append((p.D[k],f[top].mean(),f[new].mean(),len(h),f[h].mean() if h else np.nan,f[[s for s in bad]].mean() if bad else np.nan,f[sc.index].mean(),np.mean(pl)))
o=pd.DataFrame(O,columns='d top new n hata bad univ pl'.split());t=lambda x:f"{x.mean()*100:+.2f}%/mah (t {x.mean()/x.std()*len(x)**.5:+.1f})"
for l,u in (('dev',o[o.d<'2024-06-01']),('holdout',o[o.d>='2024-07-01'])):
    if l=='holdout' and not '--hold' in sys.argv: continue
    C=lambda x:f"{((1+x).prod()**(12/len(x))-1)*100:.1f}%/DD{(((1+x).cumprod())/((1+x).cumprod()).cummax()-1).min()*100:.0f}";print(l,len(u),'mahine | COMBO30 bina kharch',C(u.top),'| insider-bikri hatakar',C(u.new),'| farq',t(u.new-u.top),'| placebo-hatao farq',t(u.pl-u.top),'| hatne wale/mah',round(u.n.mean(),1),'| hate share vs COMBO',t((u.hata-u.top).dropna()),'| sab bikri wale vs universe',t((u.bad-u.univ).dropna()))
