from giants import *
def concentration(l,c):
    z=1+F(1,l)+F(2,121);N=F(l*(c-1),l-2)
    for j in range(15):
        H=j+2
        A=F(1000,isqrt(int((j*j+8*N/(l-1))*10**6)))
        B=A*min(1+2/z/(l-2),1+(1-(2/(A*H)-1)/121)/z)
        if j:B=min(B,F(1,j))
        a=(1/A-j)/2;b=(1/B-j)/2
        assert 0<=b<=a and A<=F(2,H)
        assert 2*A>=(B-A)*z*(l-2) and (B-A)*z+(F(2,H)-A)/121<=A
        assert (l-1)*A*a*a+(15-l)*B*b*b+2*N*A<j+C(15-j,2)
        assert H*(121-j)-1-2*N/15>=F(H*H,2)
def pair(k,r,h,p):
    n=2*h+r
    for j in range(k):
        H=j+2
        assert 2*(H*(p-j)-1-F(2*n,k))>=H**2
        if j<(14 if r==24 else 13):
            a=F(8,10+j)
            assert a+F(1,p)<=1 and 2*n-32-a*(n+r-10*(5+j))<(k-1)**2
            continue
        x,y=(F(11,2),F(7,2)) if k==19 else (F(5),F(3))
        a=2*(x-1)/(2*x+j);b=2*(y-1)/(2*y+j);d=-F(1,j+1)
        assert 1>a>b>0 and (a+b)/2+(a-b)*(1+F(1,p))+(1+d)/p<1
        assert 2*n-(x-1)**2-(y-1)**2-F(k-3,4)-a*(h+2*r-x*(x+j))-b*(h-y*(y+j))-d*(2*h-F(k-3,2)*(j+F(1,2)))<(k-1)**2
def run(r):
    k=15;N=check(k,r,32)
    A,V,M,L,h=(79,71,28,41,40) if r==24 else (83,72,27,43,41)
    pair(k,r,h,M);split(k,2,74,M,2,True)
    for j,w,D in [(2,73,19),(3,53,19),(2,81,30),(3,59,29)]:split(k,j,w,D,2*j-3,True)
    assert (r-13)*max(A-1,V+18,88)<(r-14)*99 and 1+80//(99-max(A-1,V+3,58))==r-20 and V<=73 and 53<=53
    concentration(5,70);concentration(4,62)
    rows=[]
    def test(t,c,T=0,ds=(),es=None):
        Y=profile(k,t,t-c,*ds,dominant=True)
        try:rows.append(compressed(k,r,Y,N(T),es) if es else compare(k,r,X,Y,N(T)) if T else angle(k,r,X,Y))
        except AssertionError:
            print('bad',r,b,n,t,c,T,ds,es,flush=True);raise
    def link(b,n):
        d,g=losses(b+A,A,V,52,b)
        if n==290:
            cs=[b+n,n,171,52]
            d=prefix(cs,[F(7,2),F(5,2)])
            g=max(g,prefix(cs,[F(7,2),F(5,2),F(3,2)]))
            assert d>=147 and g>=33
        return profile(k,n+b,b,d,g,dominant=True)
    assert (2*(1200+105)-15*59)**2>225*(57**2+8*1199) and 4*(2*(1200+105)-15*59)>1800
    for b,m in [(16,39),(40,59),(60,89),(90,109),(110,120),(120,120)]:
        n=A if b<120 else 120+V
        X=link(b,n);a=(M if n==A else L)-1
        for t in range(32,90,2):test(t,max(0,t-a),t+2)
        t=67
        for T in [*range(67+27-r,272,27-r),350,420,500,600,800,1200,0]:
            if b<=40 and not T:break
            c=max(h+1,t-m)
            H=F(inv(t,m),W)
            d=t-2*H
            if 121<=t<271:
                v=max(c,t//3+1)
                def fee(x,q):return x-F(U(1,x,q),Z)
                if c>a:d=max(d,min(F(t,5)-8,fee(v,min(49-r,v-a))-4,fee(c,min(49-r,c-a))-F(1,10)))
                if b==110 and r==25 and 241<=t<=265:
                    d=max(d,min(F(43,2),losses(t,c,29)[0]))
            test(t,c,T,[d,t-3*H] if t>=350 and b<=40 else [d] if d>0 else [])
            t=T
    windows=[(290,62,31),(290,58,28)]+([(79,70,39),(79,77,38)] if r==24 else [(83,100,41),(98,70,41),(83,100,40),(98,69,40),(83,81,40)])
    for n,c,q in windows:
        t=120+c
        for T in (350,500,750,1000,1500,2500,5000,0):
            for b,j in ([(500,c),(120,350)] if t>=1000 else [(120,c)]):
                X=link(b,n)
                test(t,j,T,[losses(t,c,q)[0]])
            t=T
    def comp(es,c,*ends,d=0):
        for t,T in zip(ends,ends[1:]):test(t,c,T,[d] if d else [],es)
    def series(es,a,b,step,c,m):
        for t in range(a,b,step):comp(es,max(c,t-m),t,t+step)
    def seq(m,h,g=2):return [m-i*g for i in range(h)]
    series(seq(28 if r==24 else 26,6),53 if r==24 else 49,265,5,26 if r==24 else 24,120)
    series([120,39,37,35,33],79,265,5,39,120)
    for t,c,es in [(159,39,[120,39,37,35,33,31]),(159,39,[120,118,37,35,33]),(239,119,[120,118,37,35,33]),(161,41,[120,118,116,114,112])]:
        comp(es,c,t,500,2500,0)
    comp(seq(120,4),119,239,500,2500)
    comp(seq(120,4),350,2500,0)
    comp([500,118,116,114],119,2500,0)
    if r==24:
        series(seq(27,12,1),27,95,4,0,200)
        comp(seq(54,12,1),0,95,161)
    else:
        series(seq(26,12,1),26,74,4,0,200)
        comp(seq(32,12,1),0,74,110)
        comp(seq(68,12,1),0,110,162)
    comp(seq(120,12,1),0,120,0)
    print(r,len(rows),sum(x for x,y in rows),min(y for x,y in rows),flush=True)
if __name__=='__main__':
    for r in (24,25):run(r)
