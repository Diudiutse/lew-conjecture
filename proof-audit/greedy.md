# Greedy ridge selection

## DS1 Equalizing coordinates

Complete the designated clique $U$. Outside it greedily choose largest ridges $P,Q$ with newly covered sets $A,B$ of sizes $p,q$ and remainder $Z$ of size $z$, assuming $p\ge7$. BC ensures third value above three on failure. The first three sum exceeds $a+b+w=y+6$. If the first and first two sum are at least $a,a+b$, with $a\ge b$, the leading power sum for $j=2,3$ strictly exceeds $a^j+b^j+w^j-D_j$. Here $D_j$ is the power loss from $(a,b,w)$ to its following adjustment. Leave unchanged for $w\le b$, otherwise average just the last two if $b+w\le2a$ and average all three in the remaining case. The adjusted prefixes are bounded by the actual ones since the second is at least the third, so convexity applies. Loss is nonincreasing in either starting lower bound by the piecewise derivative $j(x^{j-1}-\bar x^{j-1})\le0$ for an averaged lower coordinate.

## DS2 Residual edges

In $Z$ let the edges number $e$ and nonedges $r$. Use RG2 for the triangle minimum $L$ and positive maximum $H$. An edge has at most one positive intermediary per clique since distinct ridges share at most one face. In $B\cup Z$ the degree cap $q$ bounds three times the internal positive count plus the cross positive count by $qe$, allowing $q-2$ per edge in that family and two more from the other cliques. With an additional cross cap $C$ use
$G(C)=\max_{0\le j\le H}(j-(L-j)_++\min(C,qe-3j))$,
default $C=3e$. It increases up to $(qe-C)/3$ then decreases, so gain tests the adjacent integers clipped to the range. Let $n_X$ count covered neighbors. Count ordinary clique neighbors with weight one and designated with half, then add the signed triangles using two covered faces to obtain $B_X$. Closed walks give second increment $z^2-2r+2\sum n_X$ and third increment at most $z+6e+6G+6\sum B_X$.

## DS3 Separated pair

At distance two, cross edges arise only by adding points of the opposite difference, forming a biclique of size at most two by two. With $s,t$ active points the ordinary-clique cube increment is $6st-6(s\binom t2+t\binom s2)\le6$ since double contacts form negative triangles. With one designated clique B3 also gives at most six. Square increments are at most eight. An outside positive intermediary between cliques must contain the common part and one point of each difference. Two distinct choices exceed the face size or include a clique ridge, so at most one such triangle occurs per outside face.

Let $P,Q$ be far with $i=0,1$ near the designated ridge. For $i=0$ constant directions give starts $p,q$ with principal moment excesses at most $24,42$, including at most four positive triangles meeting all three cliques by counting $A,B$ cross edges. For $i=1$ write near and far sizes $m$ and $f$. By RG1 the near and designated spectrum is $m+1,1^{m-1},(-1)^m$ plus zeros. Use descending starts $m+1,f$ with the far constant direction. At most two positive triangles meet all three since for ridges $Fa,Fb$ their common triangle ridge must be $Fx$. The union face cannot meet the far star through the near ridge. At most one far face contains $F$ and it offers only two outside points. Principal excesses are at most $2m-1+16,-1+24$. Interlacing reserves at least $(m-3)_+$ positive and $m$ negative units in the tail. Deduct $2m-3$ squares. If the rest is below $W$, convexity gives tail cube sum at least $-2-(1+W)^{3/2}$. For $m=2$ another square could be deducted and the relaxation still holds.

## DS4 Six contacts

