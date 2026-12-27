"""Scaled integer tail comparisons. Iterate all integral exceptional counts."""
from math import comb as C
from collections import Counter
from functools import cache
tested=Counter()
def reject(name,x,y,den=1):
 if x<=0:return
 assert y>=0 and y*y*den**3>=x**3,(name,x,y,den)
 tested[name]+=1
@cache
def losses(p,s,w):
 if s>=w:return 0,0
 a=max(p*6,2*(p+s+w))
 b=(6*(p+s+w)-a)//2
 return tuple(sum((6*x)**i for x in (p,s,w))-a**i-2*b**i for i in (2,3))
def lower(n,e,r):
 return max(0,C(n,3)-r*(n-2),-((n*n*e-4*e*e)//(3*n)))
for y in range(2,41):
 for e in range(C(y,2)+1):
  if (y,e)==(3,3):continue
  Z=7*y+6*(e+min(e,y)-lower(y,e,C(y,2)-e))
  for p in range(4,2*y+1):
   a=max(6*p,2*(p+y+3));b=3*(p+y+3)-a//2
   reject('small',36*(p*p+5*y+2*e)-a*a-2*b*b,a**3+2*b**3-216*(p**3+Z))
for z in range(1,39):
 for r in range(C(z,2)+1):
  e=C(z,2)-r;L=lower(z,e,r)
  for q in range(3,z+5):
   H=min(C(z,3),C(z,3)-r*(z-2)+C(r,2),e*(min(q,z)-2)//3)
   def G(cap):
    budget=(q-1)*e
    # slope is positive before budget-cap, negative after crossing
    a=min(H,max(0,(budget-cap)//3))
    def g(t):return t-max(0,L-t)+min(cap,budget-3*t)
    return max(g(a),g(min(H,a+1)))
   for h in (0,1):
    s=q+h;w=z+3-h
    a,b=losses(max(4,s),s,w)
    x=36*(z*z-2*r+8*z+3-h-w*w)+a
    if x<=0:continue
    den=2*w-1
    for c in range(z-1):
     l=z-c
     if r<max(0,C(c,2)-c*(q-1))+l*max(0,c-3):continue
     f=max(l+max(0,l*c-r),(2-h)*l)+max(0,2*c-q*(q-1))
     X=(x-72*f)*den+(36*f if h and s>=w else 0)
     if X<=0:continue
     u=min(e,C(c,2))
     g=G(2*u+min(C(l,2),e-u))
     debit=0 if h else 6*q
     if s>w or (h and s==w):debit=6*l
     V=216*(w**3+h-25*z-6*e+18*l-6*g-2-debit)-b
     reject('near'+str(h),X+36*den,V,den)
   for j in (0,1,2,4):
    w=z+3
    for p in ([4,5] if j==4 and q<=4 else [max(4,q)]):
     a,b=losses(p,q,w)
     X=36*(2*j+z*z-2*r+8*z-w*w)+a
     if X<=0:continue
     V=216*(w**3-6*int(j in (1,2))-13*z-6*e)-b
     limit=min(z,j*(q-2))
     g=G(e+min(e,j*C(q-2,2)))
     if j<4:
      reject('far',X-72*(z-limit if j else max(0,z-9)),V-1296*(g+limit))
      continue
     for t in range(limit+1) if p==4 else [limit]:
      if p==4:
       if r<C(t,2)-min(3*t//2,t*t//4)+max(0,t-4)*(z-t):continue
       u=t//2 if q==4 else 0
       g=G(e+u-max(0,C(t,2)-r-u))
      for i in range(z-t+1):
       reject('square'+str(p==4),X-144*(z-t-i),V-1296*(g+t-4*i))
print(tested)
