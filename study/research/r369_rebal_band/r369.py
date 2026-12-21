"""r369 (21 Dec 2026) — freefincal (Jay Sheth): "calendar ki jagah 5-ank band par rebalance karo" (lekhak ne khud band nahi jaancha). Hamare liye: PLAYBOOK + gold (aur Nifty+gold, Nifty+gold+debt) kab barabar karein?
KARAN: rebalance jokhim ghatata hai; har sauda kharch+tax. Band = sauda tabhi jab jokhim sach me badhe.
NIYAM PEHLE LIKHA: mishran M1 PLAYBOOK 67/gold 33, M2 PLAYBOOK 80/20, M3 Nifty 50/gold 50, M4 Nifty 50/gold 25/debt 25 (6.5% sthir).
 Tareeke: kabhi nahi (DRIFT), saal me ek baar (12 alag mahine), chhamahi, band 5/10/15 ank (mahine ke ant me jaanch), band 20% sapeksh.
 Kharch: becha hua hissa PLAYBOOK 0.8%, Nifty/gold ETF 0.15% + munafe par 12.5% tax (ausat laagat). 2007-02..2024-06. Shuruaat 2007..2014 ke har saal se (rolling) bhi.
 Badlav tabhi: koi band saalana (12 mahino ka ausat) se Sharpe >=0.03 zyada HO aur DD bura na ho, M1..M4 me se >=3 me, aur rolling shuruaat me >=75% me. Warna saalana hi theek. Holdout nahi chhua."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__));__file__=H+'/../r364_playbook_regime/r364.py';exec(open(__file__).read().split("if __name__=='__main__':\n    print('BASE'")[0])
p=z(BASE);ix=p.index
RT_=pd.DataFrame({'pb':p.pct_change().fillna(0),'nf':NB.reindex(ix).pct_change().fillna(0),'g':GR.reindex(ix).fillna(0),'d':1.065**(1/250)-1},index=ix)
RT_.to_pickle('/tmp/r369_rt.pkl')
KH={'pb':.008,'nf':.0015,'g':.0015,'d':.0005}
MX={'M1 PB67/G33':{'pb':2/3,'g':1/3},'M2 PB80/G20':{'pb':.8,'g':.2},'M3 NF50/G50':{'nf':.5,'g':.5},'M4 NF50/G25/D25':{'nf':.5,'g':.25,'d':.25}}
def sim(w,rule,a=None):
    k=list(w);W=np.array([w[x] for x in k]);R_=RT_[k] if a is None else RT_[k][RT_.index>=a];me=(R_.index.month!=np.roll(R_.index.month,-1));me[-1]=False
    v=W.copy();c=W.copy();o=np.empty(len(R_));nt=0;fee_=0;M=R_.index.month;X=R_.values;kh=np.array([KH[x] for x in k])
    for i in range(len(R_)):
        v=v*(1+X[i])
        if me[i]:
            t=v.sum();q=v/t;ty,par=rule
            go=(ty=='yr' and M[i]==par) or (ty=='half' and M[i]%6==par) or (ty=='band' and np.abs(q-W).max()>par) or (ty=='rel' and (np.abs(q-W)/W).max()>par)
            if go:
                nt+=1;tr=t*W-v;s=np.where(tr<0,-tr,0);b=np.where(tr>0,tr,0);gain=np.maximum(0,1-c/v)*s
                f_=(s*kh+b*kh).sum()+gain.sum()*.125;fee_+=f_/t;c=np.where(tr<0,c*(1-s/v),c+b);v=t*W*(1-f_/t);c=c*(1-f_/t)
        o[i]=v.sum()
    return pd.Series(o,index=R_.index),nt,fee_
def ms(n): return met(n,str(n.index[0].date()),'2030')
RU={'DRIFT':[('no',0)],'saalana':[('yr',m) for m in range(1,13)],'chhamahi':[('half',m) for m in range(6)],'band5':[('band',.05)],'band10':[('band',.10)],'band15':[('band',.15)],'sapeksh20%':[('rel',.20)]}
for nm,w in MX.items():
    print('\n'+nm,'| asli bhaav')
    res={}
    for r_,L in RU.items():
        S=[sim(w,x) for x in L];m=[ms(s[0]) for s in S];res[r_]=m
        print(f"  {r_:11s} CAGR {np.mean([x['C'] for x in m]):5.1f} ({min(x['C'] for x in m):.1f}..{max(x['C'] for x in m):.1f}) DD {np.mean([x['DD'] for x in m]):4.0f} Sh {np.mean([x['Sh'] for x in m]):.2f} bura saal {np.mean([x['bura'] for x in m]):.0f} | sauda {np.mean([s[1] for s in S]):.0f} baar, kul kharch+tax {np.mean([s[2] for s in S])*100:.1f}%",flush=True)
    for b in ('band5','band10','band15','DRIFT'):
        win=dd=n=0
        for y in range(2007,2017):
            a=f'{y}-02-01';x=ms(sim(w,RU[b][0],a)[0]);yy=[ms(sim(w,('yr',m),a)[0]) for m in (3,6,9,12)];n+=1;win+=x['Sh']>np.mean([q['Sh'] for q in yy]);dd+=x['DD']>=np.mean([q['DD'] for q in yy])-1
        print(f"   rolling shuruaat {b}: Sharpe saalana se behtar {win}/{n}, DD bura nahi {dd}/{n}")
