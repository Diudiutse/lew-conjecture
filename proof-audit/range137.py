from range127 import *
def grid13():
    p=q=0
    for D,A,B,J in tab:
        for a in range(A,120):
            for b in range(B,a+20):
                p+=1
                assert cap2(7,13,a,b,J)<=(a+b-D)*Q
            q+=1
            b=max(B,a+20)
            assert rho(up(12,a,a-J),a+12)+F(2*a*Q,b*(2*b-a-3))<=(a-D)*Q
    print(p,q,flush=True)
def three(k):
    for A,d,c,D in lim[k]:
        st=Counter()
        y=3+(k-1)**2//2-c
        for z in range(40,100):assert 4*Q+rho(up(12,z,z-y),4*z,2)<=(z-D)*Q
        for a in range(A,300):
            l=d
            while 3*inv(a+l,l)<=(a+l-D)*W:l+=1
            for p in range(1,1+a-max(lower(k,a,d,c),y+1)):
                b=max(l,p)
                z=a-p
                q=min(p,z-y)
                assert q>0
                x=head(12,a,p)
                v=max(x,min(2*x,cap2(k,13,z,p,z-q)))
                m=(a-D)*Q-rho(x,a+12)
                if 3*b>a+6 and (m-rho(v-x,a+12))*b*(3*b-a-6)>=3*a*Q:
                    st[1]+=1;continue
                h=up(12,z,q)
                u=m-rho(h,4*z,2)
                assert (u-Q)*(b+2)>=2*a*Q or 2*b>a+3 and u*b*(2*b-a-3)>=2*a*Q,(k,a,b,p)
                st[2]+=1
        print(k,c,D,st,flush=True)
tab=[(9,34,8,13),(10,39,8,13),(11,42,140,13),(12,41,8,16),(14,45,8,20),(15,46,140,17),(15,52,30,17),(17,46,28,20),(17,51,8,21),(18,46,35,21),(19,46,40,22),(19,55,8,24),(21,50,40,25),(22,52,45,25),(22,61,8,27),(25,70,8,30),(26,60,50,30),(28,65,60,32)]+table12[-7:]
lim={7:[(46,26,0,3),(46,30,0,4),(46,26,5,2),(46,35,8,1),(46,35,9,0),(46,40,12,-1),(70,65,0,5),(70,65,5,3)],8:[(52,33,0,6),(52,33,7,3),(52,33,10,2),(52,33,14,1),(70,65,1,9),(70,65,8,5),(70,65,10,4),(70,65,14,2)]}
def cycle(k,X,t,Y,N):
    assert N>=23 and all(x[-1]>=W for x,s in X)
    return all(sum(cyc(i,j,13,N,12) for i,j in zip(x,y[::-1]))<=2*(s+(t+C(k,2))*W) for x,s in X for y in Y)
def run13(k):
    T,A,d0,D0,J,C0=(10,46,26,11,19,12) if k==7 else (13,52,33,15,25,14)
    assert gap(k,13,T-1)>=0 and gap(k,14,T-1)>=0
    for r,t,a in ([(10,10,35),(10,16,42),(11,23,46)] if k==7 else [(10,13,46),(10,19,52)]):prove(k,r,t,a)
    layers(k,T,13 if k==7 else 17,9,5)
    for t in range(T,J+k+1):
        X=profile(k,A,d0,12 if k==7 else 15)
        for d in range(1,t+1):assert cycle(k,X,t,exterior(k,13,t,d),13+t+min(t-d,t//T-1))
    three(k)
    for b in range(k+1,245):assert compare(k,13,profile(k,A,b,9 if b<140 else D0),500,outercap(k,13,b,500),0,True)
    for a,b,D,c in [(150,245,D0,170),(162,331,D0,136),(230,365,38,60)]:assert redpair(k,13,profile(k,a,b,D),red(k,500,500-c),0)
    assert compare(k,13,profile(k,A,245,D0),500,[y for y,s in profile(k,170,330,8)],0,True)
    def high(c):return min(10 if k==7 else 16,J-c)
    for c in range(60):
        a,b=500-2*c,500-c
        assert min(a,b)>=300 and (a-c+1)//2>=135
        assert compare(k,13,triple(k,a,b,120,high(c) if c<=C0 else None),500,exterior(k,13,500,b,True),0,True)
    st=Counter()
    for t in range(T,500):
        amin=(35 if t<16 else 42 if t<23 else 46) if k==7 else 46 if t<19 else 52
        def step(l,h):
            c=t-l
            a,b=max(amin,l-c),max(k+1,l)
            N=13+t+min(c,t//T-1)
            if l==h:Y=exterior(k,13,t,l)
            elif t>=28:
                Y=[]
                for x,y,q,s in red(k,t,h):
                    assert s==t*W
                    Y.append((x,y)+(q,)*(k-2))
            else:Y=[]
            def test(a,j=None):
                for D,u,v,z in reversed(tab):
                    if a<u or b<v or lower(k,a,l,c)<z:continue
                    try:X=triple(k,a,b,D,j)
                    except AssertionError:continue
                    if cycle(k,X,t,Y,N):return True
                    if l<h:return False
                    if (k,t,l) in [(7,10,2),(7,11,2)] and compare(k,13,X,t,Y,N):return True
            if Y and test(a):st[l==h]+=1;return h-l+1
            if l<h:
                m=(l+h)//2
                return step(l,m)+step(m+1,h)
            assert a>=A and l>=d0 and c<=C0
            if a>=300:
                assert l>=300 and lower(k,a,l,c)>=135
                j=high(c)
            else:
                j=max(f for u,v,w,f in lim[k] if a>=u and l>=v and c<=w)
                if l>=60:assert lower(k,300,l,c)>=40
                else:assert test(300);st['split']+=1
            assert any(test(a,i) for i in range(j,-3,-1)),(k,t,l)
            st['third']+=1
            return 1
        assert step(1,t)==t
    print(k,st,flush=True)
if __name__=='__main__':
    grid13()
    run13(7)
    run13(8)
