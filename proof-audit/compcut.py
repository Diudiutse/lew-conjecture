from fractions import Fraction as F
from math import comb as C
def check(f,a,b,m=0,M=0):
    # quadrilateral a<=x<=b, mx<=y<=M (or Mx when a=0)
    a,b,m,M=map(F,(a,b,m,M))
    def upper(x):return M if a else M*x
    points=[(a,m*a),(b,m*b),(b,upper(b)),(a,upper(a))]
    A=f(F(0),F(0))
    def coeff(u,v):
        return (u+v)/2-A,(u-v)/2
    p,l=coeff(f(F(1),F(0)),f(F(-1),F(0)))
    q,n=coeff(f(F(0),F(1)),f(F(0),F(-1)))
    c=f(F(1),F(1))-A-p-l-q-n
    for (x,y),(u,v) in zip(points,points[1:]+points[:1]):
        dx,dy=u-x,v-y
        H=p*dx**2+q*dy**2+c*dx*dy
        L=(l+2*p*x+c*y)*dx+(n+2*q*y+c*x)*dy
        z=f(x,y)
        assert z>=0 and (not -2*H<L<0 or 4*H*z>=L*L),(a,b,x,y,z)
    det=4*p*q-c*c
    if det:
        x,y=(c*n-2*q*l)/det,(c*l-2*p*n)/det
        if a<=x<=b and m*x<=y<=upper(x):assert f(x,y)>=0
for k in range(10,20):
    h=k-2
    count=0
    for p in range(k,max(17,2*h)+1):
        t=min(7,max(j for j in range(2,10) if C(j,2)<=p))
        U=4*h*h-max(0,2*h-p)**2
        for i in range(6):
            b=min(i+1,F(k,2))
            if b<=i:continue
            def B(x):return C(i+1,2)+(k-1-i)*x
            if k==10 and i==4 and 14<=p<=16:
                check(lambda x,y:(p+B(x)-x)**2-(p*(p-1)+256)*x*(1-x/p),i,b)
                continue
            for j in range(t if i<t else 1):
                def Z(x,y):
                    if i>=t:return B(x)-i*x+C(i+1,2)
                    if not j:return B(x)+p-(p+C(t,2))*x/t
                    return B(x)+p-j*x-(p-C(j+1,2))*y
                def V(x,y):return x-y*y-(x-y)**2/(k-1) if j else x-x*x/k
                domain=i,b,F(1,t) if j else 0,int(j>0)
                check(Z,*domain)
                check(lambda x,y:Z(x,y)**2-U*V(x,y),*domain)
                count+=1
    print(k,count)
for j in range(1,6):
    check(lambda x,y:(x-F(1,2))**2+(1-j+C(j+1,2)*x)/18,F(1,j+1),F(1,j))
for i in range(1,6):
    for j in range(6):
        def E(x,y):return C(i+1,2)+(1-i-(j or F(5,2)))*x+C(j+1,2)*y
        def value(x,y):
            if j:r,b,z=y,(x/2-y)**2,18*(x-y)**2/19
            else:r,b,z=x/6,x*x/12,18*x*x/20
            return b+((x/2+1-r)*E(x,y)+z)/18
        D=i,i+1,F(1,6) if j else 0,int(j>0)
        check(value,*D)
        check(lambda x,y:x+E(x,y)/18,*D)
print('large ok')
