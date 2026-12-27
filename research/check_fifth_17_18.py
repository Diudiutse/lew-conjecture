"""Two-spectrum certificates for 17 and 18 exterior faces. Exact arithmetic."""
from check_fifth_two_spectra import R,comb,corners,frontier,permutations
from check_fifth_layers import edge
from functools import lru_cache

@lru_cache(None)
def cost(l,b,w,alpha):
    t=w/(1+alpha*l)
    v=b-l+t
    return l-1+(max(0,v)**2-max(0,v-2*t)**2)/(4*t)

def worst(graph,outer,w,alpha):
    choices={p for v in outer for p in permutations(v)}
    vals=set(b for v in outer for b in v)
    def scores():
        for row in graph:
            tab=[{b:cost(l,b,w,alpha) for b in vals} for l in row]
            for p in choices:
                yield sum(T[b] for T,b in zip(tab,p))
    return max(scores())

def rows(n):
    # Largest exterior ridge degree interval, upper bound for mu_1, weight.
    if n==17:
        return [(1,5,R(17,2),R(35,3)),(6,6,R(9),R(35,3)),(7,7,R(97,10),R(35,3)),
                (8,8,R(21,2),R(35,3)),(9,9,R(56,5),R(23,2)),(10,10,R(107,10),R(23,2)),
                (11,11,R(56,5),R(23,2)),(12,12,R(121,10),R(11)),(13,13,R(261,20),R(21,2)),
                (14,14,R(1403,100),R(10)),(15,15,R(751,50),R(10)),(16,16,R(17),R(11)),
                (17,17,R(17),R(12))]
    assert n==18
    return [(1,5,R(43,5),R(35,3)),(6,6,R(1833,200),R(59,5)),(7,7,R(197,20),R(12)),
            (8,8,R(1056,100),R(12)),(9,9,R(1131,100),R(1185,100)),(10,10,R(11),R(12)),
            (11,11,R(57,5),R(12)),(12,12,R(61,5),R(23,2)),(13,13,R(131,10),R(11)),
            (14,14,R(351,25),R(10)),(15,15,R(751,50),R(10)),(16,16,R(801,50),R(19,2)),
            (17,17,R(18),R(11)),(18,18,R(18),R(12))]

def cross_bound(n,s,alpha):
    if alpha==R(1,2):
        loss=R(0) if s<=5 else R(29,20) if s==6 else R(5,2) if s==7 else R(s-4)
    else:
        assert 0<=alpha<R(1,2) and s>=5
        loss=(2-2*alpha)*(s-5)
    return 3*n-loss

def exterior(n,s,U):
    if n==s:return [(R(n+1),R(1),R(1),R(1),R(1))]
    if n==s+1:return [tuple(map(R,v)) for v in [(n+1,2,1,1,1),(n,3,1,1,1)]]
    ub=[U+1]+[n+comb(i+1,2) for i in range(2,6)]
    if s==n-2:
        assert (R(13,3)-1)**2>=11
        ub[2:]=[s+R(13,3)+i for i in range(3,6)]
    if (n,s)==(18,7):
        for j in range(2,n+1):
            E=comb(s,2)+2*(n-s)+edge(n-s,max(s,j))
            assert n+2*E-(j-2)**2<=174
        assert R(187,10)**2>=348
        ub[1]=R(207,10)
    return frontier(corners(ub))

def verify(n):
    if not __debug__:raise RuntimeError("Enable assertions")
    g=35-n
    caps=[14]+[g+comb(i+1,2) for i in range(2,6)]
    assert all(i*caps[i]<(i+1)*caps[i-1] for i in range(1,5))
    assert (14-2)*(14-(35-25))>=2*(g-1) and 14-2>2
    graph=corners(caps)
    print("Graph",n,len(graph),caps,flush=True)
    covered=set()
    for a,b,U,w in rows(n):
        alpha=R(3,10) if n==18 and a in (14,15) else R(1,2)
        D=cross_bound(n,a,alpha)
        for s in range(a,b+1):
            covered.add(s)
            assert D>=cross_bound(n,s,alpha)
            z=n-s
            if U==n:continue
            if U>=s and (U-1)*(U+1-s)>=2*(n-1):continue
            assert U>=max(s,z+2) and (U-s)*(U-z-2)>=R(z,s),(n,s)
        outer=exterior(n,a,U)
        gap=g+n+10-worst(graph,outer,w,alpha)-D/w
        assert isinstance(gap,R) and gap>=0,(n,a,b,gap)
        print(n,a,b,U,w,alpha,D,len(outer),gap,flush=True)
    assert covered==set(range(1,n+1))

if __name__=='__main__':
    for n in (17,18):verify(n)
