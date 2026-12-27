from fractions import Fraction as F
from math import comb as C
from itertools import product
cases=positive=0
gaps=[]
for y,p in product(range(2,11),range(2,21)):
 if not (y<=p+4 and p<=2*y):continue
 for e in range(C(y,2)):
  r=C(y,2)-e
  if r<y-5:continue
  cases+=1
  a=max(p,F(p+y+1,2)); b=p+y+1-a
  tail=p*p+y+2*e+4*y-a*a-b*b
  if tail<=0:continue
  positive+=1
  lower=max(0,C(y,3)-r*(y-2))
  # Maximize the signed bound using breakpoints of a concave piecewise linear function.
  maxT=min(C(y,3),C(y,3)-r*(y-2)+C(r,2),(p-2)*e//3)
  assert maxT>=0
  breaks={0,maxT,lower,(p-3)*e//3,(p-3)*e//3+1}
  signed=max(t-max(0,lower-t)+min(e,(p-2)*e-3*t) for t in breaks if 0<=t<=maxT)
  deficit=a**3+b**3-(p**3+7*y+6*(e+signed))
  assert deficit>=0 and deficit**2>=tail**3
  gaps.append((deficit**2-tail**3,y,p,e))
print(cases,positive,min(gaps))
