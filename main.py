R=[]
for i in range(32):
 r=i//4;R.append((r,2*(i%4)+(1-r%2)))
Q={p:i for i,p in enumerate(R)}
S=[[-1]*4 for _ in range(32)]
J=[[0]*4 for _ in range(32)]
for i,(r,c)in enumerate(R):
 for d,(x,y)in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  if(r+x,c+y)in Q:S[i][d]=Q[r+x,c+y]
  if(r+2*x,c+2*y)in Q:J[i][d]=(Q[r+x,c+y],Q[r+2*x,c+2*y])
W=[Q[7-r,7-c]for r,c in R]
O=((1,2),(3,4));E=((3,4),(1,2));F=((0,1),(2,3))
P="00007777555545543443222211112222"
K="12212332344345544554344323321221"
def C(b,i,p,s,t,o):
 g=0
 for d in range(4)if p%2==0 else F[s]:
  j=J[i][d]
  if j:
   m,l=j
   if b[m]in E[s]and b[l]==0:
    g=1;n=bytearray(b);n[i]=0;n[m]=0;r=R[l][0]
    if p==1 and r==0 or p==3 and r==7:n[l]=p+1;o.append(t+(l,))
    else:n[l]=p;C(bytes(n),l,p,s,t+(l,),o)
 if not g and len(t)>1:o.append(t)
def G(b,s):
 o=[]
 for i in range(32):
  if b[i]in O[s]:C(b,i,b[i],s,(i,),o)
 if o:return o
 for i in range(32):
  p=b[i]
  if p in O[s]:
   for d in range(4)if p%2==0 else F[s]:
    t=S[i][d]
    if t>=0 and b[t]==0:o.append((i,t))
 return o
def A(b,m):
 n=bytearray(b);p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z][0]-R[a][0])==2:n[Q[(R[a][0]+R[z][0])//2,(R[a][1]+R[z][1])//2]]=0
 if p==1 and R[m[-1]][0]==0 or p==3 and R[m[-1]][0]==7:p+=1
 n[m[-1]]=p;return bytes(n)
def V(b,s):
 t=0
 for i,v in enumerate(b):
  if v==1:t+=100+3*int(P[i])
  elif v==2:t+=275+2*int(K[i])
  elif v==3:t-=100+3*int(P[W[i]])
  elif v==4:t-=275+2*int(K[W[i]])
 if s:t=-t
 return t+3*(len(G(b,s))-len(G(b,1-s)))
class X(Exception):0
class Z:
 def __init__(e,B=6000):e.B=B;e.n=0;e.T={}
 def q(e,b,s,a,f,p):
  e.n+=1
  if e.n>e.B:raise X
  m=G(b,s)
  if not m:return p-99999
  if abs(R[m[0][1]][0]-R[m[0][0]][0])<2:return V(b,s)
  z=-99999
  for x in m:
   v=-e.q(A(b,x),1-s,-f,-a,p+1)
   if v>z:z=v
   if z>a:a=z
   if a>=f:break
  return z
 def s(e,b,s,d,a,f,p):
  e.n+=1
  if e.n>e.B:raise X
  if d==0:return e.q(b,s,a,f,p)
  k=(b,s);h=e.T.get(k);tm=0
  if h and h[0]>=d:
   if h[2]==0:return h[1]
   if h[2]==1 and h[1]>a:a=h[1]
   if h[2]==2 and h[1]<f:f=h[1]
   if a>=f:return h[1]
   tm=h[3]
  m=G(b,s)
  if not m:return p-99999
  m.sort(key=lambda x:(x==tm,abs(R[x[1]][0]-R[x[0]][0])==2),reverse=True)
  a0=a;z=-99999;bm=m[0]
  for x in m:
   v=-e.s(A(b,x),1-s,d-1,-f,-a,p+1)
   if v>z:z,bm=v,x
   if z>a:a=z
   if a>=f:break
  e.T[k]=(d,z,0 if a0<z<f else 2 if z<=a0 else 1,bm)
  return z
 def best(e,b,s):
  m=G(b,s)
  if len(m)==1:return m[0]
  e.n=0;e.T={};w=m[0];d=1
  try:
   while d<41:
    a=-99999;bm=w;bs=-99999
    for x in m:
     v=-e.s(A(b,x),1-s,d-1,-99999,-a,1)
     if v>bs:bs,bm=v,x
     if bs>a:a=bs
    w=bm;d+=1
  except X:pass
  return w
def best_move(b,s):return Z().best(b,s)
def name(m):return"".join(chr(97+R[i][1])+str(8-R[i][0])for i in m)
import json,os,sys,urllib.request as u
Y=os.environ.get;U=Y("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set");D=Y("MAKEFUN_PROMPT_FILE");H=Y("MAKEFUN_TRIAL_SEED")
def T(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as s:return json.load(s)
 except Exception as e:sys.exit(p+" "+str(e))
def B(t):
 q=t.split();b=bytearray(32)
 for k,c in enumerate(q[0]):b[(7-k//4)*4+k%4]={"b":1,"B":2,"w":3,"W":4}.get(c,0)
 return bytes(b),0 if q[1]=="b"else 1
while 1:
 g=T("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=B(g["position"]);m=name(best_move(b,s))
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=T("/move",{"game":g["game"],"move":m})
