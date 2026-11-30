# r108b robustness (written before): (1) drop 2020-03-06 price-war outlier; (2) per-event list upstream d15 for Brent<-1; (3) median & share negative.
import pandas as pd
T=pd.read_csv('r108_rows.csv',parse_dates=['date'])
T['bre']=pd.cut(T.brent,[-99,-1,1,99],labels=['Brent<-1','flat','Brent>+1'])
X=T[T.date!='2020-03-06']
for lab,D in [('all',T),('ex-2020-03-06',X)]:
    s=D[(D.bre=='Brent<-1')]
    e=s.groupby(['date','grp']).d15.mean().unstack()
    print(lab,'Brent<-1 events',len(e)); print(e[['upstream','OMC']].round(2).to_string())
    for g in ['upstream','OMC']:
        print(g,'mean',round(e[g].mean(),2),'median',round(e[g].median(),2),'share<0',round((e[g]<0).mean()*100),'%')