At most two neighbors occur per clique, contributing at most one per clique to $B_X$. A near pair admits at most two positive intermediaries ($Fx$), a far pair one, so $B_X\le6+i$. For $i=1$ a six-neighbor face must contain $F$ since otherwise at most three graph neighbors occur. Write it $Fuv$. Both points are near-star leaves. If the far ridge misses two points of $F$ choose two of its three outside points. More omissions are impossible. If it misses one $j$ with external points $x,y$ distinct from $a,b$, then $uv$ contains exactly one of that pair. The other leaf and $j$ must be far completions. When near size is $q$ with $h$ of $x,y$ among leaves, this gives at most $h(q-h)\le\max(3,2q-4)$. When far size is $q$ with $s$ of $a,b$ among its completions, there are at most $2(q-1-s)$. Each missing $a,b$ completion removes at least two cross edges, saving four squares in the principal allowance. Thus for the combined second moment one may use $\sum n_X\le5z+\min(z,\max(3,2q-4))$ with these savings.

Take $w=z+6-i$ with lower starts $\max(7,q+i),q$ for the loss. DS2 and DS3 after subtracting the leading terms require
$$
W=D_2-2r+\begin{cases}-12&i=0\\-7+2\min(z,\max(3,2q-4))&i=1\end{cases}>0,
$$
$$
w^3-D_3-6e-6G-\begin{cases}42+37z&i=0\\25+43z&i=1\end{cases}<(W+i)^{3/2}.
$$

## DS5 One clique

Keep only the first and designated cliques, leaving $n=q+z$ and recomputing $e,r,G$. Let $h$ indicate a near first ridge. Use starts bounded below by $7+h,0$ and $w=n+6-h$. When far the principal excesses are at most eight and six, with $n_X\le4,B_X\le3$ per remaining face, giving
$W=D_2-28-4n-2r>0,\ w^3-D_3-6-19n-6e-6G(2e)<W^{3/2}$.
When near let $c$ be graph faces and $l=n-c$ nongraph faces. If the second ridge misses the core then $l\ge q-1$. Graph degree is at most $q$ giving at most $c(q-1)$ graph adjacencies. Each nongraph face has at most three graph neighbors overall. Thus $r\ge(\binom c2-c(q-1))_++l(c-3)_+$, with mixed count at least $M=(lc-r)_+$ and graph adjacencies at most $u=\min(e,\binom c2,c(q-1),e-M)$. B2 counting graph pairs, mixed pairs and nongraph pairs gives $C=2u+\min(e-u,\binom l2)$. Graph faces have $n_X,B_X$ at most four. Nongraph faces have at most $3l-M$ covered neighbors in total and $B_X\le1$ by halving RG1's column inequality. Deduct near-star tail units as in DS3 to obtain
$W=D_2-23-2n-2r-2l-2M>0,\ w^3-D_3-1-25c-7l-6e-6G(C)<(W+1)^{3/2}$.
For $q\le1$ use only squares with $r=\binom n2$, dropping negative $l,M$ terms without requiring a second ridge.

## DS6 Large parameters

For $n\ge88$ eliminate the designated zero block. The leading value is below $\mu+6$ with $\mu$ the outside top. Inv2 gives $\mu\le p+2y/\mu$. The leading value exceeds $(y+6)/3$, hence $2y/\mu<9$, so the first is below $p+15$ and second above $(n-9)/2$. Subtract the first ridge. The top is at least the original second, with upper block norm at most two by H0 and cross square sum at most $4n$. Thus the second is less than the new remaining top plus ten by $4n/((n-9)/2-2)<10$. That remaining top exceeds $(n-29)/2$ but is at most $q+2n/\mu'$ by Inv2, with $\mu'$ that top and $4n/(n-29)<6$. Hence $z-q\le41$ irrespective of ridge locations.

For $z\ge88$ write $d=(z-q)_+,s=z-d,b=w-z,a=d+b$. Both starts can be lowered to $s$, yielding $D_2^*=2a^2/3,D_3^*=2sa^2+8a^3/9$ by expansion. As $6e+6G\le(2s+20)e\le(s+10)z(z-1)$, the left cube difference in DS4 is at least $(3b-9+d)z^2-dz-D_3^*$ and the right base at most $D_2^*+2iz$. After dividing by $z^2$ the left increases by $(d+2a^2)z>4da^2$ while the full right decreases. Thus only 88 needs checking. The same argument applies below with $b=4,5$ after verifying the discarded linear and constant terms are nonnegative.

