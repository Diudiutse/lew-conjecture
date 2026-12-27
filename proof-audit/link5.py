from functools import cache
from math import comb as C,isqrt
Q=10000
W=60*Q
@cache
def up(r,n,d):
    if d==1:return Q
    return max(up(r,n,d-1),head(r,n,d))
@cache
def head(r,n,d):
    if d==n or d==1:return d*Q
    a=n-d
    y=up(r,a,min(a,d))
    upper=min(n*Q,(Q*d+isqrt(((d-2)**2+8*(n-1))*Q**2)+2)//2)
    low=max(y,Q*d)
    while low+1<upper:
        z=(upper+low)//2
        b=z-Q*d
        rhs=max(min(2*a-i,a+r)*b+i*Q for i in {0,a,max(0,a-r)})
        if z*b*(z-y)>=Q*Q*rhs:upper=z
        else:low=z
    return upper
@cache
def profiles(n,d,r,known):
    k=min(5,n+1-d) if known else 5
    low=W*d if known else 0
    h=(head if known else up)(r,n,d)*60
    c=[(n+C(i,2))*W for i in range(1,k+1)]
    top=min([h]+[u//i for i,u in enumerate(c,1)]+[(u-low)//i for i,u in enumerate(c[1:],1)])
    knots={0,top}
    for i,u in enumerate(c,1):
        for j,v in enumerate(c,1):
            if i!=j:
                knots.update(((u-v)//(i-j),(u-j*h)//(i-j)))
    keep=set()
    for x in knots:
        if 0<=x<=top:
            A=min(u-i*x for i,u in enumerate(c,1))
            P=tuple(min(i*h,A+i*x) for i in range(1,k+1))
            assert P[0]>=low
            if any(all(m<=b for m,b in zip(P,p)) for p in keep):continue
            keep={p for p in keep if any(m<b for m,b in zip(P,p))}
            keep.add(P)
    return [tuple(b-a for a,b in zip((0,)+p,p))+(0,)*(5-k) for p in keep]
@cache
def outer(t,d):
    h=min(t-4,d) if t<=24 else d
    return profiles(t,h,3,False)+[v for i in range(h+1,d+1) for v in profiles(t,i,3,True)]
def test():
    N=P=0
    best=(10**15,)
    for m in range(41,116):
        @cache
        def angle(u,v):
            r=(u-v)**2+4*(m*W-u)*(v+3*W)//(m+2)
            return u+v+isqrt(r)+1
        for t in range(11,m-14):
            s=m-t
            for b in range(10,min(s-5,(m-1)//2)+1):
                d=min(t,b,max(m-b-20,m-2*b+2))
                assert d>=1
                N+=1
                for u in profiles(s,b,2,True):
                    for v in outer(t,d):
                        loss=2*W*(m+10)-sum(angle(x,y) for x,y in zip(u,reversed(v)))
                        assert loss>=0
                        best=min(best,(loss,m,b,s-b))
                        P+=1
    print(N,P,best,2*W)
if __name__=='__main__':test()
