# Graph profiles

## PF1 Pairs outside a star

Fix an $i$-star in group $A$. Consider far faces with $x+y>3$ contacts where $x,y$ are the numbers in each group. If neither is $A$ charge $x+y-3$ to distinct-label pairs by FB1. Otherwise take $x$ in $A$ and use the other group's $\binom y2$ pairs first. Recovering that group and triple fixes the other group as $A$. Only $x=3,y=1,2$ leaves one pair unpaid. Its triangle in $A$ has a nonstar edge. Pair that with an edge in the other group preferring distinct labels. If only equal labels work the other group has just one edge and both remaining triangle edges pass through the star center, determining that center as the third point. The three pair charges have distinct group types, giving $D-3z\le\binom{t-i}2$.

Alternatively count equal-label pairs. Each far face gives at least $x+y-3$ by only three available labels. Fix one such pair. When neither group is $A$ an extra edge determines the third point with at most $t-i-2$ choices. If $A$ occurs and the other group has at least two contacts, use its other edge with at most that group's size minus one choices. If just one, $A$ has a triangle through the fixed edge. Distinct third points use disjoint additional edge pairs. Charge each triangle a nonstar edge, using the fixed edge if the other two lie in the star, which uniquely forces the center as third point. Thus this branch gives at most $|A|-i$ choices and together at most $t-i-1$. Hence $D-3z\le h(t-i-1)$, including $t=i$ when $h=0$.

## PF2 Graph degrees

For $g$ graph edges write the decreasing nonisolated degree sequence $v$ of sum $2g$. Internal adjacency is $\sum\binom{v_i}2$ and signed triangles equal $\sum\binom{v_i}3$ minus graph triangles. Delete vertex $i$. Edges involving nonneighbors number at most the sum of the largest $|v|-1-v_i$ other degrees and each remaining edge makes a triangle. Maximize this lower bound across vertices. The prefix restriction of the original program follows by counting internal ordered pairs and limiting exterior neighbors by prefix length.

In profile5.py generate decreasing partitions. After $b$ terms with $l$ remaining, the next $r$ must satisfy $r\le b+l-r$. In place of the prefix test, peel the highest-degree vertex. If it joins a lower-degree point but misses another of equal or larger degree, that other point has a neighbor distinct from these three which misses the lower point by comparing neighbor counts. Switch the two edges, preserving simplicity and degrees. Iteration places the highest vertex's neighbors first. Thus peeling removes no feasible sequence. Retain undominated pairs of adjacency and signed triangle bounds as FL5 needs only these.

## PF3 Excluding degree eight

If a subfamily-minimal counterexample has maximum degree at most eight, FL6 and ST5 give $p=8,m\ge31$. In Inv2 use $\lambda>(m+5)/5$. Starting at $m=72$, $m^2-70m-75>0$ and increasing, giving upper limit 71. In profile5.py check each $m=31,\ldots,71$ and $2\le j\le m-6$ with FL6's trial, using PF2 for 31 faces and graph otherwise. Throughout $4(m-1)\le36(m-5)$ and $\binom{71}3<10^5$. Repeat ST5's replay filter also applying PF1 to the chosen maximum star. Only 32 faces reach star comparison in logs/profile5.json, with all 366 excluded.

## WT1 Directional graph estimate

For graph block $G$ put $M=H^\top H$ and keep $Q,C,J$ from CQ2. Restricted triangle boundary columns yield $\|CJ\|_F^2+\|HCJ\|_F^2/2=D\le3n$. Fix $w>0$. In each $M$ eigendirection $l$ complete squares with weight $(1+l/2)/w$ to bound cross cost by
$$D/w+w\operatorname{tr}[(I+M/2)^{-1}(Q-Q^2)].$$
The graph projection has eigenvalues $1-x_i$ and zeros, where $x_i$ are exterior frame Gram values. The squared basis-change entries are doubly stochastic. Each set of rows meets at least as many columns in its support. Match, subtract minimum matched weight and renormalize. The number of positive entries decreases, giving a convex combination of permutations. Thus treat each pairing via
$$(l-1)(1-x)+2wx(1-x)/(l+2).$$
For fixed $x\in[0,1]$ this is convex in $l$ with slope at most one. Exterior completion parameters may be chosen separately at each vertex because the projection and $w$ were fixed before mixing.

## WT2 Reduced prefix

FL9 and ST5 give $n=11,g\ge20,p\le g-10$. On graph edges apply Inv2 to $\lambda=\lambda_{\max}(M)-2$. If $\lambda\ge g-8$ then $\lambda(\lambda-p+2)\ge4(g-8)>2(g-1)$, impossible. Thus the graph top is at most $g-6$. Graph gives the remaining prefixes, with five decreasing values bounded in prefix sum by $g-20+(14,23,26,30,35)$. If the parenthesized budgets already hold, no decrease is needed. Otherwise cap all values at a common level until the parenthesized budgets hold and some prefix is tight. If more values were decreased than this prefix length, the longer prefix has strictly smaller allowed mean yet all equal capped values, impossible. Thus total decrease is at most $g-20$. The WT1 slope allows replacing $g$ on the right by 20 simultaneously.

In an exterior positive clique with ridge missing at least two core points only two columns can be nonzero. For one omission use FL8's common-edge splitting. Without common edge, private rows have squared diagonal at most two and $D\le10+11$. Otherwise let $i$ count other present edges per column and $s$ count total missing. The common row contributes 11, the two common image rows contribute $s/2$ and remaining diagonal weights are $i+[i=1]/2\le2$, giving $D\le21+s/2$. Without projection we also have $D\le33-s+11$. The lower envelope is at most $86/3<29$.

## WT3 Eleven faces

weighted5.py uses adjacent differences $d_j=l_j-l_{j+1}$ with a terminal zero. Prefix coefficients are $\min(i,j)$. With exactly $h$ positive differences the tight prefix constraints need full rank on these $h$ coordinates, else perturb both ways. Enumerate supports and equally many tight prefixes, solve by determinants and check every constraint, giving 30 vertices including zero. Pay the exterior by CQ1 with $u,c$ and use WT1 at $w=83/10$. Check endpoints and interior concave maxima of the quadratic in each $x$. Try the three choices $(u,c)=(14/5,-1/2),(3,0),(19/5,9/20)$ in order. The logs/weighted5.json coverage counts for positive clique, negative clique and neither are $(18,4,8),(30,0,0),(18,4,8)$, with minimum margins to 41 respectively $1/166,13421/9296,1987/464800$. Thus at least twelve faces lie outside the largest graph core.
