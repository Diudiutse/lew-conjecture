from math import comb as C
def split(k,j,w,degree,res,fan=False):
    for i in range(k):
        a=k-i-1-res;b=j-1-degree;c=-j*b+C(i+1,2)-C(j,2)
        if fan:
            neg=max(res,2*j-3)
            assert degree-j+1>neg+res
            b+=res+neg;c-=j*neg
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


from fractions import Fraction as F
from functools import cache
@cache
def fee(k,h,j):
 if j==1:return 1+(k-1)**2//2
 if j==h:return 0
 s=k+1+max(0,h-(3 if k==13 else 4))
 a,b=0,k*k
 while b-a>1:
    w=(a+b)//2
    try:split(k,j,w,s,1 if j==2 else j,True)
    except AssertionError:b=w
    else:a=w
 if a:split(k,j,a,s,1 if j==2 else j,True)
 return a
def test(k,h):
 @cache
 def cost(L):
    ret=[]
    for j in range(1,L+1):
        w=fee(k,h,j)
        d=max(0,w-2*(L-j))
        if j>=3:d=F(j*d,max(F(j+1,2),F(2*j,3)))
        ret.append((d,j))
    return min(ret)
 @cache
 def dp(n):
    if n==0:return 0,[]
    def val(L):
        d,j=cost(L)
        net=d-2*(h-L)
        v,r=dp(n-L)
        return v+L*net*(2 if net>=0 else 1),[(L,j)]+r
    return min(val(L) for L in range(1,n+1))
 # Cross-check the recurrence by listing all unordered partitions.
 def partitions(n,m):
    if n==0:
        yield ()
    for j in range(1,min(n,m)+1):
        for q in partitions(n-j,j):yield (j,)+q
 count=0;least=None
 for parts in partitions(h,h):
    score=F(0)
    for L in parts:
        diff=cost(L)[0]-2*(h-L)
        score+=max(L*diff,2*L*diff)
    assert score>=0,(k,h,parts,score)
    if len(parts)>1:least=score if least is None else min(least,score)
    count+=1
 assert dp(h)[0]==2*h*cost(h)[0]>=0
 return count,least
if __name__=='__main__':
 for k in range(13,20):
    for h in range(1,k+1):
        n,v=test(k,h)
        print(k,h,n,v)


