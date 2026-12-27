from transfer5 import degree,F,C,cache
from math import isqrt
from itertools import product
from functools import lru_cache
U=10**6
def rt(a):return isqrt(U*U*a)+1
@cache
def first(y,D,M):
    t=y+D
    a=M-t
    if a*U<=U+rt(2*t):return True
    gap=F(1,4)-F(t*U,a*(a*U-U-rt(2*t)))
    return any((D+c)*U*gap.denominator>D*(D*U-rt(4*y-c))*gap.numerator for c in range(y+1)) if gap>0 else True
def three(a,d,p,n):
    if p<4:return False
    y=p+n
    v=[(a,U+rt(2*(a+y)),a+y),(d,rt(4*y),y+2),(p,(rt(96*n+169)+3-U)//4,2*p+4+n)]
    return all(s*U>L for s,L,_ in v) and sum(F(t*U,s*(s*U-L)) for s,L,t in v)<=F(1,2)
@lru_cache(300000)
def fee(i,s,y,delta,d,w):
    if s<2:return 3*U
    h=i-int(i==1 or delta>C(i-1,2))
    a=C(6-i,2)-8+delta
    worst=0
    for lo in range(y):
        L=min((w+5)*U,((a+h)*U+rt((a-h)**2+4*(2*i*y-lo))+1)//2)
        diff=s*U-L
        for r in {d,i-1}:
            b=s*diff-r*U
            if b<=0:return 3*U
            f=((i-1)*s+lo+1+(i-2)*r)*U-r*diff
            worst=max(worst,-((-U*f)//b))
    return worst
def four(a,d,p,q,z,l=0):
    for e,f,g in product(range(2),range(3),range(4)):
        if e+f+g>4 and z<21:continue
        D=max(d,p+f,q+g)
        A=max(a,D)
        cost=0
        for i,s,y,k,b in [(4,q+g,z,e+f+g,g),(3,p+f,q+z,e+f,f),(2,D,p+q+z,e,e),(1,A,A+p+q+z,0,0)]:
            cost+=fee(i,s,y,k,b,z-l)
            if cost>2*U:return False
    return True
R=60
def power(h,t,a,d,p,q):
    vec=[a,max(d-2,0),max(min(p,d-1)-2,0),max(min(q,d-1)-3,0)][:h]+[0]*(5-h)
    total=R*(sum(vec)+t+10-C(h,2))
    for i in range(h+1):
        add=total-R*sum(vec[:i])
        assert add%(5-i)==0
        mean=add//(5-i)
        if mean>=R*vec[i]:break
    v=[R*x for x in vec[:i]]+[mean]*(5-i)
    assert sum(v)==total and all(x>=R*b for x,b in zip(v,vec))
    return tuple(sum(x**j-(R*b)**j for x,b in zip(v,vec))-(5-h)*(R*h)**j for j in (2,3))+(2*h-2,)
def bonus(h,v,left):
    return v*h*h-(h-1)*min(v,h*max(0,21-left))
def peel(B,h,v,u,left):
    assert 0<=u<=h
    r,s,c=B
    A=2*v*u+(h-u)*max(v,min(2*v,4))
    return r-R**2*(v*v+2*A),s-R**3*(v**3+6*(u*C(v,2)+bonus(h,v,left))),c
@lru_cache(400000)
def tri(v,h,l,x,y):
    if not y:return 0
    r=C(v,2)-x
    L=max(0,C(v,3)-r*(v-2),-((v*v*x-4*x*x)//(3*v)),-(((2*x+8*r)*v-4*x*x)//(6*v)))
    s=next((k for k in range(min(l,v),1,-1) if (k-2)*(v-k)<=r),0)
    if s==0:return None if x else 0
    H=(s-2)*y//3
    j=max(2,2-((3*(H-L))//y))
    while j<=v and (j-2)*(v-j)>r:j+=1
    if j>v or C(j,2)>y:return None if x else 0
    H=min(H,((s-2)*(y-C(j,2))+v-j)//3)
    return min(2*H-L,H-C(j,3))+h*(y-max(0,C(j,2)-3))
def ruled(B,v,h,l):
    a,b,c=B
    stack=[(0,C(v,2) if l>1 else 0)]
    while stack:
        x,y=stack.pop()
        W=R**2*((1+4*h)*v+2*y)-a
        if W<=0:continue
        g=tri(v,h,l,x,y)
        if g is None:continue
        T=b+R**3*(c**3-v-6*(bonus(h,v,0)+y+g))
        if T>=0 and T*T>=(W+(R*c)**2)**3:continue
        if x==y:return False
        m=(x+2*y)//3
        stack.extend([(x,m),(m+1,y)])
    return True
def run(M,special,dim=False):
    cnt=[0]*4
    for y in range(46 if dim else 1 if special else 21,81 if special else 161):
        D=max(1,M//2+1-y,M-2*y-2 if special else 1)
        H=y+2 if special else next((k for k in range(degree(y),D-1,-1) if first(y,k,M)),0)
        if H<D:continue
        for p in range(max(1,y-48 if special else 1),min(H,y-2,32 if special else 50)+1):
            n=y-p
            d=max(D,p)
            a=max(10,d,M-H-y,(M-y+1)//2)
            cnt[0]+=1
            B=power(2,y,a,d,p,0)
            if ruled(B,y,2,p) or special and three(a,d,p,n):continue
            pair=[power(3,n,a,d,p,0),peel(B,2,p,min(2,H-p),n)]
            for q in range(1,min(p,n-1)+1):
                z=n-q
                if dim and z<44:continue
                cnt[1]+=1
                if any(ruled(b,n,3,q) for b in pair):continue
                bounds=[power(4,z,a,d,p,q)]+[peel(b,3,q,min(3,H-q,2+p-q),z) for b in pair]
                cap=min(z,q,16)
                if any(ruled(b,z,4,cap) for b in bounds):continue
                cnt[2]+=1
                for l in range(1,cap+1):
                    w=z-l
                    if dim and z==44 and w<=41:continue
                    if any(ruled(peel(b,4,l,min(4,H-l,2+p-l,3+q-l),w),w,5,min(w,l)) for b in bounds):continue
                    cnt[3]+=1
                    assert four(a,d,p,q,z,l),(M,special,y,p,q,l)
    print(M,special,cnt,flush=True)
if __name__=='__main__':
    for special in [True,False]:
        run(142,special)
        run(40,special,True)
