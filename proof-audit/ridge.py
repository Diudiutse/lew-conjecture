from signed42 import *
def tail(J):
    j,k,l=J
    a=F(67,20)
    c=2*a-1
    def f(i,a):return 2*a-1+i*F(3*a-1,2)
    assert 21*290>=6000
    z=min(1200*(1-3/a)-3*c,min(F(j,3)-18,min(F(k,2),l)-17)-3,
          min(F(k,2),l)-c-f(1,F(21,10))-8,120-c-2*f(1,F(5,2)),
          min(F(310*3,8),l)-c-f(1,F(5,2))-f(2,F(8,5)))
    assert z>=l-20
    return l-20
def run(k,left,r,late):
    s=lambda i:k*i//50
    u=1+(k-1)**2//2
    e=5 if late and k>37 else 4
    A=e*u//(1+e)
    z=(2*k-15)**2
    V=[3*z//32-1 if late else z//12-1,min(z//16-6,(2*k-24)**2//12-2),(2*k-33)**2//12-4]
    for i,(v,n) in enumerate(zip(V,[5+2*late,7,9]),2):
        exchange(k,i,v,n,[2+int(i==2 and late)]+[2]*(i-2))
        e+=n-1
    den=[[6,4],[5,4,3],[6,5,4,3]] if late else [[5,3],[4,3,2],[5,4,3,3]]
    X,Z=[profile(k,b+A,b,*[int(prefix([b+A,A,*V],ps)) for ps in den]) for b in (k+1,400)]
    B=(z//8-r)//4+2
    J=[3*B-11,2*B-8,B-5]
    cuts(k,r,u,J,B,B+1)
    d0=s(74 if late else 80)
    assert k<=d0<s(96)<=B and u>r+2*(d0-4)
    t0=t=s(90 if late else 97)
    N=check(k,r,t)
    ans=[]
    for b in ([98] if late else [])+[110,125,145,165,190,235]:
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
    for l,b,x,m in [(T,1200,X,M),(1200,2500,X,U),(2500,0,Z,U)]:
        ans.append(compare(k,r,x,profile(k,l,l-J[0],L,m),N(b)))
    ans.append(compare(k,r,X,profile(k,2500,400,1600,1100)))
    n=left-e
    m=(3*n+4)//5-2
    w=(n+2)//3-2
    D=min((s(850)-v)//i for i,v in enumerate(J,1))
    assert D>=B+1
    t=t0
    for b,d in [(145,d0),(235,s(96)),(850,B),(0,B+1)]:
        es=spectrum(m,d-3)
        if not b:
            for i,x in enumerate(spectrum(w,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(b)),es))
        t=s(b)
    print(k,left,r,e,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k,(p,q) in enumerate([(82,87),(87,96),(93,101),(100,106),(102,110)],37):
        run(k,k*21//10+1,p,False)
        run(k,p+1,q,True)
