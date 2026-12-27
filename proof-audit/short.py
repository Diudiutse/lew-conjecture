from ridge import *
def split(k,j,w,adj=False):
    for i in range(k):
        a=k-i+1-2*j+int(adj);b=j-1-2*k;c=-j*b+C(i+1,2)-C(j,2)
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
        a=F(12,14+j)
        assert a+F(1,p)<=1
        assert 2*n+k-1-72-a*(n+r-14*(7+j))<=k*(k-1)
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
    B,J,w2,w3={26:(54,[140,88,37],247,187),25:(50,[128,80,33],248,188),24:(48,[116,70,25],226,169),30:(63,[174,113,53],294,170),29:(59,[162,105,49],318,250),28:(61,[166,107,49],293,228),27:(57,[152,97,43],269,207)}[k]
    V=v[1:]
    l=0
    for j,Wj in [(3,w3),(2,w2),(1,u)]:
        if j>1:split(k,j,Wj-1,k<=25)
        def budget(d):return max(v[q-1]+C(q-1,2)-C(q-j,2)+(q-j)*d for q in range(j,4))
        a=Wj//(Wj-budget(2*j))
        l+=a+1
        assert a>0 and l*budget(2*k-1)<(l-1)*Wj and (a+1)*budget(2*j)<a*Wj
        h=max(J[i]+(i+1-j)*(B-1) for i in range(j-1,3))
        if j==1 and k<=28:pair(k,r,h,B)
        elif j>1:split(k,j,r+2*h)
        else:assert r+2*h<Wj
    e=l-1
    den=[[F(11,2),F(7,2)],[6,F(9,2),F(7,2)]] if k<30 else [[F(9,2),3],[F(9,2),F(7,2),3]]
    def link(b):
        ds=den
        if k<=25:
            d,g,h=[[F(28,5),F(69,20)],[F(103,20),F(39,10),F(13,4)],F(7,2)]
            if k==25 and left==49:d,g,h=[7,5],[F(27,5),F(43,10),F(7,2)],F(18,5)
            if k==24 and left==45:d,g,h=[F(13,2),F(223,50)],[F(551,100),F(431,100),F(327,100)],F(173,50)
            if b>=600:g[0]=h
            ds=[d,g]
        return profile(k,b+A,b,*[int(prefix([b+A,A,*V],ps)) for ps in ds])
    X=link(k+1)
    assert B>=2*k and B-4>J[2] and J[0]-B+2<=J[1] and J[1]-B+3<=J[2]
    late=True
    d0=s(74 if late else 80)
    assert k<=d0<s(96)<=B and u>r+2*(d0-4)
    t0=t=s(84 if k==41 else 85)
    N=check(k,r,t)
    ans=[]
    for b in ([85] if k==41 else [])+[87,90,93,97,102,106,110,125,145,165,190,235]:
        c=min(d0-4,t-(d0 if t<s(145) else s(96)))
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
    L,M=[int(prefix([T,*J],ps)) for ps in [[F(18,5),3],[4,3,2]]]
    U=tail(J)
    Z=int(prefix([1200,*J],[F(5,2),3]))
    if k<=25:
        M=int(prefix([T,*J],[F(73,20),F(11,4),F(17,10)]))
        Z=int(prefix([1200,*J],[F(43,20),F(68,25)] if k==25 else [F(53,25),F(63,25)]))
    for t,b in [(T,400),(400,800),(800,1200)]:
        if k<=25:
            ps=[F(18,5),F(27,10)] if t<400 else [F(5,2),F(27,10)] if k==25 else [F(12,5),F(63,25)]
            L=int(prefix([t,*J],ps))
        ans.append(compare(k,r,X,profile(k,t,t-J[0],L,M),N(b)))
    def last(t,b,d,c):
        Y=profile(k,t,t-c,Z,U)
        ans.append(compare(k,r,link(d),Y,N(b)) if b else angle(k,r,link(d),Y))
    if k<=27:
        last(1200,1900,k+1,500)
        last(1200,1900,700,J[0])
        last(1900,3000,600,J[0])
        last(3000,0,600,600)
        last(3000,0,2400,J[0])
    else:
        last(1200,1900,k+1,J[0])
        last(1900,10000,600,J[0])
        last(10000,0,3000,J[0])
        assert inv(10000,3000)<=3100*W
        ans.append(angle(k,r,link(600),profile(k,10000,3000,3800,700)))
    assert inv(1900,600)<=630*W
    ans.append(angle(k,r,X,profile(k,1900,600,640,10)))
    n=left-e
    m=(3*n+4)//5
    w=(n+2)//3
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,s(96)),*[(z,B) for z in [260,350,375,400,450,500,550,650,750,850,1300,2200,4000,0]]]:
        es=spectrum(m,d-3)
        if t>=s(400 if k==26 else 375):
            D=min((t-v)//i for i,v in enumerate(J,1))
            assert D>=B
            for i,x in enumerate(spectrum(w,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),es))
        t=s(b)
    ans.append(compressed(k,r,outside(k,s(235),B-2),0,spectrum(m-2,B-3)))
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
rows=[(26,43,46,261,185,123),(26,47,49,261,185,123),(26,50,52,270,197,138),
(25,40,42,241,168,110),(25,43,44,241,168,110),(25,45,46,241,168,110),(25,47,48,247,179,124),(25,49,49,252,198,139),
(24,37,39,220,169,110),(24,40,41,220,169,110),(24,42,43,220,169,110),(24,44,44,226,180,125),(24,45,45,232,180,125)]
if __name__=='__main__':
    for row in rows:run(*row)
