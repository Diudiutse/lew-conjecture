from ridge import *
def run(k,left,r,late):
    s=lambda i:k*i//50
    u=1+(k-1)**2//2
    e=9
    A=9*u//10
    V,B=[([443,280,166],105),([475,300,180],110),([515,320,220],114)][k-39]
    for i,(v,n,hs) in enumerate(zip(V,[16 if k==41 else 13,10,12 if k==41 else 9],[[3],[2,3],[2,2,3 if k==41 else 2]]),2):
        exchange(k,i,v,n,hs)
        e+=n-1
    den=[[6,5],[6,5,4],[6,5,4,3]]
    X,Z=[profile(k,b+A,b,*[int(prefix([b+A,A,*V],ps)) for ps in den]) for b in (k+1,400)]

    J=[3*B-11,2*B-8,B-5]
    assert B>=2*k and B-4>J[2] and J[0]-B+2<=J[1] and J[1]-B+3<=J[2]
    for j in range(1,4):
        H=max(J[i]+(i+1-j)*(B-1) for i in range(j-1,3))
        h=r+2*H
        if j==1:assert h<u
        elif j==2 and k<41:assert min((k-6)*(2*k-13),F(9,4)*(k-8)**2,F(9,16)*(2*k-15)**2)>4*h
        else:assert 8*h<=(2*k-9*j+3)**2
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
    L,M=[int(prefix([T,*J],ps)) for ps in [[5,F(16,5)],[4,3,2]]]
    U=tail(J) if late else M
    a,b,c=J
    high=c-19
    assert min(F(2500,16)-F(81,5),min(F(a,3)-18,min(b//2,c)-17)-2,min(b//2,c)-F(27,5)-F(11,2)-8,160-F(27,5)-F(29,2),min(F(400,3),c)-F(27,5)-F(29,4)-F(11,2))>=high
    for l,b,x,m in [(T,1200,X,M),(1200,2500,X,U),(2500,0,Z,high)]:
        ans.append(compare(k,r,x,profile(k,l,l-J[0],L,m),N(b)))
    ans.append(compare(k,r,X,profile(k,2500,400,1600,1100)))
    n=left-e
    m=(3*n+4)//5-2
    w=(n+2)//3-2
    D=min((s(850)-v)//i for i,v in enumerate(J,1))
    assert D>=B
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,s(96)),(850,B),(0,B)]:
        es=spectrum(m,d-3)
        if not b:
            for i,x in enumerate(spectrum(w,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),es))
        t=s(b)
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k,l,r in [(39,102,105),(40,107,110),(41,111,115)]:run(k,l,r,True)
