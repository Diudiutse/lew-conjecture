from multi44 import *
def exchange(k,q,v,l,hs):
    assert 2*k>9*q-3 and len(hs)==q-1
    for i in range(1,q+1):
        W=1+((k-1)**2//2 if i==1 else (2*k-9*i+3)**2//8)
        assert l>=2
        if i==q:
            assert l*v<(l-1)*W
            return
        h=hs[i-1]
        assert 2<=h<=l and h*(v+2*i*(q-i))<(h-1)*W
        assert l*(v+(2*k-1)*(q-i))<(l-1)*W
        l-=h;v+=q-i-1
def prefix(ns,ps,signed=True):
    n=len(ps);fee=0;ls=[]
    for i,a in enumerate(map(F,ps)):
        assert a>=n-i and 2*a-1>=max(i,2)
        c=2*a-1+i*((3*a-1)/2 if signed else 2*a)
        ls.append(ns[i]*(1-(n-i)/a)-fee-(n-i)*c)
        fee+=c
    return min(*ls,ns[n]-fee)
def run(k,left,r):
    s=lambda i:k*i//50
    signed=k==42 and left==119
    strong=k==42 or left>=113
    if k==43:
        A,J,B,t0,stop,hi=706,[365,243,120],126 if strong else 128,72,740,150
        if left>=120:ns,v,ds,large=[14,7,10],[570,263,182],[396,216,104],[540,216,110]
        elif strong:ns,v,ds=[5,8,8],[352,255,177],[328,208,104];large=ds
        else:ns,v,ds=[3,7,6],[293,250,165],[268,170,76];large=ds
    else:
        A,J,B,t0,stop,hi=706 if left>=115 else 672,[350,233,115],121,69,950,146
        if left>=115:ns,v,ds,large=[16,7,9],[550,292,210],[405,245,100],[520,245,122]
        elif left>=110:ns,v,ds,large=[12,7,9],[520,280,186],[385,233,97],[490,233,114]
        else:ns,v,ds=[4,6,8],[288,224,159],[255,161,74];large=ds
    u=1+(k-1)**2//2
    e=6 if k==42 and left>=115 else 4
    assert (e+1)*A<=e*u
    for q,(n,b) in enumerate(zip(ns,v),2):
        if k==43 and left<120:cover(k,u,q,n,b)
        else:exchange(k,q,b,n,[3 if q==2 and n>=12 else 2]+[2]*(q-2))
        e+=n-1
    assert e<left
    ps=[5,4,4,F(13,4)]
    for j in [2,3,4]:
        assert prefix([A,A,*v],ps[:j],False)>=ds[j-2]
        assert prefix([A+400,A,*v],[5,F(11,2)] if j==2 and large!=ds else ps[:j],False)>=large[j-2]
    if signed:
        large=[520,260,134]
        for x,p in zip(large,[[5,F(11,2)],[F(21,5),F(7,2),F(5,2)],[5,F(21,5),3,3]]):assert prefix([A+400,A,*v],p)>=x
    X=profile(k,A+k+1,k+1,*ds)
    N=check(k,r,t0)
    cuts(k,r,u,J,B,s(hi))
    assert s(70)>s(65)+3 and r+2*s(65)<u
    t=t0;ans=[]
    for end,c,d in [(87,14 if signed else 12,70),(90,14 if signed else 12,72),(95,16 if strong else 13,72 if strong else 73),(104,20 if strong else 18,72 if strong else 73),(112,23,80),(120,26,80),(155,37 if strong else 32,83 if strong else 88),(175,48,107),(200,59,116),(235,65,135)]:
        assert t-s(c)>=s(d) and c<=65
        ans.append(compare(k,r,X,outside(k,t,s(c)),N(s(end))))
        t=s(end)
    for end in [*range(265,336,2),340,350,360,380,420,500,610]:
        l=t-B-isqrt((B-3)**2+8*(t-1))
        Y=profile(k,t,B-1,l) if l>0 else outside(k,t,t-B+1)
        ans.append(compare(k,r,X,Y,N(s(end))))
        t=s(end)
    T=J[0]+B
    assert all(t>=i*B+x for i,x in enumerate(J,1))
    d2,d3=J[1]-23,J[2]-47
    assert prefix([T,*J],[4,4],False)>=d2 and prefix([T,*J],[4]*3,False)>=d3
    if signed:
        d3=90
        assert prefix([T,*J],[4,3,2])>=d3
    ans.append(compare(k,r,X,profile(k,T,B,d2,d3),N(1800)))
    d3=90 if k==43 else 87
    ps=[F(16,5),F(16,5),F(11,5)] if k==43 else [F(16,5),F(31,10),2]
    assert prefix([1800,*J],ps,False)>=d3
    ans.append(compare(k,r,X,profile(k,1800,1800-J[0],d2,d3),N(2500)))
    assert 3*(400+isqrt(398**2+8*2499)+1)<=2*1400
    ans.append(compare(k,r,X,profile(k,2500,400,1600,1100)))
    if signed:
        d3=96
        assert min(F(2500,16)-F(81,5),min(F(350,3)-18,F(233,2)-17,115-17)-2,115-F(27,5)-F(11,2)-8,160-F(27,5)-F(29,2),115-F(27,5)-F(29,4)-F(11,2))>=d3
    ans.append(compare(k,r,profile(k,A+400,400,*large),profile(k,2500,2500-J[0],d2,d3)))
    n=left-e;m=(n+1)//2-2;p0=(n+2)//3-2
    D=min((s(stop)-z)//i for i,z in enumerate(J,1))
    assert D>=s(hi)
    t=t0
    for end,d in [(90,70),(104,72 if strong else 73),(120,80),(155,83 if strong else 88),(200,107),(235,135),(stop,None),(0,hi)]:
        es=spectrum(m,(s(d) if d else B)-3)
        if not end:
            for i,x in enumerate(spectrum(p0,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(end)),es))
        t=s(end)
    print(k,left,r,n,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k,ends in [(43,[94,102,112,117,119,122]),(42,[92,97,104,109,114,118,120])]:
        for i,j in zip(ends,ends[1:]):run(k,i+1,j)
