from fractions import Fraction as F
from math import isqrt,comb as C
from collections import Counter
def gains(L,a,b):
    assert a>=b>=0 and L>a+b
    x=max(a,L/3)
    y=max(b,(L-x)/2)
    z=L-x-y
    assert x>=y>=z>=0
    return tuple(x**j+y**j+z**j-a**j-b**j for j in [2,3])
def tri(n,e,q,limit,budget):
    if not e:return 0
    r=C(n,2)-e
    low=max(0,C(n,3)-r*(n-2),-((n*n*e-4*e**2)//(3*n)),-(((2*e+8*r)*n-4*e**2)//(6*n)))
    high=min(C(n,3),e*(min(q,n)-2)//3)
    if n>q:high=min(high,r*(q-2)*(n-2)//(n-q))
    k=(budget-limit)//3
    return max(2*t-max(low,t)+min(limit,budget-3*t) for t in [min(high,max(0,k)),min(high,max(0,k+1))])
def allow(n,E,q,c,W,V,extra):
    # Successive right-to-left exact checks.  Skip an interval via
    # monotone upper bound on all positive terms, fallback binary split.
    scale=max(W.denominator,V.denominator)
    Wn,Wd=W.numerator,W.denominator
    Vn,Vd=V.numerator,V.denominator
    def passes(e,h):
        R=Vn+Vd*(c**3-6*(e+h))
        B=Wn+Wd*(2*e+c*c)
        return R>=0 and R*R*Wd**3>=B**3*Vd**2
    def ok(lo,e):
        if Wn+2*e*Wd<=0:return True
        cap,budget=extra(e)
        if e==lo:return passes(e,tri(n,e,q,cap,budget))
        # looser than candidate: ignore total triangle lower for intervals
        if passes(e,cap+e*(min(q,n)-2)//3):return True
        r=C(n,2)-lo
        low=max(0,C(n,3)-r*(n-2),-((n*n*lo-4*lo**2)//(3*n)),-(((2*lo+8*r)*n-4*lo**2)//(6*n)))
        high=min(C(n,3),e*(min(q,n)-2)//3)
        if n>q:high=min(high,r*(q-2)*(n-2)//(n-q))
        if passes(e,cap+2*high-max(low,high)):return True
        mid=(lo+e)//2
        return ok(mid+1,e) and ok(lo,mid)
    return ok(0,E)
def mixed(p,q,z,far,g=None,single=False,allfar=False):
    L=p+q+z+F(35,4)
    n=z+q*single
    if single:
        a=p+(F(5,4) if not far else F(1,4) if p>=12 else 2)
        d2,d3=gains(L,F(a),F())
        c=3
        k=2+far
        d2-=2*k*k
        d3-=2*k**3
    else:
        u=4 if not far else min(5,2+2*(F(isqrt(10**10*(q*q+14))+1,10**5)-q))
        d2,d3=gains(L,F(p+4),F(q+u-4))
        c=3+far
        d2-=c*c
        d3-=c**3
    E=C(n,2)
    h=n if g is None else g+q*single
    if g is not None:
        r=n-h
        E=min(E,C(r,2)+3*r+h*(q-1),E-r*max(0,h-3))
        if single:E=min(E,C(q,2)+2*g+C(g,2)+3*r+C(r,2))
    if q==1:E=0
    use=h-max(0,q-3)*int(single and allfar)
    W=11*n+(2*far+4*(not single))*use-d2
    V=d3-25*n-((6+12*far) if single else (36+18*far))*use
    def extras(e):
        m=2*e
        if not single:m+=min(e,C(h,2),h*(q-1))
        if far:m+=min(e,C(use,2),2*C(q,2))
        return m,(q+1+single)*e
    return allow(n,E,q,c,W,V,extras)
if __name__=='__main__':
    for m in range(1,73):
        for f in range(73):
            if m+f<8 or max(m,f)<6:continue
            s=f+2
            d=max(0,f-m)
            w=f*f+6*f+4-s*s+F(d*d,2)
            v=s**3-7-f**3-3*f*(f+1)-F(3*(m+s+2)*d*d,4)
            if w>0 and (v<0 or v*v<(1+w)**3):
                r=s-F(2,m+2)
                assert r>m+2 and (r-f)*(r+1)>=f+2+2*f/(r-m-2)
    stats=Counter()
    for far in [0,1]:
        for q in range(1,73):
            for z in range(311-q-max(q,7)):
                p=max(q,7,21-z)
                if mixed(p,q,z,far):
                    stats['coarse']+=1
                    continue
                for g in range(z+1):
                    p=max(q,7,21-z+g)
                    if p>72 or p+q+z>310:break
                    stats['fine']+=1
                    if mixed(p,q,z,far,g):continue
                    assert q+z-g<21
                    for flag in range(far,2):
                        if flag and q+z<=18 and p>=21:
                            assert F(18+q+z,p)/(p-(q+z+F(17,2))/2)<=F(1,4)
                            stats['small']+=1
                        else:
                            assert mixed(p,q,z,flag,g,True,far),(p,q,z,flag,g,far)
                            stats['single']+=1
    print(stats)
