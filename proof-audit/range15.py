from range14b import *
@cache
def wide_cap(k,n,d):
    assert 8*(n-1)>=4*k*k and n>=C(k,2)
    h=inv(n,d)
    assert h>=(k-1)*W
    out=[]
    for i in range(1,k+1):
        a=(n+C(i,2))*W
        xs=[(i-1)*W,min(i,k-1)*W]
        xs.extend(F(a-j*h,i-j) for j in range(1,k+1) if i!=j)
        for q in xs:
            if not (i-1)*W<=q<=min(i,k-1)*W:continue
            u=a-i*q
            v=tuple(min(j*h,j*q+u) for j in range(k+1))
            if any(all(x<=y for x,y in zip(v,w)) for w in out):continue
            out=[w for w in out if any(x>y for x,y in zip(w,v))]+[v]
    assert out
    return [tuple(ceil(b-a) for a,b in zip(v,v[1:])) for v in out]
def high15(k,T,L,A):
    assert gap(k,15,T-1)>=0 and gap(k,16,L-1)>=0
    layer_bound(k,14,T,A)
    st=Counter()
    def left(t,h):
        b=max(k+1,t-h)
        a=max(A,t-2*h,(10*b+12+(k-1)**2//2)//12)
        D=max(22,(t-3*h)//2-6)
        if k==13:
            d=max(1,t-h)
            a=max(a,min(d+14,2*d-h))
            z=max(42 if t>=200 and b>=102 else 26,min(d-h,(a-h+1)//2))
            D=max(D,min((a-30)//2,z-7))
        return a,b,min((a+b-7)//4,D)
    def rect(t,u,c,h):
        N=14+u+min(u//L,h+1) if u else 0
        a,b,D=left(t,h)
        X=sx(k,a,b,D)
        if pay(k,15,X,red(k,t,t-c),N,13):st['red']+=1;return
        if k==13 and t>=110 and c>=26:
            j=2*t//5
            m=max(82,(10*j+84)//12)
            g=35 if j>=102 and m>=100 else 22
            if pay(k,15,sx(k,m,j,g),red(k,t,t-c),N,13) and angle(k,15,X,t,wide_cap(k,t,j),N,13):st['split']+=1;return
        if c==h and (u==t or 2*c<t):
            Y=exterior(k,15,t,t-c,t!=u)
            if angle(k,15,X,t,Y,N,13):st['ext']+=1;return
            if k==13 and c<=35 and min(a,t-c)>=550:
                assert min(t-2*c,(a-c+1)//2)>=245
                if angle(k,15,triple(k,a,b,D,min(52-c,D//2-3)),t,Y,N,13):st['third']+=1;return
        if u>t and u-t>=h-c:
            m=(u+t)//2
            rect(t,m,c,min(m-1,h))
            rect(m+1,u,c,h)
        else:
            assert h>c,(k,t,c)
            m=(c+h)//2
            rect(t,u,c,m);rect(max(t,m+2),u,m+1,h)
    X=sx(k,A,k+1,22)
    if k<=16:
        assert angle(k,15,X,700,wide_cap(k,700,250),0,13)
        X=sx(k,*left(700,450))
    assert pay(k,15,X,red(k,700,620),0,13)
    rect(700,0,0,79)
    for c in range(25):rect(T,699,c,c)
    start=T
    while start<700:
        stop=min(699,2*start-1)
        rect(start,stop,25,stop-1)
        start=stop+1
    print(k,st,flush=True)
if __name__=='__main__':
    estimates(15,[(22,82,26,30,25-F(50,58))])
    for args in zip(range(13,22),(28,31,35,38,42,45,49,53,57),(28,31,34,38,41,45,49,53,56),(82,94,108,122,137,153,171,188,204)):high15(*args)
