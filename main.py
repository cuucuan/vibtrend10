import os,json,glob
r=range;l=len
def M(a):
 a=sorted(a);n=l(a);return a[n//2]if n%2 else(a[n//2-1]+a[n//2])/2
E=lambda a:M(sorted(a)[-3:])if a else 0
def S(T,V):
 u=sorted(V);thr=.3*M(V);br,bi=max(((u[i]/u[i-1],i)for i in r(3,l(u)-4)if u[i-1]>0),default=(0,0))
 if br>3.2:thr=(u[bi-1]+u[bi])/2
 A=[(t,v)for t,v in zip(T,V)if v>thr]
 if l(A)<15 or A[-1][0]-A[0][0]<14:return'insufficient_data',None
 t,y=map(list,zip(*A));n=l(y)
 for i in r(1,n-1):y[i]=m if y[i]>2*(m:=max(y[i-1],y[i+1]))else y[i]
 def sm(k):
  if k==1:return[(y[0]+y[1])/2]+[y[i-1]+y[i]+y[i+1]-max(y[i-1],y[i],y[i+1])-min(y[i-1],y[i],y[i+1])for i in r(1,n-1)]+[(y[-2]+y[-1])/2]
  S=sorted;return[M(y[:3]),M(y[:4])]+[S((y[i-2],y[i-1],y[i],y[i+1],y[i+2]))[2]for i in r(2,n-2)]+[M(y[-4:]),M(y[-3:])]
 s=sm(1);s5=sm(2);K=24;SL=[slice(i*n//K,(i+1)*n//K)for i in r(K)];C=[sorted(s5[sl])for sl in SL]
 Y=[c[(3*l(c))//4]for c in C if c];Ym=[M(c)for c in C if c];X=[M(t[sl])for sl,c in zip(SL,C)if c];L=l(Y);b=M(sorted(Y[:8])[:5])
 def sc(b):return next((i for i in r(2,L)if X[i]-t[0]>=11 and Y[i]>1.14*b and M(Y[i:i+3])>1.12*b and M((z:=Ym[i:i+3]))>1.1*b and(i+1>=L or max(Y[i+1:i+3])>1.1*b)and(M(Ym[i:i+6])>=1.15*b or max(z)>=1.28*b)),None)
 di=sc(b)
 if di and di>=6:b=max(b,min(M(Y[:di+8]),b*1.1));di=sc(b)
 ts=next((i for i in r(n-1,-1,-1)if y[i]<=1.14*b),-1)+1;k=n-ts
 def Ck():return 2<=k<=5 and ts>0 and t[-1]-(t[ts-1]+t[ts])/2<10 and(my:=M(y[ts:]))>=1.2*b and(ts*K//n<1 or max(Y[:ts*K//n])<my*.97)and y[-1]>=.85*max(y[ts:])
 if not di:return('insufficient_data'if Ck()else'no_change'),None
 ci=di
 while ci>0 and Y[ci-1]>1.05*b:ci-=1
 w=(t[-1]-t[0])/K;lo=(X[ci-1]if ci else t[0])-.5*w;oi=next((i for i in r(n)if t[i]>=lo and s[i]>1.08*b and M(s[i:i+3])>1.07*b),di*n//K)
 while oi>0 and s[oi-1]>1.06*b and t[oi-1]>=lo:oi-=1
 if oi<6 or t[oi-1]-t[0]<10 or n-oi<7 or t[-1]-t[oi]<14:return('insufficient_data'if Ck()and X[di]>=t[ts]-3 else'no_change'),None
 Yp=Ym[di:];pk=max(M(Yp[i:i+2])for i in r(l(Yp)));enm=M(Yp[-3:]);dp=pk-b;R=(enm-b)/max(dp,1e-9);pkj=di+Ym[di:].index(max(Ym[di:]));npm=sum(v>b+.45*dp for v in Yp)
 ppm=M(Ym[pkj+1:])if pkj+1<L else enm;enq=E(Y[-6:]);sh=M(Ym[pkj+1:pkj+4])if pkj+1<L else enm;run=mr=0
 for v in s[oi:]:run=run+1 if v>1.15*b else 0;mr=max(mr,run)
 ipk=max(r(oi,n),key=lambda j:s5[j]);tr=ipk>0 and t[ipk]-t[ipk-1]>7 and ipk+2<n and s5[ipk+2]<s5[ipk]*.9
 if pk>1.2*b and R<.48 and enm<.82*pk and ppm<b+.55*dp and npm>=2 and mr>=4 and max(Ym[:di])<b+.6*dp and sh>=enm*.95 and not(pk<1.45*b and enq>1.22*b and sum(v>1.15*b for v in Yp)>.4*l(Yp))and pkj<L-2 and not tr:Lb=0
 elif enq<1.17*b or enm<1.05*b and enq<1.22*b or di>=3 and M(Yp)<1.1*M(Ym[:di])or di>=6 and enq<1.03*M(sorted(Y[:di])[-6:-2]):return'no_change',None
 else:
  j=int(l(Yp)*.3);h=Yp[j:];hx=X[di+j:];m=l(h);sx=sum(hx);sy=sum(h);d=m*sum(x*x for x in hx)-sx*sx
  Lb=1 if d and(m*sum(x*v for x,v in zip(hx,h))-sx*sy)/d*(hx[-1]-hx[0])>.075*enm and enm>M(Yp[:max(2,l(Yp)//4)])*1.05 else 2
 on=t[oi];Lv2=M(Ym[-4:]);Lv=M(Ym[di:di+6])if Lb==0 else Lv2;cap=(.35*b)**2;o0=max(oi,di*n//K-n//K);oi2=next((i for i in r(o0,n-5)if M(s[i:i+6])>1.16*b),o0)
 ox0=t[ipk]-20 if Lb==0 else min(t[oi2]-28,X[ci]-26);P=[(t[i],s5[i])for i in r(n)if ox0-2<=t[i]<=min(t[oi2]+50,t[min(ipk+3,n-1)]if Lb==0 else t[-1])]
 if l(P)>80:P=P[::l(P)//70+1]
 LbL=[[],[],[],[]];best=None;ox=ox0
 while ox<=t[oi]+2:
  Q=[(x-ox,v)for x,v in P if x>=ox];Q3=[(x,v)for x,v in Q if b<v<b+.8*(Lv2-b)]
  for md in(0,1,2,3):
   if md==0:sl=Lv-b
   else:
    W=Q3 if md==3 else Q;den=sum(x*x for x,v in W)
    if not den:continue
    sl=sum(x*(max(v-b,0)**.5 if md==2 else v-b)for x,v in W)/den
   if sl<=0:continue
   f=[lambda d:Lv,lambda d:b+sl*d,lambda d:b+(sl*d)**2,lambda d:min(b+sl*d,Lv2)][md];se=sum(min((v-(b if x<ox else f(x-ox)))**2,cap)for x,v in P);LbL[md]+=(se,ox,sl),;best=(se,ox,md,sl)if best is None or se<best[0]else best
  ox+=1
 if best:
  bs,bx,bm,bsl=best
  if Lb==1 and LbL[1]:
   bs1=min(c[0]for c in LbL[1])
   if bs1<=1.15*bs:bx=max(min(c[1]for c in LbL[1]if c[0]<=1.15*bs1),min(LbL[1])[1]-8);bm=1;bsl=min(LbL[1])[2]
  thr=b+.2*((M(Ym[di:di+6])if Lb else pk)-b);cr=next((t[i]for i in r(n-2)if max(bx-10,t[oi2]-18)<=t[i]<=bx+10 and M(s5[i:i+3])>thr),None)
  if cr is not None and(cr<bx-3 or bm==2 and thr>=1.18*b and bx<cr<=bx+10 or bm==0 and bx<cr<=bx+10):bx=cr
  on=min(t[oi2]+w,max(bx,t[0]+6))
 return['spike_recovery','sustained_rise','step_stable'][Lb],round(on,4)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=True)
for f in glob.glob(I+'/*.in'):
 d=json.load(open(f));L,on=S(d['timestamps'],d['values']);json.dump({'label':L,'onset_time':on},open(O+'/'+os.path.basename(f)[:-3]+'.out','w'))
