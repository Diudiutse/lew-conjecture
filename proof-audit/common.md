# Covered blocks and greedy degree thresholds

## H0 Covering by ridges

Faces are $d$-sets. Designate $h$ ridges, collecting transposed rows in $B$. Use $W=N-BB^\top$ throughout, one identity matrix above the residual-one convention. Let $U$ denote covered faces and $Y$ the residual block of size $y$. Each increase in face multiplicity $b$ uses at least one unused cofacial ridge pair, so $\Delta=|U|+\binom h2-\|B\|_F^2$ is at least the count $p$ of ridge pairs at distance two or greater. Assign each covered face to any designated ridge in it. Diagonal entries become $1-b$ and same-group edges vanish. At distance one for $Sa,Sb$ only matches $Sax,Sbx$ can survive since the edges of union face $Sab$ into both groups vanish. At distance two each must add an opposing difference point giving at most four edges. Greater distances give none. A face outside a clique needs exactly one missing ridge point for contact, hence at most two neighbors there. Thus covered absolute row sums are at most $b-1+2(h-b)\le2(h-1)$. A separate spectral upper bound is $h-1+\min(p,h-1)$. The cross block $C$ has squared Frobenius norm at most $2hy$.

## H1 Full block bound

For $y>0$ write $T=y+h+p$. The upper block has gap at least $y+1$. The lower block requires
$K=(y+1)(N_Y-I)+C^\top C\preceq(y+1)(T-1)I$.
Its diagonal is at most $2h$. If nonadjacent faces have two common neighbors in one clique both would contain both completing points and omit one ridge point, making them adjacent. Thus the off-diagonal contribution for nonadjacent faces has modulus at most $h$. For adjacent faces multiply by the edge sign. A positive triangle's third face contains the intersection ridge with at most one choice per designated ridge. A negative triangle's third face deletes a point from the union. Draw the complements of the designated ridges inside the union as edges. Only endpoints can be deleted. For $q>0$ nontrivial components there are at most $h+q$ endpoints. One edge from each component gives $\binom q2\le p$ so endpoints number at most $h+1+p$. With no edges there are none. Thus off-diagonal magnitude is at most $y+1+h+p$ and absolute row sum at most $(y+1)(T-1)-2p$. Eliminate the upper block by completing squares. At $y=0$ use H0 for $h-1+p$.

## H2 Weighted concentration

Let $h_0$ be the maximum number of designated ridges sharing a $d-2$-set. Each covered face gives the clique on its $b$ designated ridges edge weights $2/b$ without duplication. Total weighted degree is $D=h(h-1)-2\Delta$. For an edge of positive weight count its endpoint degree sum by one per other vertex plus the smaller of the two weights. A common neighbor contains the intersection (at most $h_0-2$) or lies within the union (at most $b-2$ with smaller weight $2/b$). Restoring twice the edge weight gives at most $h-2+h_0-2+2(b-2)/b+4/b=h+h_0-2$. Weighting and summing yields the degree square sum between $D^2/h$ and $D(h+h_0-2)/2$. Thus $h(h-h_0)\le4\Delta$, also for zero total weight.

## H3 Projection loss

Use $M=N-I$. In a partition $A,X$ each $A$-face has at most $q$ edges to $X$ and every ridge of $A$ has degree at most $w$ in $X$. Let rank $j$ projection $P$ have trace $f>1/2$ on $A$. Choose $l=\lceil2f-f^2/j\rceil\le j$ highest positive-degree ridges in $A$, padding with zeros. Write their transposed row blocks $Z,E$ and last degree $s$. Inside $A$ denote covered and remaining parts by $U,Y$ with projection traces $r,v$. On removing the outer products the loss less the square allowance for the cross term is
$$
\operatorname{tr} Z^\top(I-P_{AA}-P_{AX}P_{XA})Z
=\|(I-P_{AA})Z\|_F^2\ge(s-l+1)v .
$$
For positive coefficient Gram diagonal dominance gives $ZZ^\top\ge(s-l+1)\Pi$ with range projection of rank $l$ supported on $U$. On that range the bracket has trace at least $l-r-(f-f^2/j)\ge v$ since compression rank is at most $j$. A nonpositive coefficient is immediate. By $2\langle E,P_{XA}Z\rangle\le wl+\|P_{XA}Z\|_F^2$ the selected rows' combined internal and two-way cross contribution is at most $|U|+\binom l2+wl-(s-l+1)v$.

