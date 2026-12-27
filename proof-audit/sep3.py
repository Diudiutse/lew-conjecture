from fractions import Fraction as F
from math import comb as C
from functools import lru_cache
@lru_cache(200000)
def gain(n,e,p,f,aug):
    if not e:return 0
    r=C(n,2)-e
    lo=max(0,C(n,3)-r*(n-2),-((n*n*e-4*e**2)//(3*n)))
    hi=min(C(n,3),C(n,3)-r*(n-2)+C(r,2),e*(min(n,p)-2)//3)
    if p<n:hi=min(hi,r*(p-2)*(n-2)//(n-p))
    k=2*e+f*min(e,4*C(p,2))
    if not aug:return 2*hi-max(lo,hi)+k
    h=((p+f-1)*e-k)//3
    return max(2*t-max(lo,t)+min(k+e,(p+f)*e-3*t) for t in {min(hi,max(0,h)),min(hi,max(0,h+1))})
def test(p,z,f,a,b,c,aug):
    n=z if aug else p+z
    L=n+(p if aug else 0)+F(15,2)+f
    s=L-a
    d=max(0,s-a)
    G=s*s-F(d*d,2)
    R=F(s**3)-3*L*d*d/4-b**3
    G=F(G)-b*b
    base=n*(1+2*((7 if aug else 5)+f))
    cubes=n*((58+21*f) if aug else (28+15*f))
    for e in range(max(0,(G-base)//2+1),C(n,2)+1):
        w=base+2*e-G
        v=R-cubes-6*(e+gain(n,e,p,f,aug))+c**3
        if v<0 or v*v<(w+c*c)**3:return False
    return True
if __name__=='__main__':
    for f in (0,1):
        a=2+f
        b=11+2*f
        assert 2*a*a+F(b*b,2)-b*(F(15,2)+f)<0
        count=fall=0
        for z in range(80):
            for p in range(max(2,z-33),z+7):
                count+=1
                cases=[(F(p+3),4)] if f or p<5 else [(F(p+3),3),(p+F(11,4),4)]
                if all(test(p,z,f,A,B,6,True) for A,B in cases):continue
                fall+=1
                assert p<z+6 and test(p,z,f,F(a),a,a+1,False),(z,p,f)
        print(f,count,fall,flush=True)
    z=80
    for j in range(34):
        w=5*z+F((j+3)**2,2)
        v=F(9*z*z,2)+j*z*(z-1)-79*z-F(3*(2*z+12)*(j+3)**2,4)
        assert v>0 and v*v>=(w+36)**3
    for t,k in enumerate((86,107,127),3):
        K=F(k,10)
        u=F(4*(2*t+5),3)
        assert (K-2)*(K-2*t+2)>=10*t and K>2*t-2
        assert C(t,2)+2*t+K*t+(u+t-K)**2/(4*(u/t-2))<=F(15,2)+35*(t-2)
        x=F(t,3)
        a=x-F(1,3)
        v=8*(1+x)/3
        assert v>2*x and 3*t*(3+5*a/2+(x-2-2*a+v)**2/(4*(v-2*x)))<=F(17,2)+41*(t-2)
    for s,d,V,A,eta in [(59,14,F(12*59+4*184,56),12,2),(73,33,F(6*73+3*236,71),6,F(1,2)),(73,26,F(2*73+3*236+12,71),6,F(1,2))]:
        assert V/d+F(d*A,4*s*s)<eta
    print('transfer ok')
