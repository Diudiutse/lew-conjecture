# Rank seven and component comparisons

## SV1 Initial ranges

After K6 take first rank seven. D13 gives $r\ge14$, CI5 and H8 give first degree at least eight and seventh at most 83. In SX2 take $s=3,h=0,\ldots,7$. With $100\theta$ successively 29, 369, 385, 415, 437, 482, 490, 539, six.initial gives residual caps 159, 153, 147, 140, 133, 125, 118, 110. DO1 gives $r\le n+2h-2$ for positive $h$, or $r\le n-2$ starting with one face without ridges. Thus $r\le157$. Joint exchange improves this to 65 but the additional tests through 157 make rank seven independent of that refinement.

## SV2 Combining positive triangles

In SX8 a new face has $e$ exceptional neighbors. Let $t,u$ count positive triangles using exactly one or two exceptions respectively. Then $t\le e,\ t+2u\le(p+h-2)e$, the second by counting extensions on ridges shared with exceptional neighbors. Add to obtain $2(t+u)\le(p+h-1)e$. Thus replace $D+3$ by $\min(D+3,p+h+1)$.

## SV3 Upper range certificate

The unit 176400 in seven.py is divisible by every square through seven squared. For initial $h<7$ take degrees at least 22 and $H=21$. For $h=7$ loop over seventh degree $d$ from 22 to 83 with $H=d$ and successive floors $d-i+1$. Apply SX3–8 to seven terms. The price7 routine equalizes the tail and take7 multiplies the deduction unit by 49. A direct test uses an upper bound on $p$ and can stop for smaller $p$. Deductions use the exact $p$. Clique eight is for deductions only. For $R\ge44$ also use nonlinear SX4. Over intervals for edges among $v$ faces and ordinary neighbor counts use right endpoints for the square increment, JM3 for the cube with ordinary count closest to $3l/2$ (clamp to the interval), and round negative square terms toward zero. Ordinary count is at most $l(v+2h)+\binom l2$. Abandon this test only after both intervals reach singletons without exclusion. The log logs/seven.json reproduces all depth counts for seven ranges from 21 to 65 and excludes the three added ranges.

## SV4 Principal block correction

Let $B$ contain the full rows of $h$ ridges as columns, $Z$ their normalized versions, $Q$ the space projection and $W$ the old block after subtracting row outer products. Assume degree floor $d\ge2h$. Put $g=d-2h+1$. Off-diagonal moduli are at most one, so $B^*B\succeq(d-h+1)I$ and $\epsilon^2=\|Q-ZZ^*\|_F^2\le h(h-1)/d^2$. Within its clique each column leaves only negative diagonal entries of absolute sum at most $h-1$. In extensions of an adjacent ridge only a matching of equal additions can remain, at most the current degree in size. A nonadjacent clique allows at most two positions and double contacts cancel when both retained. Therefore $\|WZ\|_F^2\le h(h-1)(1+(h-1)/d)$. The normalized Gram lower bound gives $\|WQ\|_F^2\le K=h(h-1)(d+h-1)/(d-h+1)$.

Pad the first $h$ projection $P$ by zeros as needed. Put $e=h-\mathrm{tr}(PQ),t=\|Q-QPQ\|_F^2$. Its crossing square is $e-t$. UN3 controls the complement and $\mathrm{tr}(WZZ^*)\le0$. Block by $Q$ and apply joint Cauchy to the $Q$ rows to get
$$\mathrm{tr}(WP)\le he+\sqrt{K[(\sqrt t+\epsilon)^2+4(e-t)]}\le he+2\sqrt{K(e+\epsilon^2/3)}.$$
The loss from row outer products is at least $(d-h+1)e$. Completing the square bounds total head excess above the sum of full degrees by $K/g+g\epsilon^2/3$. If at least $\delta$ pairs are nonadjacent then repetitions number at most $\binom h2-\delta$. Thus raise $\tau$ of SX3 by $\max(0,\delta-\lceil K/g+gh(h-1)/(3d^2)\rceil)$, using zero for insufficient $d$. Add this only once and keep $H_j$ unchanged.

## SV5 Components and deductions

