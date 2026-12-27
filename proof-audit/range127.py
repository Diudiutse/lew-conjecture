from range126 import *
table12=[(9,34,8,13),(10,39,8,13),(11,42,140,13),(12,40,8,16),(14,45,8,20),(15,46,140,17),(17,50,8,21),(19,55,8,24),(22,60,8,27),(25,70,8,30),(30,80,8,35),(38,100,8,43),(45,120,8,52),(60,160,8,70),(75,200,8,85),(90,230,8,100),(120,300,8,135)]
limits={7:[(0,3),(5,1),(8,0)],8:[(0,6),(8,3),(10,2)]}
def rho(x,h,b=0):return (x+b*Q+isqrt((x-b*Q)**2+4*h*Q*Q)+2)//2
def lower(k,a,d,c):
    return max(13 if k==7 else 17,min(d-c,(a-c+1)//2),min(d,1+(k-1)**2//2-c,a-k+1) if d>=k else 0)
def grid12():
    p=q=0
    for D,A,B,J in table12:
        for a in range(A,120):
            for b in range(B,a+20):
                p+=1
                assert cap2(7,12,a,b,J)<=(a+b-D)*Q
            q+=1
            b=max(B,a+20)
            assert rho(up(11,a,a-J),a+11)+F(2*a*Q,b*(2*b-a-3))<=(a-D)*Q
    print(p,q,flush=True)
def three(k,A,d):
    for c,D in limits[k]:
        st=Counter()
        y=2+(k-1)**2//2-c
        for a in range(A,300):
            l=d
            while 3*inv(a+l,l)<=(a+l-D)*W:l+=1
            for p in range(1,1+a-max(lower(k,a,d,c),y+1)):
                b=max(l,p)
                z=a-p
                q=min(p,z-y)
                assert q>0
                x=head(11,a,p)
                v=max(x,min(2*x,cap2(k,12,z,p,z-q)))
                m=(a-D)*Q-rho(x,a+11)
                if 3*b>a+6 and (m-rho(v-x,a+11))*b*(3*b-a-6)>=3*a*Q:
                    st[1]+=1;continue
                h=up(11,z,q)
                u=m-rho(h,4*z,2)
                assert (u-Q)*(b+2)>=2*a*Q or 2*b>a+3 and u*b*(2*b-a-3)>=2*a*Q,(k,a,b,p)
                st[2]+=1
        print(k,c,D,st,flush=True)
def ok(k,X,t,Y,N):
    assert N>=23 and all(x[-1]>=W for x,s in X)
    return all(sum(cyc(i,j,12,N,11) for i,j in zip(x,y[::-1]))<=2*(s+(t+C(k,2))*W) for x,s in X for y in Y)
def run(k):
    T,L,A,d0,U,D0=(11,10,42,30,350,11) if k==7 else (13,13,46,40,450,15)
    assert gap(k,12,T-1)>=0 and gap(k,13,L-1)>=0
    if k==7:prove(7,10,11,36)
    prove(k,10,16 if k==7 else T,A)
    layers(k,T,13 if k==7 else 17,9,4)
    for t in range(T,26 if k==7 else 33):
        X=profile(k,47 if k==7 else 54,d0,10)
        for d in range(1,t+1):assert ok(k,X,t,exterior(k,12,t,d),12+t+min(t-d,t//L-1))
    three(k,A,d0)
    for b in range(k+1,220):assert compare(k,12,profile(k,A,b,9 if b<140 else D0),U,outercap(k,12,b,U),0,True)
    for a,c in [(70,60),(A,150)]:assert redpair(k,12,profile(k,a,220,D0),red(k,U,U-c),0)
    for c in range(60):
        a,b=U-2*c,U-c
        z=min(a,(a-c+1)//2)
        assert a>=160 and z>=70
        J=None
        if c<=(8 if k==7 else 12):
            assert a>=300 and z>=135
            J=min(5,7-c) if k==7 else min(10,12-c)
        assert compare(k,12,triple(k,a,b,60,J),U,exterior(k,12,U,b,True),0,True)
    st=Counter()
    for t in range(T,U):
        def step(l,h):
            c=t-l
            a,b=max(36 if k==7 and t<16 else A,l-c),max(k+1,l)
            N=12+t+min(c,t//L-1)
            if l==h:Y=exterior(k,12,t,l)
            elif t>=28:
                Y=[]
                for x,y,q,s in red(k,t,h):
                    assert s==t*W
                    Y.append((x,y)+(q,)*(k-2))
            else:Y=[]
            def test(a,J=None):
                for D,u,v,j in reversed(table12):
                    if a<u or b<v or lower(k,a,l,c)<j:continue
                    try:X=triple(k,a,b,D,J)
                    except AssertionError:continue # unused nonmonotone profiles
                    if ok(k,X,t,Y,N):return True
            if Y and test(a):st[l==h]+=1;return h-l+1
            if l<h:
                m=(l+h)//2
                return step(l,m)+step(m+1,h)
            assert a>=A and l>=d0
            big=l>=64 and lower(k,max(a,300),l,c)>=105
            if not big:assert a<300 and test(300);st['split']+=1
            J=max(j for u,j in limits[k] if c<=u)
            assert any(test(a,j) for j in range(J,-3,-1)),(k,t,l)
            st['third']+=1
            return 1
        assert step(1,t)==t
    print(k,st,flush=True)
if __name__=='__main__':
    grid12()
    run(7)
    run(8)
