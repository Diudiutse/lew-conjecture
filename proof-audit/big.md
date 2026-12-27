# Bounds at large ranks

## BA1 Prefix breakpoints

Extend to the upper reduced dimension R by adjoining common points. If omissions and each ridge-connected component have at least $t_0$ faces, at finite upper endpoint T use support $N=R+T+\lceil T/t_0\rceil$. Check gap$(k,r,t_0-1)$ at $2,R,R+1$ and use LL1 and DF3 endpoints.

Suppose a block has $m\ge n$ faces with extra prefix bounds $m-D_i$ for positive sums, the first from LL5. Take w as in LL5 and set $g=\max_j(jw-\binom j2)$, $n^*=\max(n,g)$. The band.profile cumulative entries are zero, $\min(n^*+iw-g,n^*-D_i)$ and finally $n^*+(q+1)w-g$. Sort differences decreasingly, append copies of w and add $m-n^*$ to the first entry to dominate every prefix. On $[j-1,j]$ the jth term gives g so include only interior breakpoints $(\binom j2+D_i)/(j-i)$ with $D_0=n$. Differences are affine on each piece and checked at endpoints to be at least w. Ordered prefix sums maximize affine functions so endpoint interpolation suffices. For a single first term one may also use red from LL5.

At finite N apply V12A with common parameter $\delta=R-1+j-1$, since link terms are at least $j-1$. Endpoint replacement by the larger of zero and the floor of upward-rounded w minus one only relaxes the bound. Check exterior entries plus R against N individually. After restoring the charge the actual face count and first-entry charge bound suffice. Infinite ranges use LL4. Reverse pairing matches extra head terms only to tails. If compression gives $\lambda_h\ge E\ge k-1$ use MP2. First separate $s+kw-g$ then lower all h leading entries to E and use w for the rest. Both angle functions less their link argument are nonincreasing in that argument. The band.compare routine uses scale $2W$, rounding entries up and charges down, flooring variable parameters and using integer square root of the floored radicand plus one. The nonnegative count of remaining slots verifies k accommodates all heads.

## BA2 Three points

Take B on $r_0=\max(21,k-6)\le r\le R<2k$. Since $b\ge k+1$, if h points have $t'\ge T,c\le C$ then MP1 gives ridges each containing all other points. In one point's link choose the other $h-1$ ridges and B with $T-C$ extensions per group. The former omit their respective points and thus are disjoint. Cross magnitudes at most one by MP1 cancellation give hth value at least $T-C-h+1$. BA1 compression excludes this.

Choose the three most frequent remaining points, of ranks at most $h+2$. Each can be paired with $m=r_0-h-1$ points no more frequent, including itself. LL2's first layer $u=1+\lfloor(k-1)^2/2\rfloor$ gives $ma\ge(m-1)u$. After deleting the B clique, adjoin that point to a ridge of maximum residual degree in the link. At distance one from B use NN5's $m-1$ points. At distance two at most two first-layer faces contain the new ridge, so use $m-2$ intersection points. If all three distances are at least three, the first layer contains none of these new ridges and the total is at least $2u$. Use the minimum of the three for z. Put $D=\min(\lfloor3k/2\rfloor,Z-7)$ with $A\ge2D+\max(30,R+10)$. By SH2 when $b\le a-D-10$ use $2H\le s-D$. Otherwise residual top is at most $a-D-4$ and the two corrections total at most $(a+R-1)/(a-D-4)+4/9\le2+4/9$.

## BA3 First band

The omission and component threshold $t_0=2k-5$ follows from LL1's second omit.py test. Since $R<2k$ all dimensions $2,R,R+1$ lie in its $[2,2k]$ and LL1 convexity applies directly. In band.py ranks 21 through 267 use six rows of pars and eight integral percentage ranges. First test BA2 compression with exterior profile (T,0). Then compare link $(A+k+1,k+1,D)$ with two exterior blocks, $(2k-5,0)$ and finite support for $t'\le T$, $(T,C+1)$ and infinite support for $t'\ge T$. All pass in logs/band.json, giving $r>R$.

