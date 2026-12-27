from range9 import *
from itertools import combinations
def five():
    count=0
    for v in combinations(range(1,30),5):
        ns=[j-i for i,j in zip((0,)+v,v)]
        e=[i*j for i,j in zip([6]+ns,ns)]
        if any(64*(e[i]+e[i+1])>=ns[i]*e[i]*e[i+1] for i in range(4)) or 64>=e[-1]*ns[-1]:continue
        count+=1
        q=[F(16,i) for i in e]+[0]
        w=[x+y for x,y in zip(q,q[1:])]
        for j in range(1,5):
            s=min(sum(w[:j]),sum(w[j:]),F(9,2))
            z=int(s)
            q[j]=max(8,z*(9-z)+(8-2*z)*(s-z))**2*F(1,4*e[j])
        assert any(4*(x+y)>=m for x,y,m in zip(q,q[1:],ns))
    print('five',count,flush=True)
rows=[(7,54,10,15,F('8.6')),(9,54,15,17,13),(14,65,19,22,17),(17,65,21,25,19),(36,170,41,44,39)]
def second():
    for D,u,j,l,e in rows:
        assert l>=D+6 and (u-l+2)**2+8*(u-1)<=(u-D)**2
        assert u>2*l+1 and 1+F(2*(j-1),u-j+2)<=j-e
        assert F(u+9,u-e)+F(2*u,(u-l+1)*(u-2*l-1))<=e-D
def sx(k,a,b,D):
    return [(x,(a+b)*W) for x in shifted(k,a+b,b,D)]
def run(k,A,T,L):
    def N(t,c):return 9+t+min(c,t//L-1)
    if k>=13:
        for t in range(T,200):assert coarse(k,9,A,k+1,t,0,N(t,t-1))
        assert coarse(k,9,A,k+1,200,51) and coarse(k,9,98,150,200,0)
        return
    prove(k,9,T,A)
    if k==12:
        def visit(t,d,m):
            if coarse(k,9,max(A,2*d-t-2),max(k+1,d),t,t-m,N(t,t-d)):return
            assert d<m
            mid=(d+m)//2
            visit(t,d,mid)
            visit(t,mid+1,m)
        for t in range(T,350):visit(t,1,t)
        assert coarse(k,9,A,k+1,350,90) and redpair(k,9,sx(k,170,261,36),red(k,350,350),0)
        return
    for u,v,h,B in [(250,499,65,110),(500,0,150,220)]:
        n=N(v,v-1) if v else 0
        assert redpair(k,9,sx(k,A,B,7),red(k,u,u-h),n)
        assert fixed(k,9,A,B,u,shifted(k,u,u-h,17),n)
        for b in range(k+1,B):combined(k,9,A,b,u,outercap(k,9,b,u),n)
        for c in range(h):
            a=u-2*c-2
            assert a>=65 and min(u-2*c,(a-c+1)//2)>=21
            assert compare(k,9,sx(k,a,u-c,17),u,exterior(k,9,u,u-c,True),0,True)
    stats=Counter()
    for t in range(T,250):
        n=N(t,t-1)
        if t>=56:assert redpair(k,9,sx(k,A,k+1,7),red(k,t,t-55),n)
        for c in range(min(t,55)):
            d=t-c
            a,b=max(A,d-c-2),max(k+1,d)
            z=max(10,min(d-c,(a-c+1)//2),min(d,1+(k-1)**2//2-c,a-k+1) if d>=k else 0)
            D=max(l for l,x,y,_,_ in rows[:4] if a>=x and z>=y) if t>=30 else 7
            stats[D]+=1
            assert compare(k,9,sx(k,a,b,D),t,exterior(k,9,t,d),n,True),(k,t,d,D)
        if t>=75:assert fixed(k,9,A,A-9,t,shifted(k,t,t-65,17),n)
        for c in range(A-19,min(65,t) if t>=75 else t):
            d=t-c
            a=max(A,d-c-2)
            if c<a-19:continue
            b=max(a-9,d)
            if fixed(k,9,a,b,t,exterior(k,9,t,d),n):
                stats['normal']+=1
                continue
            assert c>=35 and cap2(k,10,c,d,21)<=(t-14)*Q
            assert fixed(k,9,a,b,t,shifted(k,t,d,14),n)
            stats['outer']+=1
    print(k,stats,flush=True)
if __name__=='__main__':
    five()
    second()
    for k,(A,T,L) in enumerate(zip((54,66,66,66,65,76,88),(17,20,23,26,29,33,36),(17,20,23,26,29,32,36)),9):
        assert A<=near(k,9) or k<=12
        run(k,A,T,L)
