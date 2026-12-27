"""Exact checks for fifth-20.md. Run with assertions enabled."""
from check_fifth_17_18 import R, comb, corners, cross_bound, edge, frontier, worst


def gram():
    # In (2), rho <= 2.9 - 0.3 v, so only v=5,...,9 can matter.
    for v in range(5, 10):
        for u in range(v+1):
            rho = R(44 - 6*v - 4*u + 7*min(v-5, u), 10)
            if rho <= 0:
                continue
            left = R(3, 5)*(11-v)
            right = rho
            if u:
                assert rho < R(13, 10)
                right *= 1 + R(3*u, 20)/(R(13, 10)-rho)
            else:
                assert rho < 2
            assert left >= right, (v, u, rho)


def second_bound(s, t, q):
    # q bounds mu_1 + mu_2. Here t bounds the residual ridge degree.
    z = 20-s
    for j in range(2, 21):
        a = edge(z, max(j, t))
        E = comb(s, 2) + a + 2*z
        V = 20 + 2*E - q*q/2
        if V <= (j-2)**2:
            continue
        pos3 = 3*comb(s, 3) + min((s-2)*(a+2*z), (t+1)*a)
        B = 20 + 6*E + 2*pos3 - 6*max(comb(j, 3), z)
        diff = q**3/4 - B
        assert diff > 0 and diff**2 >= V**3, (s, t, q, j, V, B)


def tail_bounds():
    # Bounds for the sum of the first i positive parts of the residual B.
    for z, i, q, trace2 in [(4, 3, R(9), 32), (4, 4, R(10), 32),
                            (3, 3, R(697, 100), 21), (3, 2, R(577, 100), 19),
                            (2, 2, R(13, 3), 12)]:
        assert q >= z and q*q/i + (q-z)**2/z >= trace2
    # s=16 and beta_1 > 4.47, using L_i <= L_4 <= 10.
    a = R(447, 100)
    for i, q in [(3, R(847, 100)), (4, R(897, 100))]:
        assert R(10, i) < a < q
        assert a*a + (q-a)**2/(i-1) + (q-4)**2/4 >= 32
    # s=17 with a positive triangle and six contacts.
    assert (2*R(577, 100)-3)**2 >= 66


def rows():
    # Exterior ridge degree interval, branch, U, Q, w.
    # Q bounds the second prefix of the shifted exterior eigenvalues.
    return [
        (1, 5, 0, R(89, 10), 23, R(123, 10)),
        (6, 6, 0, R(949, 100), R(41, 2), R(123, 10)),
        (7, 7, 0, R(1016, 100), R(209, 10), R(123, 10)),
        (8, 8, 0, R(1086, 100), R(211, 10), R(123, 10)),
        (9, 9, 0, R(116, 10), 21, R(61, 5)),
        (9, 9, 1, R(116, 10), 23, R(63, 5)),
        (10, 10, 0, R(11), R(43, 2), R(123, 10)),
        (10, 10, 1, R(1235, 100), 23, R(123, 10)),
        (11, 11, 0, R(1191, 100), R(221, 10), R(23, 2)),
        (11, 11, 1, R(1191, 100), 23, R(119, 10)),
        (12, 12, 0, R(123, 10), 23, R(47, 4)),
        (13, 13, 0, R(1314, 100), 23, R(57, 5)),
        (14, 14, 0, R(1408, 100), 23, R(109, 10)),
        (15, 15, 0, R(1505, 100), 23, R(53, 5)),
        (16, 16, 0, R(1603, 100), R(45, 2), R(41, 4)),
        (16, 16, 1, R(1603, 100), 23, R(109, 10)),
        (17, 17, 0, R(1702, 100), 22, R(10)),
        (17, 17, 1, R(1702, 100), 23, R(111, 10)),
        (18, 18, 0, R(1801, 100), 23, R(54, 5)),
        (19, 19, 0, R(1901, 100), 23, R(111, 10)),
        (20, 20, 0, R(20), 23, R(12)),
    ]


def first_bound(s, branch, U):
    z = 20-s
    assert s <= U <= 20
    if s == 10 and branch == 0:
        assert (9-1)*(9+1-7) >= 2*(z-1)
        assert U == 11
        for r in (0, z):
            assert (2*z-r-R(r, s))/U + R(r, s)/(U-s) <= U-9
    elif U < 20 and (U-1)*(U+1-s) < 38:
        assert U >= z+2 and (U-s)*(U-z-2) >= R(z, s)


def exterior_caps(s, branch, U, Q):
    T, F, H = 26, 30, 35
    if 6 <= s <= 11 and branch == 0:
        second_bound(s, s if s < 9 else 7, R(Q)-2)
    elif s == 16:
        assert U <= R(1603, 100)
        if branch == 0:
            assert Q == R(45, 2)
            F, H = R(291, 10), 31
        else:
            assert Q == 23 and R(45, 2)-2-U >= R(447, 100)
            F, H = R(57, 2), 30
    elif s == 17:
        assert U <= R(1702, 100) and Q == 22 + branch
        T, F, H = (26 if branch == 0 else R(129, 5)), 28, 29
    else:
        assert Q == 23
        if s == 18:
            T, F, H = R(76, 3), R(79, 3), R(82, 3)
        if s == 19:
            T, F, H = 24, 25, 26
        if s == 20:
            Q, T, F, H = 22, 23, 24, 25
    caps = [U+1, Q, T, F, H]
    assert caps == sorted(caps)
    return caps


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    gram()
    tail_bounds()
    g = 18
    caps = [g-3] + [g+comb(i+1, 2) for i in range(2, 6)]
    assert all(i*caps[i] < (i+1)*caps[i-1] for i in range(1, 5))
    graph = corners(caps)
    assert len(graph) == 28
    print("Graph", len(graph), caps)
    print("s_min s_max branch U+1 Q T F H w alpha D exterior_vertices gap")
    expected = {(s, 0) for s in range(1, 21)}
    expected.update((s, 1) for s in (9, 10, 11, 16, 17))
    gaps = []
    for lo, hi, branch, U, Q, w in rows():
        assert lo == hi or (lo, hi) == (1, 5)
        for s in range(lo, hi+1):
            expected.remove((s, branch))
            first_bound(s, branch, U)
        alpha = R(3, 10) if 11 <= lo <= 19 else R(1, 2)
        D = (60-R(7, 5)*(lo-4) if alpha == R(3, 10)
             else cross_bound(20, lo, alpha))
        if lo in (9, 10, 11) and branch == 1:
            D -= 4
        ext = exterior_caps(lo, branch, U, Q)
        outer = ([(R(21), R(1), R(1), R(1), R(1))] if lo == 20
                 else frontier(corners(ext)))
        gap = g+20+10 - worst(graph, outer, w, alpha) - D/w
        assert isinstance(gap, R) and gap >= 0, (lo, hi, branch, gap)
        gaps.append(gap)
        print(lo, hi, branch, *ext, w, alpha, D, len(outer), gap, flush=True)
    assert not expected
    print("Verified", len(gaps), "rows. Minimum gap", min(gaps))


if __name__ == "__main__":
    verify()
