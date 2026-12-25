"""PAPER BOOK 'CHAMPION-3' (r321, 18 Dec 2026): 1/3 NIFTYBEES + 1/3 COMBO20 + 1/3 GOLDBEES. Asli paisa nahi. Virtual Rs 10 lakh.
Niyam (pehle se tay; badlaav sirf d06 guardrail se):
 COMBO20: aaj ki F&O list (data/fo_lots.csv, index chhodkar; liquidity D nahi), >=250 din; score = rank(12-1 mahine chaal) + rank(kam 250-din utaar-chadhaav). Top 20 barabar; purana share tab tak raho jab tak rank 40 me hai.
 Signal mahine ke aakhri kaam-din ke close par, sauda AGLE din ke close par. Chhoota mahina agle run par poora hota hai (mom_paper ki 17 Dec wali galti na ho).
 Teeno hisse Janvary me ek baar barabar. Kharch 0.15% har taraf. Hisaab adj-close ke anupaat se (split/dividend sambhal jaate). Shadow: NIFTYBEES akela, 2/3 Nifty+1/3 gold.
Ummeed (survivorship-free 2011-26, net): CAGR ~14%, sabse badi giravat ~-21%. COMBO 2024-07 se Nifty se peeche chal raha hai — isliye ye jaanch hai, pakka nahi.
Out: paper/champion_state.json, paper/champion_history.csv, paper/champion_trades.csv, paper/champion_report.md"""
import os,json,time,datetime as dt,numpy as np,pandas as pd,yfinance as yf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=f'{R}/paper';SF=f'{P}/champion_state.json';C=.0015;CAP=1_000_000
IX={'NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','SENSEX','BANKEX'};L=[s for s in pd.read_csv(f'{R}/data/fo_lots.csv').symbol if s not in IX and 'NIFTY' not in s]
D_=set(l.strip() for l in open(f'{P}/avoid_liquidity_D.txt') if l.strip() and not l.startswith('#')) if os.path.exists(f'{P}/avoid_liquidity_D.txt') else set();L=[s for s in L if s not in D_]
st=json.load(open(SF)) if os.path.exists(SF) else dict(date=None,sig=None,pending=None,year=None,combo={},cash=0.,N=0.,G=0.,shN=CAP,sh23=[CAP*2/3,CAP/3],started=False)
def get(sy):
    o={}
    for i in range(0,len(sy),80):
        x=sy[i:i+80];df=None
        for a in range(3):
            try: df=yf.download([f'{s}.NS' for s in x],period='2y',interval='1d',auto_adjust=True,progress=False,threads=True,group_by='ticker');break
            except Exception as e: print(e);time.sleep(8)
        if df is None: continue
        for s in x:
            try: c=df[f'{s}.NS']['Close'].dropna()
            except Exception: continue
            if len(c): c.index=pd.to_datetime(c.index).tz_localize(None).normalize();o[s]=c
    return pd.DataFrame(o).sort_index()
A=get(sorted(set(L)|set(st['combo'])|{'NIFTYBEES','GOLDBEES'}));assert {'NIFTYBEES','GOLDBEES'}<=set(A) and A.shape[1]>150,'data adhoora — kitaab nahi chhui'
# 23 Dec fix: Yahoo kabhi aakhri dino ki row adhoori deta hai (21 Dec raat: data 17 Dec par ruka, kitaab ki tareekh PEECHHE chali gayi).
# (1) NIFTYBEES ki aakhri tareekh par jo share khaali hain unhe ek-ek karke dobara lo; (2) tareekh kabhi peeche nahi.
# 25 Dec fix: 24 Dec run me batch download ne NIFTYBEES ki 24 Dec row nahi di (baaki robot ko mili) -> dono ETF hamesha ek-ek karke bhi lo
for s in ('NIFTYBEES','GOLDBEES'):
    try:
        c=yf.Ticker(f'{s}.NS').history(period='2y',auto_adjust=True)['Close'].dropna();c.index=pd.to_datetime(c.index).tz_localize(None).normalize();c=c[~c.index.duplicated(keep='last')]
        A=A.reindex(A.index.union(c.index));A[s]=A[s].combine_first(c)
    except Exception as e: print(s,e)
print('index aakhri',A.index[-1].date(),'| NIFTYBEES aakhri',A['NIFTYBEES'].dropna().index[-1].date())
Tn=A['NIFTYBEES'].dropna().index[-1];miss=[s for s in A.columns if pd.isna(A.at[Tn,s])]
if A.loc[Tn].notna().mean()<=.6 and miss:
    print('aakhri din adhoora, dobara:',len(miss))
    for s in miss:
        try:
            c=yf.Ticker(f'{s}.NS').history(period='2y',auto_adjust=True)['Close'].dropna();c.index=pd.to_datetime(c.index).tz_localize(None).normalize();c=c[~c.index.duplicated(keep='last')]
            A=A.reindex(A.index.union(c.index));A[s]=A[s].combine_first(c)
        except Exception as e: print(s,e)
