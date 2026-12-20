"""r349 (20 Dec 2026) — PLAYBOOK me ek hi sector ki bheed: 18 Dec ke MID top-15 me ~7 pharma/healthcare. Sector-seema (cap) se jokhim ghatta hai kya? + gayab (delisted) share ka tanaav-test.
KARAN: momentum ek sector me bhar jata hai -> ek khabar (jaise US tariff) se poori kitaab girti; seema = muft ka bikhraav, par momentum ka bada hissa khud sector-momentum hai -> return ghat sakta hai.
NIYAM PEHLE LIKHA: N15, buffer 30. Mukhya roop: ek sector me max 4/15 (yfinance ke 11 bade sector); aas-paas 3 aur 5. Seema rakhne aur naya lene dono par lagti hai.
 Sector label: data/fund/info.csv + dead_sector_ai.csv (AI andaza) + fo_exits; label nahi -> seema nahi lagti.
 Apnao agar: cap4 ka Sharpe DONO sleeve me >=3/4 din-offset par zyada AUR DD bura nahi (ausat) AUR cap3/cap5 bhi ulti disha me nahi. 50/50 kitaab ka CAGR 1 pp se zyada na gire. DEV 2017-24H1, holdout band.
 Tanaav: jo share panel se hamesha ke liye gayab ho, aakhri din ke baad -30% / -60% ghaata maan kar (merger/naam-badlav bhi isme = zaroorat se sakht)."""
import sys,inspect;sys.argv=['x'];import os
HH=os.path.dirname(os.path.abspath(__file__));SRC=HH+'/../r346_playbook_exact/r346.py';__file__=os.path.abspath(SRC);exec(open(SRC).read().split("if __name__=='__main__':")[0])
m={'Information Technology':'Technology','Chemicals':'Basic Materials','Metals & Mining':'Basic Materials','Construction Materials':'Basic Materials','Forest Materials':'Basic Materials','Capital Goods':'Industrials','Construction':'Industrials','Services':'Industrials','Fast Moving Consumer Goods':'Consumer Defensive','Automobile and Auto Components':'Consumer Cyclical','Textiles':'Consumer Cyclical','Consumer Durables':'Consumer Cyclical','Consumer Services':'Consumer Cyclical','Power':'Utilities','Oil Gas & Consumable Fuels':'Energy','Realty':'Real Estate','Telecommunication':'Communication Services','Media Entertainment & Publication':'Communication Services','Diversified':'Industrials'}
SEC={}
for f in ('fo_exits_sector_fate.csv','dead_sector_ai.csv','info.csv'):
    d=pd.read_csv(RT+'/data/fund/'+f)
    for s,x in zip(d.symbol,d.sector):
        if isinstance(x,str) and x not in ('UNKNOWN',''): SEC[s]=m.get(x,x)
CAP=[99]
def pick(held,pos,rk,N):
    cnt={};out=[]
    def ok(s):
        k=SEC.get(s)
        if k is None: return True
        if cnt.get(k,0)>=CAP[0]: return False
        cnt[k]=cnt.get(k,0)+1;return True
    for s in sorted([s for s in held if pos.get(s,1e9)<2*N],key=lambda s:pos[s]):
        if len(out)<N and ok(s): out.append(s)
    for s in rk:
        if len(out)>=N: break
        if s not in out and ok(s): out.append(s)
    HL.append(out);return out
src=inspect.getsource(V.sim);old="keep=[s for s in held if pos.get(s,1e9)<(2*N)][:N];new=[s for s in rk if s not in keep][:N-len(keep)];held=keep+new"
assert old in src;src=src.replace(old,"held=pick(held,pos,rk,N)").replace('def sim(','def simc(');ns=V.__dict__;ns['pick']=pick;HL=[];exec(src,ns);A='2017-01-01';HS=str(HO.date());NV={}
for nm,(lo,hi,gu,c) in SL.items():
    V.COST=c
    for o in OFF:
        P=signals(o,lo,hi,gu,'2016-12-01')
        for cap in (99,5,4,3):
            CAP[0]=cap;HL.clear();q,t=V.simc(P,'CR',15,0,0);NV[nm,o,cap]=q
            lab=np.mean([np.mean([s in SEC for s in h]) for h in HL]);mx=np.mean([max(pd.Series([SEC[s] for s in h if s in SEC]).value_counts()) for h in HL])
            print(f"{nm:5s} off{o:2d} cap{cap:2d} { {k:float(v) for k,v in met(q,A,HS).items()} } turn {t:.1f} label {lab*100:.0f}% sabse bada sector {mx:.1f}/15",flush=True)
        if o==0:
            for x in (-.3,-.6):
                R2=RR.copy();last={s:ON[s][::-1].idxmax() for s in cols if ON[s].any()};cut=D[-25]
                for s,d in last.items():
                    if d<cut: R2.iat[D.get_loc(d)+1,cols.get_loc(s)]=x
                CAP[0]=99;HL.clear();q,_=V.simc({**P,'R':R2},'CR',15,0,0);gone={s for h in HL for s in h if last[s]<cut};print(f"   TANAAV gayab par {x*100:.0f}%: { {k:float(v) for k,v in met(q,A,HS).items()} } kitaab me kabhi rahe gayab share {len(gone)}",flush=True)
for cap in (99,5,4,3):
    q=[mix({'m':NV['MID',o,cap],'s':NV['SMALL',o,cap]},(.5,.5)) for o in OFF];b=[mix({'m':NV['MID',o,99],'s':NV['SMALL',o,99]},(.5,.5)) for o in OFF]
    print('MILI cap',cap,[tuple(float(v) for v in met(x,A,HS).values()) for x in q],'vs bina-cap',[ex(x,y,A,HS) for x,y in zip(q,b)] if cap!=99 else '')
P=signals(0,100,500,False,'2016-12-01')
