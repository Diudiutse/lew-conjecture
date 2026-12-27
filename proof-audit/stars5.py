from testbound import free,run5
from boundary5 import *
@cache
def parts(t,q):
    if not t:return [()]
    return [(a,)+rest for a in range(min(q,t),0,-1) for rest in parts(t-a,a)]
@cache
def stars(n,p,S):
    if not n:return [(0,0,0,0,0)]
    out=[]
    for s in range(1,min(p,n,S)+1):
        u=n-s
        b=min(n*(s-1),C(s,2)+2*u+edge(u,max(3,s)))
        for c in range(int(s<p)+1):
            out.append((s,c,b,min(3,n,2+u),min(s,u+1)))
    return out
@cache
def choices(t,q,b,h,p,l,z,D,g,A,S):
    tri=D>2*z+C(t,2)-b-h
    best={}
    for arr in parts(t,q):
        if sum(C(x,2) for x in arr)<b or sum(i*x for i,x in enumerate(arr))<h:continue
        a,c,*rest=arr+(0,0)
        if D>z*(min(a,3)+min(c,3)):continue
        R=sum(C(x,2) for x in rest)
        for i,x,b1,u,r in stars(a,p,S):
            if b1+C(c,2)+R<b:continue
            if i==a and c==1 and i>=2 and D==3*z:
                k=i-1
                m,n=divmod(z,k)
                if z>k*(t-i) or 2*A>2*(m*C(k,2)+C(n,2))+z*(t-i-1):continue
            if i==a and len(arr)==2:
                if S>max(i,c,z+int(D<=z+t-1),g-i-x-h+2):continue
                if c==h==1:
                    K=g-i-x-1
                    if not any(A<=C(f,2)+C(z-f,2)+z-f+min(z-f,K+2*z-D) for f in range(max(0,D-2*z),min(p-2,z,K)+1)):continue
            for j,y,b2,v,s in stars(c,p,S):
                miss=2*t-l-i*(1-x)-j*(1-y)
                if miss<0 or i*x+j*y>l or b1+b2+R<b:continue
                rem=b-C(i,2)-C(j,2)
                if rem<0:continue
                if i==a and len(arr)==2:
                    if h>j:continue
                    if j==c:
                        if D>3*z+C(j,2):continue
                        if h>=2:
                            if x!=y or t-miss-h>p-x:continue
                            K=g-t-x
                            if D>min(3*z+C(h,2),2*z+K+min(K,C(h,2))):continue
                            if S>max(i,z+int(D<=z+t-1),K+2):continue
                slots=sorted([u,v]+[min(3,w) for w in rest],reverse=True)
                cap=sum(slots[:2])
                if D>cap*z or tri and slots[0]<3:continue
                gain=C(i+x,3)+C(j+y,3)+pack(rem,min(S,max(r,s,*rest)),p)-tri
                key=(*sorted([(i,x),(j,y)],reverse=True),miss,cap,sum(slots[:3]))
                best[key]=max(best.get(key,-10**7),gain)
    return best
@cache
def outer(z,t,S,j,A,D,h,c2,c3,full):
    if not A:return min(D//2,(S-2)*h)
    ans=-10**7
    for s,u,n,w,neg in far(z,S,j,A):
        if full and n==0:continue
        for v in range(min(2,t,S-s)+1):
            top=min(s*c2,max(v*s+t-v,2*c3 if v==0 else 0))
            if D>n*c2+top or (not v and cut(s)>2*n+min(top,D)):continue
            d=D-s*v
            H=h-C(v,2)
            a=A-u
            if min(d,H)<0:continue
            pos=min((w+4)*a//3+d//2,(w-2)*a//3+min(2*a,(w-1)*d//2)+min(d//2,w*H),(w+1)*a//3+C(w+1,2)*H)
            ans=max(ans,C(s+v,3)+pos-neg-max(0,d-c2*n-t+v))
    return ans
def root(x):
    return F(1+isqrt(int(x*10**16)),10**8)
@cache
def price(y,p,x,I,J,u,S,f,base):
    i,c=I
    L=max(0,i-u)
    a=max(0,L-4)
    b=max(0,L-1+c)
    best=-10**7
    def apply(total,k):
        nonlocal best
        w=F(total,k)
        v=F(y+10-total,4-k)
        if v<0:return
        if v<=w<=max(base,S):
            B=k*w**3+(4-k)*v**3
            H=k*w**2+(4-k)*v**2
        elif base==p and (p+total)/(k+1)>=v:
            w=F(p+total,k+1)
            B=(k+1)*w**3+(4-k)*v**3-p**3
            H=(k+1)*w**2+(4-k)*v**2-p**2
        else:return
        W=y+2*x-H-a-b
        if W<=0:best=10**7
        else:best=max(best,(B-y-6*x+a-b+1-root((W+1)**3))//6)
    if i+f==y-2:apply(F(y-1),2)
    for pair in ((I,),(I,J)) if J[0] else ((I,),):
        M=sum((s+F(max(0,s-u),s)-F(min(s,u)**2,s*base)) for s,r in pair if r)
        T=i+len(pair)-1
        total=sum(s for s,r in pair)+2*M/(T+root(T*T+4*M))
        apply(total,len(pair))
        if len(pair)==1 and f>=2:apply(total+f-1,2)
    return best
def check(y,p,base,data):
    j,x,g,_,row=data
    l,t,A,D,h,b,inside,neg,S,need=row
    z=y-t
    if min(inside,pack(b,min(g-p,S),p))+farvalue(z,t,S,j,A,D,h)-neg<=need:return
    for (I,J,u,c2,c3),val in choices(t,g-p,b,h,p,l,z,D,g if p==base else 3*(y+p),A,S).items():
        i=I[0]
        if i+J[0]>y-2:continue
        for F0 in range(2,S+1) if A and S==i else [S]:
            f=S if S>i else F0 if A else 0
            if i+f>y-2:continue
            score=min(val,inside)+outer(z,t,F0,j,A,D,h,c2,c3,i+J[0]==t and D>0)-neg
            if score>need and score>price(y,p,x,I,J,u,S,f,base):
                return data,I,J,u,c2,c3,F0,score
if __name__=='__main__':
    for m in range(28,31):
        for p in range(8,m-(18 if m<30 else 20)):
            for data in run5(m,p):
                res=check(m-p,p,p,data)
                assert not res,(m,p,res)
            print(m,p,'ok',flush=True)
    for y in (19,20):
        for data in free(y):
            res=check(y,y+2,30-y,data)
            assert not res,(y,res)
        print(y,'ok',flush=True)