## H4 Residual trace

The remaining $U$ block has upper endpoint at most $2l-3$. The depleted $X,U$ block has absolute row and column bounds $2l,q$ since all edges through a designated ridge disappear. Its norm is at most $\sqrt{2lq}$. Factor the projection as a frame times its transpose to bound cross contribution by $2\sqrt{2lqr(j-f)}$. The nonempty remaining block has maximum ridge degree at most $s$ so Inv2 bounds $M_Y$ above by $s+\sqrt{2|Y|}$. At most $(2l+q)|Y|$ edges lead to the remainder with corresponding one-way projection squares at most $v-v^2/j$. Subtract $|A|$ and complete squares in $\sqrt{|Y|}$ to bound internal $A$ trace plus both cross terms less $|A|$ by
$$
\binom l2+wl+(2l-3)r+(l-1)v+2\sqrt{2lqr(j-f)}
+(v/\sqrt2+\sqrt{(2l+q)v(1-v/j)})^2 .
$$
For empty remainder set $v=0$.

## H5 Positive contractions

With $h$ ridges, rank $t$ and residual trace $f$, cross projection squares are at most $f$ also for a positive contraction. If $f\le b<1$ the top of $N_Y$ is at most $y$. Maximize $-(1-f)y+2\sqrt{2hyf}$ in $\sqrt y$ and include the covered contribution to bound trace minus $y$ by $2ht/(1-b)$. When $f>1/2$ apply H4 for projections with $A=Y,X=U,q=2h,w=h$ since distinct ridges share at most one face. The bound is
$$
2(h-1)(t-f)+f+\binom l2+hl+(2l-3)r+(l-1)v+
4\sqrt{lhr(t-f)}+(v/\sqrt2+\sqrt{(2l+2h)v(1-v/t)})^2 .
$$
When $t\le h$ divide by $ht$ and write $z=v/t$. Constant-coefficient terms among the first six total $-2(t-v)$ and $2lr+lv\le2hf-hv$ so the first six give at most $7/2-z$. The radical contributes at most $2(1-z)$ and the final square at most $z(\sqrt{z/2}+2\sqrt{1-z})^2$. Their sum is at most $11/2+(1+\sqrt2)z-7z^2/2<6$ since the maximal increment is $(3+2\sqrt2)/14<1/2$. Include the $b=1/2$ case and rank zero. Filling weights in spectral order and interpolating gives the bound $y+6ht$ for positive contractions of any trace $t\le h$.

## H6 Row-space error

Assume minimum selected degree at least $S>h-1$ with $S\ge2$. Normalize columns to $Z$ with range projection $Q$. Gram lower bounds before and after normalization are $(S-h+1)I$ and $(1-(h-1)/S)I$. Equality of nonzero spectra gives $\|Q-ZZ^\top\|_F^2\le A=h(h-1)/S^2$. On its own clique original column $b_i$ sees only the diagonal of $W$ of absolute sum at most $h-1$ and nonpositive quadratic form. Two retained contacts from outside make a negative triangle and cancel. Other output coordinates have modulus at most one. By H0 distance-one matches take at most $s_i$ positions and distance two at most two, hence
$$
\|WQ\|_F^2\le \|WZ\|_F^2/(1-(h-1)/S)\le V=
h(h-1+((h-1)^2+y)/S)/(1-(h-1)/S).
$$
For rank $k\ge h$ projection $P$ put $\delta=h-\operatorname{tr}PQ$. The compression $F=(I-Q)P(I-Q)$ has trace $k-h+\delta$. Projection loss is at least $(S-h+1)\delta$. The trace of $Q-QPQ$ is $\delta$ and its covered cost at most $2(h-1)\delta$. By $\operatorname{tr}Z^\top WZ\le0$ the cost of $Q$ itself is at most $\sqrt A\|QWQ\|_F$. Also $QP(I-Q)$ has squared norm at most $\delta$. Combine cross and latter error by Cauchy. Failure requires
$$
y+\binom k2-\binom h2+\Delta+(S-3(h-1))\delta
<\operatorname{tr}FW+\sqrt{V(A+4\delta)} .
$$

