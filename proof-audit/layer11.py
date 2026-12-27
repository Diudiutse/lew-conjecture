from ranges import F,C,isqrt,cache,near
from omit import gap
M=10**6
@cache
def upper(k,n):
    out=[]
    for j in range(k):
        a=j+C(k-j,2)
        cand=[F(k)]
        for H in (F(j+2),F(4*n,a)-j):
            p=(H-j)**2/4
            if H>j and H*(k+1-j)-p>=H*H/(k+2):
                cand.append(k-1+(2*n-H*a)/p)
        out.append(min(cand))
    return -((-max(out)*M)//1)
def valid(k,ns,Y):
    g=k-1
    v=len(ns)
    edges=[]
    endpoints=[]
    cur=0
    Y=max(Y,sum(ns))
    for i,n in enumerate(ns,1):
        a=ns[i-2] if i>1 else k+1
        e=n*min(a,i*(i+1))
        if i>1:
            e=min(e,(a+isqrt(a*a+4*a*(i+1)*n*(n-1)))//2)
        edges.append(e)
        endpoints.append((Y-cur,k+1+cur))
        cur+=n
    lo=[0]*(v+1)
    hi=[k*M]*(v+1)
    phi=[0]*(v+1)
    for _ in range(48):
        before=(lo[:],hi[:])
        for i,(l,h) in enumerate(endpoints):
            def value(x):
                if x<=M:return g*x+l*(M-x)
                if x>=g*M:return g*(k*M-x)+h*(x-g*M)
                j,r=divmod(x,M)
                return j*(k-j)*M+(k-2*j-1)*r
            val=min(value(lo[i]),value(hi[i]))
            if lo[i]<=M<=hi[i] or lo[i]<=g*M<=hi[i]:val=min(val,g*M)
            phi[i]=max(phi[i],val*val//(4*M*edges[i]))
        hi[1]=min(hi[1],upper(k,ns[0])-phi[1])
        for i,n in enumerate(ns):
            if hi[i]<lo[i]:return False
            D=(n*M)**2-4*n*M*(phi[i]+phi[i+1])
            if D<=0:return False
            w=max(0,(n*M-isqrt(D)-1)//2)
            for j in (i-1,i+1):
                if 0<=j<v:
                    cap=hi[j]-lo[j+1]
                    if cap<=0:return False
                    w=max(w,phi[max(i,j)]*M//cap)
            hi[i+1]=min(hi[i+1],hi[i]-w)
            lo[i]=max(lo[i],lo[i+1]+w)
            if hi[i+1]<lo[i+1] or hi[i]<lo[i]:return False
        if before==(lo,hi):break
    return True
def prove(k,r,T,A):
    count=0
    def step(ns,budget,Y):
        nonlocal count
        weight=r-len(ns)-1
        assert weight>0 and sum(ns)<Y,(k,r,T,A,ns)
        for n in range(1 if ns else 1+(k-1)**2//2,1+budget//weight):
            count+=1
            if valid(k,ns+[n],Y):step(ns+[n],budget-n*weight,Y)
    for a in range(near(k,r),A):step([],a*r,a+T)
    print(k,r,T,A,count,flush=True)
if __name__=='__main__':
    for k,t,l in zip(range(6,14),[9,12,14,17,20,23,27,30],[9,11,14,17,20,23,26,30]):
        assert gap(k,7,t-1)>=0 and gap(k,8,l-1)>=0
    for k,t,a in ((6,9,22),(6,16,26),(7,12,29),(7,16,32),(8,14,37),(9,17,46)):prove(k,7,t,a)
