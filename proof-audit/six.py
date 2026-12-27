from joint import tri,F,C,isqrt,cache,lru_cache
import math
limits=[120,115,108,87,55,26,6]
def initial(k,s,h,limit):
    def sqrt(x):return F(isqrt(int(10**20*x))+1,10**10)
    s=F(s)
    t=F(h,k)
    v=F(limit+1,k*k)
    u=sqrt(F(1,k))
    M=1+u/(2*s)
    H=u*(1+2*M*sqrt(1+1/s))
    b=F(159,100)*u/(s-F(1,k))
    for j in range(1,3000):
        q=F(j,100)
        if q*k<=2 or (1-b)*q<=2*t or M*u*q>2*s:continue
        J=max(0,q+t-s-b*v)**2/(4*q)
        w=min(F(1,2),H/(2*J)) if J else F(1,2)
        if F(C(h,2),k*k)+s*(1-t)+J+t*w*(H-J*w)-(1-b-2*t/q)*v<F(k-1,2*k):return j
    raise AssertionError((k,h,limit))
S=3600
def price(f,n,k=6,water=True):
    h=len(f)
    t=sum(f)+n+C(k,2)-C(h,2)
    a=k
    if water:
        for i in f:
            if i*a<=t:break
            t-=i
            a-=1
    assert a and S%(a*a)==0
    z=max(0,h-1-f[-1]) if f else 0
    return tuple(S*t**j//a**(j-1)-S*(sum(x**j for x in f[k-a:])+(k-h)*h**j+(h*(h-1) if j==2 else 3*(h-1)*sum(f)+6*C(h,3)+h*z**3)) for j in (2,3))+(max(0,2*h-2),)
def take(B,h,p,u):
    x,y,c=B
    assert 0<=u<=h
    return x-S*(p*p+4*p*u+2*(h-u)*max(p,min(4,2*p))),y-S*(p**3+6*(u*C(p,2)+p*h*h)),c
@lru_cache(350000)
def reject(B,n,h,p):
    x,y,c=B
    def step(l,r):
        w=S*((1+4*h)*n+2*r)-x
        if w<=0:return True
        g=tri(n,h,p,l,r)
        if g is None:return True
        a=y+S*(c**3-(1+6*h*h)*n-6*(r+g))
        if a>=0 and a*a>=(w+S*c*c)**3//S:return True
        m=(l+r)//2
        return l<r and step(m+1,r) and step(l,m)
    return step(0,C(n,2) if p>1 else 0)
def cover():
    for h,L in enumerate([120,115,110,105,99,93,88]):
        print(h,initial(6,3,h,L),flush=True)
        for d in range(19,72 if h==6 else 20):
            H=d if h==6 else 18
            for n in range(limits[h]+1,L+1):
                b=price([d-i for i in range(h)],n,water=False)
                for p in range(min(n,H),0,-1):
                    if reject(b,n,h,p):break
                    assert reject(take(b,h,p,min(h,H-p)),n-p,h+1,p),(h,d,n,p)
    search()
def search(R=0,U=0):
    cnt=[0]*7
    @lru_cache(150000)
    def test(b,n,h,p):
        if not R:return reject(b,n,h,p)
        x,y,c=b
        A=U+c
        B=U*A+c*c
        l=R+2-2*h if h else R+1
        v=n-l
        assert v>=0 and l>0 and v+h>=1
        d=2*(v+h-1)
        D=min(d,v+2*h,p+h-1)
        if x>=S*(v*v+6*l-2+2*l*v+4*h*n):return True
        def bound(m,extra):
            target=12*A*(A*y+B*x-S*m*((1+4*h)*B+(1+6*h*h)*A))-extra*S
            def step(i,j):
                g=tri(m,h,p,i,j)
                if g is None or target>=12*A*S*(2*B*j+6*A*(j+g)):return True
                k=(i+j)//2
                return i<j and step(k+1,j) and step(i,k)
            return step(0,C(m,2) if p>=2 else 0)
        return bound(n,0) or bound(v,12*A*((l+2*d)*B+(l+3*(D+3)*d)*A)+l*(9*A+2*B)**2)
    def visit(f,n,H,last,old):
        h=len(f)
        if n<(R-2*h+2 if R else 50-h):return
        allb=[price(f,n,water=bool(R)),*old]
        cap=n-R+2*h if R else n if h==6 else n-49+h
        for p in range(min(last,cap),6 if R and not h else 0,-1):
            cnt[h]+=1
            if any(test(b,n,h,p) for b in allb):break
            new=[take(b,h,p,min(h,H-p)) for b in allb]
            if any(test(b,n-p,h+1,p) for b in new):continue
            assert h<6,(R,f,n,p)
            visit(f+[min(p,f[-1]) if h else p],n-p,min(H,h+p),p,new)
    for h in range(6):
        for n in range(limits[h]+1):visit([19-i for i in range(h)],n,18,18,[])
    print(R,U,cnt,flush=True)
    test.cache_clear()
if __name__=='__main__':
    cover()
    a=16
    for b in [17,21,30,36,44,48,51,53]:
        search(a,b)
        a=b+1
