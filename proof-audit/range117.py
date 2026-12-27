from range10 import *
from layer11 import prove
from range109 import estimates
seven=[(D,a,8,j) for D,a,j in [(9,34,13),(10,39,13),(12,40,16),(15,45,20),(17,50,21),(20,55,24),(22,60,27),(25,70,30),(30,80,35),(38,100,43),(45,120,52),(60,160,70),(75,200,85),(90,230,100),(120,300,135)]]
def layers(k,T,J,h=8,out=4):
    count=0
    def step(i,left,m,remain,prev):
        nonlocal count
        assert i<h and remain>0
        for n in range(1,1+left//(h-i)):
            count+=1
            q=F(min(k-1,remain)**2,n*min(i*(i+out),m))
            if q>=n or prev+q>=m:continue
            step(i+1,left-(h-i)*n,n,remain-n,q)
    for u in range(J):step(1,h*u,100,T+u,0)
    print(k,'layers',count,flush=True)
@cache
def triple(k,a,b,D,J=None):
    if J is None:return profile(k,a,b,D)
    n=a+b
    h=max(inv(n,b),n*W//2)
    points=set(range(1,k))
    for j in range(2,k):
        for i,v in [(2,D),(3,J)]:
            if j==i:continue
            q=F(C(j,2)+v,j-i)
            if j-1<=q<=j:points.add(q)
    X=[]
    for q in points:
        g=max(i*q-C(i,2) for i in range(1,k+1))
        v=[0,h,W*(n+min(-D,2*q-g)),W*(n+min(-J,3*q-g))]+[W*(n+i*q-g) for i in range(4,k+1)]
        x=tuple(l-j for j,l in zip(v,v[1:]))
        assert min(x)>=0 and x[0]<=n*W and x==tuple(sorted(x,reverse=True))
        X.append((tuple(ceil(i) for i in x),n*W))
    return X
def finite(k,T,L,U,table,amin,J,off,last):
    stats=Counter()
    for t in range(T,U):
        def step(l,h):
            c=t-l
            A,B=max(amin(t),l-c-off),max(k+1,l)
            N=11+t+min(c,t//L-1)
            def z(a):return max(J,min(l-c,(a-c+1)//2),min(l,1+(k-1)**2//2-c,a-k+1) if l>=k else 0)
            def test(a):
                for D,u,v,j in table:
                    if a<u or B<v or z(a)<j:continue
                    X=profile(k,a,B,D)
                    if h==l:
                        q=compare(k,11,X,t,exterior(k,11,t,l),N)
                        if q:stats[D,q]+=1;return True
                    elif t>=28 and redpair(k,11,X,red(k,t,h),N):
                        stats[D,0]+=1;return True
            if test(A):return h-l+1
            if l<h:
                m=(l+h)//2
                return step(l,m)+step(m+1,h)
            assert k==7,(k,t,l)
            limit=next(u for u in (40,45,50,55,60,70,80,100) if u>A and test(u))
            stats[limit]+=1
            for a in range(A,limit):
                for b in range(B,a+t):
                    assert compare(k,11,[(x,(a+b)*W) for x in two(k,11,a,b,z(a))],t,exterior(k,11,t,l),N,True)
                    stats['fixed']+=1
            return 1
        assert step(1,last(t))==last(t)
    print(stats,flush=True)
def run():
    assert gap(7,11,10)>=0 and gap(7,12,10)>=0
    for t,a in [(11,34),(16,39),(25,40)]:prove(7,9,t,a)
    layers(7,11,13)
    grid(11,seven,120)
    estimates(11,[(D,max(120,a),j,D+10,D+(F(3,2) if D<=20 else F(5,2) if D<=38 else 4)) for D,a,b,j in seven])
    for b in range(8,140):assert compare(7,11,profile(7,40,b,9),350,outercap(7,11,b,350),0,True)
    assert redpair(7,11,profile(7,40,140,9),red(7,350,290),0)
    for c in range(60):
        a,b=350-2*c,350-c
        z=min(a,(a-c+1)//2)
        assert a>=160 and z>=70
        if c<=6:assert a>=300 and z>=135
        X=triple(7,a,b,60,min(2,7-c) if c<=6 else None)
        assert compare(7,11,X,350,exterior(7,11,350,b,True),0,True)
    finite(7,11,11,350,seven,lambda t:34 if t<16 else 39 if t<25 else 40,13,0,lambda t:t)
if __name__=='__main__':run()
