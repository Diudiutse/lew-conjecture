"""Rational certificate for fifth-core-floor.md. No floating point."""
from fractions import Fraction as R
from math import isqrt


def phi(x,u,c):
    return max(0,x-c)**2-max(0,x-c-2*u)**2


def bound(n,kind,u,c):
    if kind=="negative":
        return phi(2-n,u,c)+(n-1)*phi(2,u,c)
    if kind=="positive":
        return phi(n,u,c)+(n-1)*phi(0,u,c)
    cap=n-1 if kind=="proper" else n
    F=[i*phi(1,u,c) for i in range(n+1)]
    edges=[0]*(n+1)
    for s in range(2,cap+1):
        base=max(phi(s,u,c)+(s-1)*phi(0,u,c),
                 phi(2-s,u,c)+(s-1)*phi(2,u,c))
        loss=min(max(0,s-c-2*u)**2,max(0,c+s-2)**2)
        for i in range(s,n+1):
            t=i-s
            a=i*(2*s-7)
            x=min((a+isqrt(a*a+16*i*i*(i-1)))//4*2,
                  edges[t]+s*(s-1)+4*t)
            edges[i]=max(edges[i],x)
            F[i]=max(F[i],min(base+F[t]+4*t,x+i*(1-c)**2-loss))
    return F[n]


def target(x):
    return sum(min(x,i) for i in range(1,5))


def check(n,kind,rows):
    # The four columns are four times the right endpoint, u, c, v.
    D=24 if kind=="positive" else 3*n
    left=R(0)
    margins=[]
    for row in rows:
        right,u,c,v=(R(x,4) for x in row)
        assert left<right<=5 and not any(left<i<right for i in range(1,5))
        mid=(left+right)/2
        eta=min([R(4)]+[1+(10-target(x)+R(14,5))/(5-x)
                        for x in (left,right) if x<5])
        assert eta>=1 and u>0 and v>=max(u,2) and (v-u)*right<=8
        if kind=="positive":assert v>=R(13,4) and 19+16/v<=D
        F=bound(n,kind,u,c)
        for x in (left,right):
            assert (eta-1)*(5-x)<=10-target(x)+R(14,5)
            val=(c+v)*x+(u-v)*mid*(2*x-mid)/4+F/(4*u)-n+D/(v+eta)
            assert val<target(x),(kind,x,val)
            margins.append(target(x)-val)
        left=right
    assert left==5
    print(n,kind,len(rows),min(margins))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check(8,"all",[(2,39,6,39),(4,24,0,24),(6,19,-2,19),(8,12,-2,12),
                   (12,10,-4,10),(16,9,-4,17),(20,9,-6,15)])
    check(9,"proper",[(4,29,4,29),(6,20,-2,20),(8,15,-2,15),(12,11,-4,11),
                      (14,11,-4,15),(16,10,-4,18),(20,10,-6,16)])
    check(9,"positive",[(4,27,8,27),(6,20,-2,20),(8,13,-2,13),
                        (12,11,-4,13),(16,10,-4,18),(20,10,-6,16)])
    check(9,"negative",[(4,1,8,19),(8,1,8,10),(12,1,8,10),
                        (16,2,6,10),(20,2,6,8)])