## DS7 Separated ridges

disjoint.py computes power differences with sixfold coordinates. For $q\ge z+6$ no averaging loss remains, internal positives are capped by size, $qe-3H\ge3e$ and the DS4 minimum saturates. Enumerating $z<88$ and every nonedge count with $W>0$ gives 1948867 and 2023538 comparisons. The latter continues beyond the first exception leaving 31 pairs, all $q\le3$. The single test uses the entire remainder with both placements and all legal $l,r$, leaving none. It further checks 176 square comparisons for $q\le1$ and 84 large-range endpoints.

## NS1 Two near stars

Assume $p\ge7,2\le q\le p$. SM6 and DS7 cover smaller degrees and $q\le1$ respectively. When $P,Q$ are far but both near $R$, write them $R-i+a,R-j+b$ with distinct missing and outside points. By B0 switch their designated columns to $e_a-e_x,e_b-e_x$ with leaf sets $I,J$ and internally all ones. The only cross edge occurs for two copies of outside pair $ab$, with positive sign since the two columns are opposite and make a negative triangle with a shared designated neighbor. Write its indicator $\eta$. Set $u=p+1,v=q+1$. The individual star spectrum and two negative triangles per cross edge give principal excess over $u,v$ of $2(p+q)-2+2\eta,-2-6\eta$.

Use constant one on each star separately and its column sum divided by $u$ or $v$ on designated coordinates. These are single-block leading vectors. Their column sums are $p e_a-\sum_{x\in I}e_x$ and $q e_b-\sum_{y\in J}e_y$, so
$$T=|I\cap J|-p[a\in J]-q[b\in I].$$
The Gram diagonal is $p(u+1)/u,q(v+1)/v$ with cross term $T/(uv)$, and the quadratic cross term is $\eta+T(1/u+1/v)$. Tracing the compression times the inverse Gram matrix yields
$$
\lambda_1\ge u,\qquad
\lambda_1+\lambda_2\ge u+v-
\frac{(u+v)T^2+2uv\eta T}{pquv(u+1)(v+1)-T^2}
\ge u+v-\delta,\qquad\delta=\frac{2}{3v^2}.
$$
Indeed $|T|\le p+q$ and $pquv(u+v+1)\ge(p+q)^2$ give denominator at least $pqu^2v^2$. For the numerator use the upper bound $2pqu^2/3$ as follows.

* If $\eta=0$ at most one subtraction occurs, hence $|T|\le p$. It suffices that $3p(p+q+2)\le 2q(p+1)^2$. Right minus left at $q=2$ is $(p-2)^2$ with positive slope in q.
* If $\eta=1$ then $-(p+q)\le T\le0$. Convexity in T gives the endpoint bound $(p+q)(p^2+q^2-2)$. For $x=p-q\ge0$ the coefficients of $2pqu^2-3(p+q)(p^2+q^2-2)$ in descending powers are
$$2q-3,\quad 6q^2-8q,\quad 6q^3-10q^2+2q+6,\quad 2q(q+1)(q-2)(q-3).$$
All are nonnegative at integral q at least two.

Raising the second to $u+v-\lambda_1\le v$ if necessary costs at most $2v\delta$ and $3v^2\delta$, both at most two. Use DS1 with $w=z+4$ and deduct two from each power bound.

## NS2 Reflected path

Subtract both ridge rows on the principal block to obtain $H$. The rank-two positive update preserves positive lower bounds and loses at most the two deepest negative magnitude bounds by intersecting trial spaces with its kernel. Interlace to the full block and discard the first three positives for the tail. If retained baseline moments are $L_2,L_3$, negative magnitudes at most $c$ and actual tail squares below $L_2+W$ then $W>0$ and the tail cube sum is at least $L_3+c^3-(W+c^2)^{3/2}$. Convexity concentrates new squares on a negative of largest magnitude, allowing a virtual baseline.

