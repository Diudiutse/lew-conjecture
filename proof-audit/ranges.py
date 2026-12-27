from link5 import head,Q,C,isqrt,cache
from fractions import Fraction as F
from math import lcm
from collections import Counter
W=Q*lcm(*range(1,14))
def near(k,r):
    return ((r-1)*(1+(k-1)**2//2)+r-1)//r
def ceil(x):return -(-x.numerator//x.denominator)
def inv(n,b):
    return min(n*W,(b*W+isqrt(((b-2)**2+8*(n-1))*W**2)+2)//2)
@cache
def red(k,n,d):
    assert n>=k and 1<=d<=n
    gap=F(n*W-inv(n,d),W)
    out=set()
    for i in range(2,k):
        c=C(i,2)
        for m,a in ((1,i-1),(1,i),(i,n+c),(i-1,gap+c),(i-2,2*gap+c-n)):
            if not m:continue
            q=F(a,m)
            if not i-1<=q<=i:continue
            g=q*i-c
            z=max(g,n)
            b=min((z-g)/2,max(0,q+gap-g))
            out.add((ceil((q+z-g-b)*W),ceil((q+b)*W),ceil(q*W),int(z*W)))
    return sorted(out)
def cost(u,v,r,N):
    extra=4*W*(v+r*W)
    if N:
        assert v+r*W<=N*W
        extra=extra*N*W//(u+(N+r-1)*W)
    return u+v+isqrt((u-v)**2+extra)+1

def coarse(k,r,a,b,t,c,N=0):
    for u,v,q,s in red(k,a+b,b):
        for x,y,p,z in red(k,t,t-c):
            total=(k-4)*cost(q,p,r,N)+cost(q,x,r,N)+cost(q,y,r,N)+cost(u,p,r,N)+cost(v,p,r,N)
            if total>2*(s+z+W*C(k,2)):return False
    return True
def big():
    count=0
    for k in range(10,268):
        for m,r in ([(2,k-7)] if k>=15 else [(2,2),(3,k-7)]):
            a=near(k,m)
            assert coarse(k,r,a,k+1,3*k-11,0),(k,r)
            count+=len(red(k,a+k+1,k+1))*len(red(k,3*k-11,3*k-11))
    print('large',count,flush=True)
@cache
def profiles(k,n,d,h):
    l=min(k,n-d+1)
    if l==1:return [(n*W,)+(0,)*(k-1)]
    lines=[(i,(n+C(i,2))*W) for i in range(1,l+1)]
    cap=min([h]+[a//i for i,a in lines]+[(a-d*W)//(i-1) for i,a in lines[1:]])
    knots={0,cap}
    for i,a in lines:
        for j,b in lines:
            if j!=i:knots.update(((a-b)//(i-j),(a-j*h)//(i-j)))
    out=[]
    for q in knots:
        if 0<=q<=cap:
            z=min(a-i*q for i,a in lines)
            v=[0]+[min(i*h,i*q+z) for i,a in lines]
            if any(all(a<=b for a,b in zip(v,w)) for w in out):continue
            out=[w for w in out if any(a>b for a,b in zip(w,v))]+[v]
    assert out
    return [tuple(b-a for a,b in zip(v,v[1:]))+(0,)*(k-l) for v in out]
def full(k,r,n,d):
    assert k<=13
    return profiles(k,n,d,head(r,n,d)*(W//Q))
def water(x,y,E,budget):
    gaps=sorted(abs(a-b-W) for a,b in zip(x,y[::-1]))
    rhs=2*budget-sum(x)-sum(y)-len(x)*W
    rad=4*E*W**2
    for j,g in enumerate(gaps,1):
        rad+=g*g
        if j==len(x) or rad<=j*gaps[j]**2:
            free=rhs-sum(gaps[j:])
            return free>=0 and free**2>=j*rad
def exact(k,r,s,b,t,d,stats):
    pairs=[(x,y) for x in full(k,r-1,s,b) for y in full(k,r,t,d)]
    budget=(s+t+C(k,2))*W
    stats['quad']+=1
    if all(sum(cost(u,v,r,r+2*t-d) for u,v in zip(x,y[::-1]))<=2*budget for x,y in pairs):return
    stats['water']+=1
    E=F(t*((r+1)**2//4),k+r-1)
    assert all(water(x,y,E,budget) for x,y in pairs),(k,r,s,b,t,d)
def small(k,r,T):
    A=near(k,r)
    for t in range(T,101):
        assert coarse(k,r,50,k+1,t,0,r+2*t-1 if t<100 else 0)
    for a in range(A,50):
        assert coarse(k,r,a,35,100,max(0,33-a))
    for b in range(k+1,35):
        for u,v,q,z in red(k,A+b,b):
            x=(u,v)+(q,)*(k-2)
            for y in profiles(k,100,1,ceil(F(inv(100,b)*Q,W))*(W//Q)):
                assert sum(cost(i,j,r,0) for i,j in zip(x,y[::-1]))<=2*(z+(100+C(k,2))*W)
    stats=Counter()
    def visit(lo,hi):
        a,b,t=lo
        i,j,l=hi
        if b>=i+l:return
        if coarse(k,r,a,b,t,max(0,t-j,min(t-i,b-i-2)),r+2*l-1):return
        if hi==lo:
            stats['triple']+=1
            for d in range(1,1+min(t,b,max(a,t+a-b+2))):
                exact(k,r,a+b,b,t,d,stats)
            return
        m=max(range(3),key=lambda x:hi[x]-lo[x])
        mid=(hi[m]+lo[m])//2
        visit(lo,hi[:m]+(mid,)+hi[m+1:])
        visit(lo[:m]+(mid+1,)+lo[m+1:],hi)
    visit((A,k+1,T),(49,147,99))
    print(k,r,stats,flush=True)
if __name__=='__main__':
    assert __debug__
    for k,T in enumerate((10,12,15,18),6):
        for r in (2,3):small(k,r,T)
    big()
