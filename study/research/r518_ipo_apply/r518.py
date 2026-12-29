import pandas as pd, numpy as np, sys
B=sys.argv[1]
s=pd.read_csv(B+'/cg_subs.csv.gz'); l=pd.read_csv(B+'/cg_listing.csv.gz'); i=pd.read_csv(B+'/cg_issue.csv.gz'); o=pd.read_csv(B+'/ipo_outcomes.csv.gz')
l=l[l['Issue Category'].eq('Mainboard')]
num=lambda x: pd.to_numeric(pd.Series(x).astype(str).str.replace(',','').str.replace('%',''),errors='coerce')
l['open_g']=num(l['% Gain/Loss (Issue price v/s Open price on Listing)']).values
l['close_g']=num(l['% Gain/Loss (Issue price v/s close price on Listing)']).values
l['ld']=pd.to_datetime(l['Listing Date'],format='%d-%b-%Y',errors='coerce')
d=l[['cg_ipo_id','company','ld','open_g','close_g']].merge(s[['cg_ipo_id','QIB (x)','NII (x)','Retail (x)','Total (x)']],on='cg_ipo_id')
i['ofs']=num(i['Offer for sale as % of Issue Amount']).values; i['size']=num(i['Issue Amount (Rs.cr.)']).values
d=d.merge(i[['cg_ipo_id','ofs','size']],on='cg_ipo_id',how='left').merge(o[['cg_ipo_id','ret_12m']],on='cg_ipo_id',how='left')
d=d.dropna(subset=['open_g','QIB (x)','ld']); d=d[d.ld>='2010-01-01']
d['era']=np.where(d.ld<'2023-01-01','DEV 2010-22','HOLD 2023-26')
print('n',len(d), d.groupby('era').size().to_dict())
def tab(col,bins,labels):
    d['b']=pd.cut(d[col],bins,labels=labels,right=False)
    g=d.groupby(['era','b'],observed=True).agg(n=('open_g','size'),win=('open_g',lambda x:(x>0).mean()*100),loss10=('open_g',lambda x:(x<-10).mean()*100),med_open=('open_g','median'),mean_close=('close_g','mean'),med12m=('ret_12m','median'))
    print('\n##',col); print(g.round(1).to_string())
tab('QIB (x)',[0,1,5,20,50,100,1e6],['<1','1-5','5-20','20-50','50-100','100+'])
tab('Retail (x)',[0,1,3,10,30,1e6],['<1','1-3','3-10','10-30','30+'])
tab('ofs',[-1,1,50,90,101],['0 (fresh)','1-50','50-90','90-100 (pure OFS)'])
# combo: QIB<1 and retail<3 mid-way
d['weak']=(d['QIB (x)']<1)
print('\nQIB<1 by era:',d[d.weak].groupby('era').open_g.agg(['size','median',lambda x:(x>0).mean()*100]).round(1).to_string())
# (panel save band)
