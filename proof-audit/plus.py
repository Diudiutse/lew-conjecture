from math import isqrt
from functools import cache
from fractions import Fraction as F
Z=10**5
@cache
def U(i,n,m):
    d=n-m
    assert 0<m<n
    H=((d*Z+isqrt(((d-2)**2+8*(n-1))*Z**2))//2+1)
    if not i:
        return min(H,d*Z+Z//10) if n>=40 and 3*m<=n else H
    G=(H-i*Z)**2+2*i*Z*((3*n+2)*Z-H)
    z=max(H+i*Z,(H+i*Z+isqrt(G))//2+1)
    assert 2*(z-i*Z)*(z-H)>=i*Z*((3*n+2)*Z-H)
    assert H*2>=i*Z
    R=(H-i*Z)**2+4*i*Z*((n+2*d)*Z-H)
    y=max(H+2*i*Z,(H+i*Z+isqrt(R))//2+1)
    assert (y-i*Z)*(y-H)>=i*Z*((n+2*d)*Z-H)
    return min(z,y)
@cache
def losses(t,A,V,Y=0,B=0):
    # n1 at least N. If d1<n1/3 the two next entries are each <= n1/3+9.
    N=520;M=260
    assert A<N and V<M and Y<V and t>=40
    D=N*Z//3-18*Z
    G=N*Z//3-27*Z
    # If d1>=n1/3 then d0>=n1/3 and first excess <= 7.
    D=min(D,(M-7-9)*Z)
    if Y:G=min(G,(M-7-9)*Z-U(2,M,Y))
    for m in range(V,M):
        # d0>=n1-m and hence n0/d0<=1+N/(N-m)
        C=(Z+2*N*Z//(N-m)+1)
        q=N*Z-U(1,N,m)-C
        D=min(D,q)
        if Y:G=min(G,q-U(2,m,Y))
    for n in range(A,N):
        for m in range(V,n):
            t0=max(t,2*n-m,n+B)
            q=n*Z-U(0,t0,n)+(t0-n)*Z
            h=U(1,n,m)
            D=min(D,q-h)
            if Y:G=min(G,q-h-min(h,U(2,m,max(Y,2*m-n))))
    return F(D,Z),F(G,Z)
