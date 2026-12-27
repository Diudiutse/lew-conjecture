from verified18 import floorA
from quick import *
from moment20 import moment20
from brows20 import *
from range116 import phi
@lru_cache(1500)
def pref(k,a,b,*levels):
    n=a+b
    M=math.lcm(*range(1,k+1))
    S=M*W
    top=max(inv(n,b)*M,(n-levels[0])*S//2)
    ks=set(range(S,k*S,S))
    for i,v in enumerate(levels,2):
        for j in range(2,k+1):
            if j!=i:
                w=(v+C(j,2))*S//(j-i)
                if (j-1)*S<w<j*S:ks.add(w)
    X=[]
    for q in ks:
        g=max(j*q-C(j,2)*S for j in range(1,k+1))
        v=[0,top]+[n*S+min(i*q-g,-levels[i-2]*S if i<=1+len(levels) else i*q-g) for i in range(2,k+1)]
        x=tuple(sorted(((j-i+M-1)//M for i,j in zip(v,v[1:])),reverse=True))
        assert x[-1]>=0
        X.append((x,n*W))
    return X
def clique(r,k,X,t,T,m):
    for x,s in X:
        def one(g):
            z=F(sum(x),W)+F(r,k+r-1)+F(4*m+T+8,4*(k+r-1)*g)
            for j,u in enumerate(x[::-1]):
                u=F(u,W)
                h=max(g,u)
                v=0 if j else t
                z+=F(r*r,4*(k+r-1)*h)+phi(1+h-u+2*v,h+v)
            return z<=F(s,W)+t+C(k,2)
        if not any(one(F(g,2)) for g in range(6,25)):return False
    return True
def run(k):
    r=20
    for i in (19,20):assert gap(k,i,OM[k]-1)>=0 and gap(k,i+1,CO[k]-1)>=0
    assert chain(k)*98**2<729 and chain(k)*85**2<343
    u=1+(k-1)**2//2
    def ab(t,H,w=1):
        j=8 if t>=112 and k<=18 else 3
        g=20-j
        def both(i):return min(level(k,v-i,t,v) for v in (19,20))
        d=max(w,t-H)
        a=max(floorA(k,g,t),t-2*H,min(d+both(j+3),2*d-H-2))
        b=max(k+1,d,1+(4*(a+t)+5*k*k)//(8*k-4))
        a=max(a,((g-2)*b+u+g-1)//g)
        z=min(both(j),max(both(j+1),((g-3)*(u-2)+g-3)//(g-2)),(max(2*u,b+u-9)+2)//3)
        z=max(z,min(d-H,(a-H+1)//2),min(d,u-H,a-k+1) if d>=k else 0)
        return a,b,z,min((a-30)//2,z-7,(a+b-7)//4)
    st=Counter()
    def box(t,T,c,H,tail=False):
        N=19+T+min(H+1,T//CO[k]) if T else 0
        def solve():
            a,b,z,D=ab(t,H)
            X=sx(k,a,b,D)
            def fits(x,y=None):
                return pay(k,r,x,red(k,t,t-c),N,18) if y is None else angle(k,r,x,t,y,N,18)
            if fits(X):return 'ordinary'
            def third(a,z,D,Y):
                if k>18:return False
                def best(table):return max([-6]+[m for l,v,w,q,m in table if a>=l and t-H>=v and H<=w and z>=q])
                J=min(D-k+1,best(ROWS))
                G=min(J-k+1,best(FOUR))
                return J>0 and fits(pref(k,a,b,D,J,*([G] if G>0 else [])),Y)
            def split(a,b,z,D,Y):
                if k>18 or c<65 or a<140 or t<max(C(k,2),119):return False
                D1=min((a-30)//2,max(67,z)-7,(a+b-7)//4)
                return fits(pref(k,a,b,D1,30),Y) and fits(sx(k,a,b,D),[x for x,_ in sx(k,c,t-c,28)])
            if H<=64 and t>=C(k,2) and third(a,z,D,None):return 'group'
            if c>=65 and 2*(t-1)>=k*k:
                d=900 if tail else 2*t//5
                A,B,Z,V=ab(t,H,d)
                if (fits(sx(k,A,B,V)) or d>=60 and split(A,B,Z,V,None)) and fits(X,wide_cap(k,t,d)):return 'split'
            if c==H and t>2*c and c<=64:
                Y=moment20(k,t,c)
                if fits(X,Y) or third(a,z,D,Y):return 'moment'
            if c==H and (t==T or t>2*c):
                Y=exterior(k,r,t,t-c,t!=T)
                if fits(X,Y) or third(a,z,D,Y) or t-c>=60 and split(a,b,z,D,Y):return 'fixed'
                if k<=18 and c==0 and t<112:
                    Z=max(z,t)
                    v=min(385,Z-7,(800+b-7)//4)
                    if (fits(sx(k,800,b,v),Y) or third(800,Z,v,Y)) and clique(r,k,X,t,T,799):return 'clique'
        result=solve()
        if result:st[result]+=1;return
        if T>t and T-t>=H-c:
            m=(t+T)//2
            box(t,m,c,min(m-1,H));box(m+1,T,c,H)
        else:
            assert H>c and not tail,(k,t,c,ab(t,H))
            m=(c+H)//2
            box(t,T,c,m);box(max(t,m+2),T,m+1,H)
    P=11 if k<=18 else 0
    box(2500,0,140,2500,True)
    box(2500,0,P,139)
    for t,end,c in [(OM[k],111,0),(112,2499,P)]:
        edge=25 if t<112 else 65
        for i in range(c,edge):box(t,end,i,i)
        c=edge
        t=max(t,c+1)
        while t<=end:
            T=min(end,t+t//4)
            box(t,T,c,T-1)
            t=T+1
    print(k,st,flush=True)
if __name__=='__main__':
    for k in range(13,27):run(k)
