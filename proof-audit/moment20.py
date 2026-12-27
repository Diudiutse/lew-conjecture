import math
from range117 import *
unit=W
def moment20(k,t,c):
    W=math.lcm(*range(1,k+1))*unit
    if not c:return [(t*unit,)+(0,)*(k-1)]
    d=t-c
    assert t>2*c
    h=min(t*Q,d*Q+ceil(F(2*c*Q,d-c)))
    B=d*Q+(c*Q+isqrt(c*c*(c+8)*Q*Q)+2)//2
    l=min(k,c+1)
    bounds=[h]
    for u in range(1,l):
        v=u*((u+c)*(c+4)-c)
        y=ceil(F(c*u*Q+isqrt(c*c*v*Q*Q)+1,u+c))
        if c>=6:
            h2=ceil(F(c*u*Q+isqrt(u*c*((u+c)*(c*c+2*c+10)-c*c)*Q*Q)+1,u+c))
            h3=max(c,2*min(u,c-1))*Q+isqrt(2*c*u*Q*Q)+1
            y=min(y,max(h2,h3))
        bounds.append(min(h+y,B,(u+1)*h))
    bounds=[z*(W//Q) for z in bounds]
    a=[(t+C(i,2))*W for i in range(1,l+1)]
    cap=min([bounds[0]]+[v//i for i,v in enumerate(a,1)]+[(v-d*W)//i for i,v in enumerate(a[1:],1)])
    knots={0,cap,*range(W,l*W,W)}
    for i,v in enumerate(a,1):
        for j,z in enumerate(bounds,1):
            if i!=j:
                assert (v-z)%(i-j)==0
                knots.add((v-z)//(i-j))
    out=set()
    for q in knots:
        if not 0<=q<=cap:continue
        g=min(v-i*q for i,v in enumerate(a,1))
        v=[0]+[min(b,i*q+g) for i,b in enumerate(bounds,1)]
        x=tuple(j-i for i,j in zip(v,v[1:]))+(0,)*(k-l)
        assert tuple(sorted(x,reverse=True))==x and x[-1]>=0
        out.add(tuple((u*unit+W-1)//W for u in x))
    return out
