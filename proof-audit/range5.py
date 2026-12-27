from range4 import *
def component():
    for m,c,z in [(1,3,12),(2,2,6),(3,1,5)]:
        g=min(gap(k,u,c*k-z) for k in range(6,268) for u in (3,m*k+1))
        print('components',g,flush=True)
        assert g>=0
@cache
def exterior(k,r,n,d,infinite=False):
    c=n-d
    if not c:return [(n*W,)+(0,)*(k-1)]
    l=min(k,c+1)
    assert k<=13
    top=min(n*Q,d*Q+ceil(F(2*c*Q,d-c))) if infinite else head(r,n,d)
    H=top*(W//Q)
    B=(d*Q+(c*Q+isqrt(c*c*(c+8)*Q*Q)+2)//2)*(W//Q)
    a=[(n+C(i,2))*W for i in range(1,l+1)]
    cap=min([H]+[v//i for i,v in enumerate(a,1)]+[(v-d*W)//i for i,v in enumerate(a[1:],1)])
    knots={0,cap,*range(W,l*W,W)}
    for i,v in enumerate(a,1):
        for j in range(1,l+1):
            if i!=j:
                for line in (B,j*H):
                    assert (line-v)%(j-i)==0
                    knots.add((line-v)//(j-i))
    best=[]
    for q in sorted(knots):
        if not 0<=q<=cap:continue
        shift=min(v-i*q for i,v in enumerate(a,1))
        v=[0]+[min(i*H,i*q+shift,B) for i in range(1,l+1)]
        if any(all(i<=j for i,j in zip(v,u)) for u in best):continue
        best=[u for u in best if any(i>j for i,j in zip(u,v))]+[v]
    assert best
    return [tuple(j-i for i,j in zip(v,v[1:]))+(0,)*(k-l) for v in best]
def fixed(k,r,a,b,t,Y,N):
    for u,v,q,s in red(k,a+b,b):
        for y in Y:
            if sum(cost(i,j,r,N) for i,j in zip((u,v)+(q,)*(k-2),reversed(y)))>2*(s+(t+C(k,2))*W):return False
    return True
def both(k,r,s,t,X,Y,N,stats):
    stats['full']+=1
    budget=(s+t+C(k,2))*W
    if all(sum(cost(i,j,r,N) for i,j in zip(x,reversed(y)))<=2*budget for x in X for y in Y):return True
    stats['water']+=1
    E=F(t*((r+1)**2//4),k+r-1)
    return all(water(x,y,E,budget) for x in X for y in Y)
def run(k,T,L):
    r=5
    A=14 if k==6 else near(k,r)
    assert gap(k,r,T-1)>=0 and gap(k,r+1,L-1)>=0
    if k==11:
        assert coarse(k,r,A,k+1,T,0)
        return
    def N(t,c):return r+t+min(c,t//L-1)
    for a in range(A,111):assert coarse(k,r,a,110,150,max(12,108-a))
    for b in range(k+1,110):tail(k,r,A,b,150)
    for c in range(12):
        t=150
        while True:
            hi=min(1023,t+t//4)
            assert fixed(k,r,max(A,t-2*c-2),t-c,t,exterior(k,r,t,t-c,True),N(hi,c) if t<1024 else 0)
            if t==1024:break
            t=hi+1
    stats=Counter()
    def check(t,d,z):
        c=t-d
        a=max(A,d-c-2)
        b=max(k+1,d)
        if coarse(k,r,a,b,t,t-z,N(t,c)):return
        if d!=z:
            m=(d+z)//2
            check(t,d,m)
            check(t,m+1,z)
            return
        stats['single']+=1
        Y=exterior(k,r,t,d)
        def ok(u,v):return fixed(k,r,u,v,t,Y,N(t,c))
        if ok(a,b):return
        stats['split']+=1
        assert ok(160,b)
        for i in range(b,t+159):
            lo=max(a,i-t+1,min(d,i-c-2))
            if ok(lo,i):break
            for j in range(lo,160):
                if ok(j,i):break
                assert both(k,r,i+j,t,full(k,r-1,i+j,i),Y,N(t,c),stats),(k,r,t,d,i,j)
    for t in range(T,150):check(t,1,t)
    print(k,stats,flush=True)
if __name__=='__main__':
    component()
    for k,(T,L) in enumerate(zip([9,12,15,18,21,24],[9,12,15,17,20,24]),6):run(k,T,L)
