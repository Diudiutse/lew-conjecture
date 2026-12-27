from fractions import Fraction as F
from functools import cache
from itertools import product
from giants import split
@cache
def parts(h,n,m):
    if n==0:return [()] if not h else []
    return [(i,*a) for i in range(1,min(m,h-n+1)+1) for a in parts(h-i,n-1,i)]
@cache
def blocks(A):
    if not A:return {()}
    ret=set()
    for b in blocks(A[1:]):
        ret.add(tuple(sorted(b+((A[0],),))))
        for i,g in enumerate(b):
            ret.add(tuple(sorted(b[:i]+b[i+1:]+((A[0],*g),))))
    return ret
def weight(j):return max(F(j+1,2),F(2*j,3))
def pairs(v):return (sum(v)**2-sum(x*x for x in v))//2
@cache
def group(g):
    w=[weight(x) for x in g]
    c=max(F(sum(g),2),max(w))
    B=F(0)
    for v in product(*(range(i+1) for i in g)):
        over=sum(min(a,b) for a,b in zip(v,w))-c
        if over>0:B=max(B,over/pairs(v))
    return c,B*pairs(g)
@cache
def profiles(h,a,m):
    ret=[]
    for A in parts(h,h-a,m):
        if A[0]!=m:continue
        for gs in blocks(A):
            c=sum(group(g)[0] for g in gs)
            err=sum(group(g)[1] for g in gs)
            save=2*sum(group(g)[0]*sum(g) for g in gs)
            assert 2*c>=h
            ret.append((max(map(sum,gs)),c,err,save))
    return ret
@cache
def dual():
    split(19,2,125,24,1,True)
    return 126
@cache
def adjust(k,h,a,m,d,Y,b,p,R):
    u=1+(k-1)**2//2
    base=u-2*(h-1)
    G=0
    if a==0 and h>=2 and Y<2*base-9:
        G=max(G,2*p*Y-(R-2))
    if a<2:return G
    if h<=11:
        gs=profiles(h,a,m)
        if gs:G=max(G,min(((p*h*Y-(R-2)*err+save)/c-2*h for size,c,err,save in gs if size>=b),default=0))
    if h==2*a and m==2:
        j=max(2,b+b%2)
        G=max(G,F(4,3)*p*Y-2*h+F(2*(j*j+2*(h-j)),h))
    if m>=3 and a==m-1 and h>m:
        U=u if h==m+1 else base
        if 9*m<(m-1)*U and (p*h-h+1)*Y>9*m-(m-1)*U:
            G=max(G,p*h*Y/(weight(m)+h-m))
            if h<=11:
                c,err=group((m,)+(1,)*(h-m))
                G=max(G,(p*h*Y-(R-2)*err)/c)
    if k==19 and m>=4 and h==m+2 and a==m and d>=24:
        w=F(m,3);q=F(3,2)
        assert m*q/(2*w+q)+2*w/(w+2*q)*F(d-a,d-1)<=F(4*m,h)
        G=max(G,min(p*h*Y/(2*w+q),(p*h*Y-w*(Y-dual())-9*m+2*(w*m+3))/(w+q)-2*h))
    return G
if __name__=='__main__':
    for h,n in enumerate([1,3,6,14,27,58,111,223,424,817,1527],1):
        assert sum(len(blocks(A)) for j in range(1,h+1) for A in parts(h,j,h))==n
        print(h,n)
    dual()
