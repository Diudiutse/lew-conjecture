from math import comb as C,isqrt
from fractions import Fraction as F
from itertools import product
def integral(v):
    return 21*(1-v*v)**4-960*v*v*(1-v*v)**2-5760*v**4+1280*v**3*(3+v**4)
def cert():
    from math import factorial
    # recover polynomial on each subinterval from differences at integers in its local coordinate
    low=10**10
    for i in range(42):
        vals=[integral(F(i+j,100)) for j in range(9)]
        coef=[0]*9
        basis=[1]
        for k in range(9):
            for h,w in enumerate(basis):coef[h]+=vals[0]*w/factorial(k)
            vals=[y-x for x,y in zip(vals,vals[1:])]
            basis=[x-k*y for x,y in zip([0]+basis,basis+[0])]
        for j in range(9):
            low=min(low,sum(coef[h]*C(j,h)/C(8,h) for h in range(j+1)))
    print('Bernstein',low)
    assert low>0 and F('1.59')**2>F(101,40)
    for mask in product(range(2),repeat=4):
        a,b,c,d=mask
        assert 3*sum(mask)+(a-b-c+d)**2-2*(a+d)*(b+c)<=10
K=268
s=F(39,20)
Y=F(63,50)
def down(v):
    return F(isqrt(int(v*10**24)),10**12)
def up(v):
    return down(v)+F(1,10**12)
def cover(i):
    lo=F(i,64)
    hi=lo+F(1,64)
    T=(1+hi)/2
    M=1+1/(2*s*down(K))
    H=(1+2*M)/down(K)
    for j in range(95,-1,-1):
        z=F(j,100)
        dd=F('1.59')*((1-z)/(s-F(1,K))+z/(T-F(1,K)))/down(K)
        S=s*(1-z)+T*z
        if S<hi+F(2,K) or z+dd>=1:continue
        theta=max(2*hi/(1-z-dd),up((S-hi-F(2,K)+dd*Y)**2+8*hi*Y)+F(1,25))
        if M*theta>2*s*down(K):continue
        def endpoint(t):
            J=max(0,theta+t-S+F(2,K)-dd*Y)**2/(4*theta)
            w=min(F(1,2),H/(2*J)) if J else F(1,2)
            return t*t/2+S*(1-t)+t*H*w+(1-t*w*w)*J-(1-dd-2*t/theta)*Y
        if max(map(endpoint,[lo,hi]))<F(267,536):return j
    raise AssertionError(i)
if __name__=='__main__':
    cert()
    print([cover(i) for i in range(64)])
    u=F(51,4)*(1-F(51,4*K))
    assert down(u)*(1-1/(4*K*u))/2>=F(907200185327411,520710000000000)