## H7 Cubic improvement

Take $h=k,S=12k$. Write $p=\operatorname{tr}P_{YY}/k\le\delta/k$ and $a=y/k^2$. Relax Inv2 to $S/2+\sqrt{S^2/4+2y}\le S+2y/S$ with the actual degree cap $s_k$. Use the **same actual degree** $S'=s_k\ge S$ in the loss and residual upper bound and only relax $2y/S'$ after cancellation. With covered upper bound $2(k-1)$, cross square bounds $2ky$ and $kp(1-p)$, obtain
$a<2(1-p)+(1+a/6)p+2\sqrt{2ap(1-p)}$.
At six the right side is at most $2+\sqrt{12}$ with derivative thereafter at most $1/6+1/\sqrt{12}$, so $a<6$. Thus H6 permits $V=Ck^2$ with $C=19/11$ or $7/5$ at rank four. If $\operatorname{tr}FW\le y+Dk\delta$ then necessarily
$$
\Delta/k+(9+3/k-D)\delta<\sqrt{C(1/144+4\delta)}.
$$
H5 with $D=6$ gives $\delta<1$. Write $f=\operatorname{tr}F_{YY},T=\operatorname{tr}F_{YY}^2$, so cross squares are at most $f-T\le f(1-T)$. Residual and cross cost less $y$ is at most $-(1-\sqrt T)y+2\sqrt{2ky(f-T)}\le4kf$. Hence use $D=4$ giving $\delta<.28$, then complete squares for $\Delta/k<C/5+5/576<.36$. Apply H5 again with $D=25/9$ for $\delta<.2$. At rank four keep $3/k$ for $\delta<.13$. The squared comparisons are in cover.py. The radical divided by $\delta$ decreases strictly.

## H8 The last selected degree

By H2 remove at most one ridge to get common core $R$. A single exception cofacial with any core ridge misses exactly one core point, and restoring it uniquely fixes the common face. Adding that ridge creates at most one repetition so $\Delta\ge k-2$, impossible. For $n$ noncore faces let projection trace be $g\le\delta$. Graph interpolation bounds the graph contribution by $m-n+\binom k2-(k-1)g$. Each noncore face meets graph faces only by restoring a missing core point and deleting one of three exterior points. Thus other contributions minus $n$ are at most $-(1-g)n+2\sqrt{3ng}$. At ranks five and higher this is at most $3g/(1-g)\le4g$. At rank four the expression decreases for $n\ge1$, and at one use $12g\le(1+2g)^2$ with difference decreasing but positive on $[0,.13]$. Zero faces are immediate. Hence $s_k<12k$.

## H9 Full coverage

Write $a=s_k/k,z=y/k^2,p=\operatorname{tr}P_{YY}/k$. If fewer than $k$ ridges exist, the first $k-1$ cover. Take polar decomposition $B=VG^{1/2}$ with partial isometry supported on the covered block, so $T=V^\top PV$ has trace at most $k(1-p)$. Adding an appropriate fraction of $I-T$ to reach this trace only decreases loss. The diagonal contribution is at least $s_k kp$. The off-diagonal pairing with the centered compression has magnitude at most $\sqrt{k(k-1)kp(1-p)}$. Inv2 bounds the residual top by $s_k+kg$ with $g=\sqrt{2z+a^2/4}-a/2$. For ranks five and higher H0 bounds the matching part by $k$, far-edge squares by $8\Delta$, so far-edge trace minus $\Delta$ is at most $2k$. Combining and dividing by $k^2$, loss error plus far edges cost at most $1/(2\sqrt k)+2/k<5/8$. At rank four H0 bounds the covered residual trace minus $\Delta$ by $\max(3k(1-p),6k(1-p)-3)$ by maximizing the piecewise linear bound at zero or three. Thus failure requires
$$
z+e<A(1-p)+pg+2\sqrt{2czp(1-p)}
$$
with $(A,e,c)=(1,-5/8,1)$ at ranks five and higher and $(3/4,0,1.17)$ or $(3/2,3/16,1.17)$ at four. The latter two assume $z\ge4$ since increasing the cross coefficient by $\sqrt3/4$ gives factor at most $1+\sqrt{3/512}$.

