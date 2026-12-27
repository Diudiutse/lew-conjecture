from fractions import Fraction as F
from math import comb
def verify(n,q,eps,u,v):
    c=(5+eps)/2
    b=[max(c,u+1),max(c,v+1),4-eps]
    mean=(sum(b)+n-eps)/3
    A=3*mean**2-sum(r*r for r in b)
    B=3*mean**3-sum(r**3 for r in b)
    z=1+7*n-A
    h=B+1-7*n
    e0=F(n*(n+q-2),4)
    w=z+2*e0
    V=h-(2*q+8)*e0+max(0,6*e0-9*n*(q-1))
    if 9*w<=4*(n-6)**2 and V>=0 and V**2>=max(0,w)**3:return 0
    for e in range(comb(n,2),-1,-1):
        W=z+2*e
        if W<=1:break
        t=(q-2)*e//3
        total=max(0,-((n*n*e-4*e*e)//(3*n)))
        value=h-6*(e+2*t-max(t,total)+min(e,3*n*(q-1)//2))
        assert value>=0 and value**2>=W**3,(n,q,e)
    return 1
if __name__=='__main__':
    nums=[0,0,0]
    count=0
    for n in range(21,311):
        for q in range(2,min(72,n)+1):
            count+=1
            a=F(9*q,10) if q>2 else 0
            b=0 if 20*q<=n+45 else max(F(3*q,5),q-F(n,5))
            c=0 if 5*q<=n else max(F(q,3),F(23*q-7*n,20))
            for i,row in enumerate([(F(1),a,a),(F(1,4),b,b),(F(1,4),q,c)]):
                nums[i]+=verify(n,q,*row)
    print(count,nums)
