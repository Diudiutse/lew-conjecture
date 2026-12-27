# Link parameters at the first failure

## LL1 Inertia and omitted faces

Both eliminations of LI1 apply at any $z\ge k-1$ with $h=z+r-1>0$. Define $F$ using $T_k$. It remains a supremum of projection traces, even and convex. On short intervals avoiding the original spectrum, first increase $z$ and then decrease the parameter. The decrease is at least the number above threshold capped at $k$ times the interval length. Sum over a subdivision of compact intervals as in LI1. Since eigenvalue $k$ strictly exceeds the starting point by G3, the first $k$ sum at fixed parameter $u=1/\sqrt{r+k-2}$ is an upper bound. Replace five by $k$ in LI2 and set $p=r+k-2$. When the first block trace is exactly $k$ take $j=k-1$. The exterior allowance is $t+\binom{k-j}2$ since $\binom j2+j(k-j)+\binom{k-j}2=\binom k2$. The remaining column norms and concavity do not depend on rank. Thus for $t\le T$ put $x=1+\binom{k-j}2/T$ and check for $0\le j<k$
$$4x(x+j-1)\ge (r+1+x)^2/p+(T-1)(1+1/p)^2.$$
Indeed the exterior allowance per face is at least $x$. First replace $(t-1)$ under the radical by $T-1$, then test $x$. The right side expands into an affine function of $p$ plus nonnegative multiples of its reciprocal and reciprocal square, so test endpoint dimensions.

For $6\le k\le267$, omit.py checks $r\le k,2k,3k$ at $T=3k-12,2k-6,k-4$ respectively. The minimum differences multiplied by $4(pT)^2$ are 50520, 46320 and 5616. For $r=2,3$ and ranks six through nine it verifies $T=9,11,14,17$. Rank six through dimension nineteen is detailed in logs/omit.json. Each occurring noncommon vertex misses at least $T+1$ faces.

## LL2 Star contacts

For a ridge of degree $p\ge k$ use XC1 compression with $L=\max(1,k/(p-k+1))$. Under $\sum_{i<k}x_i+Lq\le(k-1)^2$ we still have $x_k\le k-1$. Completing the square in $q$ leaves $H^2w(1-w)/L\le A+Bw$. For $j\le k-2$ we have $B\ge H(p-k+1)\ge H^2/L$. The final segment requires $(k+1)^2/L\le(\sqrt{k-1}+\sqrt{k+(k+1)(p-k)})^2$. The right side is increasing concave in $p-k$, while the left side is affine up to $k-1$ and then constant. Check the endpoints using $4(k-1)\ge(k+1)^2/k$ at the start and $A+B\ge k^2$ at the other end. Failure thus forces the strict reverse inequality. Double-neighbor columns contribute zero to $q$ and single-neighbor columns contribute $1/p$. Each touching face contributes at most $\max(2,1+(L-1)/p)=2$, so there are at least $1+\lfloor(k-1)^2/2\rfloor$ such faces.

## LL3 Choosing the link vertex

By G2, G3 and Graph remove common vertices to obtain empty intersection and $r\ge2$. For a maximum-degree ridge $R$ of degree $b$ choose its most frequent vertex $o$. CI5 and LT4 give $k+1\le b<m/2$. The link has $s=b+a$ faces and the exterior has $t$. Maximum link ridge degree equals $b$. Each touching face in LL2 contains $r-1$ vertices of $R$, hence
$$ra\ge(r-1)(1+\lfloor(k-1)^2/2\rfloor).$$
If an exterior ridge of maximum degree $d$ is adjacent to $R$, a common vertex has degree at least $b+d$, so $d\le a$. Otherwise LT5 gives $b\le m-b-d+2$. In either case
$$d\le\min(t,b,\max(a,t+a-b+2)).$$

## LL4 Local angles at arbitrary rank

Assume $s,t\ge k$. AN1 needs no rank-five restriction. Take any $N\ge r+2t-d$. AN2's scalar derivative and variance estimates hold in each direction. Diagonalize the first-block projection on the leading $k$-space and complete both sides to $k$ orthogonal directions. For each pair first average over the spectral weights on the first side by the variance bound, then over the exterior weights by convexity in the other variable. Each direction contributes the product of two spectral weight distributions, of mass one. Summing over the $k$ directions gives pairing weights of total mass $k$ with marginal sums at most one. Fixing either side selects the top $k$ values on the other side. Decomposition into permutations and nonpositive mixed derivative give reverse pairing. After centering take positive parts. Either side can be replaced by a prefix majorant since separate convexity gives nonnegative decreasing gradients in the sorted order on that side and summation by parts applies. For decreasing majorants $x,y$ with $y_1+r\le N$, sum the following over reverse pairs
$$\psi(u,v)=\frac{u+v+\sqrt{(u-v)^2+4(v+r)N/(N+u+r-1)}}2.$$
Both partial derivatives lie between zero and one. Use the limit for $N=\infty$, in which the expression increases with $r$.

