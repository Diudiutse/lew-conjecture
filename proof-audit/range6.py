from range5 import *
@cache
def shifted(k,n,b,loss):
    gap=F(n*W-inv(n,b),W)
    out=set()
    for j in range(2,k):
        c=C(j,2)
        for x,m in ((j-1,1),(j,1),(c+n,j),(c+gap,j-1),(2*gap-n+c,j-2),(loss+c,j-2)):
            if not m:continue
            q=F(x,m)
            if not j-1<=q<=j:continue
            g=j*q-c
            z=n-g
            v=min(z/2,max(0,q+gap-g))
            e=max(0,loss+2*q-g)
            assert z>=0 and v>=2*e
            out.add(tuple(ceil(W*l) for l in (q+z-v,q+v-e,q+e)+(q,)*(k-3)))
    return out
def concentrated(k,r,t,c,Y,N):
    b=t-c
    a=t-2*c-2
    X=shifted(k,a+b,b,4)
    assert X and all(sum(cost(i,j,r,N) for i,j in zip(x,y[::-1]))<=2*W*(a+b+t+C(k,2)) for x in X for y in Y)
def run6(k,T,L):
    r=6
    def A(t):return (18 if t<22 else 23) if k==7 else near(k,r)
    def N(t,c):return r+t+min(c,t//L-1)
    assert gap(k,r,T-1)>=0 and gap(k,r+1,L-1)>=0
    if k>=11:
        for t in range(T,151):assert coarse(k,r,A(t),k+1,t,0,N(t,t-1) if t<150 else 0)
        return
    for a in range(A(250),111):assert coarse(k,r,a,110,250,max(18,108-a))
    for b in range(k+1,110):tail(k,r,A(250),b,250)
    stats=Counter()
    for c in range(18):
        t=250
        while True:
            stats['tail']+=1
            Y=exterior(k,r,t,t-c,True)
            if k<=8 and c<=11:
                concentrated(k,r,t,c,Y,0)
                break
            hi=min(4095,t+t//4)
            assert fixed(k,r,max(A(t),t-2*c-2),t-c,t,Y,N(hi,c) if t<4096 else 0)
            if t==4096:break
            t=hi+1
    def visit(t,d,z):
        c=t-d
        a=max(A(t),d-c-2)
        b=max(k+1,d)
        if coarse(k,r,a,b,t,t-z,N(t,c)):return
        if d<z:
            m=(d+z)//2
            visit(t,d,m)
            visit(t,m+1,z)
            return
        stats['single']+=1
        Y=exterior(k,r,t,d)
        def ok(u,v):return fixed(k,r,u,v,t,Y,N(t,c))
        if ok(a,b):return
        if k<=8 and t>=45 and c<=11:
            stats['transfer']+=1
            return concentrated(k,r,t,c,Y,N(t,c))
        stats['split']+=1
        assert ok(160,b)
        for i in range(b,t+159):
            lo=max(a,i-t+1,min(d,i-c-2))
            if ok(lo,i):break
            for j in range(lo,160):
                if ok(j,i):break
                assert both(k,r,i+j,t,full(k,r-1,i+j,i),Y,N(t,c),stats)
    for t in range(T,250):visit(t,1,t)
    print(k,stats,flush=True)
if __name__=='__main__':
    for k,(T,L) in enumerate(zip((12,15,17,20,24,27),(12,14,17,20,23,27)),7):run6(k,T,L)
