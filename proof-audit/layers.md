# Rank-five layers

## FL1 Edges leaving a clique

Only minimality among subfamilies is needed. By K4 the fifth value exceeds four and all proper subfamilies satisfy the required prefixes. Let a full $p$-clique have $\ell$ outgoing edges. The leading-five projection on it has decreasing compression values $x_i$ and trace $t$. Its contribution is at most $px_1$ and the other block's at most $m-p+\beta(5-t)$. Cross projection squares are $\sum x_i(1-x_i)$. Now $10-\beta(5-t)$ is the minimum of five expressions $jt+\binom{5-j}2$. Use an attaining index, pay the cross term by $\ell/\eta+\eta\sum x_i(1-x_i)$ with positive $\eta$, and complete squares in $1-x_1$ and the other at most $\min(4,p-1)$ entries $x_i$ to get
$$
4\ell>4\eta(j+\binom{5-j}2)-(\eta-p+j)_+^2-\min(4,p-1)(\eta-j)_+^2.
$$
For each $j$ the cut routine of layers.py maximizes the right side on an eighth-grid and minimizes over indices. For $p=2,\ldots,8$ this yields lower bounds 8,11,14,15,16,16,17. The right side is nondecreasing thereafter.

## FL2 Second clique

Keep $y,t,z,\ell,e$ of CQ5. The exterior maximum ridge degree $s$ satisfies the clique deletion bound. If $p+s>g$ with g the largest core size bound, the ridges must be far, hence $\ell\le4+2(y-s)$. Constant directions give first two sum at least $p+s$. If above $2(m+10)/5$ use the square prefix bound $(p+s)^2/2+(m+10-p-s)^2/3$ with tail $100/(m-5)$.

Let $A$ count far edges, $D$ near-far, $b$ same-group and $h$ intergroup, totaling $e$. A label pair with $w$ near faces and $v$ clique neighbors gives $\binom{w+v}3$ negative triangles without repetition by uniqueness of the union. The label routine tries $1\le w\le j-v,0\le v\le2$ deducting $w,wv,\binom w2$, truncating the last demand at zero, returning a large sentinel if impossible. CQ5 requires $2h+\ell\le(j-1)t$.

The groups recursion orders group sizes $x$ decreasingly, starting at index zero. Group $i$ offers at most $ix$ intergroup equal-label pairs with predecessors. For largest graph star $r$ apply the FS2 deletion count with FD4 cap $\max(3,r)$ on remaining graph adjacency since pairwise intersecting graph edges share an endpoint or form a triangle. At $r=p$ the center cannot have a clique face, consuming $r$ of $2t-\ell$ missing incidences. If far faces exist choose one maximizing near contacts. It must obtain at least $\lceil D/z\rceil$ neighbors in at most two groups, using edges on the same exterior triple, at most $\min(x,3,2+x-r)$ in each. Enumerate participation per group for the full upper bound.

## FL3 Extension corrections

Choose largest far clique $i$ of either sign. A positive ridge misses at least two points and has at most two near extensions. A negative clique union misses at least one point. With a near face there is exactly one omission, so dropping one of three exterior points gives at most three near faces. Hence $D\le2t+\min(3,t)(i-2)+6(z-i)$. Use the clique deletion bound for other far edges including extension costs.

If $A>0$ also choose a maximum positive clique of size $s$. Put $u=\binom s2,n=z-s$ with at most $f=\min(A-u,D_{\rm edge}(n,\max(s,j)))$ far edges outside it. Other ridges have at most one clique extension so counting on outside far edges gives pure far positives at most $\binom s3+\lfloor sf/3\rfloor$ as in CQ5, with degree including extensions at most $s$. Pure far negatives number at least $\max(0,A-u-f-n,L(z,A)-\binom s3-\lfloor sf/3\rfloor)$.

Let this ridge have $v\le\min(2,p-s,t)$ near extensions, leaving nonnegative $a=A-u,d=D-vs,H=h-\binom v2$. If it misses two points, a nonextension near face making contact must use the variable point so has at most one neighbor. Three missing points give $v=0$ and at most three clique faces in contact by restoring a point. More give none. Thus $d\le6n+\max(t-v,[v=0]\min(2t,18))$ and at least $(d-6n-t+v)_+$ negative triangles on two far and one near face by double contacts.

