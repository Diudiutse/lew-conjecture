from range8 import *
def verify(k,T,L):
    A=50 if k==9 else near(k,8)
    def N(t,c):return 8+t+min(c,t//L-1)
    if k>=12:
        for t in range(T,200):assert coarse(k,8,A,k+1,t,0,N(t,t-1))
        assert coarse(k,8,A,k+1,200,50) and coarse(k,8,100,151,200,0)
        return
    stats=Counter()
    for u,v,h,B in [(200,249,50,90),(250,349,70,115),(350,499,90,165),(500,0,150,240)]:
        n=N(v,v-1) if v else 0
        for a in range(A,B+1):
            c=max(h,B-a-2)
            if coarse(k,8,a,B,u,c,n):continue
            assert a<B and c>=65 and min(c-a,B-a-4)>=19
            stats['outer']+=1
            assert fixed(k,8,a,B,u,shifted(k,u,u-c,14),n)
        for b in range(k+1,B):combined(k,8,A,b,u,outercap(k,8,b,u),n)
        for c in range(h):
            a,b=u-2*c-2,u-c
            assert a>=65 and min(u-2*c,(a-c+1)//2)>=19
            assert compare(k,8,[(x,(a+b)*W) for x in shifted(k,a+b,b,14)],u,exterior(k,8,u,b,True),0,True)
    def visit(t,d,m):
        c=t-d
        a,b=max(A,d-c-2),max(k+1,d)
        n=N(t,c)
        if coarse(k,8,a,b,t,t-m,n):return
        if d<m:
            j=(d+m)//2
            visit(t,d,j)
            visit(t,j+1,m)
            return
        stats['single']+=1
        Y=exterior(k,8,t,d)
        if fixed(k,8,a,b,t,Y,n):return
        z=max(min(d-c,(a-c+1)//2),min(d,1+(k-1)**2//2-c,a-k+1) if d>=k else 0)
        for D,U,J in [(5,32,10),(9,50,15)]:
            if a>=U and z>=J and compare(k,8,[(x,(a+b)*W) for x in shifted(k,a+b,b,D)],t,Y,n,True):
                stats[D]+=1
                return
        raise AssertionError((k,t,d))
    for t in range(T,200):visit(t,1,t)
    print(k,stats,flush=True)
if __name__=='__main__':
    for k,(t,l) in enumerate(zip([17,20,23,26,30,33],[17,20,23,26,29,33]),9):verify(k,t,l)
