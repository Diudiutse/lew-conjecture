from math import comb as C
from fractions import Fraction as F
from collections import Counter
def certificate(n,q,cap,ell,w,v):
    wn,wd=w.numerator,w.denominator
    vn,vd=v.numerator,v.denominator
    def passes(e,tri):
        d=wn+wd*(2*e+ell**2)
        u=vn+vd*(ell**3-6*(e+tri))
        return u>=0 and u*u*wd**3>=d**3*vd**2
    E=C(n,2) if q>=2 else 0
    def verify(lo,e):
        if wn+2*e*wd<=0:return True
        if e==0:return passes(0,0)
        r=C(n,2)-lo
        high=e*(min(q,n)-2)//3
        if n>q:high=min(high,r*(q-2)*(n-2)//(n-q))
        low=max(0,C(n,3)-r*(n-2),-((n*n*lo-4*lo**2)//(3*n)),-(((2*lo+8*r)*n-4*lo**2)//(6*n)))
        if passes(e,cap*e+2*high-max(low,high)):return True
        if lo<e:
            k=(lo+e)//2
            return verify(lo,k) and verify(k+1,e)
        high=min(high,C(n,3)-r*(n-2)+C(r,2))
        # here 3*high <= (q-2)*e so the cap already suffices
        if passes(e,cap*e+2*high-max(low,high)):return True
        for s in range(2,n+1):
            if C(s,2)>e:break
            if (s-2)*(n-s)>r or (s-2)*e<3*(low-high):continue
            return passes(e,cap*e+2*high-max(low,high+C(s,3)))
        return True
    return verify(0,E)
def stars(p,q,z,i,j,h,double):
    a=p+i
    L=p+q+z+F(35,4)
    if double:
        n=z
        b=q+j+h
        pair=L-z-4
        c=3 if i*j or h else 4
        e2=5*c*c-2*(i+j+h)
        e3=3*c**3+66+6*(q+1)*(1-h)
        K,M,cap=7,55,3
    else:
        n=q+z
        b=0
        pair=F(a)
        c=2
        e2,e3,K,M,cap=(12,11,5,31,2) if i else (19,27,6,43,3)
    x=max(F(a),pair/2,L/3)
    u=max(pair-x,(L-x)/2)
    v=L-x-u
    assert x>=u>=v>0
    def power(k):return x**k+u**k+v**k-a**k-b**k
    return certificate(n,q,cap,c,e2+n*(1+2*K)-power(2),power(3)-e3-n*M)
if __name__=='__main__':
    for i,j in [(0,1),(1,0),(1,1)]:
        for h in range(2):
            counts=Counter()
            for q in range(1,73):
                for z in range(311-q):
                    p=max(q+h,7,21-q-z)
                    if p>72 or p+q+z>310:continue
                    double=stars(p,q,z,i,j,h,True)
                    if not double:assert stars(p,q,z,i,j,h,False),(p,q,z,i,j,h)
                    counts[double]+=1
            print(i,j,h,counts,flush=True)
