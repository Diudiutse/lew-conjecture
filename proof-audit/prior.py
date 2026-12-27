from component import split
from ridge import *
def pair(k,r,h,p):
    n=2*h+r
    for j in range(k):
        z=5 if k<=22 else 7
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
    B,J,w2,w3={18:(32,[62,32,3],116,76),19:(36,[70,36,3],132,89),20:(40,[79,41,4],149,103),21:(42,[87,47,8],167,118)}[k]
    edge=(k,r) in [(18,24),(19,27),(20,30),(20,31),(21,34),(21,35)]
    if edge and k!=18 and (k,r)!=(20,31):J=[z+1 for z in J]
    V=v[1:]
    l=0
    for j,Wj in [(3,w3),(2,w2),(1,u)]:
        if j>1:split(k,j,Wj-1,2*k,1 if j==2 else 3)
        def budget(d):return max(v[q-1]+C(q-1,2)-C(q-j,2)+(q-j)*d for q in range(j,4))
        a=Wj//(Wj-budget(2*j))
        l+=a+1
        assert a>0 and l*budget(2*k-1)<(l-1)*Wj and (a+1)*budget(2*j)<a*Wj
        h=max(J[i]-1+(i+1-j)*(B-1) for i in range(j-1,3))
        if j==1 and k<=28:pair(k,r,h,B)
        elif j>1:split(k,j,r+2*h,B,2*(j-1))
        else:assert r+2*h<Wj
    e=l-1
    def link(b):
        ds=[[F(28,5),F(69,20)],[F(103,20),F(39,10),F(13,4)]]
        if b>k+1:
            ds[1][0]=F(7,2)
            if edge:
                ds=[[F(14,5),F(9,2)],[F(7,2),F(37,10),F(14,5) if k<=19 else F(5,2)]]
                if k==21 and r==35:ds[1]=[F(7,2),F(41,10),F(16,5)]
        ns=[A+b,A,*V]
        d,g=[prefix(ns,ps) for ps in ds]
        if edge and b>=850:
            x,c,y=(F(41,10),3,F(14,5)) if k==21 and r==35 else (F(37,10),F(14,5),F(5,2))
            t=(7*x-3)/2;v=5*c-2
            g=max(g,min(A*(1-2/x)-2-2*t,v2*(1-F(1,c))-2-t-v,v3-2-t-v,prefix([A+b,(A+b)//3,*V],[F(7,2),y,c])))
        return profile(k,b+A,b,d,g)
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
    L=prefix([T,*J],[F(18,5),F(27,10)])
    z=F(11,5) if k==21 else F(21,10)
    E=min(min(J[1],J[0]*(1-1/z))-2-(7*z-3)/2,prefix([430,144,*J[1:]],[F(23,10),F(3,2)]))
    ans.append(compare(k,r,X,profile(k,T,B,L),N(210 if k==18 else 300)))
    for t,b,p,d in ([(210,300,128,L)] if k==18 else [])+[(300,430,170,L),(430,800,280,E),(800,1200,280,225),(1200,1900,500,180),(1900,2500,850,170),(2500,4000,1100,200),(4000,0,1800,200)]:
        assert t<800 or 2*inv(t,p)<=(t-d)*W
        for x,Y in [(X,profile(k,t,p,d)),(link(p),profile(k,t,t-J[0],L if t<=300 else E))]:
            ans.append(compare(k,r,x,Y,N(b)) if b else angle(k,r,x,Y))
    n=left-e
    m=(3*n+4)//5
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,min(s(96),B)),*[(z,B) for z in [260,350,375,400,450,500,550,650,750,850,950,1100,1300,1600,2200,4000,8000,20000,0]]]:
        if t>=s(375):
            d=min((t-v)//i for i,v in enumerate(J,1))
            assert d>=B
        h=m if t<s(235) else min(n,k-2)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),spectrum(h,d-2)))
        t=s(b)
    ans.append(compressed(k,r,outside(k,s(235),B-2),0,spectrum(m-2,B-2)))
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
rows=[(19,24,25,122,87,43),(19,26,26,122,87,55),(20,24,27,135,99,50),(20,28,29,135,99,65),(21,24,27,150,111,57),(21,28,30,150,111,75),(21,31,33,160,111,75),(18,24,24,108,76,49),(19,27,27,130,87,58),(20,30,30,144,110,65),(21,34,34,167,124,85),(20,31,31,144,110,74),(21,35,35,175,132,87)]
if __name__=='__main__':
    for row in rows:run(*row)
