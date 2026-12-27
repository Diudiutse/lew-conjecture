from fractions import Fraction as F
from math import comb
def triangle(n,e,q):
    r=comb(n,2)-e
    low=max(0,comb(n,3)-r*(n-2),-((n*n*e-4*e*e)//(3*n)))
    high=min(comb(n,3)-r*(n-2)+comb(r,2), (q-2)*e//3)
    # up to the crossing the function is increasing, afterwards decreasing
    j=min(high,(q-2)*e//3)
    return low,j-max(0,low-j)+e
def check():
    c=d=0
    for n in range(2,64):
        for e in range(comb(n,2)+1):
            L,_=triangle(n,e,2)
            w=3*(5*n+2*e)-(n+6)**2
            if w>0:
                d+=1
                v=(n+6)**3-9*(7*n+6*e+6*(min(e,n)-L))
                assert v>=0 and v*v>=3*w**3
            for q in range(2,n+1):
                Q=max(3,q)
                s=n+2*Q+3
                w=3*(n+2*e+6*n+2*Q**2+9+2*(q==2))-s*s
                if w<=0:continue
                c+=1
                H=triangle(n,e,q)[1]
                v=s**3-9*(2*Q**3+27+18*(q==2)+7*n+6*e+6*H-1)
                assert v>=0 and v*v>=3*(3+w)**3,(n,e,q,v,w)
    print(c,d)
def tail(A=F(0),B=F(2,3),X=F(0),Y=F(1),depth=0):
    t=F(1,64)
    w=Y-1+F(2,3)*(1-A)**2+t+3*t*t
    if w<=0:return 1
    # f increasing. Concave parabola in x peaks at (2B+1)/4.
    x=min(Y,max(X,(2*B+1)/4))
    v=(1+2*A)**3/9-2*A**3-min(B*Y,(2*B+1-2*x)*x)+min(0,9-6*(1-A)**2-8*Y)*t
    if v>=0 and v*v>=w**3:return 1
    assert depth<40
    m=(A+B)/2
    n=(X+Y)/2
    return sum(tail(a,b,x,y,depth+1) for a,b in [(A,m),(m,B)] for x,y in [(X,n),(n,Y)])
if __name__=='__main__':
    check()
    print(tail())
