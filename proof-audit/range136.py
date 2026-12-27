from range126 import *
from range127 import rho
table13=[(a if a!=33 else 34,z,7,D) for a,z,D in rows12[:-1]]+[(39,18,28,14)]
@cache
def deficit(r,a,z,B):
    b=max(B,a+20)
    v=a*Q-rho(up(r-1,a,a-z),a+r-1)-ceil(F(2*a*Q,b*(2*b-a-3)))
    for i in range(B,b):
        v=min(v,(a+i)*Q-cap2(6,r,a,i,z))
    return F(v,Q)
def schur(g,y,q,H,pair):
    if pair:
        j,h,w,u,v=1,1,4*y,2,F(2*y,q-1)
    else:
        j,h,w,u,v=3+F(30,q*q),4,6*y,F(6*q+12,q-2),F(3*y,q-2)
    K=(g-h)*(g-H)-w
    t=(y-j)*K-u*(g-H)-v*(g-h)
    return g>h and K>0 and t>=0 and t*t>=4*w*u*v
def third13():
    for tail in (False,True):
        stats=Counter()
        for a in ([0] if tail else range(39,100)):
            for z in (range(25,70) if tail else range(min(25,(a-2)//2),a)):
                g=F(z-6 if z<45 else z-15) if tail else deficit(13,a,z,max(28,a-z))
                assert g>=3
                for q in range(1,1+(z if tail else min(z,a-z))):
                    H=F(head(12,z,q),Q)
                    if (g-H)*(g-2)>=3*z+2-H:
                        stats[5]+=1;continue
                    y=z-q
                    pair=min(q,28)>y+9
                    if pair and y<2:stats[9]+=1;continue
                    assert q>2 and y>0
                    assert schur(g,y,q,F(up(12,y,min(y,q)),Q),pair),(a,z,q)
                    stats[10]+=1
        print(tail,stats,flush=True)
def run():
    for t,a in [(9,30),(14,31),(20,39)]:prove(6,11,t,a)
    for u,j,B,D in table13:
        for a in range(u,100):assert deficit(13,a,j,B)>=D
    checkrows(13,[(u,j,D) for u,j,B,D in table13[:10]],[F(35,4)]*2+[10,14,17,18,22,23,28,32])
    third13()
    for b in range(7,100):assert compare(6,13,profile(6,37,b,7),200,outercap(6,13,b,200),0,True)
    assert redpair(6,13,profile(6,37,100,7),red(6,200,120),0)
    for c in range(80):
        a,b=350-2*c,350-c
        z=min(a,(a-c+1)//2)
        assert a>=120 and z>=52
        if c<=4:assert a>=300 and z>=135
        X=triple(6,a,b,45,3-c if c<=4 else None)
        assert compare(6,13,X,350,exterior(6,13,350,b,True),0,True)
    stats=Counter()
    for t in range(9,350):
        for d in range(1 if t<200 else t-79,t+1):
            c=t-d
            N=t+13+min(c,t//9-1)
            A,B=max(d-c,30 if t<14 else 31 if t<20 else 39),max(7,d)
            Y=exterior(6,13,t,d)
            def test(X):return angle(6,13,X,t,Y,N,11)
            def z(a):return max(9,min(d-c,(a-c+1)//2))
            J=0 if c<=3 and d>=28 else None
            def group(a):return any(test(triple(6,a,B,D,J)) for u,j,v,D in table13 if a>=u and z(a)>=j and B>=v)
            if group(A):stats['group']+=1;continue
            limit=next(u for u in (35,40,45,50) if u>A and group(u))
            stats[limit]+=1
            for a in range(A,limit):
                for b in range(B,a+t):
                    X=two(6,13,a,b,z(a))
                    if test([(x,(a+b)*W) for x in X]):stats['fixed']+=1;continue
                    assert not c and clq(13,a,b,t,X)
                    stats['clique']+=1
    print(stats)
if __name__=='__main__':run()
