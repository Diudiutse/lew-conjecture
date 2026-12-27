# The low ridge-degree bound at rank three

## I1 Fixing rank three

Set $M=N-I$. If there is a counterexample with maximum ridge degree at most three, minimize its size at the same face size and rank. Then $S_3(M)>m$ and $m\ge4$. Inv2 gives $(m/3)(m/3-1)<2(m-1)$, hence $m\le20$. Let $a$ be the diagonal entry of the top-three projection at any face. Deleting that coordinate leaves a positive contraction of trace $3-a$. Fill the largest eigenvalues of the remaining block first. Interpolating K2 and minimality gives a contribution at most $m+2-2a$ for $N$. The crossing row of the projection has squared length $a(1-a)$, so the degree $q$ satisfies $2\sqrt{qa(1-a)}>1+a$. Since $(1+a)^2-8a(1-a)=(1-3a)^2$, we get $q\ge3$.

If one $(d+1)$-set contains the family, then $M=I-J$ up to a sign switch and the top-three sum is at most three. Otherwise take complements within the actual vertex set. Complement faces have size at least two and every complementary ridge corresponds to an original $(d+1)$-set, of degree at most $m-1$. Number the vertices from one. For an exchange $i,j$, multiplying the original and complementary edge signs gives $(-1)^{i+j-3}$ since one index is lost in counting predecessors of the deleted vertices. Switching by parity of the index sum of each face turns the complementary matrix into $-M$. Inv2 gives
$$-\lambda_{\min}(M)\le L=(m-3+\sqrt{(m-3)^2+8(m-1)})/2.$$

## I2 Second and third moments

Let $x=\operatorname{tr}M^2$, and let $P,Q$ count positive and negative triangles. Sign gives $6P\le x,6Q\le(m-3)x$. For $x=ma+r,0\le r<m$, the degree square sum is at least $B=ma^2+2ar+r$ by balancing pairs differing by at least two. Counting nonreturning two-step walks gives $B-x\le6(P+Q)+4(m(m-1)-x)$. Thus $B\ge x^2/m$ implies $x^2+(5-m)xm\le4m^2(m-1)$, and
$$\operatorname{tr}M^3=6(P-Q)\le\min(x,4m(m-1)-B-x)$$
is a multiple of six.

Put $b=m/3,c=-m/(m-3),w=m(b-c)$ and write the top-three sum as $m+\epsilon$. Center the first three values at $b$ and the rest at $c$. The squared deviations sum to $x-w-2(b-c)\epsilon$, so $x>w$. The cubic remainder after linearization at $u$ is $(\lambda+2u)(\lambda-u)^2$, with coefficient at least $2c-L$. Hence the cubic trace strictly exceeds $m(b^2-c^2)+(2c-L)(x-w)$, since the remaining coefficient of $\epsilon$ is $(b-c)(3b-c+2L)>0$.

[incidence.py](incidence.py) scans positive even $x\le m(m-1)$ for $4\le m\le20$. Rounding the radical upward to the nearest millionth with integer square roots relaxes the cubic lower bound. Only $m=7,8,9$ remain.

## I3 Enumeration and spectral test

Choose a maximum-degree center $X$, of degree $\Delta\ge x/m>m^2/[3(m-3)]$. Each of the $t=m-1-\Delta\le3$ remaining faces touches the exchange grid, since otherwise its degree is at most two. Rows have length at most two. Fix row labels by the number of double rows and introduce column labels in order of first appearance, forbidding only repeated columns within a row. This covers every labeling class. Each of the $t$ faces exchanges two vertices each way and, touching the grid, uses at most one unseen vertex on each side. Reserve $t$ vertices per side. Unused rows represent common vertices. Enumerate all pairings of the two-subsets on the two sides. Filter by minimum degree three, final edge count strictly above $w/2$, and at most four grid contacts per new face. Finally check actual ridge degrees, degrees and total edge count. Deduplication by sets fixes the center and the family determines its vertex union, so a representative survives.

Write $p_j=\operatorname{tr}M^j$, $p_0=m$, and $(u*v)_j=\sum_i\binom ji u_i v_{j-i}$. The power sums of unordered sums of three eigenvalues at distinct indices are
$$q=(p*p*p-3((2^jp_j)_j*p)+2(3^jp_j)_j)/6.$$
Indeed, apply inclusion–exclusion to the three equality events in ordered triples. Convolve $(m^j)_j$ with $((-1)^jq_j)_j$ to get the power sums of the differences between $m$ and each triple sum. Newton's recurrence gives the elementary symmetric coefficients through degree $\binom m3$. If all are nonnegative, the monic product of the factors $x+m-\lambda_i-\lambda_j-\lambda_l$ is strictly positive for $x>0$. No triple sum can exceed $m$.

## IC Test results

[incidence.py](incidence.py) uses integer matrix multiplication and integer coefficients, checking divisibility and nonnegativity in Newton's recurrence. The independent enumeration uses a different normalization from the earlier program. The three sizes produce respectively 11, 42 and 356 spectral comparisons, all passing. A minimum rank-three counterexample therefore has $p\ge4$. No low ridge-degree theorem for another rank is needed.
