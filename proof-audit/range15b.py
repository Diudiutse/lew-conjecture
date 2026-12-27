from b15 import *
@cache
def links(k,a,b,D,J,G=6):
    n=a+b
    h=max(inv(n,b),min((n-D)*W//2,(n-C(k-1,2))*W))
    knots=set(range(W,k*W,W))
    for j in range(2,k):
        for i,v in enumerate((-D,-J,G),2):
            if i==j:continue
            u=(C(j,2)-v)*W
            assert not u%(j-i)
            if (j-1)*W<u//(j-i)<j*W:knots.add(u//(j-i))
    out=[]
    for q in knots:
        g=max(i*q-C(i,2)*W for i in range(1,k+1))
        v=[0,h]+[n*W+min(m*W,i*q-g) for i,m in enumerate((-D,-J,G),2)]+[n*W+i*q-g for i in range(5,k+1)]
        x=tuple(sorted(j-i for i,j in zip(v,v[1:])))
        if x[0]<q:return []
        assert x[0]==q
        out.append(x)
    return out
@lru_cache(350000)
def cost15(u,v,N,i):
    if not N:return cost(u,v,15,0)
    extra=(v+15*W)*W**2*(8*N-i)**2//(4*N*((4*N-i+56)*W+4*u))
    return u+v+isqrt((u-v)**2+extra)+1
def test(k,T,N,Y,extra):
    if not Y:return lambda *a:False
    top=max(y[0] for y in Y)+(15+extra)*W
    if N:assert top<=N*W
    ps=[par(N,top,j+1) if N else 0 for j in range(1,k-1)]
    assert ps==sorted(ps)
    def judge(a,b,*z):
        X=links(k,a,b,*z)
        if not X:return False
        for x in X:
            i=ps[max(0,x[0]//W-2)]
            for y in Y:
                if sum(cost15(u,v,N,i) for u,v in zip(x,y))>2*(a+b+T+C(k,2))*W:return False
        return True
    return judge
def clique15(k,a,b,D,J,T,U,M):
    def one(x,g):
        value=sum(x,F(15,k+14))+F(4*M+U+8,4*(k+14)*g)
        for j,u in enumerate(x):
            h=max(g,u)
            v=T if not j else 0
            value+=F(56,(k+14)*h)+phi(1+h-u+2*v,h+v)
        return value<=T+a+b+C(k,2)
    X=links(k,a,b,D,J)
    return X and all(any(one([F(i,W) for i in x],F(q,2)) for q in range(6,19)) for x in X)
def low15(k,T0,L,A0):
    st=Counter()
    u=1+(k-1)**2//2
    def ab(T,h,x=1):
        d=max(x,T-h)
        b=max(k+1,d)
        a=max(A0,min(d+14,2*d-h),(11*b+u+12)//13)
        return a,max(b,1+(4*(a+T)+5*k*k)//(8*k-4)),d
    def pick(a,b,T,d,h):
        z=max(22,min(d-h,(a-h+1)//2),min(d,u-h,a-k+1) if d>=k else 0,32 if T>=100 and b>=72 else 0,42 if T>=200 and b>=102 else 0)
        D=max(v for x,y,w,v in gaps15 if a>=x and z>=y and b>=w)
        D=min((a+b-7)//4,max(D,min((a-30)//2,z-7),(T-3*h)//2-6 if T-3*h>=48 else 0))
        J=max([-3]+[v for x,y,w,v in table if a>=x and d>=y and h<=w]+[v-h for x,y,w,v in [(225,100,50,25),(270,120,58,33),(550,245,58,52)] if a>=x and z>=y and d>=w])
        return D,min(J,D//2-3)
    def normal(T,c):
        V=[]
        for i,j,q,s in red(k,T,max(1,T-c)):
            assert s==T*W
            V.append((i,j)+(q,)*(k-2))
        return V
    def splitok(a,b,D,J,T,U,N,c,d,f):
        if not T>c>=20 or d<30:return False
        x,y,m=(35,8,10) if c>=120 and d>=120 and a>=105 else (17,7,4)
        if not f(a,b,max(x,D),max(y,J)):return False
        V=[x[::-1] for x in links(k,c,T-c,m,-3)]
        return test(k,T,N,V,U-T)(a,b,D,J)
    def rectangle(T,U,c,h,tail=False):
        a,b,d=ab(T,h)
        D,J=pick(a,b,T,d,h)
        N=0 if tail else 15+U+min(h,U//L-1)
        if not tail and T>=110 and 2*(U-c)<=T and (T<U or c<h):Y=wide_cap(k,T,U-c)
        elif c==h and (T==U or T>2*c):
            if c<=26 and T>2*c and (T!=U or T>=80):Y=moment(k,T,c)
            else:Y=exterior(k,15,T,T-c,T!=U)
        else:
            assert T>=C(k,2)
            Y=normal(T,c)
        f=test(k,T,N,Y,U-T)
        if f(a,b,D,J):st['tail' if tail else 'angle']+=1;return
        if not h:
            if not tail:
                for m in (75,90,110,125,140,160,190,220,260,330,400,600):
                    if m>a and f(m,b,*pick(m,b,T,d,h)) and clique15(k,a,b,D,J,T,U,m-1):
                        st['clique']+=1;return
            for m,j in four:
                if a>=m and d>=m-14 and f(a,b,D,j) and f(a,b,D,40,-10):
                    st['four']+=1;return
        if splitok(a,b,D,J,T,U,N,c,d,f):st['split']+=1;return
        assert not tail
        if h>c and (h-c>=U-T or c<=35):
            m=(h+c)//2
            rectangle(T,U,c,m);rectangle(T,U,m+1,h)
        else:
            assert U>T,(k,T,c)
            m=(U+T)//2
            if c<m:rectangle(T,m,c,min(h,m-1))
            rectangle(m+1,U,c,h)
    T=4000
    a,b,d=ab(T,T)
    assert test(k,T,0,wide_cap(k,T,1200),0)(a,b,*pick(a,b,T,d,T))
    a,b,d=ab(T,T,1200)
    assert splitok(a,b,*pick(a,b,T,d,T),T,T,0,400,d,test(k,T,0,normal(T,400),0))
    for c in range(400):rectangle(T,T+1,c,c,True)
    for t in range(T0,C(k,2)):
        for c in range(t):rectangle(t,t,c,c)
    t=C(k,2)
    while t<T:
        w=min(T-1,t+t//9)
        rectangle(t,w,0,w-1)
        t=w+1
    print(k,st,flush=True)
if __name__=='__main__':
    for args in [(9,16,15,64),(10,18,18,70),(11,22,21,73),(12,25,24,73)]:
        low15(*args)
        links.cache_clear()
