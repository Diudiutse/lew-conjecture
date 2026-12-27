from ranges import *
from omit import gap
def combined(k,r,a,b,t,ys,N):
    for u,v,q,z in red(k,a+b,b):
        x=(u,v)+(q,)*(k-2)
        for y in ys:
            assert len(y)==k
            assert sum(cost(i,j,r,N) for i,j in zip(x,y[::-1]))<=2*(z+(t+C(k,2))*W),(k,r,a,b,t,x,y)
def tail(k,r,A,b,t):
    h=ceil(F(inv(t,b)*Q,W))*(W//Q)
    assert b<t and h>=(k-1)*W and (b-2)**2+8*(t-1)>=4*k*k and t>=C(k,2)
    combined(k,r,A,b,t,profiles(k,t,1,h),0)
def visit(k,r,lo,hi,stats,star,callback):
    a,b,t=lo
    i,j,l=hi
    if b>=i+l:return
    c=max(star(t),t-j,min(t-i,b-i-2))
    if coarse(k,r,a,b,t,c,r+2*l-1):return
    if hi==lo:
        stats['triple']+=1
        for d in range(1,t-c+1):callback(k,r,a+b,b,t,d,stats)
        return
    m=max(range(3),key=lambda x:hi[x]-lo[x])
    mid=(hi[m]+lo[m])//2
    visit(k,r,lo,hi[:m]+(mid,)+hi[m+1:],stats,star,callback)
    visit(k,r,lo[:m]+(mid+1,)+lo[m+1:],hi,stats,star,callback)
def check(k,T):
    r=4
    A=11 if k==6 else near(k,r)
    assert gap(k,r,T-1)>=0
    for t in range(20,101):
        for c in range(5):
            d=t-c
            a=max(A,t-2*c-2)
            b=max(k+1,d)
            if t==100:
                y=(d*W+ceil(F(2*c*W,t-2*c)),(c+1)*W if c else 0,c*W)+(0,)*(k-3)
                combined(k,r,a,b,t,[y],0)
            else:combined(k,r,a,b,t,full(k,r,t,d),r+t+c)
    for b in range(k+1,65):tail(k,r,A,b,100)
    for a in range(A,66):assert coarse(k,r,a,65,100,max(5,63-a))
    star=lambda t:5 if t>=20 else 0
    for t in range(T,100):assert coarse(k,r,65,k+1,t,star(t),r+2*t-1)
    stats=Counter()
    visit(k,r,(A,k+1,T),(64,162,99),stats,star,exact)
    print(k,stats,flush=True)
if __name__=='__main__':
    for k,T in enumerate((10,12,15,18,19),6):check(k,T)