Other ridges meeting far faces have $i\le w=\min(s,n+1)$ far extensions and $l\le2$ near ones giving $\binom i3+l\binom i2+i\binom l2$. In total $\sum\binom i2=a,\sum il=d,\sum\binom l2\le H$. Use $l\le2$, or $l\binom i2\le(w-1)il/2$, or charge $l\le1$ first then correct for $l=2$. These give
$$
(w+4)a/3+d/2,\quad (w-2)a/3+\min(2a,(w-1)d/2)+\min(d/2,wH),\quad (w+1)a/3+\binom{w+1}2H .
$$
Floor integer contributions separately. Add $\binom{s+v}3$ and deduct the two negative lower bounds for farvalue. At $A=0$ only two near and one far can contribute, at most $\min(\lfloor D/2\rfloor,(p-2)h)$.

## FL4 Signed allowance

Bound positives not involving far faces and outside the leading clique's internal count by CQ5's two same-group terms and by $\lfloor pb/3\rfloor$ since with $i$ near faces and $v\le1$ clique extensions on a ridge, $(i-2)/3+v\le p/3$. For positives involving far faces use both CQ5 terms and the FL3 ridge expression. By $i+l\le p$ the first two terms sum to at most $(p+2)A/3$ and the third at most $\min(D/2,(p-2)h)$. Alternatively using $l\le1$ first gives $pA/3$ with only $h$ exceptions costing at most $2\binom{p-2}2/3$ each and third term at most $(p-2)h$. Subtract pure far negatives then minimize with FL3's net bound. Also deduct FL2 label negatives and SM3 same-group doubles. The layer routine enumerates $t,A,D,h$, recovering $b$ by subtraction. Use groups first without slot and intergroup demands then with actual demands.

## FL5 Largest graph core

For a maximum core of $g$ faces the sizes of two intersecting ridge cliques sum to at most $g+1$. Thus cliques exceeding $\lfloor(g+1)/2\rfloor$ are disjoint and contain at most $\lfloor m(p-1)/2\rfloor$ edges in total. Bound positive intermediates on remaining edges by small-clique degree. The graph routine splits at maximum star $r$ with recursive remaining adjacency and positive triangle bounds $e,b$. At most $t=\min(2(g-r),r(r-1))$ cross edges occur. Positives using one star edge and two others number at most $\min(e,\lfloor t(r-2)/2\rfloor)$ since their common point permits just one star edge and each triangle needs two cross edges. Add exact star counts retaining only coordinatewise maximal pairs.

For each bound pair $(x,a)$ try internal edge counts $e$ on $n=m-g$ outside faces. Graph cross counts range from $l=\max(0,E-x-e)$ to $t=\min(3n,E-e)$. Negative triangles using exactly two graph faces number at least $\max(0,l-n,2l-3n)$. Each exterior ridge has at most one graph extension, giving other positives at most $\min(\lfloor pe/3\rfloor,\lfloor(p-2)e/3\rfloor+\lfloor(p-2)t/2\rfloor)$, less pure exterior negatives. Alternatively at exterior maximum ridge $s$ its clique edges admit at most one graph extension requiring $s<p$. Each other edge contributes at most $\min(p,s+1)/3$. Deduct FL3's pure exterior negative minimum. The exterior routine takes the smaller and adds $a$. Search $g$ descending for the first feasible upper bound without requiring monotonicity.

## FL6 First restrictions

In layers.py trial uses twentyfold coordinates for leading moments, rounding the CQ4 tail negative magnitude upward on that scale to $10^{-8}$. The signed sum must strictly exceed need. A negative clique forcing magnitude $j-2\ge10/(m-5)$ requires tail squares above $(j-2)^2+(12-j)_+^2/(m-6)$ since $x^2+(10-x)_+^2/(m-6)$ is nondecreasing thereafter. Use FL5 then FL2–4 for all $\ell$. For $20\le m\le22$ take $2\le p\le m-8$ and for $23\le m\le65$ take $2\le p\le7$ with $2\le j\le m-p+2$. FL1 requires only subfamily minimality. For larger $m$ with $p\le7$, Inv2 requires $(m+5)(m-20)<50(m-1)$, but $m^2-65m-50$ is positive and increasing from 66. CQ6 thus gives $m\ge23,p\ge8$.

## FL7 Graph lower bound

