import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
B=38000
I=10**9
M=100000
S=[];J=[];A=[];K=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);a=[];b=[]
 for x,y in((1,-1),(1,1),(-1,-1),(-1,1)):
  u,v=r+x,f+y
  if 0<=u<8 and 0<=v<8:
   a.append(u*4+(v>>1));w,z=u+x,v+y
   if 0<=w<8 and 0<=z<8:b.append((u*4+(v>>1),w*4+(z>>1)))
 S.append(a);J.append(b);A.append(7*r+6*(i<4)+3*(f in(0,7)));K.append(int(5-abs(r-3.5)-abs(f-3.5)))
H={};L={};N=[0]
class X(Exception):pass
def j(b,i,p,s,t,u,o):
 for m,l in J[i]:
  q=b[m]
  if q*s<0 and not b[l]:
   b[m]=0;b[i]=0;b[l]=p
   if p*p==1 and(s>0 and l>27 or s<0 and l<4):o.append((t+[l],u+[m]))
   else:
    n=0
    for a,c in J[l]:
     if b[a]*s<0 and not b[c]:n=1;break
    if n:j(b,l,p,s,t+[l],u+[m],o)
    else:o.append((t+[l],u+[m]))
   b[m]=q;b[i]=p;b[l]=0
def G(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   f=0
   for a,l in J[i]:
    if b[a]*s<0 and not b[l]:j(b,i,p,s,[i],[],c);f=1;break
   if not f and not c:
    for t in S[i]:
     if not b[t] and(p*p==4 or(t>>2)-(i>>2)==s):m.append(([i,t],[]))
 return c or m
def D(b,v):
 t,u=v;p=b[t[0]];b[t[0]]=0;w=[b[x] for x in u]
 for x in u:b[x]=0
 b[t[-1]]=p
 if p==1 and t[-1]>27:b[t[-1]]=2
 elif p==-1 and t[-1]<4:b[t[-1]]=-2
 return p,w
def W(b,v,z):
 t,u=v;p,w=z;b[t[-1]]=0;b[t[0]]=p
 for x,y in zip(u,w):b[x]=y
def E(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+A[i]
  elif p==2:s+=275+K[i]
  elif p==-1:s-=100+A[31-i]
  elif p==-2:s-=275+K[31-i]
 return s
def O(v,t,y):
 k=L.get(y)or[]
 return sorted(v,key=lambda m:-(10000*(m==t)+100*len(m[1])+500*(m in k)))
def F(b,s,d,a,e,n,y):
 N[0]+=1
 if N[0]>B:raise X
 if n>=40:return 0
 k=(tuple(b),s,n);z=H.get(k);t=None
 if z and z[0]>=d:
  _,g,c,t=z
  if g==0:return c
  if g==1 and c>=e:return c
  if g==2 and c<=a:return c
 v=G(b,s)
 if not v:return -M+y
 if d<=0:return Q(b,s,a,e,n,y)
 a0=a;h=-I;bm=None
 for m in O(v,t,y):
  z=D(b,m);c=-F(b,-s,d-1,-e,-a,0 if m[1] else n+1,y+1);W(b,m,z)
  if c>h:h=c;bm=m
  if c>a:a=c
  if a>=e:
   k2=L.setdefault(y,[])
   if m not in k2:k2.insert(0,m);del k2[2:]
   break
 g=0
 if h<=a0:g=2
 elif h>=e:g=1
 if len(H)>300000:H.clear()
 if abs(h)<M-1000:H[k]=(d,g,h,bm)
 return h
def Q(b,s,a,e,n,y):
 N[0]+=1
 if N[0]>B:raise X
 if n>=40:return 0
 v=G(b,s)
 if not v:return -M+y
 if not v[0][1]:
  o=G(b,-s);q=(len(v)-len(o))*4
  return(s*E(b)+q)*(40-n)//40
 h=-I
 for m in O(v,None,y):
  z=D(b,m);c=-Q(b,-s,-e,-a,0,y+1);W(b,m,z)
  if c>h:h=c
  if c>a:a=c
  if a>=e:break
 return h
def y(i):
 r,f=i>>2,(i&3)*2+(i>>2&1)
 return "abcdefgh"[f]+str(r+1)
def d(x):
 f=ord(x[0])-97;r=int(x[1])-1
 return r*4+(f>>1)
def P(m):
 p=[d(m[i:i+2])for i in range(0,len(m),2)];t=[]
 for a,c in zip(p,p[1:]):
  if abs((c>>2)-(a>>2))==2:t.append(next(x for x,y in J[a] if y==c))
 return p,t
def R(o):
 p=o.split();m={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return[ m[c]for c in p[0]],1 if p[1]=="b" else-1,int(p[2])
def C(b,s,l,n):
 if len(l)==1:return l[0]
 v=[P(m)for m in l];N[0]=0;h=v[0];c={};o=list(b)
 for d in(2,4,6,8,10,12):
  try:
   u=None;a=-I
   for m in sorted(v,key=lambda x:-c.get(tuple(x[0]),0)):
    z=D(b,m);x=-F(b,-s,d-1,-I,-a,0 if m[1] else n+1,1);W(b,m,z);c[tuple(m[0])]=x
    if x>a:a=x;u=m
   h=u
  except X:b[:]=o;break
 return"".join(y(i)for i in h[0])
def T(p,y):
 q=Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as r:return json.load(r)
 except HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
while True:
 g=T("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,n=R(g["position"]);g=T("/move",{"game":g["game"],"move":C(b,s,g["legal_moves"],n)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
