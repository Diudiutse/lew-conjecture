# Recursive clique deletion at rank five

## PE1 Deleting a clique

Let the current family have $n$ faces, actual ridge degree $s$ and negative clique and core caps $j,G$. Delete a full clique of size $s$ leaving $z$ faces, actual ridge degree $v$ (one for empty), residual edges $e$, cut edges $l$ and positive and negative mixed triangles $x,L$. At each step
$$E=\binom s2+e+l,\qquad B=\binom s3+B_Z+x-L.$$
Every other ridge with an internal clique extension has only one, so its other extension counts $k$ sum to $l$ with $x=\sum\binom k2$. Also $k\le c=\min(v,s-1,G-s)$ since the common core supports at least $s+k$ faces. Thus $x\le\min(e,F(l,c))$ with $F$ the sum of binomials after filling bins of size $c$ greedily. For $G=s$ no cut edges occur.

When $v=s$ or $v>G-s$ the largest residual clique has no original extension, so deduct $\binom v2$ from available $e$. In the latter case the ridges are at distance at least two, giving at most four cross edges. In the former if adjacent their union is absent since it would extend the residual ridge, so only equal completions meet. Use $\max(4,v)$. The other $z-v$ faces each have at most two cross edges. Empty-family relaxations remain nonnegative. For $t$ near faces let $r$ be the largest near extension count. Other such ridges have at most $\min(r,t+1-r)$ near extensions since intersections have size at most one. Thus xcost maximizes $\binom r2+F(l-r,\min(r,t+1-r))$ for $1\le r\le\min(l,t,c)$. This bound is nondecreasing in $t$.

## PE2 Mixed negative triangles

Group near faces by label with multiplicity $w$ and $a=0,1,2$ endpoints meeting the original clique. For each $a$ sum $w,\binom w2$ to obtain $W_a,h_a$ with $h=\sum h_a$. Then $\sum W_a=t,\sum aW_a=l$ and $2h_a\le(j-1-a)W_a$. Exactly
$$L=W_2+h_1+2h_2=l-t+W_0+h_1+2h_2.$$
Thus $L\ge l-t+\lceil2h/(j-1)\rceil$ (when $j=2$ the last two $h_a$ vanish). Also $2h_0+h_1-W_0\le(j-2)(2W_0+W_1)/2=(j-2)(2t-l)/2$ giving $l-t+2h-\lfloor(j-2)(2t-l)/2\rfloor$. The charge function maximizes both and zero, deducting only mixed terms.

Same-group edges are at most $b_0=\min(e,F(t,G-s))$, also bounding mixed positives. The remaining $r=z-t$ far faces participate in at most $A=r\min(6,2(G-s),t)+\operatorname{edge}(r,\max(j,v))$ internal edges. Thus $h\ge(e-A-b_0)_+$, $e\le A+\binom t2$ and $2h+l\le(j-1)t$. The shell routine checks each $t$ and deducts charge at minimum $h$ to bound $x-L$. Apply additionally only for $s\ge4,e>F(z,G-s)$ and otherwise keep $L\ge(l-z)_+$.

## PE3 Sizes 35 through 38

peel5.py uses top-down keys $(n,s,j,G,E)$ with only $E=B=0$ at $s=1$. First apply FD4 and CQ5 edge and degree-moment bounds. Then enumerate $v$ and $l$ descending, obtaining $e$ by equality with $l\le\min(2,j-1)z$. If smaller entries bound actual residual families then maximizing the combined PE1–2 bound preserves the property. Skip when even using crude child bound $(v-2)_+ e/3$ cannot improve the current maximum. Global positives number at most $P=\lfloor(s-2)E/3\rfloor$, so $B\le\min(P,2P-\operatorname{low}(n,E))$ and return once attained. Values below $-\binom n3$ are unrealizable.

At the outer level retain $S$ with $S\le\max(g-p,z+2)$ where $z$ again counts far faces. Ridges with far faces allow at most two near extensions and cross-group pure near ridges at most two too. Relax the recursive core bound to $m-20$. Bound mixed positives by same-group edges, xcost and missing edges from PE1 then subtract charge. Compare with FB2 and XC5 requirements. fastpeel.py first relaxes xcost with $t=y$ and subtracts only $(\ell-y)_+$ then compares at actual $t$.

## TW1 Weighted graph spectrum

PE3's exclusions give $g\ge19$ relaxed to 18 with $p\le g-5$. Weight graph Laplacian rows by nonisolated degrees. At degree $a$ the absolute row bound is $a+\min(g-5,2g/a-1)$. Degrees one and two give at most $g-3$ directly. Else evaluate the convex $a-1+2g/a$ at endpoints $3,g-5$ giving at most $g-3$. Thus reduce as in WT2 to prefixes $(15,21,24,28,33)$. The WG2 column check at weight three tenths also holds for $11\le s\le19$ by stronger in spec20.py. When $s=9,10,11$ a remaining eight-clique saves four more since decreasing weights decreases the Gram. Otherwise residual degree is at most seven.

## TW2 First two terms

Start as WG3. For $s=10$ with residual degree at most seven Inv2 gives residual top at most nine. Split along the clique constant and its orthogonal space. With $r$ single contacts cross squares are $r/10$ and at most $20-r-r/10$ respectively. Eliminate the clique block of $11I-N_A$ to get lower bound $2-r/10-(20-1.1r)/11=2/11$, hence first value at most eleven.

For $6\le s\le11$ with residual degree $t\le\min(7,s)$ use $a,E$ from WG3. Three times the nonclique positive count is additionally bounded by $(s-2)(a+2z)$ since each nonclique edge has at most $s-2$ extensions. Actual cut count $c$ forces at least $c-z$ negative triangles. As $c-\max(\binom j3,c-z)$ increases weakly with $c$, substitute $c=2z$ to bound edges minus negatives by $E-\max(\binom j3,z)$. Thus moment strengthens WG3 with these two terms and checks the second prefix for $j=2,\ldots,20$.

