"""Auxiliary integer certificates for link-range-fifteen-lower.md."""
from collections import Counter
from math import isqrt
from check_fifth_link_partition import head, upper_head
from check_ridge_layer_projection import omissions
from link_range_low import Q, W, inverse, near, up
from link_range_six_at_six import cap2
from link_range_fourteen_lower import layer_test

if not __debug__:
    raise RuntimeError("Enable assertions")
assert Q == 4096 and W == 2520*Q

OM={9:16,10:18,11:22,12:25}
CO={9:15,10:18,11:21,12:24}
LOW={9:64,10:70,11:73,12:73}
ROWS=((64,40,12,5),(66,52,12,6),(72,58,15,5),(82,68,12,8),
      (100,86,1,14),(100,86,22,4),(104,90,13,10),(88,74,15,8),
      (115,100,18,7),(132,118,26,4),(64,35,16,3),(64,40,18,2),
      (70,56,1,9),(78,64,1,11),(110,96,2,15),(120,106,2,16),(150,135,3,17),
      (150,135,18,10))
SPLIT=((64,30,-1,7),(105,120,-2,8))
FOUR=((210,35),(260,43),(330,60),(430,88),(640,140),(840,190))


def counts():
    for k in range(9,13):
        omissions(k,15,OM[k])
        omissions(k,16,CO[k])
        # For k=9, 11, 12 the same check was done in link_range_fourteen_lower.
        if k==10:
            for a in range(near(k,12),LOW[k]):
                layer_test(k,12,a,OM[k])
        print("k, t, component, a:",k,OM[k],CO[k],LOW[k],flush=True)
    weights=(479,448,416,383,348,311,272,230,184,131)
    for i,z in enumerate(weights,1):
        assert 4*z**3<=100**3*(23-2*i)**2
    for t,z,j in ((100,32,8),(200,42,10)):
        u=z-1
        assert (12-j)*(t+u-13)>=11*u
        assert 4*64*sum(weights[:j])**3>100**3*9*(22*u+63)**2
    for a,J in FOUR:
        l=(J+23)//2
        assert 2*J+35<=a//2 and 3*(25+J)<=a
        assert 2*(a-1)<=6*(a//2-l+2)
        assert 6*(a-1)<=(2*l-J-3)*(a//2-l+2)
    print("two layer counts, six fourth-prefix bounds",flush=True)


def zmin(a, d, c):
    z = max(22, min(d-c, (a-c+1)//2))
    if d >= 12:
        z = max(z, min(d, 33-c, a-11))
    return z


def psi(x, h):
    return up(x+isqrt(x*x+4*h*Q*Q)+1, 2)


def t3check(g, z, q):
    H = upper_head(14, z, q)
    return g >= 3*Q and (g-H)*(g-2*Q) >= (3*z+2)*Q**2-H*Q


def third():
    counts = Counter()
    for row in ROWS+SPLIT:
        A, d, c, F = row
        m = min(27 if c==-1 else 21 if c==-2 else 37-c, d)
        assert F <= 17 and F+5 <= m
        for a in range(A, 300):
            l = d
            while 3*inverse(a+l, l) <= (a+l-F)*Q:
                l += 1
            z0 = 31 if c==-1 else 43 if c==-2 else zmin(a, d, c)
            for p in range(1, a-z0+1):
                b, z = max(l, p), a-p
                q = min(p, max(11, z-m))
                X = head(14, a, p)
                U = max(X, min(2*X, cap2(z, p, z-q, 14)))
                Z = psi(X, a+14)
                if 3*b > a+6:
                    gap = up(3*a*Q, b*(3*b-a-6))
                    if Z+psi(U-X, a+14)+gap <= (a-F)*Q:
                        counts["one"] += 1
                        continue
                if 2*b > a+3:
                    two = Z+up(2*a*Q, b*(2*b-a-3))
                else:
                    two = Z+Q+up(2*a*Q, b+2)
                assert t3check((a-F)*Q-two, z, q), (A, d, c, F, a, p, b)
                counts["two"] += 1
        z0 = 31 if c==-1 else 43 if c==-2 else zmin(300,d,c)
        for z in range(z0, 100):
            loss = 2 if z <= 50 else 4
            assert t3check((z-loss-F)*Q, z, max(11, z-m)), (A, d, c, F, z)
            counts["ray"] += 1
    print("T3", len(ROWS+SPLIT), "rows", sorted(counts.items()), flush=True)




if __name__=="__main__":
    counts()
    third()
