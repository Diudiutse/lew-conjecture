from fractions import Fraction as F
from functools import cache
from math import isqrt
from collections import Counter
R=10**6
@cache
def mu(s,n):
    x=((s-2)**2+8*(n-1))*R*R
    return (s*R+isqrt(x)+2)//2
@cache
def bound(s,n,t,h,a,D=None):
    if n==0:return a*t
    if D is None:D=2*h*n
    b=[min(j*mu(s,n),R*(n+j*(j-1)//2)) for j in range(t+1)]
    u=[x-y for x,y in zip(b[1:],b)]
    # on each interval optimize A/g+B*g+C via adjacent integers (grid in 1/R)
    cuts=sorted(set([0]+[v-a*R for v in u if v>a*R]))
    best=None
    for j,lo in enumerate(cuts):
        hi=cuts[j+1] if j+1<len(cuts) else 10**12
        active=[a*R-v for v in u if v<=a*R+lo]
        A=4*D*R**2+sum(i*i for i in active)
        g=min(hi,max(lo,isqrt(A//len(active)))) if active else hi
        if not g:continue
        val=b[-1]+(4*D*R**2+sum(max(0,g+a*R-i)**2 for i in u)+4*g-1)//(4*g)
        if best is None or val<best:best=val
    return F(best,R)
def test(s,y,a,h):
    n=s+y-h
    p=max(s,139-n)
    if p>n+8:return 'range'
    eps=F(1,40 if y<=15 else 5 if y<22 else 2)
    eta=eps+2-a-h
    E=min(F(y+6,2),max(0,bound(s,y,3,2,a)-y-5+eps,(bound(s,y,4,2,a)-y-5+eps)/2))
    if s>2+E:
        V=F(2*y+4,s) if a==2 else F(2*y+min(2*y,s),s-1)
        penalty=F(2*y,s*(s+2*y)) if h and 2*y<=s else 0
        if eta>=V/(s-2-E)-penalty:return 'two'
    A=F(mu(p,p+n),R)-p
    d=p-F(mu(s,n),R)-F(2*n,p)
    if d>0:A=min(A,n/(p*d))
    if n+6>=A+bound(s,n,3,1,0):return 'three'
    if s>E and eta>=A+(F(y+2,s) if a==2 else 1+F(y,s))/(s-E):return 'one'
    raise ValueError(s,y,a,h)
if __name__=='__main__':
    print(Counter(test(s,y,a,h) for s in range(2,220) for y in range(min(188,s+111)+1) for a,h in [(2,0),(1,1),(1,0)]))
