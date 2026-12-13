# r263b: (1) chance for 'hard reaction' subgroup drift; (2) per-stock pooled (stock-level) reaction & drift vs chance; (3) weekly: semis week <=-8%
exec(open('study/research/r263_ai_capex_fear/r263.py').read().split("rng=np.random.default_rng(263)")[0])
rng=np.random.default_rng(7)
E2=pd.read_csv('study/research/r263_ai_capex_fear/E2_events.csv',parse_dates=['us','r1','india0'])
E1=pd.read_csv('study/research/r263_ai_capex_fear/E1_events.csv',parse_dates=['us','r1','india0'])
# (1) chance for hard-reaction: random days where basket excess on day <= -1%
cv=cumex.values; react_all=(cv[1:]-cv[:-1])*100
idx=np.where(react_all<=-1.0)[0]+1  # r1 positions
idx=idx[(idx>61)&(idx<len(ix)-22)]
d20_all=(cv[idx+20]-cv[idx])*100; raw=[((1+bas.iloc[j+1:j+21].fillna(0)).prod()-1)*100 for j in idx]
print(f'baseline: any day basket <=-1% vs mkt (n{len(idx)}): next d20 excess {d20_all.mean():+.2f}, raw20 {np.mean(raw):+.2f}')
for nm,E in [('E1',E1),('E2',E2)]:
    t=E[E.react<=-1]; print(f'{nm} hard-reaction n{len(t)} d20 {t.d20.mean():+.2f} vs baseline {d20_all.mean():+.2f}; sims p', end=' ')
    sims=np.array([rng.choice(d20_all,len(t)).mean() for _ in range(3000)]); print(f'{(np.abs(sims-sims.mean())>=abs(t.d20.mean()-sims.mean())).mean():.2f}')
# (2) stock-level pooled
Bx=P[B].sub(mkt,axis=0).fillna(0).cumsum()
def pooled(E):
    rows=[]
    for _,e in E.iterrows():
        i0=ix.get_loc(e.india0); r1=i0+1
        for s in B:
            if pd.isna(P[s].iloc[max(i0-5,0):r1+21]).sum()>3: continue
            c=Bx[s].values; rows.append((s,(c[r1]-c[i0])*100,(c[r1+5]-c[r1])*100,(c[r1+20]-c[r1])*100,e.r1.year))
    return pd.DataFrame(rows,columns=['s','react','d5','d20','yr'])
for nm,E in [('E1',E1),('E2',E2)]:
    S=pooled(E); print(f'\n{nm} stock-level n{len(S)}: react {S.react.mean():+.2f} (down {(S.react<0).mean()*100:.0f}%), d5 {S.d5.mean():+.2f}, d20 {S.d20.mean():+.2f}')
    # chance: same stocks random dates
    sims=[]
    for _ in range(500):
        js=rng.integers(61,len(ix)-22,len(E)); v=[]
        for j in js:
            for s in B:
                if pd.isna(P[s].iloc[j-5:j+21]).sum()>3: continue
                c=Bx[s].values; v.append(((c[j+1]-c[j])*100,(c[j+21]-c[j+1])*100))
        v=np.array(v); sims.append(v.mean(axis=0))
    sims=np.array(sims)
    for k,col in enumerate(['react','d20']):
        o=S[col].mean(); mu=sims[:,k].mean(); p=(np.abs(sims[:,k]-mu)>=abs(o-mu)).mean(); print(f'   {col} chance {mu:+.2f} p {p:.3f}')
    print('   by stock react (top/bottom):'); g=S.groupby('s').react.agg(['mean','count']).sort_values('mean'); print(g.head(6).round(2).to_string()); print(g.tail(4).round(2).to_string())
# (3) weekly
wk=(1+semi.fillna(0)).resample('W-FRI').prod()-1
wev=wk[wk<=-0.08].index; bw=(1+bas.fillna(0)).resample('W-FRI').prod()-1; mw=(1+mkt.fillna(0)).resample('W-FRI').prod()-1; exw=(bw-mw)
res=[]
for w in wev:
    if w<pd.Timestamp('2003-03-01'): continue
    k=exw.index.get_loc(w)
    if k+5>=len(exw): continue
    res.append((w,exw.iloc[k+1]*100,exw.iloc[k+1:k+5].sum()*100))
W=pd.DataFrame(res,columns=['wk','next_wk','next4wk'])
allw=pd.DataFrame({'n1':exw.shift(-1),'n4':exw.shift(-1).rolling(4).sum().shift(-3)}).dropna()*100
print(f'\nWEEKLY semis week<=-8% n{len(W)}: next week excess {W.next_wk.mean():+.2f} (all weeks {allw.n1.mean():+.2f}), next 4wk {W.next4wk.mean():+.2f} (all {allw.n4.mean():+.2f})')
sims=np.array([allw.n1.sample(len(W),random_state=i).mean() for i in range(2000)]); print(f'   p next week {(np.abs(sims-sims.mean())>=abs(W.next_wk.mean()-sims.mean())).mean():.3f}')
