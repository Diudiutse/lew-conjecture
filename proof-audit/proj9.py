from math import isqrt
from functools import lru_cache
from bisect import bisect_right
from zero9data import T,rows
Q=32
K=9*Q
def cost(a,z):
    if not a:return z
    A=a*Q
    if 4*z>A:return K+1
    return (A-isqrt(A*(A-4*z)-1)-1)//2 if z and 4*z<A else 2*z
@lru_cache(None)
def intervals(n):
    def req(u):
        j,t=divmod(u,Q)
        return Q*j*(9-j)+t*(8-2*j)+min(48,n)*max(0,Q-u)+9*max(0,u-8*Q)
    return [(u,min(req(u),req(u+1))**2,min(u+1,K-u,K//2)) for u in range(K)]
@lru_cache(50000)
def choices(a,b,n,e):
    out={}
    for u,F,z in intervals(n):
        if 9*F>=4*e*z*(K-z):continue
        w=F//(4*Q*e)
        hi=u+1-cost(b,w)
        lo=u+cost(a,w)
        if hi>=0 and lo<=K:out[lo]=max(out.get(lo,-1),hi)
    v=-1
    for i in sorted(out):
        if out[i]<=v:del out[i]
        else:v=out[i]
    return sorted(out.items())
def combine(D,ways):
    i=0
    for low,high in ways:
        while i<len(D) and D[i][0]<=high:i+=1
        if i:yield low,D[i-1][1]
@lru_cache(None)
def tail(n,a):
    if n==a:return [(0,n)]
    d={}
    for b in range(1,n-a+1):
        U=tail(n-a,b)
        if U:
            for u,w in combine(U,choices(a,b,n-a,a*b)):d[u]=max(d.get(u,0),n+w)
    ans=[]
    for u,v in sorted(d.items()):
        if not ans or v>ans[-1][1]:ans.append((u,v))
    return ans
def possible(n,a,r,b,target):
    q=r+3-b
    h=choices(0,a,n,(q-1)*a)
    if not h:return False
    if a==n:return n>=target
    for j in range(1,n-a+1):
        V=tail(n-a,j)
        if not V or V[-1][1]+n<target:continue
        e=min(j*min(a,2*q),(a+isqrt(a*a+4*a*q*j*(j-1)))//2)
        for low,v in combine(V,choices(a,j,n-a,e)):
            if low>h[-1][1]:break
            if v+n>=target:return True
    return False
for r,row in enumerate(rows,16):
    for b,limit in enumerate(row,1):
        for n in range(T[r-16],limit):
            for a in range(33 if r==b else 1,n+1):
                assert not possible(n,a,r,b,b*T[r-16]),(n,a,r,b)
    print(r,row,flush=True)
