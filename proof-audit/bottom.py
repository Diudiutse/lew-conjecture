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
        z=5 if k==22 else 7
        a=F(2*z-2,2*z+j)
        assert a+F(1,p)<=1
        assert 2*n+k-1-2*(z-1)**2-a*(n+r-2*z*(z+j))<=k*(k-1)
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
    B,J,w2,w3={22:(44,[97,55,14],185,134),23:(46,[105,61,18],205,151),26:(54,[140,88,37],247,187),25:(50,[128,80,33],248,188),24:(48,[116,70,25],226,169),30:(63,[174,113,53],294,170),29:(59,[162,105,49],318,250),28:(61,[166,107,49],293,228),27:(57,[152,97,43],269,207)}[k]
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
            if k==23 and left>=40:d,g=[F(31,5),F(41,10)],[F(28,5),F(43,10),F(33,10)]
            if k==22 and left>=37:d,g=[F(61,10),F(24,5)],[F(49,10),F(19,5),F(29,10)]
            if b>=280:g[0]=h
            ds=[d,g]
        return profile(k,b+A,b,*[prefix([b+A,A,*V],ps) for ps in ds])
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
    late=F(12,5) if left>=40 else F(63,25)
    L=prefix([T,*J],[F(18,5),F(27,10)])
    ans.append(compare(k,r,X,profile(k,T,T-J[0],L),N(400)))
    if k==22:
        d=F(231,100)
        M=Z=min(min(55,97*(1-1/d))-2-(7*d-3)/2,prefix([400,134,55],[F(12,5),F(171,100)]))
        assert M>=F(9283,200)
    else:
        M=prefix([400,*J],[F(12,5),late])
        Z=prefix([1200,*J],[F(53,25),late])
    def cmp(t,b,x,d,l):
        Y=profile(k,t,d,l)
        ans.append(compare(k,r,x,Y,N(b)) if b else angle(k,r,x,Y))
    if left==38:
        for t,b,p,d in [(400,800,280,M),(800,1200,280,225),(1200,1900,500,180),(1900,0,850,170)]:
            assert d==M or 2*inv(t,p)<=(t-d)*W
            cmp(t,b,X,p,d)
            cmp(t,b,link(p),t-J[0],M)
    else:
        for t,b in [(400,800),(800,1200)]:cmp(t,b,X,t-J[0],M)
        cmp(1200,1900,X,700,Z)
        cmp(1200,1900,link(700),1200-J[0],Z)
        cmp(1900,3000,link(600),1900-J[0],Z)
        cmp(3000,0,link(600),2400,Z)
        cmp(3000,0,link(2400),3000-J[0],Z)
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
            if left==38:
                assert n==24
                ext=spectrum(16,d-3)
                for i,x in enumerate(spectrum(8,D-3)):ext[i]=max(ext[i],x)
                ans.append(compressed(k,r,outside(k,t,0),N(s(b)),ext))
                w=9
            for i,x in enumerate(spectrum(w,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),es))
        t=s(b)
    ans.append(compressed(k,r,outside(k,s(235),B-2),0,spectrum(m-2,B-3)))
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
rows=[(23,30,32,194,153,99),(23,33,34,194,153,99),(23,35,36,194,153,99),(23,37,39,203,153,99),(23,40,40,203,163,112),(23,41,41,209,163,112),
(22,27,30,165,123,65),(22,31,33,165,123,81),(22,34,35,165,123,81),(22,36,36,176,138,88),(22,37,37,185,147,88),(22,38,38,190,147,88)]
if __name__=='__main__':
    for row in rows:run(*row)
