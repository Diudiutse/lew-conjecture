from range9 import *
table=[(7,31,8,10),(9,40,8,13),(9,31,26,12),(11,40,26,15),(14,52,8,20),(20,80,8,28)]
def grid(r,rows,bound):
    p=q=0
    for D,A,B,J in rows:
        for a in range(A,bound):
            for b in range(B,a+20):
                p+=1
                assert cap2(7,r,a,b,J)<=(a+b-D)*Q
            h=up(r-1,a,a-J)
            z=(h+isqrt(h*h+4*(a+r-1)*Q**2)+2)//2
            b=a+20
            q+=1
            assert z+F(2*a*Q,b*(2*b-a-3))<=(a-D)*Q
    print(p,q,flush=True)
def run(k):
    T,A,J,D=(11,31,10,7) if k==7 else (14,40,13,9)
    assert min(gap(k,r,T-1) for r in (10,11))>=0
    prove(k,8,T,A)
    adjacent(k,T,J)
    for b in range(k+1,140):assert compare(k,10,profile(k,A,b,D),350,outercap(k,10,b,350),0,True)
    assert redpair(k,10,profile(k,A,140,D),red(k,350,290),0)
    for c in range(60):
        a,b=348-2*c,350-c
        assert a>=230 and min(350-2*c,(a-c+1)//2)>=80
        assert compare(k,10,profile(k,a,b,60),350,exterior(k,10,350,b,True),0,True)
    stats=Counter()
    for t in range(T,350):
        def step(l,h):
            c=t-l
            a,b=max(A,l-c-2),max(k+1,l)
            N=10+t+min(c,t//T-1)
            z=max(J,min(l-c,(a-c+1)//2))
            if l>=k:z=max(z,min(l,1+(k-1)**2//2-c,a-k+1))
            for w,u,v,j in table:
                if w<D or a<u or b<v or z<j:continue
                X=profile(k,a,b,w)
                if h==l:
                    q=compare(k,10,X,t,exterior(k,10,t,l),N)
                    if q:stats[w,q]+=1;return 1
                elif t>=28 and redpair(k,10,X,red(k,t,h),N):
                    stats[w,0]+=1
                    return h-l+1
            assert l<h,(k,t,l)
            m=(l+h)//2
            return step(l,m)+step(m+1,h)
        assert step(1,t)==t
    print(k,stats,flush=True)
if __name__=='__main__':
    grid(10,table,120)
    run(7)
    run(8)
