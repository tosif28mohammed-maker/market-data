"""# ROBOT — Group + per-share re-test (Tosif 17 Dec 2026): "1000 niyam sirf sab-share-ek-saath (pooled) par jaanche gaye — har GROUP
(top-50, large/mid/small, har sector) aur har EK SHARE par alag se jaancho. Jo kisi ek share/group par chale wo bhi kaam ka. Success list aur fail list alag."
Pehle auto_tester sirf NIFTY / BANKNIFTY / STOCKS(pooled) dekhta tha — ye uski kami thi.
Same engine (scripts/auto_tester.py ka simulate/ev/namespace) — koi naya formula nahi.
Har niyam (specs.jsonl, target STOCKS) ke liye:
  GROUPS: TOP50 (turnover rank<=50, Nifty50 jaisa), LARGE 1-100, MID 101-250, SMALL 251+, har industry (list1000).
     edge = group ke trade - usi din sab share ka wahi trade (market mood hata), kharch 0.25%, non-overlap, t.
     Daur: DISC 2003-2016 | VAL 2017-2024H1 | HOLD 2024H2-aaj (locked; chunav me nahi).
     GROUP_PASS: DISC edge>=0.3 & t>=2 & VAL edge>0 (HOLD sirf report).
  PER SHARE: har share par non-overlap trades; SHARE_PASS: DISC n>=8, edge>=0.5, t>=2 AND VAL n>=4, edge>0.
     Chance check: wahi niyam signal ko random din par khiska ke (placebo, 3 baar) -> kitne share 'tukke' se pass hote.
     Agar asli pass >> placebo pass: niyam kuch shares par sach me kaam karta hai -> list of shares (success list).
Out: study/group_retest/groups.csv, shares_pass.csv, summary.md (SUCCESS list / FAIL list). Pehle se jaancha niyam dobara nahi (done.txt).
env: U500, NI_CACHE, MAX_RULES (default 60 per run), ONLY (rule ids)"""
import os,sys,json,time,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(ROOT,'scripts'))
import auto_tester as at
CLEAN=os.environ.get('PANEL')=='survfree'   # 20 Dec 2026 r340: saaf (delisted sahit) panel + group-war kharch + holdout shart
OUT=os.environ.get('OUTDIR') or os.path.join(ROOT,'study','group_retest_clean' if CLEAN else 'group_retest'); os.makedirs(OUT,exist_ok=True)
MAXR=int(os.environ.get('MAX_RULES','60')); ONLY=set(filter(None,os.environ.get('ONLY','').split(',')))
U=os.environ.get('U500','/home/claude/u500'); rng=np.random.default_rng(17)
PER=[('DISC','2003-01-01','2016-12-31'),('VAL','2017-01-01','2024-06-30'),('HOLD','2024-07-01','2030-01-01')]
done=set(open(f'{OUT}/done.txt').read().split()) if os.path.exists(f'{OUT}/done.txt') else set()
specs=[json.loads(l) for l in open(at.SPECS) if l.strip()]
specs=[s for s in specs if s.get('spec') and (s['spec'].get('target') in (None,'STOCKS'))]
if ONLY: specs=[s for s in specs if s['rule_id'] in ONLY]
specs=[s for s in specs if s['rule_id'] not in done][:MAXR]
print('rules this run',len(specs))
D=at.data('STOCKS'); ns=at.namespace(D); C=D['c']; ix=C.index; cols=list(C.columns)
turn=(D['c']*D['v']).rolling(120,min_periods=60).median(); rk=turn.rank(axis=1,ascending=False).values
L=pd.read_csv(f'{U}/u1000/list1000.csv').set_index('symbol').industry if os.path.exists(f'{U}/u1000/list1000.csv') else pd.Series(dtype=str)
if CLEAN:   # list1000 me sirf aaj ke share; band share ke liye info.csv / dead_sector_ai
    _x=pd.concat([pd.read_csv(f'{ROOT}/data/fund/dead_sector_ai.csv')[['symbol','sector']],pd.read_csv(f'{ROOT}/data/fund/info.csv')[['symbol','sector']]]).dropna().drop_duplicates('symbol',keep='last').set_index('symbol').sector
    L=pd.concat([L.dropna(),_x[~_x.index.isin(L.dropna().index)]])
