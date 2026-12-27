from joint import *
from collections import Counter
def root(n):return F(rt(n),U)
def one(a,t):
    return F(t,a*(a-1-root(2*t))) if a>1+root(2*t) else 2
@cache
def singles(y,a,s,w):
    E=F(1,4)-one(a,s-1+y)
    if E<0:return 0
    for c in range(y+1):
        v=4*y-21-c
        L=(root(225+64*v)-7)/8
        r=225+64*(v-(c+42)/(L+1))
        L=min(w+5,(F(isqrt(int(r*U*U))+1,U)-7)/8)
        if (s*E+1)*s*(s+E-L)<s*(s+c)-1:return c
    return None
@cache
def farfee(k,p,n,w):
    if p<2:return 2
    high=0
    for i in (range(3) if k==3 else [0]):
        s=p+i
        h=2 if k==2 or i==2 else 3
        v=i*s+2*(2-i) if k==3 else 2
        b=2*C(6-k,2)-19+2*i
        for c in range(n+1):
            l=min(4*(w+5)*U,(2*h+b)*U+rt((2*h-b)**2+16*(2*k*n-c)))
            g=s*4*U-l
            if s*g<=4*U*i:return 2
            high=max(high,F((v+c)*4*U-i*g,s*g-4*U*i))
    return high
def initial(y,a,d,near):
    b=power(2,y,a,d,0,0)
    if near:return b[0]+9*R**2,b[1]+21*R**3,1
    if d<7:return b
    f=[a,d-1,0,0,0]
    for k in range(3):
        t=F(sum(f[k:])+y)+F(49,5)
        if t<=(5-k)*f[k]:continue
        X=f[:k]+[t/(5-k)]*(5-k)
        val=[(sum(v**j-u**j for v,u in zip(X,f))-2**j)*R**j for j in (2,3)]
        return val[0],val[1],2
def chain(B,d,p,q,z,l,loss):
    n=q+z
    w=z-l
    for h,v,u,r in [(2,p,min(2,d-p),n),(3,q,min(3,d-q,2+p-q),z),(4,l,min(4,d-l,2+p-l,3+q-l),w),(5,0,0,w)]:
        x,y,c=B
        if ruled((x+2*R**2*max(0,loss),y,c),v+r,h,v if v else min(l,w)):return True
        if v:
            loss-=(h-u)*(2*v-max(v,min(2*v,4)))
            B=peel(B,h,v,u,r)
    return False
def extra(near,y,a,d,p,q,z,l,e):
    w=z-l
    t=d+y-e
    if a>=t:return 'size'
    loss=0
    if near:
        c=singles(y,a,d+1-e,w)
        if c is None:return 'single'
        loss=21+c
    elif one(a,t)+farfee(2,d,y,w)+farfee(3,p,y-p,w)<=F(1,2):return 'triple'
    if chain(initial(y,a,d,near),d,p,q,z,l,loss):return 'chain'
def verify(special):
    count=Counter()
    for y in range(38 if special else 21,81 if special else 161):
        low=max(1,59-y,114-2*y if special else 1)
        H=y+2 if special else max([0]+[d for d in range(low,degree(y)+1) if first(y,d,116)])
        for p in range(max(1,y-48 if special else 1),min(H,y-2,32 if special else 50)+1):
            d=max(low,p)
            if d>H:continue
            a=max(10,d,116-H-y,(117-y)//2)
            n=y-p
            if special and three(a,d,p,n):continue
            for q in range(1,min(n-1,p)+1):
                z=n-q
                cap=min(16,z,q)
                if not cap:continue
                triple=power(3,n,a,d,p,q)
                if ruled(triple,n,3,q) or ruled(power(2,y,a,d,p,q),y,2,p):continue
                if ruled(power(4,z,a,d,p,q),z,4,cap):continue
                third=peel(triple,3,q,min(3,H-q,2+p-q),z)
                if ruled(third,z,4,cap):continue
                for l in range(1,cap+1):
                    if chain(power(2,y,a,d,p,q),H,p,q,z,l,0):continue
                    if any(ruled(peel(B,4,l,min(4,H-l,3+q-l,2+p-l),z-l),z-l,5,min(l,z-l)) for B in (third,power(4,z,a,d,p,q))):continue
                    if four(a,d,p,q,z,l):continue
                    count['enter']+=1
                    for near,e in [(False,0),(True,0),(True,1)]:
                        if special != (not near and p<=32 and n<=48):continue
                        for D in range(d,H+1):
                            test=extra(near,y,max(a,D,116+e-y-D),D,p,q,z,l,e)
                            assert test,(special,y,a,D,p,q,z,l,e,near)
                            count[test]+=1
    print(special,count,flush=True)
if __name__=='__main__':
    verify(True)
    verify(False)
