import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
V=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
B=15000
Z=100000
def R(p,b):
 q=Request(V+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as r:return json.load(r)
 except HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
G=[];Y=[];T=[[0]*32 for _ in range(5)]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1);d=[]
 for a,c in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:
   s=x*4+(y>>1);z,w=r+2*a,f+2*c
   d.append((s,-1 if z<0 or z>7 or w<0 or w>7 else z*4+(w>>1),s))
 G.append(d)
 Y.append(round(7-(abs(r-3.5)+abs(f-3.5))))
 T[3][i]=100+6*r+(10 if r==0 else 0)
 T[1][i]=-(100+6*(7-r)+(10 if r==7 else 0))
 T[4][i]=175+Y[i];T[0][i]=-T[4][i]
U=[[x for x in G[i] if x[0]>i]for i in range(32)]
D=[[x for x in G[i] if x[0]<i]for i in range(32)]
d=[G,D,0,U,G]
b=[0]*32
n=0
t={}
class X(Exception):pass
def P(p):
 s=p.split()[0]
 for i,c in enumerate(s):b[i]={'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]
def C(q,p,h,c,o):
 a=0
 for s,j,m in d[p+2][q]:
  v=b[m]
  if j>=0 and v and(v>0)!=(p>0)and b[j]==0 and m not in c:
   a=1;b[q]=0;b[m]=0;b[j]=p
   if(p==1 and j>=28)or(p==-1 and j<4):o.append((h+(j,),c+(m,)))
   else:C(j,p,h+(j,),c+(m,),o)
   b[j]=0;b[m]=v;b[q]=p
 if not a and len(h)>1:o.append((h,c))
def M(s):
 c=[];q=[]
 for i in range(32):
  p=b[i]
  if not p or(p>0)!=(s>0):continue
  g=0
  for x,j,m in d[p+2][i]:
   v=b[m]
   if j>=0 and v and(v>0)!=(s>0)and b[j]==0:
    if not g:C(i,p,(i,),(),c);g=1
   elif b[x]==0:q.append(((i,x),()))
 return c if c else q
def E():
 s=0;q=0
 for i in range(32):
  p=b[i]
  if p:
   s+=T[p+2][i]
   for x,j,m in d[p+2][i]:
    if b[x]==0:q+=1 if p>0 else-1
 return s+6*q
def A(m):
 h,c=m;p=b[h[0]];v=[(x,b[x])for x in c];b[h[0]]=0
 for x in c:b[x]=0
 k=(p==1 and h[-1]>=28)or(p==-1 and h[-1]<4)
 b[h[-1]]=2 if p==1 and k else(-2 if p==-1 and k else p)
 return p,v
def W(m,f):
 h,c=m;p,v=f;b[h[-1]]=0
 for x,y in v:b[x]=y
 b[h[0]]=p
def O(m,y):
 def k(v):
  h,c=v
  return(v==y,len(c),40 if((b[h[0]]==1 and h[-1]>=28)or(b[h[0]]==-1 and h[-1]<4))else 0)
 return sorted(m,key=k,reverse=True)
def S(e,a,l,s,y):
 global n
 n+=1
 if n>B:raise X
 m=M(s)
 if not m:return -Z+y
 if e<=0:
  c=[v for v in m if v[1]]
  if not c:return s*E()
  m=c
 k=(tuple(b),s)if e>0 else None
 z=t.get(k)if k else None
 w=None
 if z and z[0]>=e:
  q,f,o=z[1],z[2],z[3];w=o
  if q>=Z-1000:q-=y
  elif q<=-Z+1000:q+=y
  if f==0:return q
  if f==1 and q>=l:return q
  if f==2 and q<=a:return q
 u=-Z;o=None;x=a
 for v in O(m,w):
  f=A(v)
  try:r=-S(e-1,-l,-x,-s,y+1)
  except X:W(v,f);raise
  W(v,f)
  if r>u:u=r;o=v
  if r>x:x=r
  if x>=l:break
 f=2 if u<=a else(1 if u>=l else 0)
 if k and len(t)<200000:
  q=u+y if u>=Z-1000 else(u-y if u<=-Z+1000 else u)
  t[k]=(e,q,f,o)
 return u
def N(i):
 r,f=i//4,2*(i%4)+(i//4&1)
 return F[f]+str(r+1)
def K(s):
 global n
 m=M(s)
 if len(m)==1:return "".join(N(x)for x in m[0][0])
 v=m[0];e=1
 while 1:
  n=0
  try:
   o=None;w=-Z;a=-Z
   for j in O(m,None):
    f=A(j)
    try:r=-S(e-1,-Z,-a,-s,1)
    except X:W(j,f);raise
    W(j,f)
    if r>w:w=r;o=j
    if r>a:a=r
   v=o;e+=1
   if e>40:break
  except X:break
 return "".join(N(x)for x in v[0])
while 1:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  P(g["position"]);s=1 if g["position"].split()[1]=="b" else-1
  g=R("/move",{"game":g["game"],"move":K(s)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
