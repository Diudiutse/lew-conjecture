from fractions import Fraction as F
from math import isqrt,comb
from functools import cache
@cache
def table(y,core,h):
    a=min(y,F(1700000+isqrt((217+8*y)*10**10)+1,200000))
    pref=[min(a*i,y+comb(i,2)) for i in range(6)]
    best=[10**8]*6
    for k in range(52,0,-1):
        b=F(10*y-126*core,k)
        for j in range(1,6):
            r=pref[j]-pref[j-1]-h
            x=max(0,min(1,F(k+r,2*k)))
            b+=h+x*(r+k-k*x)
            best[j]=min(best[j],b)
    return best
def test(y,D,f,h,w,core):
    v=table(y,core,h)
    for k in range(30,7,-1):
        u=F(k,2)
        J=F(340+(0 if core else 10*D-40*f),13)
        R=F(5*y-63*core,13*u)
        limits=[R,min(v[1],y+5+R)]+v[2:]
        req=[y+D-J/u-5*u/289+j*(17-w-u)-limits[j] for j in range(6)]
        for x in range(11):
            if all(80*r+u*x*(8*j-x)>=0 for j,r in enumerate(req)):
                return k,x
if __name__=='__main__':
    w=F(22,5)
    assert 4*(1+F(4,17))<=5
    assert 4*(16*F(6,5)**2+4*F(7,17)**2)<=5*w*w
    for d,f,h,w0,core in [(0,0,4,4,1),(1,0,4,5,1),(6,0,4,5,0),(3,2,4,w,0),(4,4,5,w,0)]:
        pairs=[test(y,d,f,h,w0,core) for y in range(21*core,161)]
        assert all(pairs)
        print(d,len(pairs),pairs)
