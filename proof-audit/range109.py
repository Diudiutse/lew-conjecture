from range9b import *
def verify(k,T,J):
    assert 6*((k-1)**2//2-1)>7*(J-1) and 1+(k-1)**2//2>2*(J-1)
    count=0
    def step(i,left,m,remain,prev):
        nonlocal count
        assert i<=7 and remain>0
        for n in range(1,1+left//(8-i)):
            count+=1
            q=F(min(k-1,remain)**2,n*min(i*(i+3),m))
            if q>=n or prev+q>=m:continue
            step(i+1,left-(8-i)*n,n,remain-n,q)
    for u in range(J):step(1,8*u,100,T+u,0)
    print(k,'adjacent8',count,flush=True)
def estimates(r,data):
    for D,u,j,l,e in data:
        assert l>=D+6 and (u-l+2)**2+8*(u-1)<=(u-D)**2
        assert u>2*l+1 and 1+F(2*(j-1),u-j+2)<=j-e
        assert F(u+r-1,u-e)+F(2*u,(u-l+1)*(u-2*l-1))<=e-D
def run():
    assert gap(9,10,16)>=0 and gap(9,11,15)>=0
    prove(9,9,17,54)
    verify(9,17,17)
    estimates(10,[(13,54,17,21,15),(26,200,40,34,38)])
    for b in range(10,110):assert compare(9,10,sx(9,54,b,13),250,outercap(9,10,b,250),0,True)
    assert redpair(9,10,sx(9,54,110,13),red(9,250,225),0)
    for c in range(25):
        a,b=248-2*c,250-c
        assert a>=200 and min(250-2*c,(a-c+1)//2)>=40
        assert compare(9,10,sx(9,a,b,26),250,exterior(9,10,250,b,True),0,True)
    num=0
    for t in range(17,250):
        N=t+9+t//16
        if t>=37:assert redpair(9,10,sx(9,54,10,13),red(9,t,t-25),N)
        for c in range(min(t,25) if t>=37 else t):
            num+=1
            d=t-c
            assert compare(9,10,sx(9,max(54,d-c-2),max(10,d),13),t,exterior(9,10,t,d),N,True)
    print(num)
if __name__=='__main__':run()
