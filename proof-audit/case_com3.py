from fractions import Fraction as F
from math import comb as C,isqrt
def tri(n,r,p,i,c):
    e=C(n,2)-r
    if not e:return 0
    left=C(n,3)-r*(n-2)
    lo=max(0,left,-((n*n*e-4*e*e)//(3*n)))
    hi=min(C(n,3),left+C(r,2),e*(min(n,p)-2)//3)
    A=(3 if i==1 else 4)*e
    if i==3:A=min(A,e+3*C(c,2))
    k=((p+2)*e-A)//3
    return max(2*t-max(t,lo)+min(A,(p+2)*e-3*t) for t in (min(hi,k),min(hi,k+1)))
def test():
    counts=[0]*4
    for y in range(21,299):
        assert 2*(8+13*y-126)<(F(13,2)+y)**2
        for p in range(2,y+1):
            z=y-p
            if max(0,(2*z+13)*(2*y+5)-16*(6*y-63))**2>=4*(2*y+5)**2*((p-2)**2+8*(y-1)):continue
            for i,E2,E3,m,b,u,v,B in [(3,9,27,21,5,97,84,1),(1,19,21,max(0,21-p),2,61,36,4),(0,32,88,max(0,21-p),3,79,54,4)]:
                if m>z:continue
                # use exact rather than relaxed two-coordinate convex bound
                a=p+i
                t=2*z+13-2*i
                d=max(0,t-2*a)
                w8=8*(E2+z*z+2*((7 if i==1 else 8)*z-b*m))-2*t*t+d*d
                V32=4*t**3-3*(2*y+13)*d*d-32*(E3+u*z-v*m)
                for r in range(min(C(z,2)+1,(w8+15)//16)):
                    extra=max(0,z-3-r//21-m) if i==3 else 0
                    w=w8-16*(r+b*extra)
                    if w<=0:continue
                    counts[i]+=1
                    g=tri(z,r,p,i,z-m-extra)
                    value=V32+32*(v*extra-6*(C(z,2)-r+g))
                    assert value>=0 and value**2>=2*(w+8*B)**3,(p,z,i,r)
    print(counts)
    for t in range(3,6):
        u=F(1+isqrt(6*t*10**8),10000)
        K=max(F(t+5,2),2*t-2)+u
        a=F(4*(2*t+3),3)
        assert C(t+1,2)+K*t+(t+a-K)**2/(4*(a/t-2))<=F(13,2)+30*(t-2)
    assert F(3*(146+302),71*40)+F(60,73**2)<F(1,2)
if __name__=='__main__':test()
