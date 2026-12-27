from range5 import *
from link5 import up
@cache
def cap2(k,r,a,b,z):
    s=a+b
    H=up(r-1,a,min(b,a-z))
    X=head(r-1,s,b)
    Z=(H+isqrt(H*H+4*(a+r-1)*Q**2)+2)//2
    B=min((s+1)*Q,X+min(X,Z))
    if 2*b>a+3:B=min(B,b*Q+Z+ceil(F(2*a*Q,b*(2*b-a-3))))
    return B
@cache
def two(k,r,a,b,z):
    s=a+b
    cap=cap2(k,r,a,b,z)
    if cap==(s+1)*Q:return full(k,r-1,s,b)
    return capped(k,s,head(r-1,s,b),cap)
@cache
def capped(k,s,h,cap):
    assert k<=13
    out=set()
    bounds=[min(i*h,cap if i<=2 else i*h)*(W//Q) for i in range(1,k+1)]
    for j in range(2,k):
        f=W*(s+C(j,2))
        points={(j-1)*W,j*W}
        for i,v in enumerate(bounds,1):
            if i!=j:
                assert (v-f)%(i-j)==0
                points.add((v-f)//(i-j))
        for q in points:
            if not (j-1)*W<=q<=j*W:continue
            u=[0]+[min(v,f+(i-j)*q) for i,v in enumerate(bounds,1)]
            y=tuple(sorted((b-a for a,b in zip(u,u[1:])),reverse=True))
            assert y[-1]>=0
            out.add(y)
    return out
def support(t,c):return 6+t+min(c,t//9-1)
def star():
    n=0
    for c in range(12):
        t=50 if c<=8 else 200
        while True:
            n+=1
            u=min(511,t+t//4)
            N=support(u,c) if t<512 else 0
            a,b=t-2*c-2,t-c
            Y=exterior(6,6,t,b,True)
            s=a+b
            if c>=9:assert fixed(6,6,a,b,t,Y,N)
            else:
                for q in range(1,6):
                    g=C(q+1,2)
                    v=[0,inv(s,b),W*(s+min(-2,2*q-g))]+[W*(s+i*q-g) for i in range(3,7)]
                    x=tuple(l-j for j,l in zip(v,v[1:]))
                    assert min(x)>=0 and x==tuple(sorted(x,reverse=True))
                    assert all(sum(cost(i,j,6,N) for i,j in zip(x,y[::-1]))<=2*W*(s+t+15) for y in Y)
            if t==512:break
            t=u+1
    print(n,flush=True)
def run():
    assert min(gap(6,u,8) for u in (6,7))>=0
    for a in range(17,101):assert coarse(6,6,a,100,200,max(12,98-a))
    for b in range(7,100):tail(6,6,17,b,200)
    star()
    stats=Counter()
    for t in range(9,200):
        for d in range(1,t+1 if t<50 else t-8):
            c=t-d
            Y=exterior(6,6,t,d)
            N=support(t,c)
            A=max(16+(t>=12),d-c-2)
            B=max(7,d)
            def ok(a,b):return fixed(6,6,a,b,t,Y,N)
            stats['small' if t<50 else 'medium']+=1
            if ok(A,B):continue
            assert t<50 and ok(160,B)
            stats['refined']+=1
            for b in range(B,t+159):
                lo=max(A,b-t+1,min(d,b-c-2))
                if lo>=160 or ok(lo,b):break
                for a in range(lo,160):
                    if a>lo and ok(a,b):break
                    z=max(0,min(d,13-c,a-5)) if d>=6 else 0
                    assert both(6,6,a+b,t,two(6,6,a,b,z),Y,N,stats),(a,b,t,d)
    print(stats)
if __name__=='__main__':run()
