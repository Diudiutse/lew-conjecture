from range17 import level,W,inv,red,F,C,isqrt,cost,ceil,gap
from link12 import variable
from functools import cache
def profile(k,n,b,*ds,dominant=False):
    e=F(n*W-inv(n,b),W)
    if dominant and n>=430 and 3*(n-b+2)<=n:e=max(e,n-b-F(1,10))
    losses=[F(n),e,*map(F,ds)]
    out=[]
    for j in range(2,k):
        L=C(j,2)
        ws=[F(j-1)]
        if j==k-1:ws.append(F(j))
        for i,d in enumerate(losses):
            if i!=j and j-1<(v:=(L+d)/(j-i))<j:ws.append(v)
        for v in ws:
            g=v*j-L
            n0=max(n,g)
            sums=[0]+[min(n0+i*v-g,n0-d) for i,d in enumerate(losses) if i]+[n0+len(losses)*v-g]
            x=sorted((b-a for a,b in zip(sums,sums[1:])),reverse=True)
            assert x[-1]>=v
            out.append((ceil(v*W),tuple(ceil(a*W) for a in x),int(n0*W)))
    return out
def outside(k,t,c):
    return [(p,(i,j),s) for i,j,p,s in red(k,t,t-c)]
def compare(k,r,X,Y,N=0,h=0,E=0):
    if h:
        assert E>=k-1 and h<=k-2
        X=[(i*W,(),(C(i+1,2)-k*i)*W) for i in range(1,k)]
    B=C(k,2)*W
    if N:assert max(max(y) for _,y,_ in Y)<=(N-r)*W
    value=None
    for w,x,s in X:
        j=max(0,w//W-1)
        @cache
        def f(a,b):return variable(r,a,b,N,j) if N else cost(a,b,r,0)
        for p,y,t in Y:
            m=k-len(x)-len(y)-h
            assert m>=0
            total=m*f(w,p)+sum(f(w,b) for b in y)+sum(f(a,p) for a in x)
            if h:total+=h*f(E*W,p)-2*((k-h)*w+h*E*W)
            q=2*(B+s+t)-total
            assert q>=0,(k,r,w,x,s,p,y,t,q)
            if value is None or q<value:value=q
    return len(X)*len(Y),value
def pars(k):
    if k<27:return [(21,10,92,23),(23,11,96,26),(25,11,101,29),(27,11,103,31),(28,12,110,30),(30,12,114,33)][k-21]
    for top,*a in [(32,116,45,500,141),(44,125,50,470,136),(69,135,58,460,134),(94,145,65,450,125),(134,155,75,438,121),(159,165,81,415,120),(239,175,85,415,119),(267,180,87,412,113)]:
        if k<=top:return [k*i//100 for i in a]
def verify(k):
    r,h,T,c=pars(k)
    m=max(k-6,21)-h-1
    t=2*k-5
    u=(k-1)**2//2+1
    assert max(21,k-6)<=r<2*k and m>=4 and h>=3
    assert T>2*c+2 and T-c>=k and r+2*c<u
    a=u-u//m
    z=min(level(k,m-1,t,r),u-2-(u-2)//(m-2),(2*u+2)//3)
    D=min(3*k//2,z-7)
    assert D>0 and a>=2*D+max(30,r+10)
    X=profile(k,a+k+1,k+1,D)
    return [k,r,compare(k,r,None,outside(k,T,0),0,h,T-c-h+1),compare(k,r,X,outside(k,t,0),r+T+(T+t-1)//t),compare(k,r,X,outside(k,T,c+1))]
if __name__=='__main__':
    for k in range(21,268):print(verify(k),flush=True)