## TW3 Further prefixes

Suppose $z=20-s\le4$. Subtract the clique block to leave $B$, whose positive and negative inertias are at most $z$ each, trace $z$ and square trace at most $z^2+4z$ with parity $z$. Denote its first $i$ positive sum by $L_i$. Interlacing and subadditivity give $S_{i+1}\le\min(U+L_i,s+L_z)$. For $L_i\ge q\ge z$ the square trace is at least $q^2/i+(q-z)^2/z$ by Cauchy and strictly larger when exceeding $q$ strictly.

At $z=4$ obtain $L_3\le9,L_4\le10$. If the first two sum is at most 20.5 the fourth prefix is at most 25.03 and the fifth 26. Otherwise $B$ has first at least 4.47, exceeding $10/i$ for the indices in use. Deduct its square before Cauchy. At fixed $L_i$ the lower bound increases with the first. At first 4.47 it increases with $L_i\ge4.47$. Thus $L_3\le8.47,L_4\le8.97$. For $z=2$ use WG3, for $z=1$ interlacing bounds the third at zero and $z=0$ is a full clique.

At $z=3$ obtain $L_3\le6.97$. With square trace at most 19 use $L_2\le5.77$. Otherwise square trace equals 21 so the three remaining faces are pairwise adjacent and all double contacts. For a positive triangle let a rank-two projection have residual compression values $x,y$. Its contribution is at most
$$3x+2\sqrt6\sqrt{x(1-x)+y(1-y)}\le(3+\sqrt{66})/2<5.77,$$
by $y(1-y)\le1/4$ and Cauchy on $x-1/2$ and its complement. Since $B$ has at least fourteen zeros this also bounds $L_2$. Both cases give third sum at most $17.02+5.77$.

For a negative triangle the three share a union. If omissions differ, the union contains the first ridge and labels agree. Otherwise labels are the three edges on three points. Put ridge points before exterior points and index the missing position $h$ from zero. Orient labels $u,v$ and multiply by $(-1)^{h+d-1}$ to get cross columns $e_u-e_v$. For equal labels use consistent orientations. Deleting the other omitted point shifts the larger index by one, giving negative sign product. For three edges use cyclic orientation so the shared point is incoming and outgoing, again giving negative product. Both residual blocks are $2I-J$ and cross Grams respectively $2J,3I-J$. In $3I-B$ eliminate clique coordinates to obtain positive semidefinite Schur complements $I+J/3,4J/3$. The clique constant decouples, giving first seventeen and second at most three, so second prefix 22 suffices. Every $z=3$ case permits shifted fourth and fifth bounds 28 and 29.

## TW4 Twenty-one exterior faces

spec20.py extracts only 21 literal parameter lines from the source archive, giving 25 degree and branch combinations. Verify TW1–3 rational comparisons and enumerate 28 graph spectral vertices with all exterior vertices using WG4 recursive matching. The minimum margin in logs/spec20.json is $49683/3220000$ attained at $s=11$ with residual degree at most seven.

The PE3 comparisons in logs/fastpeel.json pass for ten pairs. At $(37,11),(38,11),(38,12)$ respectively 85, 20 and 446 records enter the final test and zero at the other seven pairs. Thus TW1 applies and TW4 forces at least 21 faces off each core.

## P39 Size 39

By TW4 relax $g$ to $m-21=18$. EX1 leaves $10\le p\le14$. The twentyfive.py calls fastpeel.verify(39,p,21) leave 0,0,3788,303,0 after PE3, all excluded.

## Y25 At least 26 outside

Under subfamily minimality P39 gives $p\ge15$ relaxed to 14. FB2 with $y=25$ gives quadrupled tail square budget $8x-1125>0$ and $141\le x\le350$. TW4 gives $q\le4$. Using placeholders $p_*=27,G_*=31$ in PE3, actual residual core sizes are at most 25 and the FB2 negative clique bound suffices. Outer $S=p_*$ never occurs and cliques with $S>4$ cannot extend to the original clique. Use only $\min(4,S)$ in xcost. The outer test relaxes actual core conditions and disables actual negative counts in placeholder mode, taking 14 for the star prefix lower bound. All 210 iterations of fixed25 in twentyfive.py pass.

## P40 Size 40

Y25 and the maximum-degree minimum require only $p=10,\dots,14$. Also check 15. Use PE3 with $g\le19$. The sizes routine in faster40.py recursively partitions near faces by decreasing group size, with cross capacity later size times earlier group count. Allocate at least $\lceil D/z\rceil$ contacts among at most two groups with at most three per group. If a group of size $x$ supplies three, those labels form a triangle. Each other group member misses at least one such edge so deduct $x-3$ from capacity. If there are no far faces, no contacts are required. In tight the main far clique has $s$ far and $v$ near faces. Another ridge sharing a far face shares a core and thus has far degree at most $g+1-s-v$. Otherwise the bound is $z-s$. Cap fill also by their maximum. At far degree below two count only positives using one far face and two near, bounded by near edges and half the cross count, zero when total degree is below three. Before star enumeration faster40 uses group capacities six and nine and omits the full coverage requirement in outer and tight. Larger capacities relax contact restrictions and lower penalties.

The logs/faster40.json counts entering test for the six degrees with assertions enabled are as follows. No case survives.

|Degree|10|11|12|13|14|15|
|---|---|---|---|---|---|---|
|Count|0|1339|19191|10834|303|0|

Thus any minimal counterexample has at least 41 faces. JM4 does not use this bound.
