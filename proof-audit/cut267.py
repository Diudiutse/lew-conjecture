from pivcover import F,down as sqrt,up,K,Y
from functools import lru_cache
from collections import Counter
t=F(1,K)
D=1+Y/2+12*t+F('.001')
q=F(51,4)
target=F(907200185327411,520710000000000)
low,mid,high=F('1.77'),F('2.11'),F(15137567,6700000)
assert D<low and low*low>Y+low+t and high>2+F(2,16)+36*t
tau,theta=F('.82'),F('.765')
rt=sqrt(K)
stats=Counter()
@lru_cache(None)
def uncovered(lo,h,e,E):
    ans=Y+E*(1-lo)
    if h==1:return ans
    M=1+1/(2*e*rt)
    H=(1+2*M)/rt
    b=F('1.59')/(e-t)/rt
    for v in (e,e+1,e+2):
        if 1-b<=2*h/v or M*v>2*e*rt:continue
        def endpoint(x):
            return (x*x/2+E*(1-x)+x*H/2+(v+x-e+2*t)**2/(4*v)-F(267,536))/(1-b-2*x/v)
        ans=min(ans,max(0,endpoint(lo),endpoint(h)))
    return ans

def tangent(G,H,p,B,err,w):
    g,h,P,b,d,W=map(float,(G,H,p,B,err,w))
    def trial(c):
        f=c**3-g*c-h*c/(c*c+P)
        l=3*c*c-g+h*(c*c-P)/(c*c+P)**2
        z=c-f/l
        return z,f-b-d*z/(z*z+P)-z*W/float(rt)-(c-z)*W
    left,right=1.31,3.3
    for _ in range(31):
        c=(left+right)/2
        if trial(c)[1]<0:left=c
        else:right=c
    c=F(int(right*10**7)+5,10**7)
    phi=c**3-G*c-H*c/(c*c+p)
    l=3*c*c-G+H*(c*c-p)/(c*c+p)**2
    if l<=w:return None
    z=c-phi/l
    base=F(int(z*10**8),10**8)
    if not(1<base<=z<c and 3*(base**2+p)**2>H>0 and base**2>=p):return None
    if phi<=B+err*base/(base**2+p)+z*w/rt+(c-z)*w:return None
    return c,l,z,base

def test(r,R,w,W,e,E):
    h=min(F(1),R+W)
    y=uncovered(r+w,h,e,E)
    C0=(E+up(E*E+16*(Y+E)))/2
    I=min(2*t+R*R/2,R*t+2*up(R*t))
    J=min(R*W,W*t+R*up(W*t))
    a,b=E-t-r,D-2*t-w
    G,H=R+W+3*t,E*a+D*b
    p=F('.38')*min(E*a/b,D*b/a)
    fa,fb=1/(1-p*b/(E*a)),1/(1-p*a/(D*b))
    assert min(fa,fb)>1 and min(a,b)>0
    O=y*(4*y+2*E*W+4*R*t)
    X=fa**2+(p*fb/D)**2
    Z=fb**2+(p*fa/E)**2
    err=up(2*t*(max(X,Z)*O+(p*y)**2*((fa/E)**2*b/a+(fb/D)**2*a/b)/2))
    mix=(y+R*(R+2*t)+2*E*W)**2/4+R*y*up(C0*t)/2
    norm=up(R*W*t)+min((Y+E*(1+W))/2,up(mix+2*(y+t)*J+4*E*R*W*t))
    B=min(norm,theta*norm+tau*up(C0*t*y*(y+E*(R+2*W)))/(a+b))
    tan=tangent(G,H,p,B,err,W)
    if not tan:return False
    c,l,z,base=tan
    L=(a+b)/(tau*(2-tau))
    if base**2<E or l*l>32*theta**2*L*(G+L) or 27*(l*z)**2<4*(G+(1-theta**2)*L+l)**3:return False
    gap=e-1
    A=up(h*h+min(h*e+y,Y+E))
    shift=A*up(6/e)
    assert h*(6+h+h*((shift+5)/5)**2)<25
    bound=min(F(5),A*h/(gap-h)) if h<gap else F(5)
    for _ in range(6):
        tail=(shift+bound)/5
        peak=up(h*(6+h)) if 4*h*tail**2<=6+h else tail*h+(6+h)/(4*tail)
        bound=min(bound,peak,up(h*(6+h+h*tail**2)))
        bound=F(int(bound*10**12)+1,10**12)
    pos=R*(1+A/(2*gap))+h*(A+bound)*up(R)/(rt*gap**2)
    alpha=W+I/2
    f=up(1/(4*(D-2*t)))
    neg=f*up(alpha)+(up(y+3*h*t+h*alpha)+up(alpha*((3*h*f)**2+h*y/(e+D-h-2*t)**2)))/(D+1-3*t)
    extra=F(27,512)*(4+R*R+I)/rt
    def debit(x,v0,coef):
        d=y*t/(2*e)
        loss=J+2*R*W*t/e+d+up(d*d+x*x*y*t*coef)
        v=max(0,v0-loss/base**2)
        coeff=(A+bound)/(gap*sqrt(e*K))
        val=max(0,sqrt(v)-coeff*up(x))
        f=1-coeff**2
        assert v<=x
        if 2*f>=1:val=max(val,f*sqrt(v)-coeff*up(f*(x-v)))
        return max(F(0),val**2-x*up(x)/(2*e*rt))
    da=debit(R,r*(1-t/e)-I/e,(e+D)/e**2)
    db=debit(W,w-J/e,(e+E)/e**2)
    def pen(x):return 1-up(max(0,1-x))
    old=pen(da)+db*F(1,2)
    s=F('.06')
    u=1-q*t
    def ok(d,root2,den2):
        cost=(base-1/base)*sqrt(root2)/2-1
        assert cost>0
        margin=target-c+base*d-(pos+extra+neg**2/(2*cost))/sqrt(den2)
        return margin>0
    small=q*(1-q/(K-1))
    return (ok(old,q,K*s*(1-s)) and
            ok(max(old,pen(da/s),db/(2*u)),K*(1-s)/s,small) and
            ok(max(old,pen(da/u),db/(2*s)),q,small))

def boxes(r,w,size):
    if r+w>1:return
    top=r+w+2*size
    def cover(e,E,depth):
        if test(r,r+size,w,w+size,e,E):return 1
        if depth==0 or E==e:return 0
        m=(e+E)/2
        a=cover(e,m,depth-1)
        if not a:return 0
        b=cover(m,E,depth-1)
        return a+b if b else 0
    if size<=F(1,8):
        n=cover(mid if r+w>F('.4') else low,high if top>=1 else mid if top>=F('.39') else low,8)
        if n:
            stats[1/size]+=1
            stats['intervals']+=n
            return
    assert size>F(1,8192),(r,w,size)
    for i in (0,size/2):
        for j in (0,size/2):boxes(r+i,w+j,size/2)
if __name__=='__main__':
    assert __debug__
    boxes(F(0),F(0),F(1))
    print(stats,sum(v for k,v in stats.items() if k!='intervals'))

