from link5 import *
from fractions import Fraction as F
def gap(r,j,t):
    p=r+3
    x=1+F(C(5-j,2),t)
    return 4*x*(x+j-1)-(r+1+x)**2/p-(t-1)*F(p+1,p)**2
if __name__=='__main__':
    for t in range(1,8):
        v=[gap(r,j,t) for r in (4,5) for j in range(3 if t==7 else 0,5)]
        assert min(v)>0
        print(t,min(v))
    tests=[]
    for m in range(41,116):
        n=m-7
        for d in range(1,(m+1)//2):
            y=n-d
            X=head(4,n,d)
            H=up(4,y,min(y,d,m-d-12))
            W0=n*Q-X
            z=W0
            if z<X:assert z*(z-H)>min(2*y,y+4)*Q*Q and z>H
            tests.append((W0-3*Q,W0-min(X,(H+isqrt(H*H+4*min(2*y,y+4)*Q*Q)+2)//2)))
    print(len(tests),min(x for x,y in tests),min(y for x,y in tests),Q)
    assert all(min(t)>=0 for t in tests)
