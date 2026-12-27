from third14 import *
from layer11 import valid
from functools import lru_cache
tables={14:[(30,10,7,7),(39,10,7,8),(39,14,20,11),(39,17,25,14),(39,18,27,15),(45,20,30,16),(50,22,35,18),(55,24,40,20),(60,25,40,21),(70,30,45,26),(80,35,40,30),(120,52,7,45),(160,70,7,60)],
15:[(34,11,7,8),(40,11,7,9),(41,14,14,11),(41,16,16,12),(44,18,18,13),(44,18,25,15),(44,19,28,16),(44,20,28,17),(47,23,24,15),(50,24,26,17),(55,25,28,19),(60,27,28,21),(65,30,30,24),(70,32,34,26),(75,35,38,30),(80,36,40,32),(90,40,50,35),(120,52,7,45),(160,70,7,60),(210,100,7,90)]}
lb={14:[(9,32),(11,34),(13,36),(14,37),(16,38),(18,40)],15:[(9,34),(10,35),(11,36),(12,38),(13,39),(15,41),(20,44)]}
js={14:[(40,31,0,2),(40,29,1,1),(40,27,3,0),(40,25,5,-1)],15:[(41,16,0,0),(44,17,4,-1),(44,20,2,0),(44,27,6,0),(44,29,4,2),(44,32,1,4)]}
def layer(r):
    n=r-2
    @cache
    def transition(i,l,u,v):
        e=v*min(u,i*(i+1))
        if i>1:e=min(e,(u+isqrt(u*u+4*u*(i+1)*v*(v-1)))//2)
        return min(5,l)**2*10000//e
    @cache
    def least(i,l,u,f):
        if i>=n or l<=0:return 0
        m=min(l,25)
        ans=(n-i)*(m+1)
        for v in range(1,m+1):
            z=transition(i,l,u,v)
            if z>=v*10000 or f+z>=u*10000:continue
            ans=min(ans,(n-i)*v+least(i+1,l-v,v,z))
        return ans
    count=0
    def step(vs,budget,total,f=0,used=0):
        nonlocal count
        i=len(vs)+1
        u=vs[-1] if vs else 7
        l=total-sum(vs)
        assert i<n and l>0,(r,vs,total)
        for v in range(1 if vs else 13,budget//(n-i)+1):
            z=transition(i,l,u,v)
            left=budget-v*(n-i)
            if z>=v*10000 or f+z>=u*10000 or used+z>=60000 or least(i+1,l-v,v,z)>left:continue
            count+=1
            if valid(6,vs+[v],total):step(vs+[v],left,total,z,used+z)
    a=12
    for t,b in lb[r]:
        while a<b:
            step([],a*n,a+t)
            a+=1
        print(r,t,b,count,flush=True)
    if r==15:
        assert gap(6,16,4)>=0
        layers(6,9,11,9,7)
        for i in range(13,16):
            for j in range(1,31-2*i):assert not valid(6,[i,j],43)
def deeper(n,d,Y):
    a=n-d
    lo=max(d*Q,Y)
    hi=head(14,n,d)
    while hi>lo+1:
        x=(hi+lo)//2
        w=x-d*Q
        if x*w*(x-Y)>=Q*Q*max(min(a+14,2*a-j)*w+j*Q for j in (0,a,max(0,a-14))):hi=x
        else:lo=x
    return hi
def floor2(r,a,z,b0,Y=None):
    B=max(a-z,b0)
    b=a+20
    h=up(r-1,a,a-z) if Y is None else deeper(a,a-z,Y)
    v=rho(h,a+r-1)
    g=a*Q-v-ceil(F(2*a*Q,b*(2*b-a-3)))
    for i in range(B,b):
        x=head(r-1,a+i,i) if Y is None else deeper(a+i,i,h)
        p=(a+i)*Q-x-min(x,v)
        if 2*i>a+3:p=max(p,a*Q-v-(2*a*Q-1)//(i*(2*i-a-3))-1)
        g=min(g,p)
    return g
def third(r):
    for A,d,c,j in js[r]:
        stats=Counter()
        for a in [0,*range(A,180)]:
            start=max(r-4,min(d-c,(a-c+1)//2)) if a else d-c
            for z in range(start,a or 100):
                delta=floor2(r,a,z,d) if a else analytic(z)*Q
                g=delta-j*Q
                assert g>=3*Q
                for q in range(1,1+(min(z,a-z) if a else z)):
                    y=z-q
                    if y<min(16-c,z-5):stats[0]+=1;continue
                    H=head(r-1,z,q)
                    def check(v):
                        if (v-H)*(v-2*Q)>=(3*z+2)*Q**2-H*Q:return 1
                        h=min(q,y,max(5,y+c-12)) if r==15 else min(q,y)
                        if q>2 and verify(v,y,q,up(r-1,y,h),j):return 2
                    s=check(g)
                    if not s:
                        assert r==15 and a and check(max(g,floor2(r,a,z,d,H)-j*Q)),(r,a,z,q,c,j)
                        s=3
                    stats[s]+=1
        print(r,d,c,stats,flush=True)
def second(r):
    m=100 if r==14 else 120
    l=40 if r==14 else 45
    for A,z,B,D in tables[r]:
        for a in range(A,m):assert deficit(r,a,z,B)>=D,(r,a,z,B,D)
        if A>=120:
            assert A>=2*D+30 and z>=D+7
            continue
        if z in (10,11):
            e=F(39,4) if z==10 else F(107,10)
            assert z-F(2*z,m-2*z)>=e and z-F(2*z,m-z+1)>=e
        else:e=z-1-F(2*(z-1),m-z+2)
        assert F(m+r-1,m-e)+F(2*m,(m-l+1)*(m-2*l-1))<=e-D
    for z,b in [(26,2),(50,3)]:
        assert F(2*z,180-2*z)+F(194,180-z)+F(360,(180-z)*(177-2*z))<b
    assert 1+F(138,112)+F(194,110)+F(360,110*37)<5
def run(r):
    layer(r)
    second(r)
    third(r)
    U,B,C0,A,D=(350,150,80,39,8) if r==14 else (400,200,100,44,9)
    for b in range(7,B):assert compare(6,r,profile(6,A,b,D),U,outercap(6,r,b,U),0,True)
    assert redpair(6,r,profile(6,A,B,D),red(6,U,U-C0),0)
    for c in range(C0):
        a,b=U-2*c,U-c
        z=min(a,(a-c+1)//2)
        assert a>=120 and z>=52
        if c<=6:assert a>=180 and z>=100
        x=45 if r==14 or z<70 else 60 if c>6 else 90
        assert x<90 or a>=210
        assert compare(6,r,triple(6,a,b,x,4 if c<=6 else None),U,exterior(6,r,U,b,True),0,True)
    st=Counter()
    for t in range(9,U):
        for d in range(1,t+1):
            c=t-d
            N=t+r+min(c,t//(9 if r==14 else 5)-1)
            A,B=max(d-c,max(a for u,a in lb[r] if t>=u)),max(7,d)
            Y=exterior(6,r,t,d)
            def test(X):
                assert min(x[-1] for x,s in X)>=W
                return all(sum(cyc(i,j,r,N,r-1) for i,j in zip(x,y[::-1]))<=2*(s+(t+15)*W) for x,s in X for y in Y)
            def z(a):return max(r-4,min(d-c,(a-c+1)//2))
            def F0(a):return max((f for u,v,w,f in js[r] if a>=u and d>=v and c<=w),default=None)
            def group(a,b):
                for u,j,v,D in sorted(tables[r],key=lambda row:-row[-1]):
                    if a>=u and B>=v and z(a)>=j:
                        if test(triple(6,a,b,D,F0(a))):return True
                        if r==15:return False
                return False
            if group(A,B):st['group']+=1;continue
            limit=next(u for u in ([35,39,40,45,50,55,60,70,80] if r==14 else [37,39,41,44,47,50,55,60]) if u>A and group(u,B))
            st[limit]+=1
            for a in range(A,limit):
                for b in range(B,a+t):
                    if r==15 and F0(a)!=None and group(a,b):st['retest']+=1;continue
                    X=two(6,r,a,b,z(a))
                    if test([(x,(a+b)*W) for x in X]):st['fixed']+=1;continue
                    assert not c and clq(r,a,b,t,X)
                    st['clique']+=1
    print(r,st,flush=True)
if __name__=='__main__':
    cyc=lru_cache(120000)(cyc)
    run(14);run(15)

