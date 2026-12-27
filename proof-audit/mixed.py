from ridge import *
def run(k,left,r,late):
    s=lambda i:k*i//50
    u=1+(k-1)**2//2
    v,B,large={37:([539,345,230,161],94,400),36:([525,325,215,140],89,425),32:([411,225,148,77],67,480),31:([386,206,133,67],65,480)}[k]
    A,V=v[0]+1,v[1:]
    l=0
    for j in range(4,0,-1):
        W=u if j==1 else 1+(2*k-9*j+3)**2//8
        def C(d):return max(v[q-1]+(q-1)*(q-2)//2-(q-j)*(q-j-1)//2+(q-j)*d for q in range(j,5))
        a=W//(W-C(2*j))
        l+=a+1
        assert C(2*k-1)<W and l*C(2*k-1)<(l-1)*W and (a+1)*C(2*j)<a*W
    e=l-1
    den=[[6,5],[6,5,4],[6,5,4,3]]
    if k==31:den[1]=[F(9,2),F(7,2),3]
    X,Z=[profile(k,b+A,b,*[int(prefix([b+A,A,*V],ps)) for ps in den]) for b in (k+1,large)]

    J=[3*B-11,2*B-8,B-5]
    if k==31:J=[181,119,57]
    assert B>=2*k and B-4>J[2] and J[0]-B+2<=J[1] and J[1]-B+3<=J[2]
    for j in range(1,4):
        H=max(J[i]+(i+1-j)*(B-1) for i in range(j-1,3))
        h=r+2*H
        if j==1:assert h<u
        elif j==2 and k==31:
            assert h<=307 and 25*50>4*h and F(9,16)*47**2>4*h
            for x,y,a in [(5,6,F(124,5)),(6,7,F(73,3)),(7,9,F(23))]:
                assert 28-F(y,2)-F(1,y)>=a and 61*(x-2)>=a*x and a*a*x*x>16*h*(x-2)
        elif j==2:assert min((k-6)*(2*k-13),F(9,4)*(k-8)**2,F(9,16)*(2*k-15)**2)>4*h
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
    high=c-(19 if k>=36 else 20)
    assert min(F(2500,16)-F(81,5),min(F(a,3)-18,min(b//2,c)-17)-2,min(b//2,c)-F(27,5)-F(11,2)-8,160-F(27,5)-F(29,2),min(F(400,3),c)-F(27,5)-F(29,4)-F(11,2))>=high
    for l,b,x,m in [(T,1200,X,M),(1200,2500,X,U),(2500,0,Z,high)]:
        ans.append(compare(k,r,x,profile(k,l,l-J[0],L,m),N(b)))
    ans.append(compare(k,r,X,profile(k,2500,large,*((1600,1100) if k>=36 else (1500,1000)))))
    n=left-e
    m=(3*n+4)//5-2
    w=(n+2)//3-2
    D=min((s(850)-v)//i for i,v in enumerate(J,1))
    assert D>=B
    t=t0
    for b,d in [(100,d0),(120,d0),(145,d0),(235,s(96)),*[(z,B) for z in ([850,0] if k>=36 else [260,350,450,550,650,750,850,1300,0])] ]:
        es=spectrum(m,d-3)
        if t>=s(850 if k>=36 else 450):
            D=min((t-v)//i for i,v in enumerate(J,1))
            assert D>=B
            for i,x in enumerate(spectrum(w,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),es))
        t=s(b)
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k,l,r in [(37,88,93),(36,78,89),(32,65,67),(31,63,65)]:run(k,l,r,True)
