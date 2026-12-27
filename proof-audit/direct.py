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
    return z
@cache
def losses(t,A,V,Y=0):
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
            t0=max(t,2*n-m)
            q=n*Z-U(0,t0,n)+(t0-n)*Z
            h=U(1,n,m)
            D=min(D,q-h)
            if Y:G=min(G,q-h-min(h,U(2,m,Y)))
    return F(D,Z),F(G,Z)
if __name__=='__main__':
    for a,V,Y in [(175,132,98),(149,114,84),(130,97,68),(131,98,70),(115,77,59),(156,111,84),(156,123,99),(140,110,86),(119,92,75)]:
        print(a,V,Y,[tuple(map(float,losses(a+b,a,V,Y))) for b in [20,110,170,280,850,1100]])
