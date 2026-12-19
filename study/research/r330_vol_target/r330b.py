"""r330b: girawat ka fayda sirf 2008 se? 2009-07..2024-06, aur 5 sabse badi girawat-ghatnayen."""
import sys;sys.argv=['x']
from r330 import *
for s in ('COMBO30-MID','COMBO20-BIG','NIFTYBEES'):
    r=x[s];c=.004 if 'MID' in s else .0015;e=expo(r,.15,60);e=np.where(np.isnan(e),1,e);n,w=run(r,e,c);m=w[(D>='2009-07')&(D<HS)].mean();fx=m*r+(1-m)*CASH
    print(s,'2009-07+ | bina',fm(st(r,'2009-07-01')),'| VT',fm(st(n,'2009-07-01')),'| sthir',round(m,2),fm(st(fx,'2009-07-01')))
    for nm,a,z in (('2008','2008-01','2009-03-10'),('2011','2010-11','2012-01'),('2013','2013-01','2013-09'),('2018-19','2018-01','2019-09'),('2020','2020-01-20','2020-03-25'),('2021-22','2021-10','2022-07')):
        f=lambda q:((1+q[(q.index>=a)&(q.index<z)]).prod()-1)*100
        print(f"   {nm}: bina {f(r):.0f} VT {f(n):.0f}",end='')
    print()
