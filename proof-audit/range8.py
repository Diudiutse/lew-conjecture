from range76 import *
from range6 import shifted
from layer7 import prove
def inputs():
    for k,t,l in zip(range(6,15),(9,11,14,17,20,23,26,30,33),(9,11,14,17,20,23,26,29,33)):
        assert gap(k,8,t-1)>=0 and gap(k,9,l-1)>=0
    prove(7,8,11,31)
    prove(9,8,17,50)
    for a in range(22,60):
        loss=3 if a<26 else 5
        for b in range(7,a+20):
            assert cap2(6,8,a,b,7)<=(a+b-loss)*Q
        h=up(7,a,a-7)
        z=(h+isqrt(h*h+4*(a+7)*Q*Q)+2)//2
        b=a+20
        assert z+F(2*a*Q,b*(2*b-a-3))<=(a-loss)*Q
@cache
def profile(k,a,b,D):
    if not D:return smallx(k,a,b)
    n=a+b
    h=max(inv(n,b),n*W//2)
    if D<0:
        assert k==7
        x=(h,n*W-h,3*W,3*W,W,0,0)
        assert tuple(sorted(x,reverse=True))==x and min(x)>=0
        return [(x,n*W)]
    points=set(range(1,k))
    for j in range(3,k):
        q=F(C(j,2)+D,j-2)
        if j-1<=q<=j:points.add(q)
    X=[]
    for q in points:
        g=max(i*q-C(i,2) for i in range(1,k+1))
        v=[0,h,W*(n+min(-D,2*q-g))]+[W*(n+i*q-g) for i in range(3,k+1)]
        x=tuple(l-j for j,l in zip(v,v[1:]))
        assert min(x)>=0 and x[0]<=n*W and x==tuple(sorted(x,reverse=True)),(k,a,b,D,q,x)
        X.append((tuple(ceil(i) for i in x),n*W))
    return X
def outercap(k,r,b,t):
    h=ceil(F(inv(t,b)*Q,W))*(W//Q)
    assert h>=(k-1)*W and (b-2)**2+8*(t-1)>=4*k*k and t>=C(k,2) and b<t
    return profiles(k,t,1,h)
def redpair(k,r,X,y,N):
    for u,v,q,s in y:
        for x,z in X:
            if sum(cost(i,j,r,N) for i,j in zip(x,(q,)*(k-2)+(v,u)))>2*(s+z+C(k,2)*W):return False
    return True
def run(k):
    T,U,B,C0,A={6:(9,250,115,30,22),7:(11,300,120,80,31),8:(14,200,100,52,37)}[k]
    for b in range(k+1,B):
        assert compare(k,8,profile(k,26 if k==6 else A,b,5 if k==8 else 0),U,outercap(k,8,b,U),0,True)
    if k==6:
        for a in range(26,B+1):
            assert redpair(k,8,profile(k,a,B,3),red(k,U,U-max(C0,B-2-a)),0)
    else:
        for D in ((5,-1) if k==7 else (5,)):
            assert redpair(k,8,profile(k,A,B,D),red(k,U,U-C0),0)
    for c in range(C0):
        a,b=U-2*c-2,U-c
        z=min(U-2*c,(a-c+1)//2)
        assert a>=60 and z>=15
        if k==8:assert a>=90 and z>=20
        assert compare(k,8,profile(k,a,b,14 if k==8 else 9),U,exterior(k,8,U,b,True),0,True)
    stats=Counter()
    for t in range(T,U):
        for d in range(1,t+1):
            c=t-d
            N=t+8+min(c,t//T-1)
            a,b=max(26 if k==6 and t>=16 else A,d-c-2),max(k+1,d)
            Y=exterior(k,8,t,d)
            z=min(d-c,(a-c+1)//2)
            if k==8 and d>=8:z=max(z,min(d,25-c,a-7))
            def ok(D):return compare(k,8,profile(k,a,b,D),t,Y,N)
            if k==6:
                Ds=[0,3]+([5] if a>=26 else [])
            elif k==7:
                if a>=60 and z>=15:Ds=[9]
                else:
                    assert ok(-1)
                    Ds=[5]
            else:Ds=[5]+([9] if b>=47 and z>=15 else [])
            for D in Ds:
                result=ok(D)
                if result:
                    stats[D,result]+=1
                    break
            else:raise AssertionError((k,t,d))
    print(k,stats,flush=True)
if __name__=='__main__':
    inputs()
    for k in range(6,9):run(k)
