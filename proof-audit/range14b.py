from range14 import *
from range148 import ang, params as par
from layer11 import valid
def fast(k,r,T,A):
    g=k-1
    @cache
    def transition(i,l,u,v):
        e=v*min(u,i*(i+1))
        if i>1:e=min(e,(u+isqrt(u*u+4*u*(i+1)*v*(v-1)))//2)
        return min(g,l)**2*10000//e
    @cache
    def least(i,l,u,f):
        if i>=r or l<=0:return 0
        m=min(l,26)
        y=(r-i)*(m+1)
        for v in range(1,m+1):
            z=transition(i,l,u,v)
            if z>=v*10000 or f+z>=u*10000:continue
            y=min(y,(r-i)*v+least(i+1,l-v,v,z))
        return y
    count=0
    def step(vs,budget,total,f=0,used=0):
        nonlocal count
        i=len(vs)+1
        u=vs[-1] if vs else k+1
        l=total-sum(vs)
        assert i<r and l>0,(k,vs,total)
        for v in range(1 if vs else 1+g*g//2,budget//(r-i)+1):
            z=transition(i,l,u,v)
            left=budget-v*(r-i)
            if z>=v*10000 or f+z>=u*10000 or used+z>=k*10000 or least(i+1,l-v,v,z)>left:continue
            count+=1
            if valid(k,vs+[v],total):step(vs+[v],left,total,z,used+z)
    for a in range(((r-1)*(1+g*g//2)+r-1)//r,A):step([],a*r,a+T)
    print(k,A,count,flush=True)
    least.cache_clear()
    transition.cache_clear()
def fine14(k,X,t,Y,N):
    if N<40:return False
    R=max(y[0] for y in Y)+14*W
    assert R<=N*W
    ps=[par(N,R,j) for j in range(1,k-1)]
    assert ps==sorted(ps)
    for x,s in X:
        assert W<=x[-1]<k*W and x==tuple(sorted(x,reverse=True))
        i=ps[max(0,x[-1]//W-2)]
        if any(sum(ang(u,v,N,i) for u,v in zip(x[::-1],y))>2*(s+(t+C(k,2))*W) for y in Y):return False
    return True
def clique14(k,X,t,m):
    def one(x,g):
        value=sum(x,F(14,k+13))+F(4*m+t+8,4*(k+13)*g)
        for j,u in enumerate(x):
            h=max(g,u)
            v=t if not j else 0
            value+=F(49,(k+13)*h)+phi(1+h-u+2*v,h+v)
        return value
    return all(any(one([F(i,W) for i in x[::-1]],F(q,2))<=F(s,W)+t+C(k,2) for q in range(6,25)) for x,s in X)
def low14(k,A,T,L):
    assert gap(k,14,T-1)>=0 and gap(k,15,L-1)>=0
    fast(k,12,T,A)
    st=Counter()
    def left(t,h,lo=1):
        d=max(lo,t-h)
        b=max(k+1,d)
        v=1+(k-1)**2//2
        a=max(A,min(d+14,2*d-h),(10*b+v+11)//12)
        z=max(22 if k==9 else 26,min(d-h,(a-h+1)//2),32 if t>=100 and b>=72 else 0,min(d,v-h,a-k+1) if d>=k else 0)
        D=max(D for l,j,D in data13 if a>=l and z>=j)
        return a,b,z,min((a+b-7)//4,max(D,(t-3*h)//2-6))
    def rect(t,u,c,h):
        a,b,z,D=left(t,h)
        X=sx(k,a,b,D)
        N=13+u+min(u//L,h+1) if u else 0
        if pay(k,14,X,red(k,t,t-c),N,12):st['red']+=1;return
        if t>=110 and c>=26:
            d=2*t//5
            m,s,_,g=left(t,h,d)
            if pay(k,14,sx(k,m,s,g),red(k,t,t-c),N,12) and angle(k,14,X,t,outercap(k,14,d,t),N,12):st['split']+=1;return
        if c==h and (u==t or 2*c<t):
            Y=exterior(k,14,t,t-c,t!=u)
            if angle(k,14,X,t,Y,N,12):st['ext']+=1;return
            if c<=26 and t>2*c:
                Y=moment(k,t,c)
                if angle(k,14,X,t,Y,N,12):st['mom']+=1;return
            Z=None
            J=None
            for m,j,d,H,p in [(550,245,50,35,39-c),(225,100,50,25,25-c),(100,45,80,20,min(17,25-c)),(78,39,78,5,8),(60,k+13,52,19,4)]:
                if a>=m and z>=j and t-c>=d and c<=H:
                    J=min(p,D//2-3)
                    Z=triple(k,a,b,D,J)
                    if angle(k,14,Z,t,Y,N,12):st['third']+=1;return
                    break
            if u==t:
                if fine14(k,X,t,Y,N) or Z and fine14(k,Z,t,Y,N):st['fine']+=1;return
                if c==0:
                    for m in (100,110,120,130,140,150,160,180,200,220,260,300):
                        if m<=a:continue
                        j=max(z,min(t,(m+1)//2))
                        p=min((m+b-7)//4,max(D,max(g for x,y,g in data13 if m>=x and j>=y)))
                        f=17 if j>=45 and t>=80 else J
                        Z=sx(k,m,b,p) if f is None else triple(k,m,b,p,min(f,p//2-3))
                        if fine14(k,Z,t,Y,N) and clique14(k,X,t,m-1):st['clique']+=1;return
        assert u or h<t,(k,t,c,h)
        if u>t and u-t>=h-c:
            m=(u+t)//2
            rect(t,m,c,min(m-1,h));rect(m+1,u,c,h)
        else:
            assert h>c,(k,t,c)
            m=(c+h)//2
            rect(t,u,c,m);rect(max(t,m+2),u,m+1,h)
    t,c=(1500,600) if k<11 else (700,80)
    rect(t,0,c,t);rect(t,0,0,c-1)
    for h in range(26):rect(max(T,h+1),t-1,h,h)
    s=T
    while s<t:
        u=min(t-1,2*s-1)
        rect(max(27,s),u,26,u-1)
        s=u+1
    print(k,st,flush=True)
if __name__=='__main__':
    import range12,range126
    range126.cyc=range12.cyc=lru_cache(120000)(cyc)
    grid(14,[(D,a,10,j) for a,j,D in data13],120)
    estimates(14,[(D,u,j,D+8,j-1-F(2*(j-1),u-j+2)) for a,j,D in data13 for u in [max(120,a)]])
    layers(9,16,22,11,4)
    w=[448,416,383,348,311,272,230,184]
    assert all(4*v**3<=10**6*(21-2*i)**2 for i,v in enumerate(w,1))
    assert 4*64*sum(w)**3>10**6*9*677**2
    for args in [(12,73,25,25),(11,73,22,22),(10,73,19,18),(9,64,16,16)]:low14(*args)
