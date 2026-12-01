import json,os,urllib.request as r,urllib.error as E
W=os.environ["MAKEFUN_ENV_URL"]
Y=[-1]*128;Z=[-1]*128
for q in range(32):
 x=q//4;w=q%4*2+x%2
 for k in range(4):
  a=1-2*(k>1);b=2*(k%2)-1;p=x+a;v=w+b
  if 0<=p<8 and 0<=v<8:Y[q*4+k]=p*4+v//2
  p+=a;v+=b
  if 0<=p<8 and 0<=v<8:Z[q*4+k]=p*4+v//2
P="31212222333344545665677678870000"
N=30000;M=100000;C=[0];T={};I={};H={}
class B(Exception):pass
def n(q):return chr(97+q%4*2+(q//4)%2)+str(q//4+1)
def d(v,s):return range(4)if v%2==0 else range(2*s,2*s+2)
def j(b,s,q,v,p,c,o):
 a=0
 for k in d(v,s):
  m=Y[q*4+k];x=b[m];l=Z[q*4+k]
  if l<0 or b[l]or not x or(x-1)//2==s:continue
  a=1;b[m]=0;p.append(l);c.append(m)
  if v%2 and l//4==7-7*s:o.append((tuple(p),tuple(c)))
  else:j(b,s,l,v,p,c,o)
  c.pop();p.pop();b[m]=x
 if not a and c:o.append((tuple(p),tuple(c)))
def g(b,s):
 X=bytearray(b);o=[]
 for q in range(32):
  v=X[q]
  if v and(v-1)//2==s:
   X[q]=0;j(X,s,q,v,[q],[],o);X[q]=v
 if o:return o
 for q in range(32):
  v=X[q]
  if v and(v-1)//2==s:
   for k in d(v,s):
    t=Y[q*4+k]
    if t>=0 and not X[t]:o.append(((q,t),()))
 return o
def p(b,m,s):
 X=bytearray(b);a,c=m;v=X[a[0]]
 for t in c:X[t]=0
 X[a[0]]=0;l=a[-1]
 if v%2 and l//4==7-7*s:v+=1
 X[l]=v
 return bytes(X)
def e(b,s):
 t=0;u=0
 for i,v in enumerate(b):
  if v:
   u+=1;z=(100,140)[v%2==0]+(int(P[i if v!=3 else(7-i//4)*4+i%4])if v%2 else min(i//4+1,8-i//4));t+=z if(v<3)==(s==0)else-z
 return t+3+t*(11-u)//24*(u<12)
def o(b,s,m,v,l):
 def k(w):
  p,c=w;x=b[p[0]];z=99999*(w==v)
  if c:z+=sum((140,100)[b[t]%2]for t in c)*10-(140,100)[x%2]
  if x%2 and p[-1]//4==7-7*s:z+=500
  if I.get(l)==w:z+=300
  return z+H.get((p[0],p[-1]),0)
 return sorted(m,key=k,reverse=True)
def q(b,s,a,w,d):
 C[0]+=1
 if C[0]>N:raise B
 t=e(b,s)
 if t>=w:return w
 if t>a:a=t
 if d<=0:return a
 c=g(b,s)
 if not c:return-M
 c=[m for m in c if m[1]]
 c.sort(key=lambda m:-sum(3-b[t]%2 for t in m[1]))
 for m in c:
  z=-q(p(b,m,s),1-s,-w,-a,d-1)
  if z>=w:return w
  if z>a:a=z
 return a
def f(b,s,d,a,w,l):
 C[0]+=1
 if C[0]>N:raise B
 if d<=0:return q(b,s,a,w,12)
 k=(b,s);t=T.get(k);v=None;x=a;y=w
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>a:a=t[2]
  elif t[1]==2 and t[2]<w:w=t[2]
  if a>=w:return t[2]
  v=t[3]
 m=g(b,s)
 if not m:return-M+l
 m=o(b,s,m,v,l);u=None;z=-M
 for e in m:
  n=-f(p(b,e,s),1-s,d-1,-w,-a,l+1)
  if n>z:z=n;u=e
  if n>a:a=n
  if a>=w:
   I[l]=e;A=(e[0][0],e[0][-1]);H[A]=H.get(A,0)+d*d
   break
 T[k]=(d,(z<=x)*2+(z>=y),z,u)
 return z
def R(b,s):
 m=g(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 x=o(b,s,m,None,0)[0];C[0]=0
 for d in range(1,10):
  try:
   t=T.get((b,s));w=o(b,s,m,t[3]if t else None,0);a=-M;v=-M;u=w[0]
   for e in w:
    z=-f(p(b,e,s),1-s,d-1,-M,-a,1)
    if z>v:v=z;u=e
    if z>a:a=z
   x=u
  except B:break
 return x
def y(p,L):
 d={n(i):c for i,c in enumerate(p[:32])}
 def k(m):
  v=d[m[:2]];j=(len(m)-2)//2 if abs(int(m[3])-int(m[1]))==2 else 0
  f="81"[v=="w"]if v in"bw"else 0
  return(-j,not(f and m[-1]==f),v.isupper())
 return min(L,key=k)
def c(p,L,k):
 if len(L)==1:return L[0]
 if k and k<5000:return y(p,L)
 try:b=bytes("bBwW".find(x)+1 for x in p[:32]);s=p[33]=="w";m=R(b,s)
 except Exception:m=None
 if m is not None:
  t="".join(n(q)for q in m[0])
  if t in L:return t
 return y(p,L)
def u(p,y):
 for a in range(3):
  try:
   with r.urlopen(W+p,json.dumps(y).encode())as z:return json.load(z)
  except E.HTTPError:
   if a==2:return{"_":1}
  except Exception:
   if a==2:return{"_":1}
w=D=l=0
while 1:
 for a in range(9):
  G=u("/game",{})
  if"_"not in G:break
 if"_"in G:break
 if G.get("status")=="done":break
 while G.get("status")=="your_move":
  m=c(G["position"],G["legal_moves"],G.get("clock_left_ms"))
  x=u("/move",{"game":G["game"],"move":m})
  if"_"in x:
   a=next((z for z in G["legal_moves"]if z!=m),0)
   if a:x=u("/move",{"game":G["game"],"move":a})
   if"_"in x:u("/resign",{"game":G["game"]});G=u("/game",{});T={};I={};H={};break
  G=x
 if G.get("status")=="over":
  O=G.get("outcome");w+=O=="win";D+=O=="draw";l+=O=="loss";T={};I={};H={}
print("done",w,D,l)
