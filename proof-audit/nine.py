from plus import U,Z,losses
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
        H=j+2
        assert 2*(H*(p-j)-1-F(2*n,k))>=H**2
        if j<k-2-(k==17):
            a=F(8,10+j)
            assert a+F(1,p)<=1 and 2*n-32-a*(n+r-10*(5+j))<(k-1)**2
            continue
        x,y=(F(11,2),F(7,2)) if k==19 else (F(5),F(3))
        a=2*(x-1)/(2*x+j);b=2*(y-1)/(2*y+j);d=-F(1,j+1)
        assert 1>a>b>0 and (a+b)/2+(a-b)*(1+F(1,p))+(1+d)/p<1
        assert 2*n-(x-1)**2-(y-1)**2-F(k-3,4)-a*(h+2*r-x*(x+j))-b*(h-y*(y+j))-d*(2*h-F(k-3,2)*(j+F(1,2)))<(k-1)**2
def pack(k,r,t,c,N,m,d,J):
    h=sum(x>=k-1 for x in spectrum(m,d)[:k-2])
    assert h>0
    def pay(i):return isqrt(W**2*i*(h-i)*(h-1)-1)+1 if 0<i<h else 0
    heads=[d*W+pay(i)-pay(i-1) for i in range(1,h+1)]
    assert heads==sorted(heads,reverse=True) and heads[-1]>0
    if c and t>=135:
        heads[0]=max(heads[0],W*min((t-v)//i for i,v in enumerate(J,1)))
    Y=profile(k,t,t-c,dominant=True) if c and t>=430 else outside(k,t,c)
    if t>=1000 and c==49:
        d=losses(1000,49,24)[0]
        Y=profile(k,t,t-c,d,dominant=True)
    vals=[]
    for w in range(1,k):
        @cache
        def f(x,y):return (variable(r,x,y,N,w-1) if N else cost(x,y,r,0))-2*x
        for y,z,b in Y:
            assert h+len(z)<=k and (not N or max(z)<=(N-r)*W)
            vals.append(2*(W*(C(k,2)+C(w+1,2)-k*w)+b)-sum(f(a,y) for a in heads)-(k-h-len(z))*f(w*W,y)-sum(f(w*W,u) for u in z))
    assert min(vals)>=0,(k,r,t,c,N,m,d,min(vals))
    return len(vals),min(vals)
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
    B,J={(17,28):(27,[57,31,5]),(17,29):(27,[57,31,5]),(18,30):(28,[65,38,11]),(17,26):(28,[58,31,4]),(17,27):(27,[57,31,5]),(19,31):(31,[71,42,14]),(17,24):(29,[55,28,2]),(17,25):(28,[58,31,4]),(18,27):(32,[63,33,4]),(18,28):(29,[63,36,10]),(18,29):(29,[65,37,9])}[k,r]
    ex=[J[0],max(J[0]-B+2,J[1]),0]
    ex[2]=max(J[2],ex[1]-B+3)
    degree,w2,w3=(29,123,97) if (k,r)==(18,29) else {19:(31,139,111),18:(30,124,97),17:(27,108,83)}[k]
    special=k==17 and r>=26 or k==18 and r==30
    if special:degree,w2,w3=(23,102,78) if k==17 else (24,115,90)
    V=v[1:]
    l=0
    for j,Wj in [(3,w3),(2,w2),(1,u)]:
        if j>1:split(k,j,Wj-1,degree,1 if j==2 else 3,True)
        def budget(d):return max(v[q-1]+C(q-1,2)-C(q-j,2)+(q-j)*d for q in range(j,4))
        a=Wj//(Wj-budget(2*j))
        if j<3:
            L=budget(2*j+1)
            assert degree<=Wj and L<Wj
            a=min(a,(Wj-degree)//(Wj-L))
        if special and j>=2:
            assert max(budget(degree-1),budget(2*j))<Wj
            l+=3 if j==3 else 4
        else:
            l+=a+1
            assert a>0 and l*budget(degree-1)<(l-1)*Wj
        h=max((J if j==1 else ex)[i]-1+(i+1-j)*(B-1) for i in range(j-1,3))
        if j==1 and k<=28:pair(k,r,h,B)
        elif j>1:split(k,j,r+2*h,B,2*(j-1),True)
        else:assert r+2*h<Wj
    e=l-1
    def link(b):
        return profile(k,b+A,b,*losses(b+A,A,v2,v3,b),dominant=True)
    X=link(k+1)
    assert B>=k and B-4>ex[2]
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
        return profile(k,t,t-c,losses(t,J[0],J[1])[0],dominant=True)
    for t,b in [(T,160),(160,210)]:ans.append(compare(k,r,X,P(t,J[0]),N(b)))
    for t,b,p in [(210,250,80),(250,275,110),(275,300,110),(300,325,120),(325,350,120),(350,430,135),(430,600,180),(600,800,260),(800,960,320),(960,1200,400),(1200,1500,500),(1500,1700,660),(1700,1900,750),(1900,2500,850),(2500,4000,1100),(4000,0,1800)]:
        E=losses(t,J[0],J[1])[0]
        pairs=[(X,profile(k,t,p,max(E,t-F(2*inv(t,p),W)),dominant=True))]
        if t<300:
            pairs[0]=(link(55),pairs[0][1])
            pairs.append((X,profile(k,t,55,max(E,t-F(2*inv(t,55),W)))))
        if t>=600:
            pairs.append((profile(k,p+250,p,*losses(p+250,250,97,75,p),dominant=True),P(t,J[0])))
            if t>=1200:
                assert losses(1200,130,40)[0]>=F(59,2)
                pairs.append((link(p),profile(k,t,t-130,F(59,2),dominant=True)))
            else:
                pairs.append((link(p),profile(k,t,t-80,E,dominant=True)))
        elif p>=500 and (k,r)==(17,27):
            pairs.extend([(link(p),profile(k,t,t-71,E,dominant=True)),(profile(k,p+139,p,*losses(p+139,139,97,75,p),dominant=True),P(t,J[0]))])
        elif p>=500 and k==18 and r==30:
            Y=P(t,J[0])
            pairs.append((profile(k,p+160,p,*losses(p+160,160,112,88,p),dominant=True),Y))
            for n in range(130,160):
                vals=[]
                for m in range(112,n):
                    h=U(1,n,m)
                    j=min(h,U(2,m,max(88,2*m-n)))
                    z=min(j,max(U(3,q,max(1,2*q-m)) for q in range(max(88,2*m-n),m)))
                    vals.append([h,h+j,h+j+z])
                ds=[n-F(1,10)-F(max(col),Z) for col in zip(*vals)]
                pairs.append((profile(k,p+n,p,*ds,dominant=True),Y))
        else:pairs.append((link(p),P(t,J[0])))
        for x,Y in pairs:
            ans.append(compare(k,r,x,Y,N(b)) if b else angle(k,r,x,Y))
    if (k,r)==(17,27):
        assert left-e>=14 and 12*u>14*(208-113)
        for z in range(28,112,8):
            ans.append(compare(k,r,profile(k,1000,500,75,41),outside(k,z,max(0,z-42)),N(z+8)))
    assert k==17 and r==28 and left-e==15
    split(17,2,107,46,1,True)
    ans.append(angle(k,r,link(500),profile(k,585,500,losses(585,85,40)[0],dominant=True)))
    assert max((7-j)*84+min(129*j,129+C(j,2)+39*j) for j in range(3))<645
    for z in range(28,282,4):
        ans.append(compare(k,r,profile(k,1000,500,84,50),outside(k,z,min(50,max(0,z-48))),N(z+4)))
    assert losses(614,114,97,75,500)[0]>=84 and losses(614,114,97,75,500)[1]>=50
    assert 2*49+28<129 and 9*49-C(9,2)>378
    n=left-e
    m=(3*n+4)//5
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,min(s(96),B)),*[(z,B) for z in [260,350,360,375,400,450,500,550,650,750,850,950,1100,1300,1600,2200,4000,8000,20000,0]]]:
        if t>=s(375):
            d=min((t-v)//i for i,v in enumerate(J,1))
            assert d>=B
        h=m if t<s(235) else min(n,k-2)
        ans.append(pack(k,r,t,0,N(s(b)),h,d-2+int(t>=s(235)),J))
        t=s(b)
    for q in (2,3):
        t=s(235)
        for b in [120,160,250,500,1000,1800,3500,8000,20000,0]:
            ans.append(pack(k,r,t,B-2 if q==2 else 2*B-5,N(b),(2*n+2)//3-1 if q==2 else m-2,B-2,J))
            t=b
    print(k,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':run(17,28,28,114,97,75)
