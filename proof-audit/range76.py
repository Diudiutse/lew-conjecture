from range66 import *
@cache
def shifted7(k,a,b,loss):
    n=a+b
    h=max(inv(n,b),n*W//2)
    out=[]
    for q in range(1,k):
        g=C(q+1,2)
        v=[0,h,W*(n+min(-loss,2*q-g))]+[W*(n+i*q-g) for i in range(3,k+1)]
        x=tuple(l-j for j,l in zip(v,v[1:]))
        assert min(x)>=0 and x==tuple(sorted(x,reverse=True)),(k,a,b,loss,x)
        out.append((x,n*W))
    return out
@cache
def smallx(k,a,b):
    return [((u,v)+(q,)*(k-2),s) for u,v,q,s in red(k,a+b,b)]
def compare(k,r,X,t,Y,N,tail=False):
    if all(sum(cost(i,j,r,N) for i,j in zip(x,y[::-1]))<=2*(s+(t+C(k,2))*W) for x,s in X for y in Y):return 1
    if tail:return 0
    E=F(t*((r+1)**2//4),k+r-1)
    return 2 if all(water(x,y,E,s+(t+C(k,2))*W) for x,s in X for y in Y) else 0
def check(a,b,t,c,Y,N,tail=False):
    if compare(6,7,smallx(6,a,b),t,Y,N,tail):return True
    return a>=max(40,c+20) and t-2*c>=10 and compare(6,7,shifted7(6,a,b,5),t,Y,N,tail)
def run76():
    for a in range(26,166):assert coarse(6,7,a,165,350,max(25,163-a))
    for b in range(7,165):tail(6,7,26,b,350)
    for c in range(25):assert check(348-2*c,350-c,350,c,exterior(6,7,350,350-c,True),0,True)
    stats=Counter()
    for t in range(349,8,-1):
        for d in range(1,t+1):
            c=t-d
            N=t+7+min(c,t//9-1)
            Y=exterior(6,7,t,d)
            B=max(7,d)
            A=max(22 if t<16 else 26,d-c-2)
            def ok(a,b):return check(a,b,t,c,Y,N)
            if ok(A,B):continue
            assert t<90,(t,d)
            if not ok(max(A,107-t),B):
                assert ok(200,B)
                for a in range(max(A,107-t),200):
                    if ok(a,B):break
                    stats['size']+=1
                    assert ok(a,max(B,213-t-a))
            stats['refined']+=1
            for a in range(A,213-t-B):
                hi=min(105,212-t-a,a+t-1,a+c+2 if a<d else 105)
                if hi<B:continue
                if ok(a,B):break
                for b in range(B,hi+1):
                    z=max(0,min(d,13-c,a-5) if d>=6 else 0,min(d-c,(a-c+1)//2),min(6,b-t-2))
                    assert 0<=z<a
                    assert both(6,7,a+b,t,two(6,7,a,b,z),Y,N,stats),(a,b,t,d)
        if t in (90,50,16,9):print(t,stats,flush=True)
if __name__=='__main__':run76()