GM={'TOP50':rk<=50,'LARGE':rk<=100,'MID':(rk>100)&(rk<=250),'SMALL':rk>250} if not CLEAN else {'TOP50':rk<=50,'LARGE':rk<=100,'MID':(rk>100)&(rk<=250),'SMALL':(rk>250)&(rk<=1000),'MICRO':rk>1000}
COSTM=np.where(rk<=100,0.30,np.where(rk<=250,0.50,0.80)) if CLEAN else 0.25   # round-trip %, size ke hisaab se
ONM=D['on'].values if CLEAN else None
LOCK=((D['c']>=D['h']*0.999)&(D['c'].pct_change()>=0.045)).values if CLEAN else None
EWCUM=[]
if CLEAN:
    _r=(C.pct_change().where(D['on'])).values
    for _g in (rk<=100,(rk>100)&(rk<=250),(rk>250)&(rk<=1000),rk>1000):
        _e=np.nan_to_num(np.nanmean(np.where(_g,_r,np.nan),axis=1)); EWCUM.append((_g,np.cumprod(1+_e)))
for ind in L.dropna().unique():
    m=np.array([L.get(c)==ind for c in cols]); 
    if m.sum()>=8: GM['IND:'+ind[:24]]=np.repeat(m[None,:],len(ix),0)
pidx={p:(ix>=pd.Timestamp(a))&(ix<=pd.Timestamp(b)) for p,a,b in PER}
def tstat(x): return float(np.mean(x)/(np.std(x,ddof=1)/np.sqrt(len(x)))) if len(x)>2 and np.std(x)>0 else 0.0
def nonover(days,hold):
    out=[];last=-10**9
    for d in days:
        if d>=last+hold: out.append(d); last=d
    return np.array(out,dtype=int)
def share_scan(S,R,allm,hold):
    res={}
    for j in range(S.shape[1]):
        days=np.where(S[:,j])[0]
        if len(days)<12: continue
        tk=nonover(days,hold); ed=R[tk,j]-allm[tk]; ok=np.isfinite(ed); tk,ed=tk[ok],ed[ok]
        r={}
        for p,_,_ in PER:
            m=pidx[p][tk]; x=ed[m]; r[p]=(len(x),float(np.mean(x)) if len(x) else np.nan,tstat(x))
        res[cols[j]]=r
    return res
def passes(r): 
    d,v=r['DISC'],r['VAL']; return d[0]>=8 and d[1]>=0.5 and d[2]>=2 and v[0]>=4 and v[1]>0
