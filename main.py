import json as j,os,urllib.request as u
N=12000;V=175;D=64;M=10**5
S=[[-1]*4 for _ in range(32)]
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1)
 for d,(e,f) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=a+e,b+f
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
A=[0,2,5,9,14,20,27,0]
PM=[];PK=[]
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1)
 PM.append(A[a]+(4 if 2<=b<=5 and 2<=a<=5 else 0)-(2 if b in(0,7) else 0)+(5 if a==0 else 0))
 PK.append((min(b,7-b)+min(a,7-a))*2-6)
TT={};KL=[0]*320;HI=[0]*2048;NN=[0];LM=[N];AB=[0]
CR=lambda s,q,k:not k and(s==0 and q>=28 or s==1 and q<4)
def jp(f,q,k,o,t,c,x,s,d):
 w=0
 for e in d:
  m=S[q][e]
  if m<0 or not t>>m&1:continue
  l=S[m][e]
  if l<0 or o>>l&1:continue
  w=1;n=c|1<<m
  if not k and CR(s,l,k):x.append(f|l<<5|n<<10|1<<42)
  else:jp(f,l,k,o&~(1<<m),t&~(1<<m),n,x,s,d)
 if not w and c:x.append(f|q<<5|c<<10)
def gn(B,W,K,s):
 v=B if s==0 else W;t=W if s==0 else B;o=B|W;c=[]
 m=v
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  jp(q,q,k,o^b,t,0,c,s,(0,1,2,3) if k else((0,1) if s==0 else(2,3)))
 if c:return c
 m=v
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  for e in((0,1,2,3) if k else((0,1) if s==0 else(2,3))):
   t=S[q][e]
   if t>=0 and not o>>t&1:c.append(q|t<<5|(1<<42 if CR(s,t,k) else 0))
 return c
def ap(B,W,K,s,m):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if s==0:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 K&=~c
 if m>>42:K|=1<<t
 elif K>>f&1:K=K^1<<f|1<<t
 return B,W,K
def ev(B,W,K,s):
 a=p=n=0
 for X,g in((B,1),(W,-1)):
  m=X
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;n+=1
   if K>>q&1:a+=g*V;p+=g*PK[q]
   else:a+=g*100;p+=g*PM[q if g>0 else 31-q]
 z=a+p+a*(24-n)//D
 return z if s==0 else-z
def sr(B,W,K,s,y,p,d,a,b,l):
 NN[0]+=1
 if NN[0]>=LM[0]:AB[0]=1;return 0
 if y>=40 or l<=0:return 0
 v=gn(B,W,K,s)
 if not v:return-M+p
 if d<=0 and not v[0]>>10:return ev(B,W,K,s)
 if d<0:d=0
 k=(B,W,K,s,y,l);e=TT.get(k);t=-1
 if e:
  t=e[3]
  if e[0]>=d:
   c=e[1]
   if c>M-200:c-=p
   elif c<-M+200:c+=p
   if e[2]==1 or(e[2]==2 and c>=b)or(e[2]==3 and c<=a):return c
 o=[];k0,k1=KL[p*2],KL[p*2+1]
 for m in v:
  c=m>>10&0xFFFFFFFF
  if m==t:z2=1<<30
  elif c:
   z2=(1<<28)+(100*c.bit_count()+(V-100)*(c&K).bit_count())*16+(1 if m>>42 else 0)
  elif m>>42:z2=1<<27
  elif m==k0:z2=1<<26
  elif m==k1:z2=(1<<26)-1
  else:z2=HI[s<<10|m&1023]
  o.append((-z2,m))
 o.sort();a0=a;be=-M-1;bm=v[0]
 for _,m in o:
  c=m>>10&0xFFFFFFFF;X,Y,Z=ap(B,W,K,s,m)
  w=-sr(X,Y,Z,s^1,0 if c else y+1,p+1,d-1,-b,-a,l-1)
  if AB[0]:return 0
  if w>be:be=w;bm=m
  if w>a:a=w
  if a>=b:
   if not c and not m>>42:
    if KL[p*2]!=m:KL[p*2+1]=KL[p*2];KL[p*2]=m
    HI[s<<10|m&1023]+=d*d+1
   break
 f=3 if be<=a0 else(2 if be>=b else 1);c=be
 if c>M-200:c+=p
 elif c<-M+200:c-=p
 TT[k]=(d,c,f,bm)
 return be
def pm(B,W,K,s,t):
 q=[]
 for i in range(0,len(t),2):
  f=ord(t[i])-97;g=int(t[i+1])-1;q.append(g*4+(f>>1))
 c=0
 for x,y in zip(q,q[1:]):
  for d in range(4):
   m=S[x][d]
   if m>=0 and S[m][d]==y:c|=1<<m
 f=q[0];t=q[-1];k=1 if CR(s,t,K>>f&1) else 0
 m=f|t<<5|c<<10|k<<42
 return m,ap(B,W,K,s,m)
def ch(B,W,K,s,y,l,g):
 if len(g)==1:return g[0]
 R=[]
 for t in g:
  m,(X,Y,Z)=pm(B,W,K,s,t);R.append([m,X,Y,Z,t,0])
 NN[0]=0;AB[0]=0;LM[0]=N;be=R[0]
 for d in range(1,65):
  a=-M-1;cu=None;cb=-M-1
  for q in R:
   m,X,Y,Z,t,_=q;c=m>>10&0xFFFFFFFF
   w=-sr(X,Y,Z,s^1,0 if c else y+1,1,d-1,-M-1,-a,l-1)
   if AB[0]:break
   q[5]=w
   if w>cb:cb=w;cu=q
   if w>a:a=w
  if AB[0]:break
  R.sort(key=lambda q:-q[5]);be=R[0]
  if be[5]>=M-200:break
 return be[4]
def bd(p):
 q=p.split();s=q[0]
 f=lambda t:int(''.join('1' if c in t else '0' for c in s)[::-1],2)
 return f('bB'),f('wW'),f('BW'),0 if q[1]=='b' else 1,int(q[2])
E=os.environ["MAKEFUN_ENV_URL"]
def ps(p,b):
 with u.urlopen(u.Request(E+p,data=j.dumps(b).encode())) as x:return j.load(x)
while True:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s,y=bd(g["position"])
  g=ps("/move",{"game":g["game"],"move":ch(B,W,K,s,y,g["max_plies"]-g["plies"],g["legal_moves"])})
