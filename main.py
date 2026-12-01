import os,json,urllib.request
D=((-1,-1),(-1,1),(1,-1),(1,1))
N=[];J=[];M=[]
for i in range(32):
 r=i//4;c=2*(i%4)+1-(r&1)
 n=[];j=[]
 for dr,dc in D:
  a=r+dr;e=c+dc
  n.append(a*4+(e-1+(a&1))//2 if 0<=a<8 and 0<=e<8 else -1)
  x=r+2*dr;y=c+2*dc
  j.append((a*4+(e-1+(a&1))//2,x*4+(y-1+(x&1))//2) if 0<=x<8 and 0<=y<8 else (-1,-1))
 N.append(tuple(n));J.append(tuple(j))
 M.append((7-r)*4+((7-c)-1+((7-r)&1))//2)
PM="00007777555545543443222211112222"
PK="12212332344345544554344323321221"
def C(i):
 r=i//4;return 2*(i%4)+1-(r&1)
def ds(p,s):
 return range(4) if p%2==0 else (range(2) if s==0 else range(2,4))
def jp(b,i,p,q):
 s=(p-1)//2;o=[]
 for d in ds(p,s):
  m,l=J[i][d]
  if m<0 or not b[m] or (b[m]-1)//2==s or b[l]:continue
  t=q+(l,)
  if p%2 and l//4==(0 if s==0 else 7):o.append(t);continue
  w=bytearray(b);w[i]=0;w[m]=0;w[l]=p
  r=jp(bytes(w),l,p,t)
  o+=r if r else [t]
 return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:c+=jp(b,i,p,(i,))
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for d in ds(p,s):
    t=N[i][d]
    if t>=0 and not b[t]:o.append((i,t))
 return o
def ap(b,m,s):
 w=bytearray(b);p=w[m[0]];w[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(a//4-z//4)==2:
   for d in range(4):
    if J[a][d][1]==z:w[J[a][d][0]]=0
 if p%2 and m[-1]//4==(0 if s==0 else 7):p+=1
 w[m[-1]]=p
 return bytes(w)
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   q=i if (p-1)//2==0 else M[i]
   v=(100+3*int(PM[q])) if p%2 else (275+2*int(PK[q]))
   t+=v if (p-1)//2==0 else -v
 if s:t=-t
 return t+3*(len(gn(b,s))-len(gn(b,1-s)))
class X(Exception):pass
TT={};NC=[0]
def sc(b,s,d,a,e,pl):
 NC[0]+=1
 if NC[0]>6000:raise X
 k=(b,s);h=TT.get(k)
 if h and h[0]>=d:
  if h[2]==0:return h[1]
  if h[2]==1 and h[1]>=e:return h[1]
  if h[2]==2 and h[1]<=a:return h[1]
 if d<=0:return qs(b,s,a,e,pl)
 ms=gn(b,s)
 if not ms:return pl-99999
 if h and h[3] in ms:ms=[h[3]]+[m for m in ms if m!=h[3]]
 ao=a;bv=-99999;bm=None
 for m in ms:
  v=-sc(ap(b,m,s),1-s,d-1,-e,-a,pl+1)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=e:break
 TT[k]=(d,bv,0 if ao<bv<e else 1 if bv>=e else 2,bm)
 return bv
def qs(b,s,a,e,pl):
 NC[0]+=1
 if NC[0]>6000:raise X
 ms=gn(b,s)
 if not ms:return pl-99999
 if abs(ms[0][0]//4-ms[0][1]//4)==1:return ev(b,s)
 bv=-99999
 for m in ms:
  if abs(m[0]//4-m[1]//4)==1:break
  v=-qs(ap(b,m,s),1-s,-e,-a,pl+1)
  if v>bv:bv=v
  if bv>a:a=bv
  if a>=e:break
 return bv
def best(b,s):
 ms=gn(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 NC[0]=0;TT.clear();bm=ms[0]
 for d in range(1,41):
  try:sc(b,s,d,-999999,999999,0);bm=TT[(b,s)][3]
  except X:break
 return bm
def nm(i):
 return chr(97+C(i))+str(8-i//4)
def post(u,o):
 q=urllib.request.Request(u,json.dumps(o).encode(),{"Content-Type":"application/json"})
 return json.load(urllib.request.urlopen(q))
def run():
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:return
 while True:
  g=post(u+"/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   f=g["position"].split();L=f[0];s=0 if f[1]=="b" else 1
   mp={46:0,98:1,66:2,119:3,87:4};b=bytearray(32)
   for k,ch in enumerate(L):b[(7-k//4)*4+k%4]=mp[ord(ch)]
   m=best(bytes(b),s)
   t="".join(nm(x) for x in m) if m else ""
   if t not in g["legal_moves"]:t=g["legal_moves"][0]
   g=post(u+"/move",{"game":g["game"],"move":t})
run()
