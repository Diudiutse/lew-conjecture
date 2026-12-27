from ridge import *
def split(k,j,w,degree,res):
    for i in range(k):
        a=k-i-1-res;b=j-1-degree;c=-j*b+C(i+1,2)-C(j,2)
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

@cache
def bound(k,j,degree):
    res=1 if j==2 else j
    a,b=0,k*k
    while a+1<b:
        m=(a+b)//2
        try:split(k,j,m,degree,res)
        except AssertionError:b=m
        else:a=m
    if a:split(k,j,a,degree,res)
    return a
@cache
def floorcost(k,h,a):
    keep=F(1,3) if a>=2 else F(1)
    assert 1<=h<=k and 0<=a<h
    def fee(j):
        if j==1:return (1+keep)*((k-1)**2//2+1-2*(h-1))
        if j>=min(10,k-1):return 0
        w=bound(k,j,k+1)
        return max(0,2*j*(w-2*(h-j))+1) if w else 0
    cost=[0]+[10**8]*h
    for _ in range(h-a):
        cost=[10**8]+[min(cost[n-j]+fee(j) for j in range(1,n+1)) for n in range(1,h+1)]
    return cost[h]
if __name__=='__main__':
    for k in range(13,24):
        print(k,[bound(k,j,k+1) for j in range(2,10)],sum(floorcost(k,h,a) for h in range(1,k+1) for a in range(h)))
