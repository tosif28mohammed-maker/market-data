import re,glob,os,csv
B='/home/claude/market-data/study/experts/books/'
row=re.compile(r"^\s*(\d{1,3})\.?\s+([A-Za-z&][A-Za-z0-9&'().,\-/ ]*?[A-Za-z.)'])\s{2,}-?[\d,.]+")
out=[]
for f in sorted(glob.glob(B+'motilal_wcs_*.txt')):
    m=re.search(r'wcs_(\d+)_(\d{4})_(\d{2})',f); n=int(m.group(1)); end=2000+int(m.group(3))
    L=open(f,errors='ignore').read().split('\n')
    heads=[(i,l) for i,l in enumerate(L) if re.match(r'^\s*appendix\s*(i{1,3}|\d)\s*[:\-]',l,re.I) or re.match(r"^\s*appendix\s*(i{1,3}|\d)\b.*(wealth|creators)",l,re.I)]
    for k,(i,l) in enumerate(heads):
        low=l.lower()
        if '....' in l or 'methodology' in low: continue
        typ='biggest' if 'biggest' in low and 'speed' not in low and 'consisten' not in low else 'fastest' if ('fastest' in low or 'speed' in low) else None
        if 'alphabet' in low or 'consisten' in low: typ=None
        if typ is None: continue
        if '1995' in l: continue  # WCS25 special long-term list
        j=heads[k+1][0] if k+1<len(heads) else min(len(L),i+80)
        for x in L[i+1:j]:
            r=row.match(x)
            if r and 1<=int(r.group(1))<=100: out.append(dict(wcs=n,end=end,list=typ,rank=int(r.group(1)),name=r.group(2).strip()))
import collections
c=collections.Counter((o['wcs'],o['list']) for o in out)
for k in sorted(c): print(k,c[k])
w=csv.DictWriter(open('wcs_lists.csv','w',newline=''),fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
