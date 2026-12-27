from range8 import *
def adjacent(k,T,J):
    M=1+(k-1)**2//2
    assert 5*(M-2)>6*(J-1) and M>2*(J-1)
    count=0
    def step(i,left,m,remain,prev):
        nonlocal count
        assert i<=6 and remain>0
        for n in range(1,1+left//(7-i)):
            count+=1
            q=F(min(k-1,remain)**2,n*min(i*(i+3),m))
            if q>=n or prev+q>=m:continue
            step(i+1,left-(7-i)*n,n,remain-n,q)
    for u in range(J):step(1,7*u,100,T+u,0)
    print(k,'adjacent',count,flush=True)
def inputs9():
    for k,t,l in zip(range(6,16),(9,11,14,17,20,23,26,29,33,36),(8,11,14,17,20,23,26,29,32,36)):
        assert gap(k,9,t-1)>=0 and gap(k,10,l-1)>=0,(k,t,l)
    for k,t,a in ((6,9,24),(6,11,26),(7,11,31),(7,16,36),(8,14,40)):prove(k,8,t,a)
    adjacent(7,11,10)
    adjacent(8,14,13)
    for a in range(24,60):
        loss=4 if a<26 else 5
        for b in range(7,a+20):assert cap2(6,9,a,b,7)<=(a+b-loss)*Q
        h=up(8,a,a-7)
        z=(h+isqrt(h*h+4*(a+8)*Q*Q)+2)//2
        b=a+20
        assert z+F(2*a*Q,b*(2*b-a-3))<=(a-loss)*Q
def run9(k):
    T,L,U,B,C0,A,D={6:(9,8,200,80,30,26,5),7:(11,11,300,120,80,36,5),8:(14,14,220,100,60,40,9)}[k]
    for b in range(k+1,B):assert compare(k,9,profile(k,A,b,D),U,outercap(k,9,b,U),0,True)
    assert redpair(k,9,profile(k,A,B,D),red(k,U,U-C0),0)
    for c in range(C0):
        a,b=U-2*c-2,U-c
        z=min(U-2*c,(a-c+1)//2)
        assert a>=90 and z>=20
        assert compare(k,9,profile(k,a,b,12 if k==6 else 14),U,exterior(k,9,U,b,True),0,True)
    stats=Counter()
    for t in range(T,U):
        for d in range(1,t+1):
            c=t-d
            N=t+9+min(c,t//L-1)
            a,b=max(24 if k==6 and t<11 else 31 if k==7 and t<16 else A,d-c-2),max(k+1,d)
            Y=exterior(k,9,t,d)
            z=min(d-c,(a-c+1)//2)
            if d>=k:z=max(z,min(d,1+(k-1)**2//2-c,a-k+1))
            ds=[4 if a<26 else D]
            if k==6 and a>=60 and z>=15:ds.append(9)
            if k==7 and a>=36 and b>=26 and z>=14:ds.append(9)
            if k>=7 and a>=90 and z>=20:ds.append(14)
            for x in ds:
                res=compare(k,9,profile(k,a,b,x),t,Y,N)
                if res:
                    stats[x,res]+=1
                    break
            else:raise AssertionError((k,t,d))
    print(k,stats,flush=True)
if __name__=='__main__':
    inputs9()
    for k in range(6,9):run9(k)