## H10 Six endpoints

For respective $b=5,4,4$ and $z\ge7-a/b$ we have $z+e>A$. The difference $z+e-g-2cz/(z+e-A)$ increases with $z$ since the radical derivative is at most $1/\sqrt8$. At the lower endpoint the difference is concave in $a$. The radical is the norm of $(a/2-2/b,\sqrt{14-4/b^2})$ and the rational term a constant plus positive multiple of a reciprocal. At $a=0,12$ cover.py verifies rational upper bounds for radicals by squaring. The resulting six lower bounds are $1219/43000,18869/119000,1593/2500,243/500,1131/2000,6081/86000$. Thus the two-by-two matrix with diagonal $z+e-A,z+e-g$ and off-diagonal $-\sqrt{2cz}$ is positive definite, contradicting H9. Removing the last ridge adds at most $ak$ unhit faces, leaving fewer than $7k^2$ outside the first $k-1$.

## H11 Distant gap

For $h\ge3,p>0$ compare the norms of the H0 groups. Covered top is at most $\lambda_1(J+A)-1$ where $A$ is far-pair adjacency since the cross norm is at most two. For $p\ge4$ use Frobenius bound $\sqrt{2p}\le3p/4$. Otherwise write $J+A$ as an average of matrices adding a single edge of weight $p$. For each such matrix the subspace constant on the endpoints and on the rest is two-dimensional with rows $(2+p,h-2),(2,h-2)$ and complementary values among $-p,0$. Substitution of $h+3p/4$ gives $p(3h/4-2-3p/16)$ in the characteristic polynomial. For $h\ge8/3+p/4$ this is nonnegative and the test value exceeds the midpoint of the roots. For $h=3,p=3$ use row sum five and for $h=3,p=2$ use $(5+\sqrt{17})/2<3+7/4$. Set $a=3p/4$ except in the last case where use $7/4$. For $y>0$ repeat H1 with $l=y+1$. Component count satisfies $q\le2l+a$ (at most three for the first small edge counts and otherwise $q\le1+\sqrt{2p}$). Thus signed adjacency entries lie in $[l-h-q,l+h]$ with modulus at most $l+h+a$. Schur gives $y+h+a$ also for empty remainder. This is at most $y+h+\Delta-1/4$ and when $h\ge4$ at most $y+h+3\Delta/4$.

## H12 Near gap

For $p=0$ the second bound follows from H1. For the first it remains to treat $\Delta=0,y>0$ without a common core in the whole family. Each pair of ridges is cofacial and no three are, else H0's count is strict. The first pair's intersection $R$ lies in every other ridge, since otherwise that ridge lies in the pair's union face. Among residual faces let $g$ contain the core and $n\ge1$ not. Put $l=y+3/4,b=l+h$. For target $y+h-1/4$ Schur requires $K=l(N_Y-I)+C^\top C\preceq l(b-2)I$ with right coefficient $2h+(y-1)b-b/4$. General diagonal and off-diagonal bounds are $2h$ and $b$ in magnitude. A noncore row has at most three covered neighbors, bounding diagonal and nonadjacent terms by three. For adjacency the intersection ridge omits the core. Restoring the missing point gives at most one positive intermediary and at most three negatives occur. Thus magnitude is at most $l+1$ which is at least three whenever off-diagonal terms occur.

