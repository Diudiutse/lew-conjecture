from fractions import Fraction as F
from math import comb
from functools import cache
def verify():
    for b,C in [(F(3,34),F(8,5)),(F(1,30),F(3,2))]:
        tau=F(1,22)
        for i in range(101,151):
            v=F(i,100)
            assert (1+b/v)/(1+v)-tau/(v-F(1,100))**2>=C/4
        poly=[-C,0,tau+2*C,-b,-1+b-tau-C,1]
        a,d,*tail=[sum(poly[i]*comb(i,m)*F(3,2)**(i-m) for i in range(m,6)) for m in range(6)]
        assert min(tail)>0 and d*d<4*a*tail[0]
verify()
S=10**10
def up(a,b):return -(-a//b)
def scale(x):
    v=S*x
    return up(v.numerator,v.denominator)
@cache
def enough(k,g,d,A,I,G,E,j,b,first,cap):
    if d<0:return True
    m=int(100*k*g)
    assert 1200<=m<=3000 and 100*k*g==m and b>0
    a,i,z,r=map(scale,(A,k*I,k*k*G,E))
    # Bound over a whole interval in q. Positive terms decrease with q
    # except q-1, and the beneficial inner product is smallest at the right.
    def check(l,u):
        if l>u:return True
        L=m+100*(l-2)
        H=j*b*S*100//((b+u-2)*(m+100*(u-2)))
        X=up(100*d*r,L)
        Y=a+up(200*i,L)+up(10000*z,L*L)
        Z=up(10000*z*(5 if m<=1700 else 1),L*L*(32 if m<=1700 else 6))
        for t in (12,9,6,10,8,7,11):
            B=144*S*d+24*t*X+t*t*Y+(12-t)**2*S*(u-1)-2*t*(12-t)*H
            W=144*(m-100)*(S//100)-12*t*S-t*t*Z
            if W>0 and (m-100)*B*(144*S//100)<W*W:return True
        if l==u:return False
        mid=(l+u)//2
        return check(l,mid) and check(mid+1,u)
    return check(max(2,first,m//100-d+1),cap+2)
def row(k,g,s,t,x,dx,v,high,best,need,kind,pl,cap):
    e=F(1,k);D=s-e
    d=int(2*k*best/need)
    def fixed(j,special=False):
        z=j*e
        b=int(k*(D-min(dx,t-z)))
        if special:
            sub=F(2*j,3*(int(k*t)+1)) if j>=2 else 0
            limit=(2*k*v*(1-pl*t/(t+e))/need-1-sub)//1
            if j>=2:
                A=z/D;I=A*(z-e)
                G=v*(1+A)**2+z*z+A*x*z
            else:
                A=z/(D-x);I=0
                G=v*(1+A)**2+2*t*e*(1+2*A)+A*(2*t*e*A+x*z)
            return enough(k,g,limit,A,I,G,A,j,b,2,cap)
        A=min(z/(D-dx),(z+2*e*(t-z)/(D-min(dx,t-z)))/D)
        I=A*min(dx,max(0,z-e))
        G=v*(1+min(A,(x+2*e)/(D-dx)))**2+min(z*z,x*(x+e)+z*e)
        G+=2*e*(t-z)*(1+2*A)+A*(min(dx*z,x*(x+e))+2*e*(t-z)*A)
        return enough(k,g,d,A,I,G,min(A,(x+e)/(D-dx)),j,b,1+up(j,int(k*dx)+1),cap)
    seq=range(int(k*t*high),-1,-1)
    return all(fixed(j) for j in seq) or kind==3 and all(fixed(j,True) for j in seq)
@cache
def net(k,h,a,m,Y,p,R,L):
    u=1+(k-1)**2//2
    z=u-2*(h-1)
    iso=h-2*a+max(0,m-2)
    result=2*Y+2*(h-1)-L
    if iso>=2:
        if p*Y>Y+7-z:
            result=min(result,2*Y-2*(p*h-h+iso)*Y/iso+R-2+2*(h-iso)-L)
        if Y<2*z+2*h-9 or (iso>=3 and Y<3*z+4*h-27):
            result=min(result,2*Y-2*z)
        if h>=3:
            T=(p*h*Y-Y-9)/(h-2)
            if T>Y+27-2*z-2*h and -F(9,h-2)>27-2*z-2*h:
                result=min(result,2*Y-z-min(T,z))
        if m>=3 and h==m+2 and a==m-1:
            w=F(2*m,3);v=(p*h-1)*Y-9
            result=min(result,2*Y-min(2*z-R+2,v/w-4,(v+z+2)/(w+1)-2)-L)
    if m<h:
        c=max(2,F(h,h-m))*(1-p)
        if c<1:result=min(result,max(c*Y+2*(h-2),18/(1-c)+2*(h-1)-L))
    if k<=14 and h>=2:
        if 2*p>1 and (4*m<=h+1 or (2*a==h and m==2 and h>=6) or iso>=m and p*Y>Y+7-z):
            other=0 if iso>0 and (2*p-1)*z>=9+h else 2*(9+h)/(2*p-1)-L
            result=min(result,max(other,2*(1-p)*Y))
        if (h,a,m)==(5,2,2) and p<=F(4,5) and 5*p*Y>2*Y+54-u:
            P=5*p*Y
            result=min(result,2*Y-min((2*P-2*Y-18)/3-R,(P-2*Y-18+3*(u-4))/2-R-2,(P+3*(u-8))/4-R+2)-L)
        if (h,a,m)==(6,3,2) and F(1,3)<p<=F(2,3):
            result=min(result,max(2*(1-p)*Y+R-2,108/(6*p-2),(4-6*p)*Y+20+R)-L)
    return max(0,result)
if __name__=='__main__':
    from giants import split
    for k,i,j in [(13,39,25),(14,47,33)]:
        for n,w in [(2,i),(3,j)]:
            split(k,n,w,k+1,1 if n==2 else 3,True)
            assert w>=2*(k-n)
    print('ok')
