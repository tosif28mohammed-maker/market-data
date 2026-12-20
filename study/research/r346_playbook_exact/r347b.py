"""r347b — wahi mishran 2008 ke saath (2007-24H1, bina delivery guard; sirf jaankari), aur Rs-girawat. Koi naya niyam nahi chuna."""
import pickle,sys;sys.argv=['x'];exec(open(__file__.replace('r347b.py','r346.py')).read().split("if __name__=='__main__':")[0])
NV=pickle.load(open('/tmp/r346.pkl','rb'));HS=str(HO.date());GN=(1+GR).cumprod();A='2007-02-01';z=lambda s:s[(s.index>=A)&(s.index<HS)]
for n in (15,30):
    pb=z(NV[('2007-01-01','MIX',n)][0])
    for l,p,w in (('100% PB',{'p':pb},(1,)),('2/3PB+1/3gold',{'p':pb,'g':z(GN)},(2/3,1/3)),('50PB/50gold',{'p':pb,'g':z(GN)},(.5,.5)),('1/3 har ek',{'n':z(NB),'p':pb,'g':z(GN)},(1/3,)*3),('NIFTYBEES',{'n':z(NB)},(1,)),('50 Nifty/50 gold',{'n':z(NB),'g':z(GN)},(.5,.5))): q=mix(p,w);print('N',n,l,{k:float(v) for k,v in met(q,A,HS).items()},'vs Nifty',ex(q,NB,A,HS))
