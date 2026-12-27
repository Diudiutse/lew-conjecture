from range16 import *
def chain(k):
    return F(3,(k-1)**2)+sum(F(1,i*(k-i)*(i+1)*(k-i-1)) for i in range(1,k-1))
def count(k,T,A):
    assert (A-1)//14<T-k+2
    B=chain(k)
    for v in range(1+(k-1)**2//2,15*(A-1)//14+1):
        w=0
        for j in range(2,15):
            x=int(((j-1)**2*10**9)**(1/3))
            if x**3>(j-1)**2*10**9:x-=1
            assert x**3<=(j-1)**2*10**9
            w+=x
            cost=15*(A-1) if j==14 else F(2*j+1,2)*(A-1)-F(29-2*j,2)*(T-k+2)
            cost+=3*(j-1)-F(2*j-1,2)*v
            assert F(w**3,10**9)>=(B-F(1,2*v))*max(cost,0)**2,(k,T,A,j,v)
if __name__=='__main__':
    for k in [11,12]:
        B=chain(k)
        assert B*130**2<1000 and B*51**2<729
        for r in range(17,21):
            assert min(gap(k,r,19),gap(k,r+1,19))>=0
            for t,a,z in [(20,27,34),(40,51,58),(80,62,82)]:
                dual(k,r,r-6,t,a,B)
                dual(k,r,r-4,t,z,B)
        for t,a in [(20,75),(40,105),(60,120),(80,130),(100,135)]:count(k,t,a)
        print(k,B)
