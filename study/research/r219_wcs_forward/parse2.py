import re,glob,csv
B='/home/claude/market-data/study/experts/books/'
row=re.compile(r"^\s*(\d{1,3})\.?\s+([A-Za-z&][A-Za-z0-9&'().,\-/ ]*?[A-Za-z.)'])\s{2,}(-?[\d,.].*)$")
def num(t):
    try: return float(t.replace(',',''))
    except: return None
out=[]
for f in sorted(glob.glob(B+'motilal_wcs_*.txt')):
    m=re.search(r'wcs_(\d+)_(\d{4})_(\d{2})',f); n=int(m.group(1)); end=2000+int(m.group(3))
    L=open(f,errors='ignore').read().split('\n')
    heads=[(i,l) for i,l in enumerate(L) if re.match(r'^\s*appendix\s*(i{1,3}|\d)\b',l,re.I) and '....' not in l]
    for k,(i,l) in enumerate(heads):
        low=l.lower()
        if 'biggest' not in low or 'speed' in low or 'consisten' in low or '1995' in l: continue
        j=heads[k+1][0] if k+1<len(heads) else i+80
        for x in L[i+1:j]:
            r=row.match(x)
            if not r: continue
            t=r.group(3).split()
            out.append(dict(wcs=n,end=end,rank=int(r.group(1)),name=r.group(2).strip(),price_cagr=num(t[2]) if len(t)>2 else None,
                 roe_end=num(t[-4]) if len(t)>=6 else None,pe_end=num(t[-2]) if len(t)>=6 else None))
w=csv.DictWriter(open('wcs_pe.csv','w',newline=''),fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
import pandas as pd; d=pd.DataFrame(out); print(d.groupby('wcs')[['pe_end','roe_end','price_cagr']].agg(['count','median']))
