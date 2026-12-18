"""# Champion v2 — SURVIVORSHIP-FREE F&O panel, kharch + TAX ke baad, portfolio star (r320, 18 Dec 2026)
NIYAM PEHLE LIKHA (nateeja dekhne se pehle):
 Universe: us din ki F&O list (fo_clean, hate share shamil), >=250 din itihaas. Mahine ke aakhri din signal, AGLE din ke close par sauda.
 Signal: MOM12 (12-1), MOMVOL (12-1 / 250d vol), LOWVOL, COMBO (rank MOM12 + rank lowvol). N=20/30, buffer: rank 2N tak rakho (turnover kam).
 Filter: none / Nifty>200DMA (band -> cash 4.5%/saal). Gold hissa 0/30/50% (gold INR; stock hissa filter se alag). = 48 config.
 Kharch 0.15% har taraf ke saude par. Dividend +1.2%/saal (stock+Nifty). Tax: lot-war, STCG 20% (Jul-2024 se pehle 15%), LTCG 12.5% (pehle 10%, 2018 se pehle 0), ghaata aage le jao, saal ke ant me.
 Walk-forward: har saal pichhle saare (min 3 saal) NET return ka best Sharpe. Placebo: usi filter/gold me random N share x200.
 PASS tabhi: dev (..2024-06) WF net CAGR >= NIFTYBEES +2pp, DD kam, Sharpe zyada, excess t>=2, random se upar (>=95 pct) AUR holdout (2024-07..) me NIFTYBEES se kam nahi.
 Holdout ki imaandari: v1/r160/r318 me yahi daur milte-julte signal ke liye dekha ja chuka -> 'saaf' holdout nahi."""
