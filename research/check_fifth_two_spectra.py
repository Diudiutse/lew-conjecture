"""Graph and exterior spectra. Exact verification for fifth-two-spectra.md."""
from check_fifth_weighted import R,comb,corners
from itertools import permutations
from functools import lru_cache

@lru_cache(None)
def cost(l,b,w=9):
    # l is a graph Laplacian eigenvalue. b is the shifted exterior value mu+1.
    t=R(2*w)/(l+2)
    v=b-l+t
    return l-1+(max(0,v)**2-max(0,v-2*t)**2)/(4*t)

def frontier(rows):
    return [r for r in rows if not any(r!=s and all(a<=b for a,b in zip(r,s)) for s in rows)]

def worst(graph,outer,w):
    # All assignments of distinct exterior positions to graph positions.
    out=None
    choices={v:tuple(set(permutations(v))) for v in outer}
    for row in graph:
        for v in outer:
            table=[{b:cost(l,b,w) for b in v} for l in row]
            for b in choices[v]:
                value=sum(t[x] for t,x in zip(table,b))
                if out is None or value>out[0]:out=value,row,b
    return out

def rows():
    # n, smallest and largest ridge degrees in the exterior, upper
    # bound on mu_1, crossing allowance, weight, and spectral case.
    for n,a,b,U,D in [
        (11,1,11,55,33),
        (12,1,10,56,36),(12,11,12,60,32),
        (13,1,9,53,39),(13,10,11,61,36),(13,12,13,65,34),
        (14,1,10,51,42),(14,11,11,57,38),(14,12,12,62,37),
        (14,13,13,66,36),(14,14,14,70,35)]:
        yield n,a,b,R(U,5),R(D),9,("clique" if n==a else "general")
    for n,a,b,U,w in [
        (15,1,9,R(101,10),10),(15,10,10,R(51,5),10),
        (15,11,11,R(111,10),10),(15,12,12,R(241,20),10),
        (15,13,13,R(651,50),R(19,2)),(15,14,14,15,10),(15,15,15,15,10),
        (16,1,7,R(191,20),11),(16,8,8,R(41,4),11),(16,9,10,11,11),
        (16,11,11,R(278,25),11),(16,12,12,R(603,50),11),
        (16,13,13,R(1303,100),10),(16,14,14,R(2803,200),10),
        (16,15,15,16,10),(16,16,16,16,10)]:
        D=min(R(3*n),3*n-a+(R(4) if n==16 and a>=13 else R(20,3)))
        kind="clique" if a==n else ("one" if a==n-1 else "general")
        yield n,a,b,R(U),D,w,kind

def verify():
    if not __debug__:raise RuntimeError("Enable assertions")
    g=16
    caps=[g-3]+[g+comb(i+1,2) for i in range(2,6)]
    assert all(i*caps[i]<(i+1)*caps[i-1] for i in range(1,5))
    graph=corners(caps)
    assert len(graph)==28
    print("Graph vertices",len(graph))
    covered=set()
    for n,a,b,upper,D,w,kind in rows():
        assert 1<=a<=b<=n
        for s in range(a,b+1):
            covered.add((n,s))
            z=n-s
            assert D>=min(3*n,3*n-s+(R(4) if s>=13 else R(20,3)))
            if upper==n:continue
            if upper>=s and (upper-1)*(upper+1-s)>=2*(n-1):continue
            assert s>z+2 and upper>=s+R(z,s*(s-z-2)),(n,s)
        if kind=="clique":
            assert a==b==n
            outer=[(R(n+1),R(1),R(1),R(1),R(1))]
        elif kind=="one":
            assert a==b==n-1
            outer=[tuple(map(R,row)) for row in [(n+1,2,1,1,1),(n,3,1,1,1)]]
        else:
            ub=[upper+1]+[n+comb(i+1,2) for i in range(2,6)]
            outer=frontier(corners(ub))
        val,lg,mu=worst(graph,outer,w)
        gap=g+n+10-val-D/w
        assert isinstance(gap,R) and gap>=0,(n,a,b,gap,lg,mu)
        print(n,a,b,'outer frontier',len(outer),'gap',gap,flush=True)
    assert covered=={(n,s) for n in range(11,17) for s in range(1,n+1)}

if __name__=='__main__':verify()
