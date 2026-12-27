"""Exact integer checks for link-eighth-fifteen.md. R is the dimension."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, comb

from check_fifth_link_partition import head, upper_head
from check_ridge_layer_projection import omissions
from link_range_low import Q, W, angular as basic, full, inverse, reduced, up
from link_range_ten_at_eight import outer
from link_range_five import exterior
from link_range_six_at_six import cap2

R = 15
GAPS = ((34, 13, 8, 9), (41, 14, 8, 11), (46, 18, 9, 12), (44, 17, 28, 14),
        (44, 18, 18, 13), (44, 18, 25, 15), (44, 19, 28, 16), (44, 20, 28, 17),
        (50, 22, 38, 18), (60, 22, 42, 19), (47, 23, 24, 15), (50, 24, 26, 17), (55, 25, 28, 19), (60, 27, 28, 21),
        (65, 30, 30, 24), (70, 32, 34, 26), (75, 35, 38, 29), (80, 36, 40, 31),
        (90, 40, 50, 35), (120, 52, 8, 45), (160, 70, 8, 60), (210, 100, 8, 90),
        (330, 160, 8, 150), (500, 220, 8, 210), (850, 400, 8, 390), (1100, 510, 8, 500))
LAYERS = ((13, 46), (19, 52))
BASE = 3000

WINDOW = ((52, 32, 7, 3), (52, 33, 10, 2), (52, 33, 14, 1),
          (70, 65, 8, 5), (70, 65, 10, 4), (70, 65, 14, 2),
          (52, 33, 0, 5), (70, 65, 1, 9), (50, 37, 1, 5),
          (58, 45, 1, 6), (64, 51, 1, 7), (70, 56, 1, 8),
          (100, 85, 1, 11), (110, 82, 0, 12), (130, 100, 0, 14),
          (110, 82, 2, 9), (120, 90, 3, 8), (120, 90, 4, 7),
          (62, 49, 8, 4), (86, 70, 2, 6), (110, 95, 7, 7),
          (100, 80, 12, 3), (100, 80, 16, 1), (100, 80, 17, 0),
          (110, 95, 19, -1), (165, 155, 4, 10), (130, 100, 17, 1))
SPLIT = (52, 30, 10, 2)
FOUR = ((170, 26, 24), (180, 29, 25), (210, 35, 28), (260, 43, 32), (330, 60, 41))

def intersection(r, h, T, limit):
    """If h low-support vertices lie on both ridges, exclude z < limit."""
    def visit(i, p, budget, left, prev_e, prev_g):
        assert i < h and left > 0, (r, h, T, u)
        g = min(7, left)
        for v in range(1, budget//(h-i)+1):
            e = v*min(p, i*(r+1-h+i))
            if e*min(p, v) <= g*g:
                continue
            if i > 1 and p*prev_e*e <= prev_g**2*e + g*g*prev_e:
                continue
            visit(i+1, v, budget-v*(h-i), left-v, e, g)

    for u in range(limit):
        visit(1, 200, h*u, T+u, 1, 0)



def layers():
    omissions(8, 16, 12)
    omissions(8, 15, 13)
    intersection(15, 7, 13, 14)
    intersection(15, 9, 13, 18)
    intersection(15, 9, 15, 19)
    intersection(15, 10, 20, 22)
    print("omissions and intersections")


def second():
    points = rays = 0
    for amin, z, b0, D in GAPS:
        if D <= 35:
            e = z-1-Fraction(2*(z-1), 122-z)
            assert 135/(120-e) + Fraction(240, 76*29) <= e-D
        else:
            assert z >= D+7 and amin >= 2*D+30
        for a in range(amin, 120):
            for b in range(b0, a+20):
                assert cap2(a, b, z, R-1) <= (a+b-D)*Q, (a, b, z, D)
                points += 1
            b = a+20
            H = upper_head(R-1, a, a-z)
            Z = up(H+isqrt(H*H+4*(a+R-1)*Q*Q)+1, 2)
            assert Z + up(2*a*Q, b*(2*b-a-3)) <= Q*(a-D)
            rays += 1
    print("T2 points", points, "rays", rays, flush=True)


def zmin(a, d, c):
    z = max(18, min(d-c, (a-c+1)//2))
    if d >= 8:
        z = max(z, min(d, 25-c, a-7))
    return z


def psi(x, h):
    return up(x+isqrt(x*x+4*h*Q*Q)+1, 2)


def t3check(g, z, q):
    H = upper_head(14, z, q)
    return g >= 3*Q and (g-H)*(g-2*Q) >= (3*z+2)*Q**2-H*Q


def third():
    counts = Counter()
    for row in WINDOW+(SPLIT,):
        A, d, c, F = row
        assert F <= 17 and F+5 <= min(28-c, d)
        for a in range(A, 300):
            l = d
            while 3*inverse(a+l, l) <= (a+l-F)*Q:
                l += 1
            z0 = 22 if row == SPLIT else zmin(a, d, c)
            for p in range(1, a-z0+1):
                b, z = max(l, p), a-p
                q = min(p, max(7, z-min(28-c, d)))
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
        z0 = 22 if row == SPLIT else max(18, min(d-c, (300-c+1)//2))
        for z in range(z0, 100):
            loss = 2 if z <= 50 else 4
            assert t3check((z-loss-F)*Q, z, max(7, z-min(28-c, d))), (A, d, c, F, z)
            counts["ray"] += 1
    print("T3", len(WINDOW)+1, "rows", sorted(counts.items()), flush=True)


@cache
def link(A, B, D, F, G=6):
    n = A+B
    X = []
    ks = set(j*W for j in range(1,8))
    for ell, level in ((2, D), (3, F), (4, -G)):
        for j in range(2, 8):
            if j == ell:
                continue
            val = (level+comb(j, 2))*W
            assert val % (j-ell) == 0
            q = val//(j-ell)
            if (j-1)*W < q < j*W:
                ks.add(q)
    h = max(n*W//2, inverse(n, B)*(W//Q))
    for q in sorted(ks):
        g = max(i*q-comb(i,2)*W for i in range(1, 9))
        x = [0, h, n*W+min(-D*W,2*q-g), n*W+min(-F*W,3*q-g),
             n*W+min(G*W,4*q-g), n*W+5*q-g]
        x = tuple(sorted([q]*3+[v-u for u,v in zip(x,x[1:])]))
        if x[0] < q:
            return None
        X.append(x)
    return tuple(X)


def choose(A, B, T, l, h):
    z = max(zmin(A, l, h), min(18 if T < 15 else 19, (B+27)//3), min(22, (B+18)//3) if T >= 20 else 0)
    D = max(j for x, y, w, j in GAPS if x <= A and y <= z and w <= B)
    D = max(D, min((A-30)//2, z-7))
    F = max((j for x, y, w, j in WINDOW if x <= A and y <= l and w >= h), default=-3)
    if A >= 180 and z >= 100 and l >= 50 and h <= 24:
        F = max(F, min(17, 23-h))
    if A >= 440 and z >= 200 and l >= 150 and h <= 24:
        F = max(F, 23-h)
    return D, F


def angle(t, N, Y, extra):
    if not N:
        @cache
        def f0(u,v):
            return basic(u,v,R,0)
        def compare0(A, B, D, F, G=6):
            X=link(A,B,D,F,G)
            return X and all(sum(map(f0,x,y))<=2*(A+B+t+28)*W for x in X for y in Y)
        return compare0
    assert Y and all(y == tuple(sorted(y, reverse=True)) and y[-1] >= 0 for y in Y)
    U = max(y[0] for y in Y)+(R+extra)*W
    assert U <= N*W

    def param(j):
        # Largest i=8p satisfying angular-cycle (5) and p <= delta.
        delta = R-1+j
        for i in range(min(N-1, delta+N-U//W, 2*delta)*4, 4*(R-1)-1, -1):
            S = 4*N-i
            K = S+4*delta
            if K*W < 4*U:
                continue
            if K*((K+4)*W-4*U)*N*S < U*(16*N*S+i*i):
                continue
            if (8*N-i)**2 > 16*N*K*(1+delta):
                continue
            return i
        raise AssertionError((N, U, j))

    params = [0]+[param(j) for j in range(1, 7)]
    assert params == sorted(params)

    @cache
    def f(u, v, i):
        den = 4*N*((4*N-i+4*R-4)*W+4*u)
        return u+v+1+isqrt((u-v)**2+up((v+R*W)*(8*N-i)**2*W**2, den))

    def compare(A, B, D, F, G=6):
        n=A+B
        X=link(A,B,D,F,G)
        if not X:
            return False
        assert X and all(x[0] >= W and x[0] <= 7*W and x == tuple(sorted(x)) for x in X)
        for x in X:
            i = params[max(1, x[0]//W-1)]
            for y in Y:
                if sum(f(u, v, i) for u, v in zip(x, y)) > 2*(n+t+28)*W:
                    return False
        return True

    return compare


def clique(T, U, A, B, D, F, a):
    X = link(A, B, D, F)
    if not X:
        return False
    for x in X:
        for i in range(6, 19):
            g = i*W//2
            total = sum(x)+up(15*W, 22)+up((4*a+U+8)*W*W, 88*g)
            for j, u in enumerate(x):
                h = max(g, u)
                v = 0 if j else T*W
                l = h+v
                b = W+v-u+l
                total += up(56*W*W, 22*h)+up(max(0, b)**2-max(0, b-2*l)**2, 4*l)
            if total <= (A+B+T+28)*W:
                break
        else:
            return False
    return True



def test_block(T, U, c, h, infty=False):
    """Cover T <= t <= U and c <= t-d <= h. On rays use U=T+1."""
    l = max(1, T-h)
    A = max(max(a for s, a in LAYERS if s <= T), min(l+14, 2*l-h), (10*l+36)//12)
    B = max(9, l)
    N = 0 if infty else R+U+min(h, U//12-1)
    if T >= 50 and 2*(U-c) <= T and (T < U or c < h):
        assert not infty
        Y = full(8, T, inverse(T, U-c)*(W//Q), 1)
    elif c == h and (T == U or T >= 2*c+1):
        ray = T != U or (T >= 150 and T >= 2*c+1)
        Y = exterior(8, T, T-c, ray, dimension=R)
    else:
        assert not infty and T >= 28
        Y = outer(8, T, max(1, T-c))
    f = angle(T, N, Y, U-T)
    D, F = choose(A, B, T, l, h)
    if f(A, B, D, F):
        return "angle"
    if c == h == 0 and not infty:
        for a in (55, 65, 75, 90, 120, 160, 210, 330):
            if a <= A:
                continue
            d1, f1 = choose(a, B, T, l, h)
            if f(a, B, d1, f1) and clique(T, U, A, B, D, F, a-1):
                return "clique"
    if h <= 1:
        for a0, J, _ in FOUR:
            if A >= a0 and l >= a0-14 and f(A, B, D, J) and f(A, B, D, 23-h, 0):
                return "fourth"
    if T > c >= 20 and l >= 30:
        if split(T, N, c, U-T, f, A, B, D):
            return "split"
    return None


def split(T, N, c, extra, f, A, B, D):
    if not f(A, B, max(18 if B >= 38 else 17, D), 2):
        return False
    V = link(c, T-c, 4, -3)
    if not V:
        return False
    Y = tuple(x[::-1] for x in V)
    return angle(T, N, Y, extra)(A, B, D, -3)


def tail():
    T = BASE
    assert angle(T, 0, full(8, T, inverse(T, 600)*(W//Q), 1), 0)(52, 9, 12, -3)
    f = angle(T, 0, outer(8, T, T-400), 0)
    assert split(T, 0, 400, 0, f, 500, 600, 19)
    stats = Counter()
    for c in range(400):
        method = test_block(T, T+1, c, c, True)
        assert method, c
        stats[method] += 1
    print("tails: full, split and 400 rays", sorted(stats.items()), flush=True)


def complete():
    stats = Counter()
    points = 0

    def visit(T, U, c, h):
        nonlocal points
        assert T <= U and 0 <= c <= h < U
        ans = test_block(T, U, c, h)
        if ans:
            stats[ans] += 1
            points += sum(max(0, min(h+1, t)-c) for t in range(T, U+1))
        elif h > c and (h-c >= U-T or c <= 25):
            m = (h+c)//2
            visit(T, U, c, m)
            visit(T, U, m+1, h)
        else:
            assert U > T, (T, c)
            m = (U+T)//2
            if c < m:
                visit(T, m, c, min(m-1, h))
            visit(m+1, U, c, h)

    for T in range(13, 40):
        for c in range(T):
            visit(T, T, c, c)
    lo = 40
    while lo < BASE:
        hi = min(BASE-1, lo+max(2, lo//8))
        visit(lo, hi, 0, hi-1)
        lo = hi+1
    assert points == sum(range(13, BASE))
    print("finite", points, "pairs", sorted(stats.items()), flush=True)



def exterior_second():
    total = 0
    for a in range(20, 120):
        for b in range(30, a+20):
            assert cap2(a, b, 7, 15) <= (a+b-4)*Q, (a, b)
            total += 1
        b = a+20
        H = upper_head(15, a, a-7)
        assert psi(H, a+15)+up(2*a*Q, b*(2*b-a-3)) <= (a-4)*Q, a
    print("exterior second", total, "points and 100 rays", flush=True)


def last(y, c, q):
    H = upper_head(14, y, min(q, max(7, y+c-24)))
    x = 4*Q+psi(H-4*Q, 6*y)
    return H, x


def fourth():
    counts = Counter()
    for a, J, kappa in FOUR:
        assert 2*(a-1) <= 6*(a//2-kappa+2)
        assert 6*(a-1) <= (2*kappa-J-3)*(a//2-kappa+2)
        assert a >= 3*(25+J)
        for c in (0, 1):
            for z in range((a-c+1)//2, 300):
                g = z-16-J
                assert g > 4
                for y in range(28-c, z):
                    q = z-y
                    if t3check(g*Q, z, q):
                        counts["head"] += 1
                        continue
                    assert q > 2
                    H, x = last(y, c, q)
                    A, B, w = (g-4)*Q, g*Q-H, 6*y
                    K = A*B-w*Q*Q
                    assert K > 0, (a, J, c, z, y)
                    U, V = 6*q+12, 3*y
                    extra = 1+isqrt(4*w*U*V*Q*Q)
                    L = min((y-23+c)*Q, y*Q-x)
                    lhs = ((L-3*Q)*q*q-30*Q)*(q-2)*K
                    assert lhs >= (q*Q)**2*(B*U+A*V+extra), (a, J, c, z, y)
                    counts["trace"] += 1
    for y in range(27, 85):
        assert last(y, 1, y)[1] <= (y-5)*Q, y
    print("fourth", sorted(counts.items()), flush=True)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert Q == 4096 and W == 2520*Q
    layers()
    second()
    exterior_second()
    third()
    fourth()
    tail()
    complete()
