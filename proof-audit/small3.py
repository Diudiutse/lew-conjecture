from math import comb as C
from functools import cache
from itertools import combinations
from graph3 import triangle
def starts(p):
    for a,b,N in ([(6,3,63),(5,3,5),(4,3,4),(5,2,3)] if p==5 else [(5,4,63),(5,2,3)]):
        for n in range(2,N+1):
            # raise the currently smallest coordinates by 1/6
            v=[6*a,6*b,18]
            # compute common water level, avoiding rounding
            j=max(i for i in range(6*(n+a+b+4)) if sum(max(0,i-z) for z in v)<=6*n)
            assert sum(max(0,j-z) for z in v)==6*n
            r,s=(sum(max(z,j)**h-z**h for z in v) for h in (2,3))
            for e in range(C(n,2)+1):
                W=36*(7*n+2*e)-r
                if W<=0:continue
                H=triangle(n,e,min(n,p))[1]
                V=s+216*(1-7*n-6*e-6*H)
                assert V>=0 and V**2>=(36+W)**3,(p,a,b,n,e)
@cache
def low(y,e):
    if y<2:return 0
    return max(triangle(y,e,2)[0],-((y*(2*e+8*(C(y,2)-e))-4*e*e)//(6*y)))
@cache
def parts(n,m):
    if n==0:return [()]
    if m==0:return []
    return [i*(m,)+t for i in range(n//m+1) for t in parts(n-i*m,m-1)]
def survive(y,l,e,d,b,G,slots):
    c=y-l
    f=max(0,e-C(l,2)-d-b)
    neg=max(0,f-slots,2*f-3*slots,low(y,e)-G)
    w=3*(y+4*c+2*e)-(y+6)**2
    v=(y+6)**3-9*(y+6*c+6*e+6*(G-neg+d-2*b))
    return w>0 and (v<0 or v*v<3*w**3)
def D(m,p,far=False):
    if p==5:return min(2*m,C(m,2))
    d=min(3*m,2*m+9,C(m,2))
    if far:d=min(d,{6:12,7:15,8:19}.get(m,2*m+5))
    return d
def bounds(ms,l,e,p):
    b=sum(i*m for i,m in enumerate(ms))
    g=sum(min(C(m,3),2*m if p==5 else 20+(2*m-6)//3) for m in ms)
    return b,min((p-2)*e//3,g+min(3*l,(p-2)*b)+(p-2)*C(l,2))
def screen(p):
    raw=total=0
    for y in range(1 if p==5 else 6,64):
        for e in range(C(y,2)+1):
            for c in range(max(0,((y+6)**2-3*y-6*e)//12+1),y+1):
                l=y-c
                h=C(l,2)
                d=min((p-3)*c,C(c,2),e)
                b=max(0,e-d-h-l*min(6,c))
                if b>C(c,2) or not survive(y,l,e,d,b,(p-2)*e//3,2*l):continue
                raw+=1
                assert y<=26
                for ms in parts(c,c):
                    total+=1
                    m=ms[0] if ms else 0
                    if m>=4 and y-m<=3:continue
                    d=min(e,sum(D(i,p) for i in ms))
                    cap,g=bounds(ms,l,e,p)
                    def ok(d,t):
                        b=max(0,e-d-h-l*sum(min(t,i) for i in ms[:2]))
                        return b<=cap and survive(y,l,e,d,b,g,l*min(2,len(ms)))
                    if not ok(d,3):continue
                    if p==5:
                        assert m>=4 and y-m<=min(5,m) and (not l or ms[1:2]<=(1,))
                        assert not ok(min(d,3+C(m-3,2)+sum(D(i,p) for i in ms[1:])),3)
                        if ok(d,2):assert (y,l,e,ms)==(10,0,25,(5,5))
                    else:yield y,l,e,ms
    print(p,raw,total)
if __name__=='__main__':
    for p in (5,6):
        starts(p)
        records=list(screen(p))
        print(len(records))
def split(y,l,e,ms):
    n=y-6
    for k in (0,1,2,6):
        near=k==6
        ll=l-6+k
        if ll<0:continue
        for ids in combinations(range(len(ms)),1 if near else k):
            ns=[m-(6 if near else 1)*(i in ids) for i,m in enumerate(ms)]
            if any(i<0 for i in ns):continue
            a=sum(ns[i] for i in ids)
            u=(1+near)*a
            ns.sort(reverse=True)
            dz=sum(D(m,6,not near) for m in ns)
            d=sum(D(m,6,not near) for m in ms)
            rem=C(ll,2)+ll*sum(min(3,i) for i in ns[:2])
            b=max(0,e-d-C(l,2)-l*sum(min(3,i) for i in ms[:2]))
            for x in range(2*n+1):
                E=e-15-x
                if E<0 or E>C(n,2):continue
                bmax,H=bounds(ns,ll,E,6)
                bz=max(0,E-dz-rem)
                if bz>bmax:continue
                bb=max(b,bz+(0 if near else C(k,2)))
                if near:
                    if x>u+2*l+sum(min(6,m) for i,m in enumerate(ms) if i not in ids):continue
                    bb=max(bb,x-u-2*l)
                dd=min(d,15*near+min(x,u)+min(E,dz))
                L=low(n,E)
                r=C(n,2)-E
                H=min(H,C(n,3)-r*(n-2)+C(r,2))
                cap=E if not near else min(E,C(a,2)+min(2*l,4*(sum(ns)-a))+C(ll,2))
                # enumerate exact internal positive counts
                best=E-L
                for j in range(1,H+1):
                    s=cap
                    if n in (5,6,7) and all(E>C(i,2)+2*(n-i)+C(n-i,2) for i in range(3,n)):
                        if n>6 or r or (ll and max(ns,default=0)>=2) or (not near and max(ns,default=0)>=6):continue
                        if n==6 or (not near and max(ns,default=0)==5):s=0
                    best=max(best,j-max(0,L-j)+min(s,4*E-3*j))
                tau=20+best-max(0,x-n)
                s=y+6
                z=max(2*s,6*(6+near))
                v=[z,(6*s-z)//2,(6*s-z)//2]
                W=36*(5*y-4*l+2*e)-sum(i*i for i in v)-324*near
                B=sum(i**3 for i in v)-216*(7*y-6*l+6*e+6*(tau+dd-2*bb))-432*near
                if W>0 and (B<0 or B*B<(W+36*near)**3):yield (k,y,l,e,ms,E)
if __name__=='__main__':
    left=[t for z in records for t in split(*z)]
    print(len(left),left[:5])
    assert all((k,y,l,ms,E)==(6,12,0,(6,6),15) for k,y,l,e,ms,E in left)