## BA4 Candidate count

If $j\le4$ ridge cliques cover the family, after row removal each face in $b'$ cliques loses all internal off-diagonals and has absolute row sum at most $b'-1+2(j-b')\le2(j-1)$. Rank interlacing contradicts G3. With union size at least $2k-4$, if the other side has $n\le2k-4$ then CA4 gives cut count greater than $(k-2)n-n^2/4\ge(k-2)n/2>2jn$, impossible. Thus cut count exceeds $(k-2)^2$ and exterior neighbors exceed $(k-2)^2/(2j)$. For one clique use LL2's u.

Any $e+1$ points have a-values summing to at least eu, so $(e+1)A\le eu$ allows at most e exceptions. Suppose n points each have a link cover by q ridges including B leaving at most v. Select j starting with B, keeping the chosen ridges in each surviving intersection point's cover. Add adjacent ridges successively. At least $l=n-j+1$ points remain, or retain fewer but at least two. On average neighbors contain fraction at least $(l-1)/l$ of these. If this fraction times the strict neighborhood lower bound reaches $v+(q-j)(v+q)$, some point exceeds that count. At $j=q$ this is impossible. Otherwise a new ridge covers over $v+q$ neighbors. It must be adjacent since at distance at least two each clique permits at most two completions. Every remaining point includes it in its list since any other ridge covers at most one of its faces. The condition $v\ge2k-4$ keeps subsequent cuts applicable. Deduct $n-1$ exceptions per cover condition.

## BA5 High-degree cut

With all degrees at least $2k$ the j ridge columns Z satisfy $Z^\top Z\succeq(2k-j+1)I$ and trace at most union size plus $\binom j2$ since $b'-1\le\binom{b'}2$. Let P be the leading k projection, x its trace on the union, z its trace on the column space and $\phi$ the cross squared norm. From $P^2=P$ and two Cauchy applications, $\phi\le\min(x-z^2/j,x-x^2/k)$. Deduct the column-space contribution on $I-P$, bound the remainder by BA4's absolute row sums and interpolate G3 on the other side at $k-x$ with interpolation error at most $x/2$. Cut count e satisfies
$$2\sqrt{e\phi}>(k+1-2j-x/2)x+(2k-j+1)(j-z)-\binom j2.$$
Put $a=k+1-4j,b=k-(9j-3)/2>0$. For $x\le4j$ use $az^2/j+2a(j-z)\ge aj$ so the right side is at least $a\phi+jb$ giving $e>jab$. For $x\ge4j$ use $\binom j2/x\le(j-1)/8$ and $k+1-2j-(j-1)/8-x/2\ge b(1-x/(2k))$ by endpoints zero and k. Square and use $(1-x/(2k))^2\ge1-x/k$ to get $e>b^2x/4$. Both give $e>jb^2$ and over $b^2/2$ exterior neighbors. In subsequent applications B has sufficient degree since the first added ridge covers over $2k$ faces.

## BA6 Successive interlacing

After i clique deletions let n remain with maximum degree d. Subtract ridge rows. UN3 bounds covered top by i, LR3 cross squares by $2in$ and Inv2 residual top by H. Thus $\lambda_{i+1}$ is bounded by the two-block top with diagonal i,H and cross $\sqrt{2in}$. Put $d'=\max(d,n/a)$. From $H\le d'+1+2(n-d')/(d'+2)$ get $H\le d'+2a-1$. Add at most $2in/(d'+2a-1-i)\le2ia$. Thus denominators (5,4,6,4) allow errors (9,15,35,31), relaxing the second to 16. For (5,4,4,4) use (9,16,24,33), for all fours (7,16,24,33).

