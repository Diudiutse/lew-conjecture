from link5 import W,profiles,isqrt,cache
from fine5 import farfee,F,U,rt
from functools import lru_cache
@lru_cache(500000)
def pays(r,b,m,t,d):
    if m-t<max(b,5) or t<5:return False
    L=profiles(m-t,b,r-1,True)
    Y=profiles(t,d,r,True)
    N=(r+2*t-d)*W
    H=(m+r-1)*W
    for local in [True,False]:
        ok=True
        for P in L:
            for Q in Y:
                s=sum(P)+sum(Q)
                for u,v in zip(P,reversed(Q)):
                    x=u+(r-1)*W
                    a,c=(N,N+x) if local else (H-x,H)
                    s+=isqrt((u-v)**2+4*(v+r*W)*W*a//c)+1
                if s>2*(m+10)*W:
                    ok=False
                    break
            if not ok:break
        if ok:return True
    return False
@cache
def outside(r,y,b,D,a,other=0):
    return all(pays(r,b,b+y+D,t,d) for d in (D,D-1) for t in range(max(8,d,D+other-2),y+D-a+1))
@cache
def nearcut(r,m,b,v,u):
    return u>=2 and all(pays(r,b,m,t,d) for d in [u,u-1] for t in range(max(8,d),v+1))
@cache
def fee1(y,b,w):
    error=0
    for c in range(y+1):
        slope=min((w+5)*4*U,U+rt(1+16*(2*y+4-c)))
        if b*4*U<=slope:return 2
        error=max(error,F((2+c)*4*U,b*(4*b*U-slope)))
    return error
@cache
def choices(r,y,D,e,p,q,l,near):
    n=y-p
    z=n-q
    w=z-l
    t=y+D-e
    if t<26:return ()
    possible=[]
    E=farfee(2,D,y,w)+farfee(3,p,n,w) if not near else 2
    for b in range(max(10,D,41-t),min(t-1,115-t,y+2 if not near else 115)+1):
        if near:
            for v,u in ((y,p),(n,q),(z,l)):
                if not nearcut(r,b+t,b,v,u):break
                if v-u<21:break
            if v-u<21 and nearcut(r,b+t,b,v,u):continue
        else:
            if E<=F(1,2) and E+fee1(y,b,w)<=F(1,2):continue
            total=sum(v for v in [p,q,l] if b>y-v+4)
            a=max([5,(total+1)//2]+[v for v,f in [(p,n+4),(q,z+6),(l,w+8)] if b>f])
            if outside(r,y,b,D,a):continue
            if q>=3 and b>p+z+4 and D>max(n+4,p+z+2) and outside(r,y,b,D,p,q) and outside(r,y,D,b,p,q):continue
        possible.append(b)
    return tuple(possible)
