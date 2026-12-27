from range109 import *
def six():
    counts=Counter()
    def step(v,left,q):
        if len(v)==6:
            counts[0]+=1
            es=[x*y for x,y in zip([6]+v,v)]
            vals=[F(81,4*i) for i in es]+[0]
            for i in (1,2):
                w=[x+y for x,y in zip(vals,vals[1:])]
                for j in range(1,6):
                    s=min(sum(w[:j]),sum(w[j:]),5)
                    z=int(s)
                    vals[j]=max(9,z*(10-z)+(9-2*z)*(s-z))**2*F(1,4*es[j])
                if any(4*(x+y)>=m for x,y,m in zip(vals,vals[1:],v)):return
                counts[i]+=1
            raise AssertionError(v)
        m=v[-1] if v else 6
        for n in range(1,left-4+len(v)):
            e=m*n
            if e*n<=81 or v and m*q*e<=81*(q+e):continue
            step(v+[n],left-n,e)
    step([],43,0)
    print(counts,flush=True)
rows10=[(9,66,12,17,F('10.5')),(15,58,21,23,18),(17,65,21,25,19),(22,100,26,30,24),(25,80,33,34,28),(29,100,33,37,31),(40,140,44,48,42),(60,230,64,68,62)]
def run10(k,A,T,L):
    assert gap(k,10,T-1)>=0 and gap(k,11,L-1)>=0
    def N(t,c):return t+10+min(c,t//L-1)
    if k>=14:
        assert (9*(1+(k-1)**2//2)+9)//10>=A
        for t in range(T,250):assert coarse(k,10,A,k+1,t,0,N(t,t-1))
        assert coarse(k,10,A,k+1,250,66) and coarse(k,10,118,185,250,0)
        return
    prove(k,10,T,A)
    if k>=12:
        for t in range(T,500 if k==13 else 124):
            def step(l,h):
                if coarse(k,10,max(A,2*l-t-2),max(k+1,l),t,t-h,N(t,t-l)):return
                assert l<h
                m=(l+h)//2
                step(l,m);step(m+1,h)
            step(1,t)
        assert redpair(k,10,sx(k,300,401,60),red(k,500,500),0)
        if k==13:
            assert coarse(k,10,A,14,500,100)
            return
        assert redpair(k,10,sx(k,A,13,9),red(k,500,400),0)
        assert fixed(k,10,A,69,500,shifted(k,500,400,29),0)
    else:
        for u,n,h,B,D in [(300,N(499,498),80,125,25),(500,0,150,220,29)]:
            assert redpair(k,10,sx(k,A,B,9),red(k,u,u-h),n)
            assert fixed(k,10,A,B,u,shifted(k,u,u-h,D),n)
            for b in range(k+1,B):combined(k,10,A,b,u,outercap(k,10,b,u),n)
            for c in range(h):
                a=u-2*c-2
                assert a>=100 and min(u-2*c,(a-c+1)//2)>=26
                assert compare(k,10,sx(k,a,u-c,22),u,exterior(k,10,u,u-c,True),0,True)
    stats=Counter()
    for t in (range(124,500) if k==12 else range(T,300)):
        n=N(t,t-1)
        def x(l,h):
            d=t-h
            a,b=max(A,d-h-2),max(k+1,d)
            z=max(12,min(d-h,(a-h+1)//2),min(d,1+(k-1)**2//2-h,a-k+1) if d>=k else 0)
            D=max(i for i,u,j,_,_ in rows10 if i not in (15,25) and a>=u and z>=j)
            X=sx(k,a,b,D)
            if t>=C(k,2) and redpair(k,10,X,red(k,t,t-l),n):stats['red']+=1;return
            if l==h:
                assert k<=11 and compare(k,10,X,t,exterior(k,10,t,d),n,True)
                stats['ext']+=1;return
            m=(l+h)//2
            x(l,m);x(m+1,h)
        x(0,t-1)
        if k==12:
            assert fixed(k,10,A,69,t,shifted(k,t,t-58,15),n)
            continue
        if t>=108:assert fixed(k,10,A,A-11,t,shifted(k,t,t-100,25),n)
        for c in range(A-22,100 if t>=108 else t):
            d=t-c
            a=max(A,d-c-2)
            b=max(a-11,d)
            if c<a-22:continue
            if d<=31:Y=exterior(k,10,t,d)
            else:
                J=2*F(inv(t,d),W)
                if 2*d>c+3:
                    H=F(inv(c,min(c-33,d)),W)
                    J=min(J,d+H+(c+10)/H+F(2*c,d*(2*d-c-3)))
                D=min(29,t//4-2,c//2-3,int(t-J))
                assert D>0
                Y=shifted(k,t,d,D)
            assert fixed(k,10,a,b,t,Y,n),(k,t,c)
            stats[d<=31]+=1
    print(k,stats,flush=True)
if __name__=='__main__':
    estimates(11,rows10)
    six()
    for data in zip(range(10,17),(66,75,80,80,77,90,102),(20,23,26,29,32,36,39),(19,22,26,29,32,36,39)):
        run10(*data)
        print(data,flush=True)
