from math import comb,isqrt
from fractions import Fraction as F
from itertools import combinations as choose
from collections import Counter
def cases():
 for m in range(4,21):
  b=F(m,3); c=-F(m,m-3); w=m*(b-c)
  L=F(m-3+F(isqrt(((m-3)**2+8*(m-1))*10**12)+1,10**6),2)
  # Enumerate the even second trace. Keep exact minimum-degree cost.
  for x in range(2,m*(m-1)+1,2):
   if x<=w or x<3*m:continue
   if x*x+(5-m)*x*m>4*m*m*(m-1):continue
   q,r=divmod(x,m)
   upper=min(x,4*m*(m-1)-(m*q*q+2*r*q+r)-x)
   if m*(b*b-c*c)-(L-2*c)*(x-w)<6*(upper//6):
    yield m;break
print(list(cases()),flush=True)

def grids(d):
 for pairs in range(d//2+1):
  rows=list(range(pairs))*2+list(range(pairs,d-pairs))
  def rec(cols):
   i=len(cols)
   if i==d:
    yield tuple(zip(rows,cols))
    return
   for j in range(max(cols,default=-1)+2):
    if pairs<=i<2*pairs and j==cols[i-pairs]:continue
    yield from rec(cols+[j])
  yield from rec([])
def verify(X):
 m=len(X)
 M=[[0]*m for _ in X]
 if max(Counter(x-{i} for x in X for i in x).values())>3:return False
 for i,j in choose(range(m),2):
  a=X[i]-X[j];b=X[j]-X[i]
  if len(a)==1:
   l=sum(v<min(a) for v in X[i])+sum(v<min(b) for v in X[j])
   M[i][j]=M[j][i]=(-1)**l
 deg=[sum(map(abs,r)) for r in M]
 if min(deg)<3 or max(deg)!=deg[0] or sum(deg)*3*(m-3)<=m**3:return False
 # Characteristic polynomial of additive third compound via power sums.
 # tr(A^j) from sums of ordered triples minus repeated-index contributions.
 n=comb(m,3)
 A=[[int(i==j) for i in range(m)] for j in range(m)]
 power=[]
 for i in range(n+1):
  power.append(sum(A[j][j] for j in range(m)))
  A=[[sum(x*y for x,y in zip(row,col)) for col in M] for row in A]
 def conv(a,b):
  return [sum(comb(j,i)*a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]
 cube=conv(conv(power,power),power)
 double=conv([v*2**j for j,v in enumerate(power)],power)
 q=[(cube[j]-3*double[j]+2*power[j]*3**j)//6 for j in range(n+1)]
 tr=conv([m**j for j in range(n+1)],[(-1)**j*v for j,v in enumerate(q)])
 coeff=[1]
 for j in range(1,n+1):
  num=sum((-1)**(i-1)*coeff[-i]*tr[i] for i in range(1,j+1))
  assert num>=0 and num%j==0
  coeff.append(num//j)
 return True
for m in cases():
 count=0
 for d in range(m*m//(3*(m-3))+1,m):
  t=m-1-d
  assert t<=3
  unique=set()
  for G in grids(d):
   r=max(i for i,j in G)+1
   c=max(j for i,j in G)+1
   center=frozenset(range(r+t))
   X=[center]+[center-{i}|{r+t+j} for i,j in G]
   e=d+sum(i==k or j==l for (i,j),(k,l) in choose(G,2))
   if 2*(e+4*t+comb(t,2))*3*(m-3)<=m**3:continue
   if t==0:count+=verify(X);continue
   options=[]
   for I in choose(range(r+t),2):
    for J in choose(range(c+t),2):
     w=sum(i in I and j in J for i,j in G)
     if w+t-1<3 or 2*(e+w+4*(t-1)+comb(t,2))*3*(m-3)<=m**3:continue
     options.append((w,center-set(I)|{r+t+j for j in J}))
   for group in choose(options,t):
    if 2*(e+sum(w for w,x in group)+comb(t,2))*3*(m-3)<=m**3:continue
    faces=frozenset(X+[x for w,x in group])
    if faces in unique:continue
    unique.add(faces)
    count+=verify([center]+list(faces-{center}))
 print(m,count,flush=True)