Take $u=2/(y+4)\le(h-1)/b$. Subtract $K$ from the target matrix, divide by $b$ and compare the two block lengths. The lower-bound matrix has diagonal $n-1/4,g+nu-1/4$ (each row in the second block saves at least $(2h-3)+(n-1)(h-1)$) and off-diagonal $-\sqrt{nL}$ with $L=\min(g,3)(1-u)^2+(g-3)_+9/b^2$ by cross square sums. It suffices that $L\le(1-1/(4n))(g+nu-1/4)$. At $g\le3$ use $u\ge1/(4n)$. For $g=4,n\ge2$ we have $nu\ge1/4,L\le3+9/64<3.5$. For four core faces and $n=1$ use $L\le3(7/9)^2+9/64<2$, while the right side is at least $45/16$. For $g\ge5$ use $L/g\le3/5+2/45<57/80$ and the right side divided by $g$ is at least $57/80$.

## H13 Three quadratics

Assume $2\le t\le h+1$. H5's small trace case gives $4ht\le9h(t-1)$. For large trace set $x=t/h,a=(t-1)/h,z=v/t$ and replace $l$ by $t$ to enlarge all terms, then divide by $ht$. Use
$2(x-1)r+4\sqrt{xr(t-f)}\le2x(t-v)$
with slack twice a square, combine with $-2(t-v)/h$ and relax the final square by $(u+w)^2\le4u^2+4w^2/3$ to get
$$
3+a/2+2a(1-z)+(x-2)z+z(2xz+8(1+x)(1-z)/3).
$$
This is monotone in $a,x$ for $0\le z\le1$. The following three uniform substitutions require $h\ge3$. In the three cases $t=2,3\le t\le h,t=h+1$ take $(1/3,2/3),(1,1),(1,4/3)$ respectively. The cover.py routine recovers each quadratic from three points. The whole-axis maxima $1087/252,709/120,115/18$ are at most the corresponding $9(t-1)/t$. Thus if the spectral top is at most $y+h+\Delta-\eta$ with $\eta\le h+\Delta$, interpolation at trace $1+\delta\le h+1$ gives at most $y+h+\Delta-\eta+9h\delta$.

## H14 Concentration

If the family shares a core use Graph. Otherwise take $h=k-1$. For $s_h\ge S$ H10 gives $y<7k^2$. Substitute into $V$ of H6 and combine with H13 for
$\eta+D\delta<\sqrt{V(A+4\delta)}$
where $D=S-3(h-1)-9h$. For $k=4,5,6,7$ take $78,125,180,252$ respectively and use $\eta=1/4$ by H11–12. The cover.py check finds positive leading coefficients and negative discriminants on squaring, excluding all. For $k\ge8$ take $36k$ so $V/k^2\le(1+8/36)/(1-1/36)=44/35,A\le1/1296,D\ge24k$. Reduce $D$ to $24k$ and complete squares for $\eta/k<(44/35)/24+6/1296<.058$. Substituting $.01$ and squaring with the radical divided by $\delta$ decreasing gives $\delta<.01$. Take $\eta=\Delta/4$. Without a core for the selected ridges H2 or the H8 single exception count gives $\Delta\ge\min(h/2,h-2)=h/2$, impossible.

## H15 Penultimate degree

The selected ridges share a core. Let $n$ be the number of noncore faces with projection trace $f\le1+\delta<1.01$ and compression square trace $T$. Interpolate Graph over $[k-2,k-1],[k-1,k]$. Noncore and cross contribution minus $n$ must exceed $H=(k-1)f-(f-1)_+$. By H8's three-neighbor count and Frobenius this is at most $n(\sqrt T-1)+2\sqrt{3n(f-T)}$. If $f\le1$ use H7 completion for bound $6f$. Otherwise Inv2 with H8 and H10 bounds noncore top below $12k+14k/12<14k$ so also use $14kf-n+2\sqrt{3nf}$. For $n\ge23k$ the expression decreases and is negative at the start by cover.py for $k=8$ and a decreasing upper bound after division by $k$. Otherwise use $2\sqrt T\le1+T$ and bound $-n(f-T)/2+2\sqrt{3n(f-T)}$ by six via completion. The total is below $.115k+6<k-1\le H$. Hence $s_{k-1}<36k$ with sharper thresholds for four through six in H14.
