from range17 import *
from range148 import params
from low18 import costR
import json
tab={r:x for r,o,x in json.load(open('schur12.json'))}
@cache
def weight(j,l):
    w=0
    for i in range(1,j):
        a=int((i*i*10**12)**(1/3))
        while a**3>i*i*10**12:a-=1
        w+=a
    return min(isqrt(int(F(4*w**3,10**12)/(chain(12)-F(1,l*v))))+(2*j-1)*v-2*(l+1)*(j-1) for v in range({2:61,4:22,5:100}[l],401))
def lower(h,t,l):
    y=min(399,(h-1)*(t-10)-1)
    for j in range(2,h):
        a=weight(j,l)
        y=min(y,a//(2*h) if j==h-1 else (a+(2*h-2*j-1)*(t-10))//(2*j+1))
    assert h*y//(h-1)<=400
    return y+1
def pairZ(r,t):
    if r==28 and t in [35,36]:
        assert min(lower(26,t,4),lower(25,t,5))>=113 and level(12,25,t,r)>=101
        return 113
    vals=[]
    for d in range(1,17):
        h=r-d
        a=level(12,h,t,r)
        if d<=2:a=max(a,tab[r][-3]-t)
        else:
            v=(113 if d==3 else 122)*(h-1)+15*(h-2)*min(2,max(0,d-4))+8*(h-3)*min(2,max(0,d-6))
            a=max(a,(v+h-1)//h)
        vals.append(a)
    return min(vals)
@lru_cache(2000)
def caps(r,n,b,pair):
    a=n-b
    x=inv(n,b)-n*W
    assert x<0
    if pair:
        z=a-36
        assert z>=60
        v=inv(z,36)-2*W
        J=2*W+(v+isqrt(v*v+8*(z+r-1)*W*W)+2)//2
        D=(5-z)*W+ceil(F(4*(z-1)*W,38))+ceil(F((z+r-1)*W,36))
        top=[x]+[D+i*J for i in range(5)]
    else:
        assert a>=100
        v=inv(a,36)
        assert v<a*W
        J=(v+isqrt(v*v+4*(a+r-1)*W*W)+2)//2
        top=[x+i*J for i in range(5)]
    pts=set(range(W,12*W,W))
    for j in range(2,12):
        for i,y in enumerate(top,1):
            if j!=i:
                q=F(C(j,2)*W-y,j-i)
                if (j-1)*W<q<j*W:pts.add(q)
    out=[]
    for q in pts:
        g=max(j*q-C(j,2)*W for j in range(1,13))
        u=[0]+[n*W+(min(i*q-g,top[i-1]) if i<=len(top) else i*q-g) for i in range(1,13)]
        x=sorted(b-a for a,b in zip(u,u[1:]))
        assert x[0]==q
        out.append(tuple(map(ceil,x)))
    return out
@lru_cache(300000)
def variable(r,x,y,N,j):
    d=r-1+j
    p=min(d*W,4*N*W//9,((N+d-r-2)*W-y)//2)
    assert p>=0
    rad=4*(y+r*W)*(N*W-p)**2//(N*((N+r-1)*W+x-2*p))
    return x+y+isqrt((x-y)**2+rad)+1
def verify(r):
    O,L=[tab[i][0] for i in [r,r+1]]
    assert gap(12,r,O-1)>=0 and gap(12,r+1,L-1)>=0 and O>=L
    for t in range(O,151):
        for pair in range(2 if r<=33 else 1):
            A=36+pairZ(r,t) if pair else max(lower(r,t,2),tab[r][-1]-t if t<150 else 0)
            def test(d):
                N=0 if t==150 else r+t+min(t-d,t//L-1)
                b=37 if pair else max(13,d)
                Y=exterior(12,r,t,d) if d else wide_cap(12,t,36)
                y0=max(y[0] for y in Y)+r*W
                assert not N or y0<=N*W
                for x in caps(r,A+b,b,pair):
                    j=max(0,x[0]//W-1)
                    i=params(N,y0,r-14+j) if N and r<=28 else 0
                    for y in Y:
                        s=sum(variable(r,u,v,N,j) if r>=29 and N else costR(r,u,v,N,i) for u,v in zip(x,y))
                        if s>2*(A+b+t+66)*W:return False
                return True
            if t>=73 and test(0):continue
            assert t<150
            for d in range(1,min(t,36)+1):assert test(d),(r,t,d,A,pair)
    print(r,O,L,flush=True)
if __name__=='__main__':
    for r in range(21,37):verify(r)
