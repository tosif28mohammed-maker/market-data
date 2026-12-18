"""Robot (18 Dec 2026, r327): MID+SMALL me kabhi rahe 2,082 share (jyadatar delisted/naam badla) jinka sector hume nahi pata -> muft AI (Groq/Gemini) se NSE industry label. AI ANDAZA hai (sirf kaha-suna); anjaan = UNKNOWN.
In: study/research/r327_survfree_allnse/dead_need_sector.csv -> Out: data/fund/dead_sector_ai.csv (symbol, sector, company, confidence). Run par 40 batch x 20, baaki agli baar."""
import os,csv,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ai_client as A
R=A.ROOT;OUT=R+'/data/fund/dead_sector_ai.csv'
SEC=['Automobile and Auto Components','Capital Goods','Chemicals','Construction','Construction Materials','Consumer Durables','Consumer Services','Diversified','Fast Moving Consumer Goods','Financial Services','Forest Materials','Healthcare','Information Technology','Media Entertainment & Publication','Metals & Mining','Oil Gas & Consumable Fuels','Power','Realty','Services','Telecommunication','Textiles','UNKNOWN']
done={r['symbol'] for r in csv.DictReader(open(OUT))} if os.path.exists(OUT) else set()
todo=[r for r in csv.DictReader(open(R+'/study/research/r327_survfree_allnse/dead_need_sector.csv')) if r['symbol'] not in done]
new=not os.path.exists(OUT);f=open(OUT,'a',newline='');w=csv.writer(f);new and w.writerow(['symbol','sector','company','confidence']);fail=0
for b in range(0,min(len(todo),40*20),20):
    p=todo[b:b+20];q='NSE India stock symbols (many delisted or renamed) with first/last trading dates. For each give the company name and its NSE macro sector, exactly one of: '+'; '.join(SEC)+'. If you are not sure which company the symbol was, use UNKNOWN. Do not guess from letters alone. Return JSON {"items":[{"symbol":"","company":"","sector":"","confidence":"high|medium|low"}]}.\n'+'\n'.join(f"{r['symbol']} {r['pehla']}..{r['aakhri']}" for r in p)
    t,m=A.groq(q,json_out=True,max_tokens=6000)
    if t is None: t,m=A.gemini(q,json_out=True)
    j=A.parse_json(t) or {};ok={r['symbol'] for r in p};n=0
    for x in j.get('items',[]) if isinstance(j,dict) else []:
        if x.get('symbol') in ok and x.get('sector') in SEC: w.writerow([x['symbol'],x['sector'],str(x.get('company',''))[:60],x.get('confidence','')]);ok.discard(x['symbol']);n+=1
    f.flush();print(b,m,n,flush=True);fail=0 if n else fail+1
    if fail>=3: break
