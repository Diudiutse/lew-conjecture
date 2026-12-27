"""The 19-face exterior block. All costs and comparisons are rational."""
from check_fifth_17_18 import R,corners,frontier,edge,comb,worst

def second_bound(n,s,t,q):
    z=n-s
    for j in range(2,n+1):
        a=edge(z,max(j,t))
        E=comb(s,2)+a+2*z
        W=n+2*E-q*q/2
        if W<=(j-2)**2:continue
        B=n+6*E+6*comb(s,3)+2*(t+1)*a-6*comb(j,3)
        V=q**3/4-B
        assert V>0 and V*V>=W**3,(n,s,t,j,q,E,V,W)

def gram():
    # For alpha = 3/10, trace minus the mandatory tail mass.
    for v in range(5,20):
        for w in range(v+1):
            rho=R(22,5)-R(3,5)*v-R(2,5)*w+R(7,10)*min(w,v-5)
            if rho<=0:continue
            assert v<=9
            count=14-v
            assert rho<2
            if w:
                assert rho<R(13,10)
                assert R(3,5)*count>=rho*(1+R(3,20)*w/(R(13,10)-rho))
            else:assert R(3,5)*count>=rho

def verify():
    if not __debug__:raise RuntimeError("Enable assertions")
    gram()
    n,g=19,16
    caps=[13,19,22,26,31]
    graph=corners(caps)
    print("Graph",n,len(graph),caps,flush=True)
    covered=set()
    for a,b,U,w,second in [(1,5,R(87,10),R(12),0),
        (6,6,R(933,100),R(12),0),(7,7,R(10),R(12),0),
        (8,8,R(1071,100),R(12),0),(9,9,R(229,20),R(59,5),0),
        (9,9,R(229,20),R(49,4),1),(10,10,R(58,5),R(47,4),0),
        (10,10,R(58,5),R(61,5),1),(11,11,R(23,2),R(49,4),0),
        (12,12,R(61,5),R(119,10),0),(13,13,R(131,10),R(11),0),
        (14,14,R(141,10),R(21,2),0),(15,15,R(1503,100),R(103,10),0),
        (16,16,R(801,50),R(497,50),0),(17,17,R(851,50),R(54,5),0),
        (18,18,R(19),R(123,10),0),(19,19,R(19),R(12),0)]:
        alpha=R(3,10) if a in range(13,19) else R(1,2)
        loss={1:0,6:R(29,20),7:R(5,2)}.get(a,(2-2*alpha)*(a-4))
        if a==13:loss-=R(7,5)
        D=3*n-loss-R(5*second,2)
        Q=R(22)
        if 6<=a<=10 and not second:
            Q=R([203,204,207,207,209][a-6],10)
            second_bound(n,a,a if a<=8 else 6,Q-2)
        for s in range(a,b+1):
            z=n-s
            covered.add((s,second))
            if U==n:continue
            if U>=s and (U-1)*(U+1-s)>=2*(n-1):continue
            assert U>=max(s,z+2) and (U-s)*(U-z-2)>=R(z,s),(n,s)
        if a>=18:
            outer=[tuple(map(R,row)) for row in (
                [(20,1,1,1,1)] if a==19 else [(20,2,1,1,1),(19,3,1,1,1)])]
        else:
            ub=[U+1,Q]+([R(73,3),R(76,3),R(79,3)] if a==17 else [25,29,34])
            outer=frontier(corners(ub))
        gap=g+n+10-worst(graph,outer,w,alpha)-D/w
        assert isinstance(gap,R) and gap>=0,(a,b,gap)
        print(n,a,b,second,U,Q,w,alpha,D,len(outer),gap,flush=True)
    assert covered=={(s,0) for s in range(1,n+1)}|{(9,1),(10,1)}

if __name__=='__main__':verify()