Ordinary components after subtraction are stars with at most two leaves. The special component is a four-point path with endpoint diagonal minus one and interior zero, possibly deleting interior points. Reflection splits the complete path into two blocks with diagonal $(-1,\pm1)$ and off-diagonal one, spectrum $-2,-\sqrt2,0,\sqrt2$. Missing interior points leave at most one two-block of spectrum $(-1\pm\sqrt5)/2$ and a minus one. Thus positives are at most $\sqrt2$ and the two deepest negative squares sum to at most six. Second trace $2(p+q)+2+2\eta$ and third at least minus eight follow since each endpoint has at most one incident edge. Use second trace minus twelve and third at least minus seventeen with $c=2$.

## NS3 Remaining near-star faces

Without designated contact each star contributes at most one plus at most one interstar edge. For a designated contact with the first star's missing point the outside pair excludes its center, giving at most two plus one ordinary neighbors. First star and designated clique contribute at most four (one each plus two positive intermediates). Any second-star neighbor has the same outside pair, giving two negative triangles canceling itself and a cross edge. Interchange the stars for the other case. With different missing point from both, each has at most one neighbor again offset by two negative triangles. Hence $n_X\le5,B_X\le4$. DS2 and NS1–2 require $W=D_2+2z-6-2r>0$ and $w^3-D_3-25z-6e-6G-9<(W+4)^{3/2}$.

## AS1 Starting values

Now $P,Q$ are adjacent. Use RG6 for a common core. According as $R$ meets two, one or zero ridges in the near graph, call these triangle, path and far. Subtracting two rows gives third upper bounds $z+3,z+4,z+5$ by H1. Use $w=z+b$ with $b=4,4,5$ respectively. A triangle has form $R-i+a,R-j+a$, take $u=p+1,v=q+1$ using RG1 for the first and the third bound for the leading pair sum.

Otherwise write the ridges $Fa,Fb$ with common face $M=Fab$ of indicator $h$. In a path list the near side first. Then $R=F-i+a+c$ since one core point is missing and the extra point differs from both centers. Noncommon counts $m,f$ are $p-h,q$ in either order, since the common face forces $p\ge q+1$. An ordinary star gives its whole size, a near one combined with the designated clique one more. The maximum of $\alpha=m+h+[\mathrm{path}],\beta=f+h$ thus bounds the first below. Allocate an additional $1-h$ to the smaller until equal then divide evenly to get descending $u,v$ of sum $y+6-w$. Equality uses the pair sum bound for the first. With $h=0$ the moment increases are at least $2q+1/2,3q^2+3q/2+1/4\ge6q+1$. Except for the far case $p=q$ with $u=v=q+1/2$ one may thus use lower starts $\max(7,q+1),q+1$.

## AS2 Triangle

As in NS1 but with a common center, $t$ equal-leaf matches are negative. Moment excesses are $2(p+q)-2+2t,-2-6t$. After subtraction the common center has diagonal minus two and matching triangles are negative with spectrum $1,1,-2$. Remaining components are single edges or isolated. NS2 gives $L_2\ge4+2(p+q)+2t-11,L_3\ge-11-6t,c=2$.

## AS3 Path

Before adding the designated block count both stars in full and deduct the common diagonal when present. Each of $t$ matches adds two squares and six cubes, with a negative triangle canceling the cubes if the common face exists. In a path the near faces $A_x=Fax$ and $M$ have designated columns $e_i-e_x$ with the outside index chosen accordingly, while $A_c$ already belongs to the designated clique. Only $B_c=Fbc$ can meet it on the far side, with indicator $l$. Together with $M$ this gives two negative triangles and there is no other near match to this far face. Hence principal excesses over $\alpha,\beta$ are
$2(m+h)-1+2t-h+4l,-1-h+6(1-h)t+6l-12hl$.
After subtraction ordinary leaves $U_x,A_x,B_x$ form paths of at most two edges. The special $U_i,B_c,U_b,M$ form the NS2 path with absent points deleted. The second trace is $2(m+h)+2t+1+h+4l$ and third at least minus eight. Hence take $L_2$ equal to second trace minus twelve with $L_3\ge-17,c=2$. Deducting the increase in starts and $L_2$ leaves square excess at most eight and cube excess over starts at most four by $t\le q$.