G=[];SP=[];SUMM=[]
t0=time.time()
for k,s in enumerate(specs):
    sp=dict(s['spec']); rid=s['rule_id']
    try:
        S=at.ev(sp['entry'],ns,C).values
        R,hold=at.simulate(D,ns,sp); 
        if sp.get('side')=='short': pass
        S=S&np.isfinite(R)
        if CLEAN: S=S&ONM&(np.nan_to_num(rk,nan=1e9)<=2000)&~LOCK   # r345: upper-circuit jaisa din (close=high, +4.5%+) par close me kharid mumkin nahi
        if CLEAN:   # r340: benchmark = usi share ke size-group ka EW buy&hold usi daur (t -> t+nikas din); purana 'random share par wahi nikas' benchmark ~0.1% hawa deta tha
            KX=at.simulate.last_kx.astype(int); ti=np.arange(len(ix))[:,None]; xi=np.clip(ti+np.maximum(KX,1),0,len(ix)-1)
            B=np.full(R.shape,np.nan)
            for gm_,cu in EWCUM: B=np.where(gm_,(cu[xi]/cu[ti]-1)*100,B)
            R=R-B
        R=R-COSTM
        allm=np.zeros(len(ix)) if CLEAN else np.nanmean(R,axis=1)   # CLEAN: benchmark aur kharch pehle hi R me (purane me kharch allm se kat jata tha)
        # groups
        gpass=[]
        for g,gm in GM.items():
            Sg=S&gm; days=np.where(Sg.any(axis=1))[0]; tk=nonover(days,hold)
            if len(tk)<20: continue
            val=np.array([np.nanmean(np.where(Sg[d],R[d],np.nan)) for d in tk]); ed=val-allm[tk]
            row=dict(rule_id=rid,key=s.get('key'),group=g,hold=hold)
            for p,_,_ in PER:
                m=pidx[p][tk]; x=ed[m]; row[f'{p}_n']=int(m.sum()); row[f'{p}_edge']=round(float(np.nanmean(x)),3) if m.sum() else np.nan; row[f'{p}_t']=round(tstat(x[np.isfinite(x)]),2)
            row['GROUP_PASS']=bool((row['DISC_edge'] or 0)>=0.3 and row['DISC_t']>=2 and (row['VAL_edge'] or -1)>0)
            G.append(row); 
            if row['GROUP_PASS'] and CLEAN and not (row['HOLD_n']>=10 and (row['HOLD_edge'] or -1)>0): row['GROUP_PASS']=False   # saaf robot: holdout bhi + chahiye
            if row['GROUP_PASS']: gpass.append(f"{g}(V{row['VAL_edge']:+.2f}/H{row['HOLD_edge'] if row['HOLD_n'] else 'na'})")
        # per share + placebo
        res=share_scan(S,R,allm,hold); real=[c for c,r in res.items() if passes(r)]
        plac=[]
        for _ in range(3):
            sh=rng.integers(250,len(ix)-250); Sp=np.roll(S,sh,axis=0); Sp&=np.isfinite(R)
            plac.append(sum(passes(r) for r in share_scan(Sp,R,allm,hold).values()))
        pm=float(np.mean(plac))
        for c in real:
            r=res[c]; SP.append(dict(rule_id=rid,key=s.get('key'),share=c,industry=L.get(c,''),DISC_n=r['DISC'][0],DISC_edge=round(r['DISC'][1],2),DISC_t=round(r['DISC'][2],2),
                                     VAL_n=r['VAL'][0],VAL_edge=round(r['VAL'][1],2),HOLD_n=r['HOLD'][0],HOLD_edge=round(r['HOLD'][1],2) if r['HOLD'][0] else np.nan,placebo_avg=pm,real_count=len(real)))
        verdict='SUCCESS' if (gpass or len(real)>=max(5,2.5*pm+2)) else 'FAIL'
        SUMM.append(dict(rule_id=rid,key=s.get('key'),groups_pass=';'.join(gpass),shares_pass=len(real),placebo=round(pm,1),verdict=verdict))
        print(k,rid,verdict,len(real),round(pm,1),gpass[:3],round(time.time()-t0),'s',flush=True)
    except Exception as e:
        SUMM.append(dict(rule_id=rid,key=s.get('key'),groups_pass='',shares_pass=0,placebo=0,verdict='ERROR '+str(e)[:60]))
    done.add(rid)
def app(df,fn):
    if not len(df): return
    p=f'{OUT}/{fn}'; df.to_csv(p,mode='a',header=not os.path.exists(p),index=False)
app(pd.DataFrame(G),'groups.csv'); app(pd.DataFrame(SP),'shares_pass.csv'); app(pd.DataFrame(SUMM),'rules_summary.csv')
open(f'{OUT}/done.txt','w').write('\n'.join(sorted(done)))
A=pd.read_csv(f'{OUT}/rules_summary.csv')
lines=['# Group + per-share re-test — robot ('+time.strftime('%Y-%m-%d')+')'+(' — SAAF data (survfree, delisted sahit, size-kharch, group-EW benchmark, holdout shart)' if CLEAN else ''),'',f'Niyam jaanche: {len(A)} | SUCCESS (koi group ya kai shares par, placebo se zyada): {(A.verdict=="SUCCESS").sum()} | FAIL: {(A.verdict=="FAIL").sum()}','',
       '## SUCCESS list (aage Claude judge kare; holdout column dekho)','']+[f"- {r.rule_id} {r.key}: groups [{r.groups_pass}] | shares {r.shares_pass} (tukke se ~{r.placebo})" for r in A[A.verdict=='SUCCESS'].itertuples()]+\
      ['','## FAIL list (kahin nahi chala — kisi group me bhi nahi, shares placebo jitne)','']+[f"- {r.rule_id} {r.key}" for r in A[A.verdict=='FAIL'].itertuples()]
open(f'{OUT}/summary.md','w').write('\n'.join(lines)+'\n'); print('\n'.join(lines[:30]))
