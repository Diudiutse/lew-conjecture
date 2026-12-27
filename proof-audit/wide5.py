from angles import choices,outside,pays
from deficit import edge
from fine5 import extra,initial
@__import__('functools').cache
def edges(n,r,l):
    return min(n*(r+1)*max(0,l-1)//2,edge(n,max(l,r+2)))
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
def fresh(g,b,h,l,cap,V,f,ex,dim):
    exceptions=2*(b+ex)
    K=6*(min(bonus(h,b,g),b*(h*h-f))+(ex*(2*min(b,l-1)+ex-1)+2*exceptions if g else 0))
    if b<=1 or l<2:return K+6*(J(g,V-exceptions) if g else 0)
    j=min(max(h,2),cap)
    m=min(l-2,b-2,cap-j)
    N=C(b,2)
    def score(c):
        H=2*b*m*c
        r=N-c
        L=max(H,6*b*(C(b,3)-r*(b-2)),4*c*c-2*b*c-8*b*r,8*c*c-2*b*b*c)
        return 6*b*((j+1)*c+(J(g,V-c-exceptions) if g else 0))+2*H-L
    lo,hi=max(0,V-(dim+1)*g-exceptions),edges(b,dim,l)
    if lo>hi:return -10**9
    while hi-lo>5:
        a=(2*lo+hi)//3
        d=(lo+2*hi)//3
        if score(a)<=score(d):lo=a
        else:hi=d
    return K+max(map(score,range(lo,hi+1)))//b
@lru_cache(400000)
def check(B,n,h,l,cap,r,order=None,link=1):
    o=order or 0
    g=max(0,r+2-2*h+o)
    f=0 if order is None else C(h,2)-C(o+1,2)
    ex=h-max(link,(h+(h-o)-1)//(h-o))
    if n<g:return True
    assert ex>=0
    a,b,c=B
    common=r-h+1 if order==h-1 or h==1 else 0
    if common>=1 and n<8:return True
    loss=2*h*max(0,n-common*(n-8)//(common-1)) if common>=2 else 0
    def fail(w,I):
        v=b-I*R**3
        if v*(r+c)>=w*R*(r*(r+c)+c*c) and r<18:return True
        v+=(c*R)**3
        return v>=0 and v*v>=(w+(c*R)**2)**3
    def search(x,y):
        W=R**2*((1+4*h)*n+2*(y-loss))-a
        if W<=0:return True
        S=tri(n,h,l,x,y)
        if S is None or fail(W,n+6*(min(bonus(h,n,0),n*(h*h-f))+y+S)):return True
        def cut(lo,hi):
            w=W-2*R**2*max(0,2*h*g-hi-loss)
            if w<=0 or fail(w,n+fresh(g,n-g,h,l,cap,x+lo,f,ex,r)):return True
            if hi-lo<=y-x:return False
            k=(lo+2*hi)//3
            return cut(k+1,hi) and cut(lo,k)
        if cut(0,2*h*g):return True
        if x==y:return False
        k=(2*x+y)//3
        return search(k+1,y) and search(x,k)
    return search(0,edges(n,r,l))
@cache
def mix(h,o,k,v,t,u,small):
    return max(s*v+(h-s)*(1+s)*min(2,v)+(0 if small else min(C(o+1,2),C(s,2))*v)+C(h-s,2)*min(4,2*v)+C(min(u,s),2)*v for s in range(k-o,t+1))
def reach(B,h,o,k,v,u,left,t):
    small=h==2 and left<21
    u=min(u,t,1 if small and o==1 else 5)
    a,b,c=peel(B,h,v,u,left)
    return a+2*R**2*(h-t)*max(0,v-4),b+6*R**3*max(0,bonus(h,v,left)-mix(h,o,k,v,t,u,small)),c
def possible(r,y,d,H,p,q,l):
    z=y-p-q
    sizes=[0,0,p,q,l,min(l,z-l)]
    def rec(h,n,o,blocks,hist,link):
        v=sizes[h]
        if h==5 and hist[0]==2 and o==4 and y-p-l<8:return False
        if h==3 and not near and d==H and o and all(outside(r,y,b,d,p) and (o==2 or outside(r,y,d,b,p)) for b in bs):return False
        if n<r+2-2*h+o:return False
        if 2*o<h and min([a,d,p,q,l][:2*o+1])>n+2*(h-1):return False
        if a>n+sum(max(x,2) for x in [H,p,q,l][:o])+2*(h-1-o):return False
        c=p if near else d
        if h==3 and o==1:
            if c>n+3:return False
            if c>n+2:link=3
        if h<5:
            B=concentrated(h,n,a,d,p,q)
            if h==2:
                if near:B=(B[0]+9*R**2,B[1]+21*R**3,1)
                else:blocks=blocks+[initial(y,a,d,False)]
            blocks=blocks+[B]
        cap=min([H-2,p,q+1,l+2][:h-1])
        if any(check(B,n,h,v,cap,r,o,link) for B in blocks):return False
        if h==5:return True
        for k in range(o,h+1):
            t=k if k>o else 0
            if h==3 and o==1 and c>z+5:
                if k==1:continue
                if k==2:t=1
            if h==4 and hist==(1,2) and c>z+5 and k==3:t=2
            u=min(t,H-v,2+p-v,3+q-v if h==4 else h)
            if h==2 and not near and k==1 and p+1==d==H==n-v+3:u=0
            after=[reach(B,h,o,k,v,u,n-v,t) for B in blocks]
            if rec(h+1,n-v,k,after,hist+(k,),link+int(link==h and k>o)):return True
        return False
    for near in [0,1]:
        a=max(d,10,41-y-H,(42-y)//2)
        if near:
            if y<21 or d>degree(y) or not first(y,d,2*d+y-1):continue
        elif a>y+2 or three(a,d,p,y-p):continue
        if d<H:
            if rec(2,y,near,[],(),1):return True
            continue
        for e in range(near+1):
            a=max(d,10,41-y-d+e)
            if extra(near,y,a,d,p,q,z,l,e):continue
            bs=choices(r,y,d,e,p,q,l,near)
            if not bs:continue
            a=bs[0]
            if extra(near,y,a,d,p,q,z,l,e):continue
            B=concentrated(1,y+d-e,a)
            if check(B,y+d-e,1,d,d-1,r):continue
            if rec(2,y,near,[reach(B,1,0,near,d-e,e,y,near)],(),1):return True
    return False

def run(r):
    stats=Counter()
    for y in range(max(13,r-2),106):
        H=(116-y)//2
        for p in range(max(1,(y-43)//2),min(y-max(r-4,2),H)+1):
            n=y-p
            d=max(2,p,21-y)
            if d>H:continue
            a=max(10,d,41-y-H,(42-y)//2)
            stats['p']+=1
            B=concentrated(2,y,a,d)
            if check(B,y,2,p,H-2,r):continue
            blocks=[peel(B,2,p,min(2,H-p),n),concentrated(3,n,a,d,p)]
            for q in range(max(1,n-44),min(p,n-max(1,r-6))+1):
                stats['q']+=1
                z=n-q
                if any(check(b,n,3,q,min(H-2,p),r) for b in blocks):continue
                bb=[peel(b,3,q,min(3,H-q,2+p-q),z) for b in blocks]+[concentrated(4,z,a,d,p,q)]
                lim=min(q,z-max(0,r-8),16)
                if lim<=0 or any(check(b,z,4,lim,min(H-2,p,q+1),r) for b in bb):continue
                for l in range(1,lim+1):
                    stats['l']+=1
                    w=z-l
                    if any(check(peel(b,4,l,min(4,H-l,2+p-l,3+q-l),w),w,5,min(w,l),min(H-2,p,q+1,l+2),r) for b in bb):continue
                    if four(a,d,p,q,z,l) or not possible(r,y,d,H,p,q,l):continue
                    for D in range(d,H+1):
                        stats['d']+=1
                        assert not possible(r,y,D,D,p,q,l),(r,y,D,p,q,l)
    print(r,stats,flush=True)
if __name__=='__main__':
    import sys
    run(int(sys.argv[1]))
    print(pays.cache_info())