## AS4 Distant ridge

Before adding the designated block, the excesses over the two full star moments are $2t-h$ and $6(1-h)t-h$. The common face, if present, contributes its diagonal once to each star, so subtract $h$ in both moments. Each matching edge adds two to the square trace and six to the cube trace. When $h=1$ its negative triangle with the common face cancels the latter six. In the greedy partition each group with the designated clique adds at most eight and six by B3. A positive triangle meeting both groups and the designated clique cannot use the common face since the shared ridge would be far. Only matches qualify, at most two with at most one positive each, adding twelve. If $h=1$, the two bounds become $2t-1+2\cdot8=2t+15$ and $-1+2\cdot6+12=23$. If $h=0$, use the increases in AS1 and $t\le q$. The bounds are then $2t+16-(2q+1/2)\le2t+15$ and $6t+24-(6q+1)\le23$. Matched blocks have all ones within sides and equal cross signs by adjoining the hypothetical union face and using negative matching triangles. Constant-direction eigenvalues are $t\pm1$ and sum-zero directions give $t-1$ units of each sign. For $t\ge2$ retain $t-2$ positive and $t-1$ negative units, so $L_2\ge2t-3,L_3\ge-1,c=1$. Use an empty baseline for smaller counts.

## AS5 Remaining faces

In the triangle case without designated contact, each star contributes at most one and matches at most two. With contact and the same missing point as a star, the outside pair excludes the center and the other star has no neighbor. The designated clique and that star contribute one each plus at most two positive intermediates. Distinct missing points allow only equal outside pairs, each with two negative triangles. Thus $n_X,B_X\le4$.

For the other cases first omit the designated clique. Both outside points of a graph face can meet both sides, contributing one per side plus two matches. A nongraph face has at most three graph neighbors making pairwise negative triangles with it, giving at most one. In the far case the designated clique adds at most two neighbors, one unit and one positive per side by DS3, giving bounds $6,7$. For a path, near contacts miss $c$ and on the far side only $B_c$ misses $a$. A nongraph face can therefore receive positives from only one side, at most two. A contacting graph face is $Fcx$ with $x$ distinct from $a,b,c$. Apart from the designated clique it meets only $A_x,B_x,B_c$ and only $B_c$ may give a positive with the designated clique. When $A_x$ occurs the equal outside pair with different deletion gives two negatives. Otherwise only the far side contributes at most one. Hence path bounds $5,4$.

Insert DS2 and NS2. For triangles the square excess after baseline is at most five and the cube excess after baseline and eight at most one. The path bounds are eight and thirteen, and far bounds eighteen and twenty-four. Uniformly require
$W=D_2+2z-2r-C>0,\quad w^3-D_3-6e-6G-Jz-L<(W+c^2)^{3/2}$,
with $(C,J,L,c)=(8,25,14,2)$ for triangle and path and $(7,43,24,1)$ when far.

## AS6 Residual rank three

stars.py enumerates NS3 and AS5 with $(6,25,9,2)$ for two near stars. Only $q\le z+b$ is needed since thereafter DS1 losses vanish and $qe-3H\ge3e$. Use doubled coordinates for equal half-integral starts and divide exactly afterwards. The four branches use 1949458, 1950918, 2035266 and 1692586 checks. The path uses its own cutoff $b=4$. The far branch continues beyond the first exception. Only the unequal far branch leaves $q=2,6\le z\le13$ and the far DS5 test excludes all of these. DS6 covers large ranges with positive discarded terms $(3b^2+10-J)z+b^3-L$ and right base at most $2a^2/3+2z-2$. The program checks endpoints for $d=0,\ldots,41$ in every branch. Together with SM6, RG6 and DS7 this gives $T_3(K)\le y+6$ for every designated ridge.
