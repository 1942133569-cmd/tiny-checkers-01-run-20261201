import json,os,urllib.request
E=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);s=[-1]*4;j=[-1]*4
 for d in range(4):
  dr=1 if d<2 else -1;df=-1 if d%2==0 else 1
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8 and (a+b)%2==0:s[d]=a*4+(b-(a&1))//2
  a=r+2*dr;b=f+2*df
  if 0<=a<8 and 0<=b<8 and (a+b)%2==0:j[d]=a*4+(b-(a&1))//2
 S.append(s);J.append(j)
def D(p):return range(4) if abs(p)==2 else range(2) if p>0 else range(2,4)
def jumps(b,s,p,path,out):
 mv=0
 for d in D(p):
  m=S[s][d];t=J[s][d]
  if t>=0 and b[m] and b[m]*p<0 and not b[t]:
   mv=1;v=b[m];b[s]=0;b[m]=0;b[t]=p
   if (p==1 and t>=28) or (p==-1 and t<4):b[t]=2 if p>0 else -2;out.append(path+(t,))
   else:jumps(b,t,p,path+(t,),out)
   b[t]=0;b[m]=v;b[s]=p
 if not mv and len(path)>1:out.append(path)
def gen(b,side):
 out=[]
 for s,p in enumerate(b):
  if p*side>0:jumps(b,s,p,(s,),out)
 if out:return out,1
 for s,p in enumerate(b):
  if p*side>0:
   for d in D(p):
    t=S[s][d]
    if t>=0 and not b[t]:out.append((s,t))
 return out,0
def do(b,mv):
 u=[];s=mv[0];p=b[s];u.append((s,p));b[s]=0
 for a,c in zip(mv,mv[1:]):
  if abs(c-a)>6:m=S[a][{7:0,9:1,-9:2,-7:3}[c-a]];u.append((m,b[m]));b[m]=0
 t=mv[-1];u.append((t,b[t]));b[t]=(2 if p>0 else -2) if (p==1 and t>=28) or (p==-1 and t<4) else p
 return u
def undo(b,u):
 for s,v in reversed(u):b[s]=v
def ev(b,s):
 t=0
 for q,p in enumerate(b):
  if p:
   r=q>>2;f=(q&3)*2+(r&1)
   v=100+(r if p>0 else 7-r)*4+3-abs(f-3) if abs(p)==1 else 175+6-abs(f-3)-abs(r-3)
   t+=v if (p>0)==(s>0) else -v
 return t
N=[0];TT={};K={};BUD=2500
class C(Exception):pass
def sr(b,side,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise C
 k=(tuple(b),side,d);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]<=a:return e[1]
  if e[2]==2 and e[1]>=be:return e[1]
 mv,cp=gen(b,side)
 if not mv:return -10000+pl
 a0=a
 if d<=0:
  if not cp:return ev(b,side)
  bs=-10**9
  for m in od(b,mv,None,()):
   u=do(b,m)
   try:v=-sr(b,-side,0,-be,-a,pl+1)
   finally:undo(b,u)
   if v>bs:bs=v
   if bs>a:a=bs
   if a>=be:break
  return bs
 bs=-10**9;bm=mv[0];tm=e[3] if e else None
 for m in od(b,mv,tm,K.get(pl,())):
  u=do(b,m)
  try:v=-sr(b,-side,d-1,-be,-a,pl+1)
  finally:undo(b,u)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=be:K[pl]=[m]+K.get(pl,[])[:1];break
 TT[k]=(d,bs,1 if bs<=a0 else 2 if bs>=be else 0,bm)
 return bs
def od(b,mv,tt,kl):
 def ky(m):
  c=sum(1 for x,y in zip(m,m[1:]) if abs(y-x)>6)
  cr=1 if (b[m[0]]==1 and m[-1]>=28) or (b[m[0]]==-1 and m[-1]<4) else 0
  return (m!=tt,m not in kl,-c,-cr)
 return sorted(mv,key=ky)
def think(b,side):
 mv,cp=gen(b,side)
 if len(mv)==1:return mv[0]
 N[0]=0;TT.clear();K.clear();best=mv[0];d=1;tm=None
 try:
  while d<40:
   sc=-10**9;bm=mv[0]
   for m in od(b,mv,tm,()):
    u=do(b,m)
    try:v=-sr(b,-side,d-1,-10**9,10**9,1)
    finally:undo(b,u)
    if v>sc:sc=v;bm=m
   best=bm;tm=bm;d+=1
 except C:pass
 return best
def nm(sq):
 r=sq>>2;f=(sq&3)*2+(r&1);return F[f]+str(r+1)
def post(p,bo):
 q=urllib.request.Request(E+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception:return None
def main():
 global BUD
 while True:
  g=post('/game',{})
  if not g or g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  gn=g['game'];side=1 if g['colour']=='black' else -1
  b=[0]*32
  for i,ch in enumerate(g['position'].split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
  BUD=20000 if sum(1 for p in b if p)<=8 else 9000
  m=think(b,side);mv=''.join(nm(s) for s in m)
  r=post('/move',{'game':gn,'move':mv})
  if not r:
   lm=g.get('legal_moves') or []
   if lm:post('/move',{'game':gn,'move':lm[0]})
main()
