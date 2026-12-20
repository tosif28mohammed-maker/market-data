"""NEWS EDGE jaanch (20 Dec 2026, Tosif: 'news, experts, channels se andaza — par kya sach me kaam aata hai?').
data/news/sorted_*.csv (Groq ne roz chhanti headlines: share, disha +/-, taakat 1-5, kind fact/rumour/opinion) -> har share-khabar ka
agle din close se 1/5/20 kaarobaari din ka return MINUS usi daur ka sab-share EW (data/daily_all). Ek share-din ek baar (sabse taakatwar khabar).
Kharid khabar ke din ke BAAD wale din close par (khabar ka asar pehle hi aa chuka ho sakta hai — wahi to jaanchna hai).
Out: data/news_edge.md + data/news_edge_events.csv. Har hafte robot dobara chalata hai; 100+ ghatna hone tak sirf 'shuruati' maano."""
import os,glob,numpy as np,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a=pd.read_csv(f'{R}/data/daily_all/close.csv.gz',index_col=0,parse_dates=True).sort_index();D=a.index
r=a.pct_change(fill_method=None).where(lambda x:x.abs()<.5);ew=r.mean(axis=1)
rows=[]
for f in sorted(glob.glob(f'{R}/data/news/sorted_*.csv')):
    try: x=pd.read_csv(f)
    except Exception: continue
    x=x[x.relevant.astype(str).str.lower().eq('true')&x.stocks.notna()&x.direction.isin(['positive','negative'])]
    for _,z in x.iterrows():
        try: pub=pd.to_datetime(z.published,utc=True).tz_convert('Asia/Kolkata').tz_localize(None)
        except Exception: continue
        for s in str(z.stocks).replace(';',',').split(','):
            s=s.strip().upper()
            if s in a.columns: rows.append(dict(sym=s,pub=pub,dir=1 if z.direction=='positive' else -1,strength=int(z.strength) if str(z.strength).isdigit() else 0,kind=str(z.kind),title=str(z.title)[:120]))
E=pd.DataFrame(rows)
if not len(E): print('koi ghatna nahi');raise SystemExit
E['day']=E.pub.dt.normalize();E=E.sort_values('strength').drop_duplicates(['sym','day','dir'],keep='last')
out=[]
for _,e in E.iterrows():
    i=D.searchsorted(e.day+pd.Timedelta(hours=15,minutes=30) if e.pub.hour<15 else e.day+pd.Timedelta(days=1));  # khabar din ka index
    if i>=len(D): continue
    d0=i if D[i].normalize()>=e.day else i   # khabar wala (ya agla) kaarobaari din
    rec=dict(e);rec['d0']=D[d0]
    rec['same_day']=(r[e.sym].iloc[d0]-ew.iloc[d0])*100 if d0<len(D) else np.nan
    for h in (1,5,20):
        j=d0+h
        if j<len(D) and a[e.sym].iloc[d0]==a[e.sym].iloc[d0]: rec[f'x{h}']=((a[e.sym].iloc[j]/a[e.sym].iloc[d0]-1)-((1+ew.iloc[d0+1:j+1]).prod()-1))*100
    out.append(rec)
O=pd.DataFrame(out);O.to_csv(f'{R}/data/news_edge_events.csv',index=False)
L=[f'# News edge — {D[-1].date()} (Groq-chhanti khabar -> aage ka return, sab-share EW se upar/neeche; kharid khabar-din ke close ke BAAD)','',f'Ghatna {len(O)} | din {O.d0.nunique()} | (100+ ghatna aur 3+ mahine se pehle nateeja sirf shuruati)','']
def row(lab,x):
    s=f'- {lab}: n{len(x)} | khabar-din {x.same_day.mean():+.2f}%'
    for h in (1,5,20):
        c=f'x{h}'
        if c in x and x[c].notna().sum()>=5: v=x[c].dropna();s+=f' | {h}d {v.mean():+.2f}% (t {v.mean()/v.std()*len(v)**.5:.1f}, n{len(v)})'
    return s
for d,lab in ((1,'ACHHI khabar'),(-1,'BURI khabar')):
    x=O[O.dir==d];L.append(row(lab+' (sab)',x))
    for k in ('fact','rumour','opinion'): 
        y=x[x.kind==k]
        if len(y)>=5: L.append(row(f'  {lab} — {k}',y))
    y=x[x.strength>=4]
    if len(y)>=5: L.append(row(f'  {lab} — taakat 4-5',y))
L+=['','Padhne ka tareeka: agar ACHHI khabar ke baad 5d/20d + aur t>2 ho to khabar se kharid ka edge; agar khabar-din hi sab asar aa gaya aur baad me 0/ulta, to khabar ke peeche bhaagna bekaar.']
open(f'{R}/data/news_edge.md','w').write('\n'.join(L)+'\n');print('\n'.join(L))
