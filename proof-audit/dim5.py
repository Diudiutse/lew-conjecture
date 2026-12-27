from joint import *
from collections import Counter
def concentrated(h,t,a,d=0,p=0,q=0):
    v=[a,max(d-2,0),max(min(p,d-1)-2,0),max(min(q,d-1)-3,0)][:h]+[0]*(5-h)
    v[0]=sum([a,d-1,p,q][:h])+C(h,2)-sum(v[1:])
    assert v==sorted(v,reverse=True)
    vec=[x*R for x in v]
    left=sum(vec)+(t+10-C(h,2))*R
    for i in range(5):
        assert left%(5-i)==0
        avg=left//(5-i)
        if avg>=vec[i]:break
        left-=vec[i]
    return tuple(sum(avg**j-x**j for x in vec[i:])-(5-h)*((h if h>1 else 0)*R)**j for j in (2,3))+(2*h-2,)
def J(g,u):
    t,r=divmod(max(g,u),g)
    return (t*g+r)-C(t,2)*g-r*t
@lru_cache(500000)
def fresh(g,b,h,l,cap,V):
    exceptions=2*(b+h-1)
    K=6*(bonus(h,b,g)+(h-1)*(2*min(b,l-1)+h-2)+2*exceptions)
    if b<=1 or l<2:return K+6*J(g,V-exceptions)
    j=min(max(h,2),cap)
    m=min(l-2,b-2,cap-j)
    N=C(b,2)
    def score(c):
        H=2*b*m*c
        r=N-c
        L=max(H,6*b*(C(b,3)-r*(b-2)),4*c*c-2*b*c-8*b*r,8*c*c-2*b*b*c)
        return 6*b*((j+1)*c+J(g,V-c-exceptions))+2*H-L
    lo,hi=0,N
    while hi-lo>5:
        a=(2*lo+hi)//3
        d=(lo+2*hi)//3
        if score(a)<=score(d):lo=a
        else:hi=d
    return K+max(map(score,range(lo,hi+1)))//b
@lru_cache(400000)
def check(B,n,h,l,cap,r,order=0):
    g=r+2-2*h+order
    if n<g:return True
    assert g>0
    a,b,c=B
    def fail(w,I):
        v=b-I*R**3
        if v*(r+c)>=w*R*(r*(r+c)+c*c) and r<18:return True
        v+=(c*R)**3
        return v>=0 and v*v>=(w+(c*R)**2)**3
    def search(x,y):
        W=R**2*((1+4*h)*n+2*y)-a
        if W<=0:return True
        S=tri(n,h,l,x,y)
        if S is None or fail(W,n+6*(bonus(h,n,0)+y+S)):return True
        def cut(lo,hi):
            w=W-2*R**2*(2*h*g-hi)
            if w<=0 or fail(w,n+fresh(g,n-g,h,l,cap,x+lo)):return True
            if hi-lo<=y-x:return False
            k=(lo+2*hi)//3
            return cut(k+1,hi) and cut(lo,k)
        if cut(0,2*h*g):return True
        if x==y:return False
        k=(2*x+y)//3
        return search(k+1,y) and search(x,k)
    return search(0,C(n,2) if l>=2 else 0)
def split(B,h,v,u,left,isolated):
    a,b,c=peel(B,h,v,u,left)
    return a+2*h*max(0,v-4)*R*R*isolated,b,c
def possible(r,y,d,H,p,q,l):
    a=max(d,10,41-y-H,(42-y)//2)
    sizes=[0,0,p,q,l,min(l,y-p-q-l)]
    def rec(h,n,rank,blocks):
        v=sizes[h]
        if n<r+2-2*h+rank:return False
        if h<5:blocks=blocks+[concentrated(h,n,a,d,p,q)]
        cap=min([H-2,p,q+1,l+2][:h-1])
        if any(check(B,n,h,v,cap,r,rank) for B in blocks):return False
        if h==5:return True
        for new in range(rank,h+1):
            iso=new==rank
            u=min(0 if iso else new,H-v,2+p-v,3+q-v if h==4 else h)
            if rec(h+1,n-v,new,[split(B,h,v,u,n-v,iso) for B in blocks]):return True
        return False
    for near in range(2):
        if not near and (d>y+2 or a>y+2):continue
        if near and y<21:continue
        if d<H:
            if rec(2,y,near,[]):return True
        else:
            for e in range(near+1):
                A=max(a,41-y-d+e)
                if A>=y+d-e:continue
                B=concentrated(1,y+d-e,A)
                if check(B,y+d-e,1,d,d-1,r):continue
                if rec(2,y,near,[split(B,1,d-e,e,y,not near)]):return True
    return False
def run(r):
    stats=Counter()
    for y in range(max(13,r-2),106):
        H=(116-y)//2
        for p in range(max(1,(y-43)//2),min(y-r+4,H)+1):
            n=y-p
            d=max(2,p,21-y)
            if d>H:continue
            a=max(10,d,41-y-H,(42-y)//2)
            stats['p']+=1
            B=concentrated(2,y,a,d)
            if check(B,y,2,p,H-2,r):continue
            blocks=[peel(B,2,p,min(2,H-p),n),concentrated(3,n,a,d,p)]
            for q in range(max(1,n-44),min(p,n-r+6)+1):
                stats['q']+=1
                z=n-q
                if any(check(b,n,3,q,min(H-2,p),r) for b in blocks):continue
                bb=[peel(b,3,q,min(3,H-q,2+p-q),z) for b in blocks]+[concentrated(4,z,a,d,p,q)]
                lim=min(q,z-r+8,16)
                if lim<=0 or any(check(b,z,4,lim,min(H-2,p,q+1),r) for b in bb):continue
                for l in range(1,lim+1):
                    stats['l']+=1
                    w=z-l
                    if any(check(peel(b,4,l,min(4,H-l,2+p-l,3+q-l),w),w,5,min(w,l),min(H-2,p,q+1,l+2),r) for b in bb):continue
                    if not possible(r,y,d,H,p,q,l):continue
                    for D in range(d,H+1):
                        stats['d']+=1
                        assert not possible(r,y,D,D,p,q,l),(r,y,D,p,q,l)
    print(r,stats,flush=True)
if __name__=='__main__':
    for r in [18]+list(range(9,18)):run(r)