For the p-prefix at first missed threshold i use $n/a_i+C_i$ for each remaining term. Loss is at least $(1-(p-i)/a_i)n-\sum_{j<i}C_j-(p-i)C_i$. If all attained it is at least final remainder less total errors. This gives tri.py and sixty.py link bounds and exterior three-prefix bounds with remainders after one, two and three deletions at least $J_1,J_2,J_3$. In large.py use all fours. If the threshold fails at zero use $n/4+\sqrt{2n}\le7n/24$. At one use $2(n/4+2+4\sqrt n)\le n-9n/34+4$ for $n\ge1190$. At two $n\ge280$ and a single term is at most $n/2+2$.

For an exterior two-prefix also use $c\ge J\ge238$ with at least U after two cliques, $5U\le3J$. For $d<c/4$, $2H\le2d+2\sqrt{5c/2}\le2d+2c/9$ loses at least $19J/36$. Otherwise the first is at most $d+9$, residual top at most $c-U+4$, and cross cost at most $2c/(c-U+3)\le5$, losing at least $U-18$. At $d<B$ for $t'\ge t$ verify $t-L-B\ge\sqrt{(B-2)^2+8(t-1)}$ for loss at least L since the left grows faster.

## BA7 Omission graph

For single-ridge classes the coverage minimum x and omission cap c satisfy $x\ge k,x>c+3,u>R+2c$. MP1 with uniform worst values gives mutual containment across classes. The other class uses up to two ridges leaving at most J. Call a ridge missing a candidate large if its degree is at least $y>J+3$. It must be in the candidate's list since at most one extension contains the candidate and each other ridge claims at most one face.

Two large ridges both missing two points have cut count at most $4(2J+R)$ since exterior neighbors containing both have at most r choices per old clique with at most two edges each. BA4 excludes this. For one ridge missing three points every exterior neighbor misses at least one, and $u>3(J+y+3)$ forces another adjacent covering ridge of degree above y still jointly missing two. For one ridge missing two, $u>R+2J+2y$ forces another large ridge missing one of them. Use omitted sets as edges with singletons loops. Components of two points need two edges and larger ones at least vertex count minus one. Thus edges number at least two thirds of vertices. Unassociated points each give distinct single-ridge representatives.

Choose o in the earliest nonempty class. Drop at most two counted ridges missing o and add B. All have degree at least this class's minimum $D^*$. Assign each large ridge an omitted point. Discard the extension containing it and at most one overlap with another large ridge missing it. For an unassociated point use single-ridge extensions omitting it, automatically separate. Choose B last. With $D^*-2$ faces per group MP1 gives cross magnitude at most one. For m groups the centered square norm is at most $m(m-1)$. If the hth falls below the common diagonal the final $m-h+1$ squares control its drop by $1+\lfloor\sqrt{m(m-1)/(m-h+1)}\rfloor$. Apply BA1.

## BA8 Incidence count

Allow $q=2,3$ ridges with residual caps $J_i$ at i ridges. Insert any omitted large ridge of degree at least B, leaving at most $J_i-B+i+1\le J_{i+1}$. At q omission is impossible since $B>J_q+q+1$. Likewise for $B>J_i+i+1$. Single-ridge classes still need only their own ridge. If j large ridges omit x and y and the other covering ridges have no adjacent one reaching threshold z, each point leaves at most $H_j=\max_{i\ge j}(J_i+(i-j)z)$ exterior neighbors since nonadjacency costs at most $2j\le z$. Edges including both points count as in BA7. Thus cut count is at most $2j(R+2H_j)$, or for one ridge at most $R+2H_1$ neighbors. BA4 or BA5 excludes this. Hence j cannot equal q and otherwise an adjacent ridge may be added.

