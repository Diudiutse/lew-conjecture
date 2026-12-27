"""Independent envelope, using discrete concavity rather than breakpoints."""
from math import comb as c
from fractions import Fraction as Q
from collections import Counter
stats=Counter()
def penalty(n,e):
 return max(0,-((n*n*e-4*e*e)//(3*n)))
def peak(L,H,B,A):
 def f(t):return t-max(0,L-t)+min(A,B-3*t)
 i,j=0,H
 assert j>=0
 while i<j:
  x=(i+j)//2
  if f(x+1)>f(x):i=x+1
  else:j=x
 return f(i)
def test(name,W,V):
 assert V>=0 and V*V>=W**3,(name,W,V)
 stats[name]+=1
for p in (2,3):
 for y in range(p+1,2*p+16):
  for e in range(c(y,2)+(p==2)):
   W=5*y+2*e-Q((y+3)**2,2)
   if W>0:
    B=(p-2)*e
    G=peak(penalty(y,e),B//3,B,(p-2)*y)
    test('small',W,Q((y+3)**3,4)-7*y-6*(e+G))
for z in range(1,64):
 for r in range(c(z,2)+1):
  e=c(z,2)-r
  L=max(penalty(z,e),c(z,3)-r*(z-2))
  for p in range(max(z-15,2),z+4):
   H=min(c(z,3),c(z,3)-r*(z-2)+c(r,2),min(z-2,p-2)*e//3)
   B=(p-1)*e
   # Work in half units, including all r values.
   if p>=4:
    D=max(0,z+3-p)
    for j in (0,1,2):
     W=8*j-18+4*z-4*r+D*D
     if W<=0:continue
     Z=p**3+6*(j==1)+13*z+6*(e+peak(L,H,B,2*e)+j*z)
     test('far',Q(W,2),p**3+(z+3)**3-Q(3*(p+z+3)*D*D,4)-Z)
   D=max(0,z+1-p)
   if 8*z-6-4*r+D*D<=0:continue
   for core in range(z):
    l=z-core
    if r<max(0,c(core,2)-core*(p-1))+l*max(0,core-3):continue
    A=max(2*i+min(c(l,2),e-i) for i in [min(e,c(core,2))])
    J=l+max(0,l*core-r)+max(0,2*core-p*(p-1))
    X=(p+1)**2+2*p-1+z+2*e+2*(4*z-J)
    W=2*(X-(p+1)**2-(z+2)**2-2*p+2)+D**2
    if W<=0:continue
    Z=(p+1)**3-1+13*z+6*(e+peak(L,H,B,A)+2*core)
    test('near',1+Q(W,2),(p+1)**3+(z+2)**3-Q(3*(p+z+3)*D*D,4)-Z-1)
z=64
for d in range(16):
 test('large',1+4*z+Q((d+3)**2,2),max(2*(z-4)*(z-2),d*z*(z-1))-6*z-1-Q(3*(2*z+6)*(d+3)**2,4))
print(stats)
