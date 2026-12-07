# r184b: claim basket per budget event; groups Feb-end (2003-16) / Feb-1 (2017+) / July; same-calendar control (Feb-1 window in pre-2017 years when budget was Feb-end)
exec(open('r184.py').read().split('for k in [')[0])
fx=['NFL','MADRASFERT','MANGCHEFER','RCF','FACT','CHAMBLFERT','GSFC','COROMANDEL','ZUARI','SPIC','PARADEEP','VSTTILLERS','ESCORTS']
ag=info[info.industry=='Agricultural Inputs'].symbol.tolist()
for lab,cols in [('claim',fx),('agri-ind',ag)]:
    rows=[]
    for k,i in enumerate(bi):
        b=B[k]; g='Jul' if b.month==7 else ('Feb1' if b.year>=2017 else 'FebEnd')
        n,_,pre=basket_ret(cols,i-20,i-1); _,_,post=basket_ret(cols,i-1,i+20) if i+20<len(idx) else (0,0,np.nan)
        rows.append((b.date(),g,n,round(pre,2),round(post,2) if post==post else np.nan))
    E=pd.DataFrame(rows,columns=['budget','grp','n','pre','post'])
    if lab=='claim': print(E.to_string(index=False))
    print(lab, E.groupby('grp')[['pre','post']].agg(['mean','count']).round(2).to_string())
    # same-calendar control: pre-2017 years, window ending 31 Jan (Feb-1 equivalent) when budget was Feb-end
    cc=[]
    for y in range(2003,2017):
        i=idx.searchsorted(pd.Timestamp(f'{y}-02-01')); cc.append(basket_ret(cols,i-20,i-1)[2])
    print(lab,'control: Jan window in 2003-16 (budget NOT then) mean ex %+.2f up %.0f%%'%(np.nanmean(cc),np.mean(np.array(cc)>0)*100))
    cc=[]
    for y in range(2017,2027):
        i=idx.searchsorted(pd.Timestamp(f'{y}-02-28')); cc.append(basket_ret(cols,i-20,i-1)[2])
    print(lab,'control: Feb window in 2017-26 (budget NOT then) mean ex %+.2f up %.0f%%'%(np.nanmean(cc),np.mean(np.array(cc)>0)*100))
