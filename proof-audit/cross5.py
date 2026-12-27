from profile5 import *
from functools import lru_cache
@cache
def combine(g,p):
    if g<=20:return profile(g,p) if g else [(0,0)]
    vals=[]
    for r in range(1,min(p,g)+1):
        t=min(2*(g-r),r*(r-1))
        for e,b in combine(g-r,r):
            vals.append((e+C(r,2)+t,b+C(r,3)+min(e,t*(r-2)//2)))
    keep=[]
    for v in sorted(vals,reverse=True):
        if not keep or v[1]>keep[-1][1]:keep.append(v)
    return keep
@lru_cache(200000)
def fill(a,f,d,h,w,L):
    if not a:return min(h,d//2) if L>=3 else 0
    if w<2:return min(h,d//2) if L>=3 else 0
    if w==2:
        return max((4*n+min(a+h-2*n,d//2-2*n) if L>=3 else 0) for n in range(1+(min(a,h,d//4) if L>=4 else 0)))
    ans=fill(a,f,d,h,w-1,L)
    if C(w,2)<=a and C(w-1,2)<=f:
        for r in range(min(2,L-w,d//w)+1):
            if C(r,2)<=h:
                ans=max(ans,C(w+r,3)+fill(a-C(w,2),f-C(w-1,2),d-w*r,h-C(r,2),w,L))
    return ans
@cache
def tight(z,t,L,j,A,D,h,c2,c3,full,actual):
    if not A:return min(D//2,(L-2)*h)
    reserve=C(j,3)-1-3*(j-3) if actual and j>=5 and h<C(j-2,2) else 0
    ans=-10**7
    for s,u,n,w,neg in far(z,L,j,A):
        if full and n==0:continue
        for v in range(min(2,t,L-s)+1):
            top=min(s*c2,max(v*s+t-v,2*c3 if v==0 else 0))
            if D>n*c2+top or (not v and cut(s)>2*n+min(top,D)):continue
            d=D-s*v
            H=h-C(v,2)
            a=A-u
            if min(d,H)<0:continue
            pos=fill(a,min(a,edge(n,max(s,j))),d,H,w,L)
            ans=max(ans,C(s+v,3)+pos-max(reserve,neg+max(0,d-c2*n-t+v)))
    return ans
def test(y,p,base,data):
    j,x,g,_,row=data
    l,t,A,D,h,b,inside,neg,S,need=row
    z=y-t
    a=min(2*t-13,S,g-p)
    if b>t*(a-1) or D>3*z+h*(t-1):return
    inside=min(inside,pack(b,a,p))
    hi=min(S,z+2)
    if inside+farvalue(z,t,hi,j,A,D,h)-neg<=need:return
    if p==base:
        m=y+p
        E=x+C(p,2)
        big=min(E,m//p*C(p,2)+C(m%p,2))
        cap=((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(p,3)
        if cap-max(neg,C(j,3))<=need:return
    for (I,J,u,c2,c3),val in choices(t,g-p,b,h,p,l,z,D,g if p==base else 3*(y+p),A,S).items():
        i=I[0]
        if i>a or i+J[0]>y-2 or D-3*z>min(C(t-i,2),h*(t-i-1)):continue
        if p!=base:
            rest=t-i-J[0]
            same=h-2*rest-C(rest,2)
            if same>=2:
                if I[1]!=J[1] or J[0]<same:continue
                u=min(u,(u+i-same)//2)
        for F0 in range(2,hi+1) if A and S==i else [S]:
            f=S if S>i else F0 if A else 0
            if i+f>y-2:continue
            full=i+J[0]==t and D>0
            L=min(F0,hi)
            goal=need+neg-min(val,inside)
            if outer(z,t,L,j,A,D,h,c2,c3,full)<=goal:continue
            goal=max(goal,price(y,p,x,I,J,u,S,f,base)+neg-min(val,inside))
            if tight(z,t,L,j,A,D,h,c2,c3,full,p==base)>goal:
                return data,I,J,u,c2,c3,F0,goal
def actual(m,p,minimum=12):
    for j in range(2,m-p+3):
        for E,g,need in trial(m,p,j,minimum,combine):
            x=E-C(p,2)
            big=min(E,m//p*C(p,2)+C(m%p,2))
            if ((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(j,3)<=need:continue
            for row in cases(m-p,p,j,x,g-p,need-C(p,3)):
                r=test(m-p,p,p,(j,x,g,need,row))
                assert r is None,(m,p,r)
    print(m,p,'ok',flush=True)
def unbounded(y,base,minimum=12):
    count=0
    for x in range(C(y,2)+2*y+1):
        w=4*(y+2*x)-(y+10)**2
        if w<=0:continue
        count+=1
        j=min(y+2,2+isqrt((w-1)//4))
        for row in cases(y,y+2,j,x,y-minimum,cost(y,x)):
            r=test(y,y+2,base,(j,x,2*y+2-minimum,None,row))
            assert r is None,(y,r)
    print(y,base,count,'ok',flush=True)
if __name__=='__main__':
    assert 77**2-75*77-100>0
    for m in range(31,77):actual(m,9)
    unbounded(21,10)
