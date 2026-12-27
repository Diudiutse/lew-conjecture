from direct import losses
from ridge import *
def split(k,j,w,degree,res,fan=False):
    for i in range(k):
        a=k-i-1-res;b=j-1-degree;c=-j*b+C(i+1,2)-C(j,2)
        if fan:
            assert degree-j+1>2*res
            b+=2*res;c-=j*res
        assert min(a*x+b*min(j,x)+c for x in [i,i+1])>0
        q=8*j*w
        A=a*a+F(q,k-j);B=a*b-F(q,k-j);D=a*c-F(q,2)
        E=b*c;H=b*b+F(q,j)+F(q,k-j)
        def check(x,z):
            if i<=x<=i+1 and 0<=z<=j:
                assert (a*x+b*z+c)**2>=q*(x-F(z*z,j)-F((x-z)**2,k-j)),(k,j,w,i,x,z)
        det=A*H-B*B
        assert A>0 and det>0
        check((B*E-D*H)/det,(B*D-A*E)/det)
        for x in (i,i+1):
            check(x,-(B*x+E)/H)
            for z in (0,j):check(x,z)
        for z in (0,j):check(-(B*z+D)/A,z)

def pair(k,r,h,p):
    n=2*h+r
    for j in range(k):
        z=F(9,2) if (k,r)==(19,28) else 5
        a=F(2*z-2,2*z+j)
        assert a+F(1,p)<=1
        if k==20 and r>=33 and j==19:
            a,b=F(10,31),F(5,26)
            assert h==81 and (a+b)/2+(a-b)*(1+F(1,p))+F(1,p)<1
            assert 2*n-25-F(25,4)-a*(h+2*r-150)-b*(h-F(315,4))<361
        else:assert 2*n+k-1-2*(z-1)**2-a*(n+r-2*z*(z+j))<=k*(k-1)
        H=j+2
        assert 2*(H*(p-j)-1-F(2*n,k))>=H**2
def angle(k,r,X,Y):
    T=k-1;L=T+r
    assert k<2*L and L>1
    @cache
    def f(x,y):
        a=k*W-x;b=T*W-y
        u=max(a,b)
        if min(a,b)>0 and a*b>L*W*W:return 2*T*W-2*u*(a*b-L*W*W)//(u*u-u*W+L*W*W)
        return cost(x,y,r,0)
    vals=[]
    for w,x,s in X:
        for p,y,t in Y:
            m=k-len(x)-len(y)
            assert m>=0
            vals.append(2*(C(k,2)*W+s+t)-m*f(w,p)-sum(f(a,p) for a in x)-sum(f(w,b) for b in y))
    assert min(vals)>=0,(k,r,min(vals))
    return len(vals),min(vals)
def spectrum(m,d):
    return [d-(1+isqrt((i*(m-1)-1)//(m-i)) if i else 0) for i in range(m)]
def run(k,left,r,A,v2,v3):
    s=lambda i:k*i//50
    u=1+(k-1)**2//2
    v=[A-1,v2,v3]
    B,J,w2,w3={18:(32,[62,32,3],116,76),19:(36,[70,36,3],132,89),20:(40,[79,41,4],149,103),21:(42,[87,47,8],167,118)}[k]
    if k==21 or k==19 and r==28:J=[a+1 for a in J]
    if k==20 and r>=33:B,J=35,[79,46,14]
    ex={(20,34):(32,155,126),(19,30):(31,139,111),(18,26):(30,124,97)}
    degree,w2,w3=ex.get((k,r),(2*k,w2,w3))
    V=v[1:]
    l=0
    for j,Wj in [(3,w3),(2,w2),(1,u)]:
        if j>1:split(k,j,Wj-1,degree,1 if j==2 else 3,True)
        def budget(d):return max(v[q-1]+C(q-1,2)-C(q-j,2)+(q-j)*d for q in range(j,4))
        a=Wj//(Wj-budget(2*j))
        l+=a+1
        assert a>0 and l*budget(degree-1)<(l-1)*Wj and (a+1)*budget(2*j)<a*Wj
        h=max(J[i]-1+(i+1-j)*(B-1) for i in range(j-1,3))
        if j==1 and k<=28:pair(k,r,h,B)
        elif j>1:split(k,j,r+2*h,B,2*(j-1))
        else:assert r+2*h<Wj
    e=l-1
    def link(b):
        return profile(k,b+A,b,*losses(b+A,A,v2,v3))
    X=link(k+1)
    assert B>=k and B-4>J[2] and J[0]-B+2<=J[1] and J[1]-B+3<=J[2]
    late=True
    d0=s(74 if late else 80)
    assert k<=d0<min(s(96),B)<=B and u>r+2*(d0-4)
    t0=t=s(84 if k==41 else 85)
    N=check(k,r,t)
    ans=[]
    for b in ([85] if k==41 else [])+[87,90,93,97,102,106,110,125,145,165,190,235]:
        c=min(d0-4,t-(d0 if t<s(145) else min(s(96),B)))
        assert c>0
        ans.append(compare(k,r,X,outside(k,t,c),N(s(b))))
        t=s(b)
    for b in [265,280,*range(290,361,10),380,420,500,610]:
        l=t-B-isqrt((B-3)**2+8*(t-1))
        Y=profile(k,t,B-1,l) if l>0 else outside(k,t,t-B+1)
        ans.append(compare(k,r,X,Y,N(s(b))))
        t=s(b)
    T=B+J[0]
    assert all(t>=x+i*B for i,x in enumerate(J,1))
    def P(t,c):
        return profile(k,t,t-c,losses(t,J[0],J[1])[0])
    ans.append(compare(k,r,X,P(T,J[0]),N(210)))
    for t,b,p in [(210,300,110),(300,350,170),(350,430,145),(430,600,180),(600,800,260),(800,1200,280),(1200,1900,500),(1900,2500,850),(2500,4000,1100),(4000,0,1800)]:
        E=losses(t,J[0],J[1])[0]
        for x,Y in [(X,profile(k,t,p,max(E,t-F(2*inv(t,p),W)))),(link(p),P(t,J[0]))]:
            ans.append(compare(k,r,x,Y,N(b)) if b else angle(k,r,x,Y))
    n=left-e
    m=(3*n+4)//5
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,min(s(96),B)),*[(z,B) for z in [260,350,360,375,400,450,500,550,650,750,850,950,1100,1300,1600,2200,4000,8000,20000,0]]]:
        if t>=s(375):
            d=min((t-v)//i for i,v in enumerate(J,1))
            assert d>=B
        h=m if t<s(235) else min(n,k-2)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),spectrum(h,d-2)))
        t=s(b)
    for q in (2,3):
        t=s(235)
        for b in [120,160,250,500,1000,0]:
            ans.append(compressed(k,r,outside(k,t,B-2 if q==2 else 2*B-5),N(b),spectrum(m+1-q,B-2)))
            t=b
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
rows=[(21,36,175,132,98),(20,32,149,114,84),(19,28,130,97,68),(19,29,131,98,70),(18,25,115,77,59),(20,33,156,111,84),(20,34,156,123,99),(19,30,140,110,86),(18,26,119,92,75)]
if __name__=='__main__':
    for k,r,*v in rows:run(k,r,r,*v)
