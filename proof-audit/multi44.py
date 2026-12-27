from forty import *
def cuts(k,r,u,J,B,C1):
    q=len(J)
    assert B>=2*k and C1>=B>J[-1]+q+1
    for j in range(1,q+1):
        if j<q:assert J[j-1]-B+j+1<=J[j]
        H=max(J[i]+(i+1-j)*C1 for i in range(j-1,q))
        if j==1:assert 2*H+r<u
        else:assert 2*k>9*j-3 and 8*(2*H+r)<=(2*k-9*j+3)**2
def spectrum(m,d):
    return [d-1-isqrt(i*(m-1)//(m-i)) for i in range(m)]
def compressed(k,r,Y,n,es):
    es=[i for i in es[:k-2] if i>=k-1]
    assert es and es==sorted(es,reverse=True)
    value=None
    for w in range(1,k):
        x=[w*W]*(k-len(es))+[i*W for i in reversed(es)]
        @cache
        def fee(a,z):return (variable(r,a,z,n,w-1) if n else cost(a,z,r,0))-2*a
        for p,y,t in Y:
            assert len(y)+len(es)<=k and (not n or max(y)<=(n-r)*W)
            diff=2*(W*(C(k,2)+C(w+1,2)-k*w)+t)-sum(fee(a,z) for a,z in zip(x,(*y,*([p]*(k-len(y))))))
            assert diff>=0,(k,r,w,n,diff)
            value=diff if value==None else min(value,diff)
    return len(Y)*(k-1),value
def run(k,left,r):
    s=lambda i:k*i//50
    top=left>=(126 if k>=46 else 118)
    A=739 if k==44 else 38*k*k//100
    u=1+(k-1)**2//2
    J,high,V,Q,D3=[
      ([375,251,125],154,(345,254,178),(306,250,170),95),
      ([355,240,128],160,(360,265,182),(321,255,178),98),
      ([365,245,130],165,(375,278,190),(335,265,185),94),
      ([365,245,135],174,(395,290,198),(),98)][k-44]
    v=V if top else Q
    ns=[4,6,7] if top else [3,5+(k==44),6]
    for q,(m,y) in enumerate(zip(ns,v),2):cover(k,u,q,m,y)
    assert 5*A<=4*u
    ds=loss(A,v,(9,16,24,33))
    X=profile(k,A+k+1,k+1,*ds)
    t=t0=s(85 if k==47 else 83)
    N=check(k,r,t)
    B=s(148 if top and k<47 else 152)
    cuts(k,r,u,J,B,s(high))
    assert s(72 if k==47 else 70)>s(65)+3 and u>2*s(65)+r
    coarse=top and k<47
    ranges=[(87,12,72 if k==47 else 70),(90,12,72),(95,16 if coarse else 13,72 if coarse else 73),(104,20 if coarse else 18,72 if coarse else 73)]
    ranges+=([(112,23,80),(120,26,80)] if k<46 else [(120,21,83)])
    ranges+=[(155,37,83) if coarse else (155,32,88),(200,48,107),(235,65,135)]
    ans=[]
    for end,c,d in ranges:
        assert t-s(c)>=s(d) and c<=65
        ans.append(compare(k,r,X,outside(k,t,s(c)),N(s(end))))
        t=s(end)
    for end in [280,300,310,313,316,319,322,325,330,340,350,360,380,420,500,610]:
        l=t-B-1-isqrt((B-2)**2+8*(t-1))
        Y=outside(k,t,t-B) if l<=0 else profile(k,t,B,l)
        ans.append(compare(k,r,X,Y,N(s(end))))
        t=s(end)
    T=J[0]+B
    assert all(t>=j*B+c for j,c in enumerate(J,1))
    d2,d3=J[1]-23,J[2]-47

    def outer(t,ps):
        a=[t,*J]
        cs=[2*(i+1)*p-1 for i,p in enumerate(ps)]
        return [min(a[n]-sum(cs[:n]),*(a[i]*(1-F(n-i)/ps[i])-sum(cs[:i])-(n-i)*cs[i] for i in range(n))) for n in (2,3)]
    assert all(a>=b for a,b in zip(outer(T,[4]*3),[d2,d3]))
    ans.append(compare(k,r,X,profile(k,T,B,d2,d3),N(2500)))
    assert 3*(400+isqrt(398**2+8*2499)+1)<=2*1400
    ans.append(compare(k,r,X,profile(k,2500,400,1600,1100)))
    assert outer(2500,[F(16,5),F(16,5),F(11,5)])[1]>=D3
    ans.append(compare(k,r,profile(k,A+400,400,*ds),profile(k,2500,2500-J[0],d2,D3)))
    n=left-4-sum(i-1 for i in ns)-(k==47)
    m=(n+1)//2-2
    p0=(n+2)//3-2
    D=min((s(740)-z)//i for i,z in enumerate(J,1))
    assert D>=s(high)
    t=t0
    for end,d in [(90,72 if k==47 else 70),(104,72 if coarse else 73),(120,80 if k<46 else 83),(155,83 if coarse else 88),(200,107),(235,135),(740,None),(0,high)]:
        es=spectrum(m,(s(d) if d else B)-3)
        if not end:
            for i,x in enumerate(spectrum(p0,D-3)):es[i]=max(es[i],x)
        ans.append(compressed(k,r,outside(k,t,0),N(s(end)),es))
        t=s(end)
    print(k,left,r,ds,m,sum(x for x,y in ans),min(y for x,y in ans),flush=True)
if __name__=='__main__':
    for k,ends in [(44,[96,105,117,124]),(45,[99,108,117,122,128]),(46,[101,111,120,125,131]),(47,[125,134])]:
        for i,j in zip(ends,ends[1:]):run(k,i+1,j)