## LL5 Reducing an arbitrarily large block

Suppose a block has size $n\ge n_0\ge k$ and top value at most $n-\delta$. Increase the first positive-part coordinate until some prefix $j$ first reaches $n+\binom j2$. Coordinate $j$ is then at least $j-1$ and the next at most $j$ if present. Separate them by $q\in[j-1,j]$, taking one on the first segment and $k-1$ on the last. Set $g=\max_{i\le k}(iq-\binom i2)=jq-\binom j2$. The total positive excess is $n-g\ge0$. Original prefixes are at most $iq+n-g$. Put
$$n_*=\max(n_0,g),\ L=n_*-g,\ D=\min(L/2,(\delta+q-g)_+).$$
Use $(q+L-D,q+D,q,\ldots)$ with $n-n_*$ added to its first entry. It dominates since the first entry is at least the lesser of $n-\delta,n+q-g$. Removing the added amount costs at most the decrease in face count, so test only the reduced vector and size. Its leading entry is at most $n_0$ since $q\le g$ or, when $L=0$, $q< n_0$. The piecewise-linear breakpoints are integers and $g=n_0,g-q=\delta,g-2q=2\delta-n_0$. Each pair of segments gives separate convexity, so test endpoints.

Inv2 gives the leading cap $H(n,b)=\min(n,(b+\sqrt{(b-2)^2+8(n-1)})/2)$. Put $c=n-b$. Before taking the positive part the deficit is $c+b/2-\sqrt{(b+2)^2+8(c-1)}/2$. For $c\ge1$ it is nondecreasing in $b$ and nondecreasing in $c$ where positive (the radical exceeds four, or at $c=1$ the deficit vanishes, and for integer $c\ge2$ the radical is at least $\sqrt{17}$). At $c=0$ the deficit vanishes. Hence use lower bounds on $b,a$ for the link. For the exterior with $t\ge T,t-d\ge c$ enlarge the degree to $t-c$ since $H$ increases with degree, then use $T-H(T,T-c)$.

## LL6 Fixed blocks and crossing allowance

For known maximum ridge degree $d$, interlacing the all-ones principal block gives leading value at least $d$ and at most $l=\min(k,n-d+1)$ positive terms among the top $k$. Use $n$ for $l=1$. Otherwise under leading cap $h$ raise the first $l$ positive-part terms together until a prefix is tight or all reach $h$, stopping each term at $h$. For the latter case take $q=h$. Otherwise separate as in LL5 with $l-1$ on the final segment. Put $C_i=n+\binom i2,A=\min_{i\le l}(C_i-iq)$. Then $A\ge0,q+A\ge d$ and the original prefixes are bounded by $\min(ih,iq+A)$. It suffices to vary $q$ between zero and the minimum of $h,C_i/i,(C_i-d)/(i-1)$, skipping the last expression at index one. Intersect all lines to get breakpoints. Take differences of prefixes and pad by zeros to form profiles. Discard profiles dominated prefixwise by others. Endpoint replacements preserve domination and inside a segment take the corresponding convex combination. For the LL4 angle or the following crossing allowance check all pairs of profiles. The chosen criterion must pass every pair in a group.

