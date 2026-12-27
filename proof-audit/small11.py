from chain import *
def layer(k,h,t,y):
    assert y//(h-1)<t-k+2
    B=chain(k)
    for i in range(1+(k-1)**2//2,1+h*y//(h-1)):
        S=0
        for j in range(2,h):
            a=int(((j-1)**2*10**12)**(1/3))
            if a**3>(j-1)**2*10**12:a-=1
            assert a**3<=(j-1)**2*10**12
            S+=a
            cap=2*h*y if j==h-1 else (2*j+1)*y-(2*h-1-2*j)*(t-k+2)
            cap+=6*(j-1)-(2*j-1)*i
            assert F(4*S**3,10**12)>=max(0,cap)**2*(B-F(1,2*i))
@cache
def caps(k,A,B,P,R):
    x=inv(A+B,B)
    v=inv(A,P)
    z=(v+isqrt(v*v+4*(A+R)*W**2)+2)//2
    assert z<(A+1)*W and v<A*W and x<(A+B)*W
    top=[x+i*z-(A+B)*W for i in range(4)]
    pts=set(range(W,k*W,W))
    for j in range(2,k):
        for i,y in enumerate(top,1):
            if j==i:continue
            q=F(C(j,2)*W-y,j-i)
            if (j-1)*W<q<j*W:pts.add(q)
    out=[]
    n=(A+B)*W
    for q in pts:
        g=max(j*q-C(j,2)*W for j in range(1,k+1))
        sums=[0]+[n+min(i*q-g,top[i-1]) if i<=4 else n+i*q-g for i in range(1,k+1)]
        u=tuple(sorted((ceil(b-a) for a,b in zip(sums,sums[1:])),reverse=True))
        assert u[-1]>=0
        out.append((u,n))
    return out
if __name__=='__main__':
    rows=[(20,82),(25,93),(30,103),(40,117),(50,129),(70,147),(90,160)]
    for t,a in rows:layer(11,18,t,a-1)
    for r in [18,19]:
        total=0
        for t in range(20,121):
            a=max(y for w,y in rows if t>=w)
            N=0 if t==120 else r+t+t//20-1
            for d in range(1,min(40,t)+1) if t<65 else [0]:
                Y=exterior(11,r,t,d) if d else wide_cap(11,t,40)
                assert angle(11,r,caps(11,a,max(12,d),40,19),t,Y,N,r-2),(r,t,d)
            if N:total+=min(40,t)
        print(r,total)
