import os,json,urllib.request
BUD=8000;KINGV=300
N=[];J=[];JM={};MIR=[0]*32
for i in range(32):
 r,p=i>>2,i&3;f=2*p+(r&1);ns=[];js=[]
 for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   m=r1*4+(f1-(r1&1))//2;r2,f2=r+2*dr,f+2*df
   l=r2*4+(f2-(r2&1))//2 if 0<=r2<8 and 0<=f2<8 else -1
  else:m=l=-1
  ns.append(m);js.append(l)
  if l>=0:JM[(i,l)]=m
 N.append(ns);J.append(js)
 MIR[i]=(7-r)*4+((7-f)-((7-r)&1))//2
PM=[3*int(c) for c in "57754554466457756886799789980000"]
PK=[6*int(c) for c in "00001111022113200231122001110000"]
INF=10**9;MATE=100000
def DR(pc):
 sd=(pc-1)//2
 return (0,1,2,3) if pc%2==0 else ((0,1) if sd==0 else (2,3))
def jumps(b,i,pc,out,path):
 sd=(pc-1)//2
 dirs=DR(pc)
 for d in dirs:
  m=N[i][d]
  if m<0:continue
  l=J[i][d];v=b[m]
  if l>=0 and v and (v-1)//2!=sd and b[l]==0:
   b[m]=0;b[i]=0;b[l]=pc
   if pc%2==1 and (l>>2)==(7 if sd==0 else 0):
    out.append(tuple(path+[l]))
   else:
    k=len(out);jumps(b,l,pc,out,path+[l])
    if len(out)==k:out.append(tuple(path+[l]))
   b[m]=v;b[i]=pc;b[l]=0
def genc(b,sd):
 out=[]
 for i in range(32):
  pc=b[i]
  if pc and (pc-1)//2==sd:jumps(b,i,pc,out,[i])
 return out
def genq(b,sd):
 out=[]
 for i in range(32):
  pc=b[i]
  if not pc or (pc-1)//2!=sd:continue
  for d in DR(pc):
   t=N[i][d]
   if t>=0 and b[t]==0:out.append((i,t))
 return out
def gen(b,sd):
 c=genc(b,sd)
 return c if c else genq(b,sd)
def apply(b,mv):
 n=bytearray(b);pc=n[mv[0]];n[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs((a>>2)-(c>>2))==2:n[JM[(a,c)]]=0
 e=mv[-1]
 if pc==1 and e>=28:pc=2
 elif pc==3 and e<4:pc=4
 n[e]=pc
 return n
def evs(b,sd,mc=None):
 s=0
 for i in range(32):
  pc=b[i]
  if pc==1:s+=100+PM[i]
  elif pc==2:s+=KINGV+PK[i]
  elif pc==3:s-=100+PM[MIR[i]]
  elif pc==4:s-=KINGV+PK[MIR[i]]
 if mc is None:s+=3*(len(gen(b,0))-len(gen(b,1)))
 elif sd==0:s+=3*(mc-len(gen(b,1)))
 else:s+=3*(len(gen(b,0))-mc)
 return s if sd==0 else -s
TT={};nd=0;KILL=None
class TO(Exception):pass
def order(b,mv,ply,ttm,caps):
 def sc(m):
  if m==ttm:return 1<<30
  if caps:
   s=0
   for a,c in zip(m,m[1:]):
    if abs((a>>2)-(c>>2))==2:s+=275 if b[JM[(a,c)]]%2==0 else 100
   return s
  return 50000 if m in KILL[ply] else 0
 mv.sort(key=sc,reverse=True)
def sr(b,sd,depth,a,be,ply):
 global nd
 nd+=1
 if nd>BUD:raise TO
 if depth<=0:
  caps=genc(b,sd)
  if not caps:
   q=genq(b,sd)
   if not q:return -MATE+ply
   return evs(b,sd,len(q))
  mv=caps;ttm=None
 else:
  key=(bytes(b),sd);ent=TT.get(key);ttm=None
  if ent:
   if ent[0]>=depth:
    v,fl=ent[1],ent[2]
    if fl==0:return v
    if fl==1:a=max(a,v)
    else:be=min(be,v)
    if a>=be:return v
   ttm=ent[3]
  caps=genc(b,sd);mv=caps if caps else genq(b,sd)
  if not mv:return -MATE+ply
 order(b,mv,ply,ttm,bool(caps))
 best=-INF;bm=None;a0=a
 for m in mv:
  v=-sr(apply(b,m),1-sd,depth-1,-be,-a,ply+1)
  if v>best:best,bm=v,m
  if v>a:
   a=v
   if a>=be:
    if not caps:
     k=KILL[ply]
     if k[0]!=m:k[1]=k[0];k[0]=m
    break
 if depth>0:
  fl=2 if best<=a0 else (1 if best>=be else 0)
  TT[key]=(depth,best,fl,bm)
 return best
def best_move(b,sd):
 global nd,KILL
 TT.clear();nd=0
 KILL=[[None,None] for _ in range(300)]
 mv=gen(b,sd)
 if len(mv)==1:return mv[0]
 best=mv[0];depth=1
 while depth<64:
  try:
   a=-INF;cb=None
   order(b,mv,0,best,False)
   for m in mv:
    v=-sr(apply(b,m),1-sd,depth-1,-INF,-a,1)
    if v>a:a,cb=v,m
  except TO:
   break
  if cb is not None:best=cb
  depth+=1
 return best
def name(mv):
 return "".join("abcdefgh"[2*(i&3)+((i>>2)&1)]+str((i>>2)+1) for i in mv)
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def run():
 U=os.environ["MAKEFUN_ENV_URL"]
 def post(p,d):
  q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
  return json.loads(urllib.request.urlopen(q).read())
 while True:
  g=post("/game",{})
  if g.get("status")=="done":return
  parts=g["position"].split()
  b=bytearray(MP[c] for c in parts[0])
  post("/move",{"game":g["game"],"move":name(best_move(b,0 if parts[1]=='b' else 1))})
if __name__=="__main__":
 run()
