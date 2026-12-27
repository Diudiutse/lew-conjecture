from six import *
S=176400
limits7=[159,153,147,140,133,125,118,110]
def price7(f,n):
    h=len(f)
    t=sum(f)+n+21-C(h,2)
    a=7
    for i in f:
        if i*a<=t:break
        t-=i
        a-=1
    assert a and S%(a*a)==0
    z=max(0,h-1-f[-1]) if f else 0
    return tuple(S*t**j//a**(j-1)-S*(sum(x**j for x in f[7-a:])+(7-h)*h**j+(h*(h-1) if j==2 else 3*(h-1)*sum(f)+6*C(h,3)+h*z**3)) for j in (2,3))+(max(0,2*h-2),)
def take7(b,h,p,u):
    x,y,c=take((0,0,b[2]),h,p,u)
    return b[0]+49*x,b[1]+49*y,c
def high(R,U):
    cnt=[0]*8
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
        return bound(n,0) or bound(v,12*A*((l+2*d)*B+(l+3*min(D+3,p+h+1)*d)*A)+l*(9*A+2*B)**2)

    def cubic(b,n,h,p):
        x,y,c=b
        l=R+2-2*h if h else R+1
        v=n-l
        d=2*(v+h-1)
        H=min(v+2*h+3,d+3,p+h+1)
        def step(i,j,a,z):
            w=S*((1+4*h)*v+l+2*(d+j+z))-x
            if w<=0:return True
            g=tri(v,h,p,i,j)
            if g is None:return True
            m=max(a,min(z,(3*l+1)//2))
            r=y+S*(c**3-l-3*H*d-(1+6*h*h)*v-6*(j+g)-9*m+3*(m*m//l))
            if r>=0 and S*r*r>=(w+S*c*c)**3:return True
            if j>i:
                u=(i+j)//2
                return step(i,u,a,z) and step(u+1,j,a,z)
            if a==z:return False
            u=(a+z)//2
            return step(i,j,a,u) and step(i,j,u+1,z)
        return step(0,C(v,2) if p>1 else 0,0,l*(v+2*h)+C(l,2))
    def visit(f,n,H,last,old):
        h=len(f)
        allb=[price7(f,n),*old]
        for p in range(min(last,n-R+2*h),7 if not h else 0,-1):
            cnt[h]+=1
            if any(test(b,n,h,p) for b in allb) or R>=44 and any(cubic(b,n,h,p) for b in allb):break
            new=[take7(b,h,p,min(h,H-p)) for b in allb]
            if any(test(b,n-p,h+1,p) for b in new):continue
            assert h<7,(R,f,n,p)
            visit(f+[min(p,f[-1]) if h else p],n-p,min(H,h+p),p,new)
    for h in range(8):
        for n in range(R-2*h+2,limits7[h]+1):
            for d in range(22,84 if h==7 else 23):
                H=21 if h<7 else d
                visit([d-i for i in range(h)],n,H,H,[])
    print(R,U,cnt,flush=True)
    test.cache_clear()
if __name__=='__main__':
    print([initial(7,3,h,x) for h,x in enumerate(limits7)],flush=True)
    l=21
    for u in [21,22,24,28,34,43,65,90,120,157]:
        high(l,u)
        l=u+1
