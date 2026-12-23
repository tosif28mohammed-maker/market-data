"""r403 (23 Dec 2026 deep, r401 se): IPO-LH paper (r335 A: listing-din close ke upar pehla close, 120 din me) ke signal ko listing-din issue price se upar/neeche band hone se baanto.
PEHLE LIKHA: guard (listing-din issue se neeche band ho to IPO-LH sauda nahi) tab jab DEV me us group ka 120d excess, baaki se >=3 ank kam aur group khud <=-1. Warna nahi."""
import sys,json,glob;sys.path.insert(0,'/home/claude/market-data/study/champion')
from ev_lib import *
src=open('/home/claude/market-data/study/research/r335_ipo_survfree/r335.py').read().split("sy=list(SER)")[0].split('"""',2)[2]
exec(src)
K=pd.read_csv('/home/claude/market-data/study/research/r401_ipo_kaggle/r401_ipos.csv.gz');lg=K.drop_duplicates('sym').set_index('sym').lg
A=G['A'];neg=[e for e in A if lg.get(e[0],np.nan)<0];pos=[e for e in A if lg.get(e[0],np.nan)>=0];na=[e for e in A if not lg.get(e[0],np.nan)==lg.get(e[0],np.nan)]
print('A signal',len(A),'| listing<issue',len(neg),'>=issue',len(pos),'pata nahi',len(na))
for lab,E in (('A sab',A),('A listing<issue',neg),('A listing>=issue',pos)):
    for part in ('dev','hold'): p.ev(E,(60,120,250),part=part,lab=lab)