After the LI1 elimination scale the second block by congruence with $\sqrt{h_0/(h_0+1)}$, where $h_0=z+r-1$. Since $C^\top C\preceq Y+rI$, the lower block is bounded by $Y+I-zI$ and the crossing is $DC/\sqrt{z+r}$. Let $B(u)$ have first block $A$, lower block $Y+I$ and crossing $uDC$. Approaching each top value $\lambda_i$ from below gives $\lambda_i\le\lambda_i(B(u_i)),u_i=1/\sqrt{\lambda_i+r}$. The prefixes $F_i(u)$ are even convex, so
$$S_k\le F_k(u_k)+\sum_{i<k}(F_i(u_i)-F_i(u_{i+1}))\le F_k(1/\sqrt{k+r-1}).$$
By LI2 column counting the squared crossing sum is at most $E=t\lfloor(r+1)^2/4\rfloor/(k+r-1)$. If needed append zero rows below $D$ in the first block, adding only nonpositive values. Diagonalize the first-block weights on the top $k$-space and sort $w$ decreasingly. By summation by parts the diagonal contributions total at most the sum of $w_i x_i+(1-w_i)z_i$ with $z_i=1+y_{k+1-i}$. The squared paired crossings $e_i$ sum to at most $E$. Drop the weight ordering and maximize termwise to get
$$2S_k\le\sum(x_i+z_i)+\max_{\sum e_i\le E}\sum\sqrt{(x_i-z_i)^2+4e_i}.$$
This enlarged right side is convex as a supremum of affine functions. Sort the absolute differences $g$ increasingly. Take the first $j$ with $H=(4E+\sum_{i\le j}g_i^2)/j\le g_{j+1}^2$, adjoining infinity at the end. Minimality gives $H\ge g_j^2$. The choice $e_i=(H-g_i^2)_+/4$ uses the entire allowance and maximizes the sum since marginal derivatives are equal on used entries and no larger on unused ones. The ranges.water routine checks the remainder is nonnegative before squaring.

## LL7 Unbounded ranges

With $Q=10000$, the program ranges.py uses $W=10000\operatorname{lcm}(1,\ldots,13)$. The red routine uses rational breakpoints, rounding vectors up and face counts down. In cost, flooring the scaled radicand before taking an integer square root plus one still gives an upper bound. Fixed profiles use link5.head of LK3 or inv. As a fixed-profile leading cap, inv is used here only for the tail at $n=100$. Ensure divisibility at breakpoints by taking $h=\lceil H(100,b)Q\rceil/Q$ or a larger number on that scale. Other profile intersection denominators divide $W$. LL6 and LL5 control fixed and reduced profiles respectively.

If $10\le k\le267,r\le k-7$, LL1 gives $t\ge3k-11$. Take infinite $N$. For $k<15$ split the dimensions into two and three through $k-7$, otherwise combine them. On the link use the LL3 floor for $a$ at minimum dimension and $b\ge k+1$. Charge no exterior leading deficit. Evaluate the angle at the largest dimension.

For $6\le k\le9,r=2,3$ the exterior floors from LL1 are 10, 12, 15 and 18. If $a\ge50$ use link floors $50,k+1$ and for each $t$ through 99 take $N=r+2t-1$, then infinity. For $a<50,t\ge100,b\ge35$ loop over $a$ and use $t-d\ge\max(0,33-a)$. For $t\ge100,b<35$ loop over $b$ and use the LL3 floor for $a$. The exterior leading term is at most $h+(t-100)/k$ since the derivative of the radical term is at most $2/\sqrt{792}<1/k$. Intersect every LL5 prefix with $i$ times the leading cap. This gives at most $t-100+\min(ih,iq+100-g(q))$. Thus use LL6 at $n=100,d=1$ with parameters covering $[1,k-1]$ since $h\ge k-1,100\ge\binom k2$. The derivative bound in LL4 absorbs extra faces.

## LL8 Finite ranges

The remaining $a\le49,t\le99,b<a+t$ imply $b\le147$. Bisect integer boxes along the longest side. Exclude first boxes where the lower endpoint for $b$ reaches the sum of upper endpoints for $a,t$. Otherwise LL3 gives an exterior $t-d$ floor equal to the maximum of $0,t_- -b_+,\min(t_- -a_+, b_- -a_+-2)$, with $N$ bounded by $r+2t_+-1$. At singletons surviving LL5 loop over $d$ as allowed by LL3. Generate both profiles by LK3 and LL6. Try LL4 for all pairs, then if needed the LL6 crossing allowance for all pairs.

## Dmin Dimensions two and three and first-rank constraint

The log logs/ranges.json covers 6,450,987 breakpoint pairs at high ranks and 8,796 individual quadruples at low ranks, including 405 using crossing allowances. An earlier tail rounding of $h$ to the $W$ grid did not guarantee grid alignment after a further integer division. The calculation was rerun in full with upward rounding to the $Q$ grid. Both dimensions pass for ranks six through nine. Higher first ranks through 267 also pass when $r\le k-7$. Thus no first failure occurs in dimensions two and three. If the first failing rank in any other dimension exceeded that dimension plus six, removing common vertices would still put it in the excluded range.
