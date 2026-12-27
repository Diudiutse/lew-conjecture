from range117 import *
from range116 import phi,checkrows
rows12=[(28,9,6),(33,9,7),(35,12,8),(40,16,12),(45,19,14),(50,20,16),(55,24,19),(60,25,20),(70,30,25),(80,35,30),(120,52,45),(160,70,60)]
def cyc(u,v,r,N,P):
    if not N:return cost(u,v,r,N)
    assert v+r*W<=N*W
    extra=(v+r*W)*(2*N-P)**2*W**2//(N*((N-P+r-1)*W+u))
    return u+v+isqrt((u-v)**2+extra)+1
def angle(k,r,X,t,Y,N,P):
    if N:assert 0<=P<=r-2 and N>P and P**2<=4*(N-P)*(N+2)
    return all(sum(cyc(i,j,r,N,P) for i,j in zip(x,y[::-1]))<=2*(s+(t+C(k,2))*W) for x,s in X for y in Y)
def clq(r,a,b,t,X):
    for x in X:
        v=[F(i,W) for i in x[::-1]]
        def test(g,m):
            l=sum(v)+F(r,r+5)/m+(a+F(t,4)+2)/((r+5)*g)
            for i,z in enumerate(v):
                q=max(g,z-1)
                u=t if i==0 else 0
                l+=F(r*r//4,r+5)/q+phi(1+q-z+(1+m)*u,q+m*u)
            return l<=a+b+t+15
        if not any(test(F(j,2),F(i,4)) for i in (2,3,4) for j in range(8,13)):return False
    return True
def run():
    prove(6,10,9,28)
    prove(6,10,16,35)
    checkrows(12,rows12[:10],[F(35,4)]*2+[10,14,17,18,22,23,28,32])
    for b in range(7,60):assert compare(6,12,profile(6,35,b,7),150,outercap(6,12,b,150),0,True)
    assert redpair(6,12,profile(6,35,60,7),red(6,150,90),0)
    for c in range(60):
        a,b=350-2*c,350-c
        z=min(a,(a-c+1)//2)
        assert a>=160 and z>=70
        if c<=3:assert a>=300 and z>=135
        X=triple(6,a,b,60,0 if c<=3 else None)
        assert compare(6,12,X,350,exterior(6,12,350,b,True),0,True)
    stats=Counter()
    for t in range(9,350):
        for d in range(1 if t<150 else t-59,t+1):
            c=t-d
            N=t+12+min(c,t//9-1)
            A,B=max(d-c,28 if t<16 else 35),max(7,d)
            Y=exterior(6,12,t,d)
            def test(X):return angle(6,12,X,t,Y,N,10)
            def z(a):return max(9,min(d-c,(a-c+1)//2))
            def group(a):return any(test(profile(6,a,B,D)) for u,j,D in rows12 if a>=u and z(a)>=j)
            if t>=72 and c==0:
                assert test(profile(6,t,t,t//2-6))
                stats['star']+=1
                continue
            if group(A):stats['group']+=1;continue
            limit=next(u for u in (35,40,45,50,55,60,70,80,90,100) if u>A and group(u))
            stats[limit]+=1
            for a in range(A,limit):
                for b in range(B,a+t):
                    X=two(6,12,a,b,z(a))
                    if test([(x,(a+b)*W) for x in X]):stats['fixed']+=1;continue
                    assert not c and clq(12,a,b,t,X)
                    stats['clique']+=1
    print(stats)
if __name__=='__main__':run()