Choose a largest graph core with $n=8,9,10$ exterior faces. Treat the first two cases first so $g\ge14$, then exclude $m=23$ before the ten-face case. An exterior neighbor of a star graph would share a $d-2$-set with the whole star contrary to maximality. For a star use direct sums with Graph, CQ6 and lower ranks. Otherwise the shifted graph top is at most $g-.9$. Use the spectrum of the complete graph if components have size at most $g$. Otherwise the nonisolated part is a nonstar tree. Bound the absolute Laplacian by degree-weighted row sums. Leaves give at most $g$. At degree $b\ge2$ the neighbor degree sum is at most $g$ since neighbors are independent, giving at most $b+g/b\le g+.1$ by endpoints.

The graph compression $Q$ has maximum $1-b$ where $b$ is the least exterior frame Gram value. Its trace is $t=5-f$. Use graph bound $g+B(t)$ with $B$ interpolating $(1,-.9)$ and the rank-two through five $\beta$ nodes, extending the first segment to zero. Its intercepts are at least minus ten, hence $(1-b)B(z/(1-b))\le B(z)+10b$. Raise unshifted graph eigenvalues to floor $\eta$. Rearrange weights, writing $z$ for trace on originally high values, with $z\ge1-b$ if such directions exist. Normalize the high part and apply the graph bound. Adding $(\eta-1)(t-z)$ gives a convex function in $z$. At $z=t$ this gives target $g+\beta(t)-(g-10)b$. With eight or nine outside faces extend the other endpoint to zero using $(\eta-1)t\le\beta(t)+14/5$. With ten faces use $(\eta-1)(t-1)\le\beta(t)+.9,\eta\le8$ at $1-b$ and $(\eta-1)t\le\beta(t)+10$ when no direction is high. For $b=1$ the claim is direct.

## FL8 Stronger cross term

With CQ2 notation, right-multiply cross columns by the projection $J$ onto the row space of the cross projection block, preserving the pairing. Complete squares with $v+\alpha\delta_i$ and $v\ge2\alpha,\alpha\ge1$. By $(v+\alpha\delta_i)(1+\alpha\lambda_i/v)\ge v+\alpha\eta$ the cross cost is $v(f-T)+D/(v+\alpha\eta)$ with $D=\|CJ\|_F^2+\alpha\|HCJ\|_F^2/v\le3n$ plus uncovered term $\operatorname{tr}\Delta[(\alpha-1)Q-\alpha Q^2]$. Take the positive part in brackets with $\Delta\le\eta I$. Four terms are at most $\eta(\alpha-1)^2/(4\alpha)$ each. The maximal $Q$ direction contributes positively only for $b>1/\alpha$ and then at most $\eta b(\alpha-1)^2/4$. Since $T\ge b^2+(f-b)^2/4$, provided $(v-u)f/2+\eta(\alpha-1)^2/4\le4$ the FL7 saving pays the terms involving $b$.

For an exterior positive clique missing at least two core points, at most two columns meet the graph and this suffices. For one omission a common graph edge $xy$ occurs when available and all remaining row supports are disjoint. With nine faces projected squares are at most $9+2\cdot5=19$ and with $w$ incomplete columns also at most $27-w$. Hence for $\alpha=1$ use $D\le19+16/v$. With ten faces and no common row the squares are at most ten and image squares at most twenty. Otherwise let $s$ count missing additional edges, giving original squares $30-s$ so $D\le40-s$. Alternatively the common row costs ten and remaining rows have diagonal column Gram of additional edge counts $i$. In $HC$ each private exterior row contributes one only when $i=1$ and the common endpoint rows cost $s$ combined. Thus $D\le10+2\cdot5+s/2$. The two bounds together give less than 27.

## FL9 Rational intervals

floor5.py extracts only literal parameters of two programs from the source archive. It independently computes the exact bound recursion and quadratic interval extrema. CQ1 and FL7–8 require
$$
(c+v)f+(u-v)f^2/4+\Phi/(4u)-n+D/(v+\alpha\eta)+\eta(\alpha-1)^2/\alpha\le10-\beta(5-f).
$$
Check lifting conditions and coefficients at endpoints without crossing integers. The margin is affine or convex quadratic. In the quadratic case test the vertex as well. For eight and nine faces use the whole table or distinguish full positive clique, full negative clique and neither. The minimum over 25 segments is $497/21492$. Thus at $m=23$ use $g\le13$, rerunning FL6 for $p=2,\ldots,13$ to exclude all. Ten faces split into positive clique and the rest with minimum $46007/4594800$ over 31 segments. Thus $m\ge24$ and at least eleven faces lie outside any core.
