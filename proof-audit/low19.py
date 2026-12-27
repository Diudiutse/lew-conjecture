from range15b import *
import brows16,brows19
@lru_cache(350000)
def costR(R,u,v,N,i):
    if not N:return cost(u,v,R,0)
    extra=(v+R*W)*W**2*(8*N-i)**2//(4*N*((4*N-i+4*R-4)*W+4*u))
    return u+v+isqrt((u-v)**2+extra)+1
def testR(R,k,T,N,Y,extra):
    if not Y:return lambda *a:False
    top=max(y[0] for y in Y)+(R+extra)*W
    if N:assert top<=N*W
    ps=[par(N,top,j+R-14) if N else 0 for j in range(1,k-1)]
    assert ps==sorted(ps)
    def judge(a,b,*z):
        X=links(k,a,b,*z)
        if not X:return False
        for x in X:
            i=ps[max(0,x[0]//W-2)]
            for y in Y:
                if sum(costR(R,u,v,N,i) for u,v in zip(x,y))>2*(a+b+T+C(k,2))*W:return False
        return True
    return judge
def cliqueR(R,k,a,b,D,J,T,U,M):
    def one(x,g):
        value=sum(x,F(R,k+R-1))+F(4*M+U+8,4*(k+R-1)*g)
        for j,u in enumerate(x):
            h=max(g,u)
            v=T if not j else 0
            value+=F(R**2,4*(k+R-1)*h)+phi(1+h-u+2*v,h+v)
        return value<=T+a+b+C(k,2)
    X=links(k,a,b,D,J)
    return X and all(any(one([F(i,W) for i in x],F(q,2)) for q in range(6,19)) for x in X)
def lowR(R,k,T0,L,A0,high):
    st=Counter()
    u=1+(k-1)**2//2

    data=brows16 if R==16 else brows19
    def ab(T,h,x=1):
        d=max(x,T-h)
        b=max(k+1,d)
        if T<59:
            a=max(136 if T>=50 else 124 if T>=40 else 75,min(d+(51 if T>=40 else 27),2*d-h-2),(15*b+u+16)//17)
        else:
            a=min(max(125 if T>=90 else 121 if T>=70 else 110,min(d+37,2*d-h-2),(10*b+u+11)//12),
                  max(102 if T>=90 else 75,min(d+20,2*d-h-2),(8*max(57,b)+u+9)//10,265-h))
        return a,max(b,1+(4*(a+T)+5*k*k)//(8*k-4)),d
    def pick(a,b,T,d,h):
        z=max(41 if T<90 else min(57,max(41,(b+54)//3),max(37,210-h)),min(d-h,(a-h+1)//2),min(d,u-h,a-k+1) if d>=k else 0)
        D=min((a+b-7)//4,max(min((a-30)//2,z-7),(T-3*h)//2-6 if T-3*h>=48 else 0))
        def best(rows,w):return max([w]+[j for x,y,c,m,j in rows if a>=x and d>=y and h<=c and z>=m])
        J=min(best(data.ROWS,-3),D//2-3)
        G=best(data.FOUR,-6)
        return D,J,max(-6,min(G,J-12)) if G>0 else -6
    def normal(T,c):
        V=[]
        for i,j,q,s in red(k,T,max(1,T-c)):
            assert s==T*W
            V.append((i,j)+(q,)*(k-2))
        return V

    def splitok(a,b,D,J,G,T,U,N,c,d,f):
        if not T>c>=69 or d<60 or a<102:return False
        def gain(z):return max(D,min(z-7,(a-30)//2,(a+b-7)//4))
        S=max(j for x,y,w,v,j in data.SPLIT if a>=x and d>=y)
        if not f(a,b,gain(80),max(S,J)):return False
        def pair(m,z):
            V=[x[::-1] for x in links(k,c,T-c,m,-3)]
            return testR(R,k,T,N,V,U-T)(a,b,gain(z),J)
        return pair(25,0) or min(c,d)>=80 and pair(27,65) and pair(39,0)
    def rectangle(T,U,c,h,tail=False):
        a,b,d=ab(T,h)
        D,J,G=pick(a,b,T,d,h)
        N=0 if tail else R+U+min(h,U//L-1)
        if not tail and T>=110 and 2*(U-c)<=T and (T<U or c<h):Y=wide_cap(k,T,U-c)
        elif c==h and (T==U or T>2*c):
            if c<=26 and T>2*c and (T!=U or T>=80):Y=moment(k,T,c)
            else:Y=exterior(k,R,T,T-c,T!=U)
        else:
            assert T>=C(k,2)
            Y=normal(T,c)
        f=testR(R,k,T,N,Y,U-T)
        if f(a,b,D,J,-G):st['tail' if tail else 'angle']+=1;return
        if not h:
            if not tail:
                for m in (75,90,110,125,140,160,190,220,260,330,400,600,900):
                    if m>a and f(m,b,*pick(m,b,T,d,h)[:2],-pick(m,b,T,d,h)[2]) and cliqueR(R,k,a,b,D,J,T,U,m-1):
                        st['clique']+=1;return
        if splitok(a,b,D,J,G,T,U,N,c,d,f):st['split']+=1;return
        assert not tail
        if h>c and (h-c>=U-T or c<=35):
            m=(h+c)//2
            rectangle(T,U,c,m);rectangle(T,U,m+1,h)
        else:
            assert U>T,(k,T,c)
            m=(U+T)//2
            if c<m:rectangle(T,m,c,min(h,m-1))
            rectangle(m+1,U,c,h)
    T,lim,cut=(4000,1200,400) if R==16 else (1800,600,200)
    a,b,d=ab(T,T)
    assert testR(R,k,T,0,wide_cap(k,T,lim),0)(a,b,*pick(a,b,T,d,T)[:2])
    a,b,d=ab(T,T,lim)
    assert splitok(a,b,*pick(a,b,T,d,T),T,T,0,cut,d,testR(R,k,T,0,normal(T,cut),0))
    for c in range(21,cut):rectangle(T,T+1,c,c,True)
    for t in range(120 if high else T0,C(k,2)):
        for c in range(3 if t>=59 else 0,t):rectangle(t,t,c,c)
    t=120 if high else C(k,2)
    while t<T:
        w=min(89 if t<90 else T-1,t+t//9)
        rectangle(t,w,21 if t>=90 else 3,w-1)
        t=w+1
    print(k,st,flush=True)
if __name__=='__main__':
    for r in (19,20):lowR(r,12,20,20,75,False)
