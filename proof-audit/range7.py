from range76 import *
from range6 import shifted
def run77():
    for a in range(32,166):
        c=max(90,163-a)
        if a>=52:assert coarse(7,7,a,165,350,c)
        else:
            assert c-a>=15 and 165-a-4>=15 and c>=60
            Y=[x for x,s in shifted7(7,c,350-c,9)]
            assert fixed(7,7,a,165,350,Y,0)
    for b in range(8,165):tail(7,7,32,b,350)
    for c in range(90):
        a,b=348-2*c,350-c
        assert min(350-2*c,(a-c+1)//2)>=15
        assert compare(7,7,shifted7(7,a,b,9),350,exterior(7,7,350,b,True),0,True)
    stats=Counter()
    for t in range(12,350):
        for d in range(1,t+1):
            c=t-d
            N=t+7+min(c,t//11-1)
            a,b=max(29 if t<16 else 32,d-c-2),max(8,d)
            Y=exterior(7,7,t,d)
            z=max(0,min(d-c,(a-c+1)//2),min(6,(a-c)//2),min(d,19-c,a-6) if d>=7 else 0)
            for D,A,Z in [(0,0,0),(2,29,6),(5,32,10)]:
                if a<A or z<Z:continue
                ans=compare(7,7,shifted7(7,a,b,D) if D else smallx(7,a,b),t,Y,N)
                if ans:
                    stats[D,ans]+=1
                    break
            else:raise AssertionError((t,d))
    print(7,stats,flush=True)
def run7(k,T,L,A):
    def N(t,c):return 7+t+min(c,t//L-1)
    if k>=11:
        for t in range(T,150):assert coarse(k,7,A,k+1,t,0,N(t,t-1))
        assert coarse(k,7,A,k+1,150,40) and coarse(k,7,70,111,150,0)
        return
    def cap(a,b,t,c,Y,n,D):
        assert min(t-2*c,(a-c+1)//2)>=(15 if D==9 else 10)
        assert a>=(60 if D==9 else 32)
        X=shifted(k,a+b,b,D)
        return all(sum(cost(i,j,7,n) for i,j in zip(x,y[::-1]))<=2*W*(a+b+t+C(k,2)) for x in X for y in Y)
    for c in range(40):
        assert cap(148-2*c,150-c,150,c,exterior(k,7,150,150-c,True),0,9)
    for u,v,B in ((150,199,65),(200,349,90),(350,0,170)):
        n=N(v,v-1) if v else 0
        for a in range(A,B+1):assert coarse(k,7,a,B,u,max(40,B-a-2),n)
        for b in range(k+1,B):
            h=ceil(F(inv(u,b)*Q,W))*(W//Q)
            assert h>=(k-1)*W and u>=C(k,2) and (b-2)**2+8*(u-1)>=4*k*k
            combined(k,7,A,b,u,profiles(k,u,1,h),n)
    stats=Counter()
    def visit(t,d,m):
        c=t-d
        a,b=max(A,d-c-2),max(k+1,d)
        n=N(t,c)
        if coarse(k,7,a,b,t,t-m,n):return
        if d<m:
            j=(d+m)//2
            visit(t,d,j)
            visit(t,j+1,m)
            return
        Y=exterior(k,7,t,d)
        stats['single']+=1
        if fixed(k,7,a,b,t,Y,n):return
        if a>=max(60,c+30) and t-2*c>=15 and cap(a,b,t,c,Y,n,9):stats[9]+=1;return
        if a>=max(37,c+20) and b>=28 and t-2*c>=10 and cap(a,b,t,c,Y,n,5):stats[5]+=1;return
        assert (k,t,d,a,b)==(8,15,2,37,9)
        for i in range(3):assert fixed(k,7,39-i,9+i,t,Y,n)
        for i,j in [(37,9),(38,9),(37,10)]:
            assert both(k,7,i+j,t,full(k,6,i+j,j),Y,n,stats)
    for t in range(T,150):visit(t,1,t)
    print(k,stats,flush=True)
if __name__=='__main__':
    run77()
    for k,(t,l) in enumerate(zip([14,17,20,23,27,30],[14,17,20,23,26,30]),8):
        run7(k,t,l,[37,46][k-8] if k<=9 else near(k,7))
