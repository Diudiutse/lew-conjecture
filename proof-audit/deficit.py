from cap import bound,mu,R,F,cache,Counter,isqrt
from pair import C,small,check
from disjoint import lh
from small3 import low
def smallgap():
    for y in range(5,16):
        assert 200*(2+9*y)<(10*y+49)**2
        for p in range(2,y+1):
            for i in range(3):
                if not i and p<=3: small(y,p,1,10)
                elif i==1 and p==2:
                    for l in range(2,y+1):
                        for e in range(C(l,2)+l*(y>l)+1):
                            g=min(e,C(l,2),3*l//2)-lh(y,e)[0]
                            W=200*(2+9*y-2*l+2*e)-(10*y+49)**2
                            V=(10*y+49)**3-4000*(1+25*y-18*l+6*(e+g))
                            assert W<=0 or V>=0 and V**2>=2*(W+200)**3
                else:check(p,y-p,1,i,10)
@cache
def edge(n,L):
    if L<2 or n<2:return 0
    if n<=L:return C(n,2)
    b=2*L-7
    return max(edge(n,L-1),min(C(L,2)+2*(n-L)+edge(n-L,L),(n*b+isqrt(n*n*(b*b+16*(n-1))))//4))
@cache
def negmax(m):
    return max(j for j in range(m+1) if (j-2)**2<8*(m-j))
def best(l,h,a,b):
    j=max(0,min(h,(b-a)//3))
    def f(i):return i-max(0,l-i)+min(a,b-3*i)
    return max(f(j),f(j+1)) if j<h else f(j)
@cache
def data(y,s):
    H=min(y,negmax(138))
    v=[]
    for e in range(edge(y,max(s,H)),-1,-1):
        l=low(y,e)
        u=min(lh(y,e)[1],(min(y,s)-2)*e//3)
        b=0
        if e>edge(y,s):
            b=next(i for i in range(s+1,H+1) if e<=edge(y,i))
            u=min(u,((s-2)*(e-C(b,2))+y-b)//3)
            l=max(l,C(b,3))
        v.append((e,6*(e+min(best(l,u,2*e,(s-2)*e),u-C(b,3)+2*e))))
    return v
@cache
def slope(s,y,near,eps,f):
    a=2-near
    start=y+4+a-eps
    return min(start/2,max(0,*[(bound(s,y,t,0,a,4*y-f)-start)/(t-2) for t in (3,4)]))
@cache
def extra(p,s,n):
    d=p-F(mu(s,n),R)-F(2*n,p)
    A=F(mu(p,p+n),R)-p
    return min(A,n/(p*d)) if d>0 else A
def projection(p,s,y,near,h,eps,L=2,fstart=0):
    n=s+y-h
    A=extra(p,s,n)
    if A+bound(s,n,3,1,0)<=n+6:return
    eta=eps+near-h
    target=eta+F(h*(p-s),p*s)
    rho=F(h,s)
    for f in range(max(fstart,max(2,p-s) if near else 0),2*y+1):
        E=slope(s,y,near,eps,f)
        if s>L+E:
            V=F(f+4,s) if not near else F(min(y,f),s-1)+F(max(0,f-y),p-1)+F(p*s,(p+s)*(s-1))
            if V<=target*(s-L-E):continue
        if s>E+rho:
            v=F(min(y,f)+(s if near else 2),s)-rho*rho
            if v<=(eta-A+rho)*(s-E-rho):continue
        return f
def powers(p,s,m,eta,q=0,h=0):
    # least concave majorant of known prefix lower bounds
    unit=960
    ordinates=[0,unit*p,int(unit*(p+s+eta)),unit*(p+s+q)-12*((80*h*(p+s-2*h)+p*s-h-1)//(p*s-h)),unit*(m+6)]
    v=[]
    while len(v)<4:
        i=len(v)
        num,k=max(((ordinates[j]-ordinates[i],j-i) for j in range(i+1,5)),key=lambda z: (12*z[0]//z[1],z[1]))
        assert num%k==0
        v.extend([num//k]*k)
    assert min(v)>=0 and sum(v)==unit*(m+6)
    return tuple(sum(t**j for t in v)-unit**j*(p**j+s**j) for j in (2,3))
def params(start,end):
    for m in range(start,end+1):
        for p in range(2,m//2+1):
            for s in range(2,p+1):
                for near,h in [(0,0),(1,0),(1,1)]:
                    y=m-p-s+h
                    if near and y<2 or not near and p>2*y+2:continue
                    eps=F(1,2 if y>=22 else 5 if y>=16 else 10 if y>=5 and near else 40)
                    yield m,p,s,y,near,h,eps
def run(start,end):
    counts=Counter()
    for m,p,s,y,a,h,eps in params(start,end):
        f=projection(p,s,y,a,h,eps)
        if f is None:counts['projection']+=1;continue
        d,t=powers(p,s,m,eps+a-h)
        for e,B in data(y,s):
            w=960**2*(9*y-2*f+2*e+(4-h if a else 8))-d
            if w<=0:break
            v=t-960**3*(B+(25*y+6*s*(1-h)+1-3*max(12,2*(p-s)+4,f+p-s) if a else 19*y+6))
            assert v>=0 and v**2>=(w+960**2*a)**3,(m,p,s,y,a,h,f,e)
        counts['moments']+=1
    print(counts)
if __name__=='__main__':
    smallgap()
    run(80,138)