import sys,os,json,itertools,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);ROOT=os.path.dirname(os.path.dirname(H));from fo_clean import load
NH=os.environ.get('NSEH','/home/claude/nse_hist');U=os.environ.get('U500','/home/claude/universe500')
rd=lambda p:pd.read_csv(f'{ROOT}/{p}',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
def prep(old=False):
    PX,R,log=load(NH,U,old);I=(1+R.fillna(0)).cumprod().where(PX.notna());D=PX.index
    nf=rd('data/NIFTY.csv').reindex(D).ffill();g=(rd('data/global/CMD_GOLD.csv')*rd('data/global/FX_USDINR.csv').reindex(rd('data/global/CMD_GOLD.csv').index).ffill()).reindex(D,method='ffill')
    n2=rd('data/NIFTY.csv');f2=(n2>n2.rolling(200).mean()).reindex(D).ffill().astype(bool)
    RR=R.fillna(0);vol=RR.where(PX.notna()).rolling(250,min_periods=230).std()
    me=[i for i in range(len(D)-1) if D[i].month!=D[i+1].month and i>=251]
    S={}
    for i in me:
        ok=PX.iloc[i].notna()&(PX.iloc[i-250:i+1].notna().sum()>=235)
        c=ok[ok].index; m=(I.iloc[:i+1][c].ffill().iloc[i-21]/I.iloc[:i+1][c].ffill().iloc[i-250]-1) if len(c) else None
        v=vol.iloc[i][c];S[i]={'MOM12':m,'MOMVOL':m/v,'LOWVOL':-v,'COMBO':m.rank(pct=True)+(-v).rank(pct=True)}
        S[i]={k:x.dropna().sort_values(ascending=False) for k,x in S[i].items()}
    return dict(PX=PX,R=RR,D=D,nf=nf,g=g,f2=f2,me=me,S=S,log=log)
COST=.0015;DIV=1.2/100/250;CASH=.045/250
def rate(d): return (.20,.125) if d>=pd.Timestamp('2024-07-23') else ((.15,.10) if d>=pd.Timestamp('2018-04-01') else (.15,0.))
def sim(P,sig,N,flt,gw,tax=True,rng=None,start=None):
    """roz ka NAV; lots se tax. holdings: {sym:[[value,costbasis,buy_i]...]} value roz nahi, segment cumulative se."""
    D=P['D'];R=P['R'];me=[i for i in P['me'] if start is None or D[i]>=start];cols={s:j for j,s in enumerate(R.columns)};RV=R.values+DIV;gr=P['g'].pct_change().fillna(0).values
    cash=1.0;lots={};nav=[];idx=[];st=lt=0.;cst=clt=0.;held=[];turn=0.;yr=D[me[0]+1].year
    for k,i in enumerate(me):
        e=i+1;e2=me[k+1]+1 if k+1<len(me) else len(D)-1
        rk=P['S'][i][sig].index
        if rng is not None: rk=pd.Index(rng.permutation(np.array(rk)))
        rk=[s for s in rk]
        pos={s:n for n,s in enumerate(rk)};keep=[s for s in held if pos.get(s,1e9)<(2*N)][:N];new=[s for s in rk if s not in keep][:N-len(keep)];held=keep+new
        on=(not flt) or bool(P['f2'].iloc[i])
        tot=cash+sum(l[0] for L in lots.values() for l in L)
        W={s:(1-gw)/max(len(held),1) for s in held} if on else {}
        if gw: W['_G']=gw
        for s in list(lots):   # bech
            v=sum(l[0] for l in lots[s]);t=W.get(s,0)*tot
            if t<v*.8 or t==0 or (s=='_G' and t<v*.9):
                x=v-t;turn+=x/tot;cash+=x*(1-COST)
                while x>1e-12 and lots[s]:
                    l=lots[s][0];u=min(x,l[0]);f=u/l[0];gain=u*(1-COST)-l[1]*f
                    if e-l[2]>248: lt+=gain
                    else: st+=gain
                    l[0]-=u;l[1]*=(1-f);x-=u
                    if l[0]<1e-12: lots[s].pop(0)
                if not lots[s]: del lots[s]
        for s,w in W.items():
            v=sum(l[0] for l in lots.get(s,[]));t=w*tot
            if t>v*1.2 or v==0:
                x=min(t-v,cash)
                if x>1e-9: cash-=x;turn+=x/tot;lots.setdefault(s,[]).append([x*(1-COST),x,e])
        # segment
        keys=list(lots);seg=range(e+1,e2+1)
        if keys:
            M=np.column_stack([gr[e+1:e2+1] if s=='_G' else RV[e+1:e2+1,cols[s]] for s in keys]);G=np.cumprod(1+M,axis=0);v0=np.array([sum(l[0] for l in lots[s]) for s in keys]);eq=G@v0
        else: eq=np.zeros(len(seg))
        cs=cash*np.cumprod(np.full(len(seg),1+CASH));nv=eq+cs
        if len(seg):
            for s,gf in zip(keys,G[-1] if keys else []):
                for l in lots[s]: l[0]*=gf
            cash=cs[-1]
        y2=D[e2].year
        if tax and (y2!=yr or k==len(me)-1):
            a,b=rate(D[e2]);s_=st+cst;l_=lt+clt;cst=clt=0.
            if s_<0: l_+=s_;s_=0.
            if l_<0: clt=l_;l_=0.
            T=s_*a+l_*b;st=lt=0.;yr=y2
            if T>0:
                tv=nv[-1];
                if cash>=T: cash-=T
                else:
                    need=T-cash;cash=0.;vv=sum(l[0] for L in lots.values() for l in L)
                    for L in lots.values():
                        for l in L: l[0]*=1-need/vv;l[1]*=1-need/vv
                nv=nv.copy();nv[-1]-=T
        nav+=list(nv);idx+=list(D[e+1:e2+1])
    return pd.Series(nav,index=idx),turn/(len(me)/12)
def met(n):
    n=n.dropna();r=n.pct_change().dropna();y=(n.index[-1]-n.index[0]).days/365.25;c=(n.iloc[-1]/n.iloc[0])**(1/y)-1;yy=n.resample('YE').last().pct_change().dropna()
    return dict(CAGR=round(c*100,1),DD=round((n/n.cummax()-1).min()*100,1),Sh=round((r.mean()*250-.06)/(r.std()*250**.5),2),worstY=round(yy.min()*100,1) if len(yy) else None)
HO=pd.Timestamp('2024-07-01')
if __name__=='__main__':
    P=prep();D=P['D'];out={}
    print('panel',P['PX'].shape,'CA log',pd.Series([l[-1] for l in P['log']]).value_counts().to_dict())
    NB=(1+P['nf'].pct_change().fillna(0)+DIV).cumprod();GD=P['g']/P['g'].iloc[0];avail=P['PX'].shift().notna()&P['PX'].notna();EW=(1+P['R'].where(avail).mean(axis=1).fillna(0)+DIV).cumprod()
    G5=(1+.5*NB.pct_change().fillna(0)+.5*GD.pct_change().fillna(0)).cumprod()
    C=[c for c in itertools.product(['MOM12','MOMVOL','LOWVOL','COMBO'],[20,30],[0,1],[0,.3,.5])];NAV={};TO={}
    for c in C: NAV[c],TO[c]=sim(P,*c)
    s0=NAV[C[0]].index[0];bench={'NIFTYBEES':NB,'EW F&O':EW,'Gold INR':GD,'50/50 Nifty+gold':G5}
    rows=[]
    for k,n in [(k,v[v.index>=s0]) for k,v in bench.items()]+[(' | '.join(map(str,c)),NAV[c]) for c in C]:
        rows.append(dict(config=k,**{f'dev_{a}':b for a,b in met(n[n.index<HO]).items()},**{f'{e}_CAGR':met(n[(n.index>=a)&(n.index<b)])['CAGR'] for e,a,b in [('11-15','2011','2016'),('16-20','2016','2021'),('21-24H1','2021','2024-07')]}))
    T=pd.DataFrame(rows);T['turn']=[None]*4+[round(TO[c],1) for c in C];T.to_csv(f'{H}/champion_v2_grid.csv',index=False)
    print(pd.concat([T.iloc[:4],T.iloc[4:].sort_values('dev_Sh',ascending=False)]).to_string())
    # walk-forward
    RET=pd.DataFrame({c:NAV[c].pct_change() for c in C});wf=[];ch={}
    for y in range(2014,D[-1].year+1):
        p=RET[RET.index<f'{y}-01-01'];b=((p.mean()*250-.06)/(p.std()*250**.5)).idxmax();ch[y]=b;wf.append(RET.loc[RET.index.year==y,b])
    W=(1+pd.concat(wf)).cumprod();print('WF choice',ch)
    def line(nm,n): 
        a=n[(n.index>=W.index[0])&(n.index<HO)];b=n[n.index>=HO];print(f'{nm:20s} dev {met(a)} HOLDOUT {met(b)}');out[nm]=dict(dev=met(a),hold=met(b))
    line('WALK-FORWARD net',W)
    for k,v in bench.items(): line(k,v)
    for lab,b in [('NIFTYBEES',NB),('50/50 Nifty+gold',G5)]:
        x=(W.pct_change()-b.pct_change()).dropna();x=x[x.index<HO];m=x.resample('ME').sum();print('excess vs',lab,'%/yr',round(m.mean()*1200,2),'t',round(m.mean()/m.std()*len(m)**.5,2))
    json.dump(dict(out=out,wf={str(k):str(v) for k,v in ch.items()}),open(f'{H}/champion_v2.json','w'),indent=1)
    import pickle;pickle.dump(dict(W=W,NAV=NAV),open('/tmp/v2.pkl','wb'))