Let $a$ equal $h$ minus the adjacency component count. The component sizes minus one sum to $a$, so adjacent pairs number at most $\binom{a+1}2$, nonisolated vertices at most $2a$ and maximum degree at most $a$. LT5 bounds isolated degrees by $n+2(h-1)$. At most $2a$ floors may exceed this. For initial floor $d$ clique $i$ has at least $d-\min(a,i-1)$ faces. A new ridge changes $a$ to $w$, $a\le w\le h$. No old neighbor occurs if unchanged. Otherwise at most $w$ occur. With neighbor cap $j$ and extension cap $u=\min(j,H-p)$ replace the crossing edge allowance in SX5 by
$$2up+(j-u)\max(p,\min(4,2p))+(h-j)\min(4,2p).$$
Each old ridge touching a new face $X$ takes form $X-Z_i+q_i$ with deleted pair $Z_i$. A positive triangle across old cliques must delete the same vertex. There are at most two choices and two require equal deleted pairs, hence adjacent old ridges. Two contacts within one clique give a negative triangle. Thus subtract at least $\delta=\binom h2-\binom{a+1}2$ from $h^2$ in SX5.

## SV6 Reselection within a batch

On any $m$-face subbatch first apply whole-batch SX5 and JM3. Alternatively loop over actual maximum degree $s$, applying SX5 with $u$ relaxed to $h$ for the first clique. Recurse on $m-s$ faces at degree cap $s$. Maximize over $s$ and take the lesser of this and the first bound. For $h=7$ or $p>21$ use only the whole batch. Every complete path retains all old cliques, so still deduct $6A\delta$ per face, as well as missing contacts and internal contributions for fixed old cliques on a single face. The sevenlow.batch routine recurses over edge intervals, stopping when the interval upper bound does not exceed an existing singleton maximum. Initialize at zero for no edges.

## SV7 Exceptional neighbors

Start DO1 in a largest component, keeping $l=R+2-2h+a$ first-loss faces or $R+1$ at $h=0$. At least $t=\lceil h/(h-a)\rceil$ ridges are initial, taking zero without ridges. Prioritize whole components whenever possible. A noninitial ridge thus contributes exceptions to only one first-loss face and at most twice. Hence $d=2(v+h-\max(1,t))$. For one loss face on one ridge bound the exceptional count by $D=\min(v+2(h-t),d,p+h-1-t)$. By SV2 the exception price is $P=2B+3A\min(D+3,p+h+1)$. With initial ridges, each residual nonloss face contributing fewer than twice saves at least $P$. If contributing twice it lacks two common vertices of the initial component and neighbors none of its faces. The square and cube save at least $4tB+6tA$. This only deducts the base term per clique, disjoint from SV5 pair deductions. Before SX8 completion therefore subtract $v\min(P,4tB+6tA)$. For zero $l$ use only $B_2<n^2+4hn$.

## K7 Lower range certificate

The sevenlow.py program starts with all SV1 initial ridge counts, degree floors and $n$, then loops over $a$. Test DO1 and the SV5 nonisolated count first, then SV4 with 22 initially and the lesser of 22 and the minimum clique floor thereafter. Pass $n$ plus correction to price7 for seven-term equal tails. Descend in $p$ from the lesser of previous degree and $n-R+2h-a$ to one, stopping at eight for clique one. After deduction test all possible $w$. Retain every ancestor comparison and use SV6, SV7 and SX7. The five ranges are 14, 15, 16, 17–18 and 19–20. Successful exit requires no unresolved branch after the eighth deduction.

The same inequalities are also implemented by sevenfast.js, recorded in logs/sevenfast.json. Split edge counts downwards in lengths one plus the floor of the potential edge count divided by 660. Use JM3 for an upper bound on $6(e+G)$ on each interval. If no greater than a bound already attained at a higher edge interval, this interval gives no larger positive linear combination. Include zero edges separately, preserving the maximum. Keys use bases 10, 100, 16 for $h\le8,p\le83,c\le12$. With scale $420^2$, check safe integers for the combined goal and square-completion numerator at each step. Initial powers use at most seven cubes of 83 and the equalized remainder. There are at most eight deductions, each cubic amount below one million, safely within range. All five ranges pass. The separate run in logs/sevenlow.json also passes in full, using the same mathematical tests with rebuilt batch caches. The depth counters record visits. A search can stop as soon as a bound excludes a branch. In dimension 14 the first counters are 1285 in sevenlow.json and 1292 in sevenfast.json. The next seven counts agree. Each implementation is checked against its own log.
