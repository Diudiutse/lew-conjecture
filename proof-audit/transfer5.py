from fractions import Fraction as F
from math import comb as C
from functools import cache
@cache
def degree(y):
    for d in range(2,69):
        v=d-2-F(4*(d+2*y),d-1)
        if v>=0 and v*v>=2*y:
            assert (d-1)**2<=128*y
            return d-1
    raise AssertionError(y)
@cache
def reserve(y,p):
    a=max(0,p-2)
    b=2*a+y+9
    x=max(a,F(b,5))
    u=F(b-2*x,3)
    return [2*x**j+3*u**j-2*a**j-3*2**j for j in (2,3)]
def test(y,p,q):
    n=y-p
    z=n-q
    assert z>0
    e=C(p,2)+C(q,2)+2*(n+z)
    G=C(p,3)+C(q,3)+C(q,2)+2*z
    s,t=reserve(y,p)
    W=9*y+2*e-s
    V=t+8-31*y-18*e-6*G
    def ok(l,r):
        w=W+2*r
        if w<=0:return True
        h=max(0,q-2)*r//3
        m=max(0,-((2*z*l+8*z*(C(z,2)-l)-4*l*l)//(6*z)),-((z*z*l-4*l*l)//(3*z)))
        v=V-30*r-6*(2*h-max(h,m))
        if v>=0 and v*v>=(w+4)**3:return True
        if l==r:return False
        cut=(2*l+r)//3
        return ok(cut+1,r) and ok(l,cut)
    return ok(0,C(z,2) if q>1 else 0)
if __name__=='__main__':
    assert F(6*48,15)+3<=F(15,2)+18 and (2+F(56,33))/15<=F(1,4)
    assert [degree(y) for y in (160,310)]==[50,67]
    count=0
    for y in range(21,311):
        limit=degree(y)
        if y<=160:continue
        for p in range(1,limit+1):
            for q in range(1,p+1):
                assert test(y,p,q),(y,p,q)
                count+=1
    print(count)
