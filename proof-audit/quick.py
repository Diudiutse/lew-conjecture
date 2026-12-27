from range17 import *
@lru_cache(500000)
def entry(u,v,r,N,P):
    return cyc(u,v,r,N,P)
def budget(r,N,P):
    if N:assert 0<=P<=r-2 and N>P and P**2<=4*(N-P)*(N+2)
def pay(k,r,X,Y,N,P):
    budget(r,N,P)
    for x,s in X:
        a,b,d,q=x[:4]
        if x[3:]!=(q,)*(k-3):
            if any(sum(entry(i,j,r,N,P) for i,j in zip(x,(w,)*(k-2)+(v,u)))>2*(s+z+C(k,2)*W) for u,v,w,z in Y):return False
            continue
        assert a>=b>=d>=q>=0
        for u,v,w,z in Y:
            if (k-5)*entry(q,w,r,N,P)+entry(q,u,r,N,P)+entry(q,v,r,N,P)+entry(a,w,r,N,P)+entry(b,w,r,N,P)+entry(d,w,r,N,P)>2*(s+z+C(k,2)*W):return False
    return True
def angle(k,r,X,t,Y,N,P):
    budget(r,N,P)
    assert X and Y
    for y in Y:
        assert len(y)==k and y[-1]>=0 and tuple(sorted(y,reverse=True))==tuple(y)
    for x,s in X:
        assert len(x)==k and x[-1]>=0 and tuple(sorted(x,reverse=True))==tuple(x)
        for y in Y:
            if sum(entry(i,j,r,N,P) for i,j in zip(x,reversed(y)))>2*(s+(t+C(k,2))*W):return False
    return True
sx=lru_cache(3000)(sx)
red=lru_cache(3000)(red)


