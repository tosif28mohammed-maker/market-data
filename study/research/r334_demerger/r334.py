"""r334 (19 Dec 2026) — AI-42641A: 'demerger se alag hui company ko listing ke 6-12 mahine baad kharido, 3-5 saal rakho' (karan: index/fund majboori me bechte hain).
PEHLE LIKHA: child = NSE corporate_actions ke DEMERGER/SCHEME (2015-26) ke baad aayi nayi company (haath se jodi, naam-mel; list CH). Kharid: (A) pehle din close (B) 125 din baad (C) 250 din baad.
Parent (D) ex-date ke agle din. Excess = usi din usi turnover-tercile ke sab share. PASS: B ya C ka 250/500 din excess >0, median >0, t>=3 (4 roop -> BH), portfolio NIFTYBEES se +3pp; tabhi holdout.
Seema: 2015 se pehle demerger list nahi; CH me chhoti companiyan chhoot sakti hain (niche chhoote parent ki ginti)."""
import sys;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
CH="""IDFCBANK:IDFC ADANITRANS:ADANIENT ARVINFRA:ARVIND MAJESCO:MASTEK JSLHISAR:JSL NIRVIKARA:BALKRISIND MAXVIL:MFSL MAXINDIA:MFSL CROMPTON:CGPOWER TCIEXP:TCI JITFINFRA:JINDALSAW FRETAIL:FEL BIGBLOC:MOHITIND TMRVL:MANDHANA SMSLIFE:SMSPHARMA
ABCAPITAL:GRASIM TIINDIA:TIFIN 5PAISA:IIFL DNAMEDIA:ZEEMEDIA SPTL:SINTEX SUNDARMHLD:SUNDARMFIN LASA:OMKARCHEM PRAXIS:FRETAIL ORIENTELEC:ORIENTPPR ADANIGREEN:ADANIENT SOLARA:STAR TALWGYM:TALWALKARS ADANIGAS:ADANIENT NILASPACES:NILAINFRA
VIKASMCORP:VIKASECO CESCVENT:CESC SPENCERS:CESC ANUP:ARVIND ARVINDFASN:ARVIND KPITTECH:BSOFT IIFLWAM:IIFL IIFLSEC:IIFL FLUOROCHEM:GFLLIMITED GREENPANEL:GREENPLY SHIL:AGI HEMIPROP:TATACOMM AARTISURF:AARTIIND POWERINDIA:ABB SUVENPHAR:SUVEN
BOROLTD:BORORENEW NDRAUTO:SHARDAMOTR FAIRCHEMOR:PRIVISCL MAXHEALTH:MAXINDIA MAXIND:MAXINDIA TARC:ANANTRAJ DEEPINDS:DEEPENR SUVIDHAA:CCAVENUE JUBLINGREA:JUBLPHARMA IWEL:GFLLIMITED GMRP&UI:GMRAIRPORT MSUMI:MOTHERSON DBOL:DHAMPURSUG TIPSFILMS:TIPSMUSIC
PPLPHARMA:PEL KAMOPAINTS:KAMDHENU BLAL:BEML AARTIPHARM:AARTIIND NSLNISP:NMDC RHL:AHLEAST REDTAPE:MIRZAINT SCILAL:SCI GHCLTEXTIL:GHCL TREL:ALLCARGO ATL:ALLCARGO NUVAMA:EDELWEISS NIITMTS:NIITLTD VLEGOV:VAKRANGEE JIOFIN:RELIANCE DIGIDRIVE:SAREGAMA
MAXESTATES:MAXVIL BAJEL:BAJAJELEC SUNCLAY:TVSHLTD BOROSCI:BOROLTD RAYMONDLSL:RAYMOND SANOFICONR:SANOFI OCCLLTD:OCCL REVATHIEQU:SEMAC ODIGMA:CCAVENUE ONESOURCE:STAR ITCHOTELS:ITC ROSSTECH:ROSSELLIND ENRIN:SIEMENS BLUSPRING:QUESS DIGITIDE:QUESS
STLNETWORK:STLTECH CHEMBONDCH:CHEMBOND RAYMONDREL:RAYMOND ABLBL:ABFRL ADVENTHTL:DBREALTY TMCV:TMPV SKFINDUS:SKFINDIA KWIL:HINDUNILVR DGCONTENT:HTMEDIA BIRLATYRE:KESORAMIND DCMNVL:DCM RBL:RICOAUTO"""
p=P();f=p.ON.idxmax();has=p.ON.any()
# naam badalne par 'pehla din' naya dikhta hai -> isliye sirf haath se chuni list
K={c:q for c,q in (w.split(':') for w in CH.split())};K={c:q for c,q in K.items() if c in p.pos and has[c] and f[c]>pd.Timestamp('2015-03-01')}
print('child mile',len(K),'| na mile:',[c for c in (w.split(':')[0] for w in CH.split()) if c not in K])
c=pd.read_csv('/home/claude/survfree/adj/corporate_actions.csv.gz',low_memory=False);c=c[(c.KIND=='DEMERGER')|(c.KIND=='SCHEME')&~c.SUBJECT.str.contains('Bonus|Amalg',na=False)].drop_duplicates(['SYMBOL','EX_DATE'])
print('ghoshna parent',len(c),'jinka child mila',c.SYMBOL.isin(K.values()).sum())
def at(n): # n-va trading din
    o=[]
    for s in K:
        i=p.D.searchsorted(f[s])+n-1
        if i<len(p.D): o.append((s,p.D[max(i,0)]))
    return o
H=(20,60,120,250,500,750)
print('saal',pd.Series([f[s].year for s in K]).value_counts().sort_index().to_dict())
p.ev(at(0),H,lab='A child, pehla din')
for n in (60,125,250): p.ev(at(n),H[1:],lab=f'child, {n} din baad')
for a in (('2015','2020'),('2020','2024-07')): p.ev(at(125),(250,500),lab=f'B 125d, {a[0]}-{a[1]}',per=a)
pa=[(s,pd.Timestamp(d)) for s,d in zip(c.SYMBOL,c.EX_DATE)];p.ev(pa,H,lab='D parent, ex ke baad')
pk=[(s,pd.Timestamp(d)) for s,d in zip(c.SYMBOL,c.EX_DATE) if s in K.values()];p.ev(pk,H,lab='D2 parent (child list hua)')
for n in (1,125,250):
    for h in (250,500): p.port(at(n),h,K=20,a='2016-01-01',lab=f'child {n}d baad')
    p.trade(at(n),.2,.5,500,lab=f'child {n}d')
p.port(pk,250,K=20,a='2016-01-01',lab='parent')
# sabse bade vijeta hatakar
f_,b_=p.fwd(500);x=[]
for s,d in at(125):
    i=p.D.searchsorted(d,side='right')
    if i+500<len(p.D) and p.D[i+500]<HOLD and p.L.iat[i,p.pos[s]]: x.append((f_[i,p.pos[s]]-b_[i,max(1,p.Q.iat[i,p.pos[s]])],s))
x.sort(reverse=True);print('500d top',[(s,round(v*100)) for v,s in x[:6]],'neeche',[(s,round(v*100)) for v,s in x[-5:]],'top3 bina ausat',round(np.mean([v for v,_ in x[3:]])*100,1))