Normally take z at least the large threshold. If one ridge omits $q+1$ points each addition loses at most one common omission so q ridges still omit two, impossible. The one-ridge argument also permits at most one exclusively associated omission per ridge. At ranks 55–69 for two ridges take $z=J_3+5<B$, still excluding four omissions. Then the third degree reaches z and the others are large. For either remaining omission insert the third in a two-ridge list leaving at most $J_2-z+3\le J_3$. It already belongs to a three-ridge list since $z-4>J_3$. Apply the three-ridge contradiction, counting as large only those at the original threshold.

With $l$ associated points and $p$ large ridges at most p points have single association, so $2l-p\le qp$. Add one per unassociated point, remove at most q and add B, giving $m=\lceil2(r_0-\#\mathrm{exceptions})/(q+1)\rceil-q+1$ or fewer. Avoid at most $q-1$ extra overlaps in BA7 so take $D^*-q$ faces.

## BA9 Second band

In large.py start at the first integer beyond BA3. Upper percentages are 240,270,270,280 at ranks 70–124,125–134,135–209,210–267 respectively. In BA4 take q=3 and suppose four exceptional points. Also deduct 1,4,1,1 points with insufficient a respectively. BA6 gives two and three link prefixes. Five finite ranges require c at least floored percentages 0,11,43,115,155. The subsequent final range requires $c\ge J$ and at least U after two cliques. BA7 covers the earlier classes by $t-c\ge x$ in ranges two through four, later by $t-c\ge y$ in range five or $t-J\ge y,t-U\ge2y$ in the last. Check compression for each class, including B throughout with disjoint groups by BA7.

## BA10 Third band

In tri.py go beyond 240% to 285% for 70–89 and 270% for 90–124. BA4 uses four ridges with eight or five points. Including insufficient a deduct 11 or 8. Use BA6 for four link terms. Ordinary tests residual degrees by interval, small tests the second term below B, and use three terms in the last range. Below B beyond the finite endpoint $t'-iB\ge J_i$ enters the three-term comparison. For $d\ge B$ and $t'<T$ in the final class, use the residual restrictions of ordinary. At T or above the three-term comparison forces some successful i-cover. For ranks 90–124 relax the budget to $J_1$. BA8 permits $z=B+1$. Use $m=\lceil(r_0-\#\mathrm{exceptions})/2\rceil-2$ and one fewer respectively. All checks pass in logs/tri.json.

## BA11 Middle bands

In sixty.py modes zero and one run beyond 135% through 190% and 240%. Cover parameters (q,n) are (3,4) then (3,5),(4,8), deducting 4 and 18. BA6 uses (5,4,6,4) with only three terms needed initially. Finite breakpoints are 205 and 515 with two terms at the end. Classify by BA9, cover by BA8 with q=2, thresholds 515 and 275 percent for $J_1,J_2$ and $z=B+1$. All twenty ranks pass in each mode.

## BA12 Fourth band

Mode two runs beyond 240% through 272% with (2,3),(3,5),(4,6), deducting 12 and using BA8's two-tier thresholds. Mode three through 280% uses (2,3),(3,4),(4,5), deducting 13 and using BA5 and denominator fifty. Both use BA6 with (5,4,4,4). For the exterior block apply ordinary first, exclude $d<B$ in the middle and use three terms from $T=J_1+B$. With $d\ge B,t'<T$ one ridge suffices. In mode three at minimum omission at least $\lfloor740k/50\rfloor$ any feasible i-cover gives $d\ge(t'-J_i)/i\ge C$, so use C as large threshold throughout. Otherwise use B, always using larger C for joint omissions. Compress in the earliest class by minimum omission. The fifteen and five rows respectively pass in logs/sixty.json.

## BA13 Final bands

As mode three replace C numerators at ranks 47,48,49 by 175,180,186. For the first two use BA6 minimum losses directly. Check $h\le\min(m,k-2)$ by lower endpoints and final-class status. Nine additional rows of logs/sixty.json cover respectively 104–125,106–134,108–137 at those ranks. Only these closed intervals are asserted.