_cut=(lambda n:pd.Timestamp(n.date())+pd.Timedelta(days=0 if n.hour*60+n.minute<945 else 1))(pd.Timestamp.now('UTC').tz_localize(None)+pd.Timedelta(hours=5,minutes=30))   # 25 Dec: bazaar ke dauraan (IST 15:45 se pehle) aaj ki adhoori row mat lo
A=A[A.index<_cut]
A=A[A['NIFTYBEES'].notna()&(A.notna().mean(axis=1)>.6)];F=A.ffill(limit=5);T=A.index[-1];log=[]
print('aakhri din',T.date(),'| NIFTYBEES aakhri',Tn.date(),'| bhare',round(float(A.loc[T].notna().mean()),2))
if st['date'] and str(T.date())<st['date']: print(f'data {T.date()} kitaab ki tareekh {st["date"]} se purana — kitaab nahi chhui');raise SystemExit(0)   # 24 Dec: ye galti nahi, fail mail na bane
if st['date']==str(T.date()): print('pehle hi hua',T);raise SystemExit
def g(s):   # pichhli tareekh se aaj tak anupaat
    p=F[s][F.index<=st['date']].dropna();n=F[s].dropna();return float(n.iloc[-1]/p.iloc[-1]) if len(p) and len(n) else 1.0
if st['started']:
    for s in st['combo']: st['combo'][s]*=g(s) if s in F else 1.0
    a,b=g('NIFTYBEES'),g('GOLDBEES');st['N']*=a;st['G']*=b;st['shN']*=a;st['sh23']=[st['sh23'][0]*a,st['sh23'][1]*b]
def signal(d):
    H=F[F.index<=d][L if set(L)<=set(F) else [s for s in L if s in F]];ok=H.iloc[-251:].notna().sum()>=235;H=H[ok[ok].index];r=H.pct_change(fill_method=None).iloc[-250:]
    s=((H.iloc[-22]/H.iloc[-251]-1).rank(pct=True)+(-r.std()).rank(pct=True)).dropna().sort_values(ascending=False).index.tolist()
    k=[x for x in s[:40] if x in st['combo']][:20];return k+[x for x in s if x not in k][:20-len(k)]
if st['pending'] and str(T.date())>st['pending']['date']:
    pk=st['pending']['names']
    if not st['started'] or st['year']!=T.year:
        tot=CAP if not st['started'] else st['N']+st['G']+st['cash']+sum(st['combo'].values());ct=sum(st['combo'].values())+st['cash']
        fee=C*(tot if not st['started'] else sum(abs(x-tot/3) for x in (st['N'],st['G'],ct)));tot-=fee;f=tot/3/ct if ct else 0;st['N']=st['G']=tot/3
        st['combo']={s:v*f for s,v in st['combo'].items()};st['cash']=st['cash']*f if ct else tot/3;st['sh23']=[sum(st['sh23'])*2/3,sum(st['sh23'])/3];st['year']=T.year;log.append('teeno hisse barabar')
    for s in [x for x in st['combo'] if x not in pk]: v=st['combo'].pop(s);st['cash']+=v*(1-C);log.append(f'BECH {s} Rs{v:,.0f}')
    tg=(st['cash']+sum(st['combo'].values()))/20
    for s in pk:
        if s not in st['combo']: x=min(tg,st['cash']);st['cash']-=x;st['combo'][s]=x*(1-C);log.append(f'KHARID {s} Rs{x:,.0f}')
    st['pending']=None;st['started']=True
nb=T+pd.offsets.BDay(1);M=T if nb.month!=T.month else F.index[F.index<T.replace(day=1)][-1];mk=str(M.date())[:7]
if st['sig'] is None: st['pending']=dict(date=str(T.date()),names=signal(T));st['sig']=mk
elif mk>st['sig']: st['pending']=dict(date=str(T.date()),names=signal(M));st['sig']=mk
st['date']=str(T.date());cv=st['cash']+sum(st['combo'].values());tot=st['N']+st['G']+cv if st['started'] else CAP
json.dump(st,open(SF,'w'),indent=1);h=f'{P}/champion_history.csv';o=pd.read_csv(h) if os.path.exists(h) else pd.DataFrame()
pd.concat([o,pd.DataFrame([dict(date=st['date'],champion=round(tot),nifty_hissa=round(st['N']),combo_hissa=round(cv),gold_hissa=round(st['G']),sirf_nifty=round(st['shN']),nifty23_gold13=round(sum(st['sh23'])))])]).to_csv(h,index=False)
if log:
    t=f'{P}/champion_trades.csv';pd.concat([pd.read_csv(t) if os.path.exists(t) else pd.DataFrame(),pd.DataFrame(dict(date=st['date'],sauda=log))]).to_csv(t,index=False)
w=['# CHAMPION-3 paper — '+st['date']+' (asli paisa nahi)',f"- Kitaab Rs {tot:,.0f} (shuru Rs 10,00,000) | sirf Nifty Rs {st['shN']:,.0f} | 2/3 Nifty+1/3 gold Rs {sum(st['sh23']):,.0f}",f"- Hisse: Nifty {st['N']:,.0f}, COMBO20 {cv:,.0f} (nakad {st['cash']:,.0f}), gold {st['G']:,.0f}",'- COMBO share: '+', '.join(f'{s} {v:,.0f}' for s,v in st['combo'].items()),'- Agle din ka sauda: '+(', '.join(st['pending']['names']) if st['pending'] else 'koi nahi'),'- Aaj: '+('; '.join(log) or 'koi sauda nahi')]
open(f'{P}/champion_report.md','w').write('\n'.join(w)+'\n');print('\n'.join(w))
