# Rank four

## FD1 Half-size bound

Use FC1 notation. Merge components outside the clique transitively if labels (external points in contacting faces) intersect. A merged group of size $l$ has at most $l+1$ labels since a spanning tree adds at most one per step and each merger identifies a point. If clique size exceeds outside size, some group has more actual clique labels than faces. Thus all labels of this group $A$ have corresponding clique faces $D$. Each nonzero row from $A$ to $D$ has opposite signs in two positions, and other groups miss $D$. Hence the direct sum of $A$ and the zero-sum space of $D$ is invariant. Its matrix is the ridge-depleted one minus a zero direction. Taking $j=1,2,3$ of the first four there contributes at most $l+\binom{j+1}2$ by H1, BC and AS6. The others are bounded by the principal block deleting $A$, and the constants sum to at most six. For $j=0$ use minimality after deleting $A$. For $j=4$ use minimality on $A\cup D$ if $A$ is a proper part of the remainder. Otherwise the complementary block has only the clique value $p$ and the invariant square trace at most $l^2+4l<4p^2$ precludes four values at least $p$. Hence $p\le m/2$. The proper-part exclusion needs only paired contacts for $A$, no other residual contacts to $D$ and no residual cross edges from $A$.

## FD2 Small remainders

For near pairs with $5\le y\le15$ use $\epsilon=1/10$. Apply PA6 squares when edgeless. Otherwise repeat PA7 for every $p$ and type with one change in type one at $p=2$. Graph edges in $Y$ form a matching. Each nongraph face meets at most one graph face and offers at most three ridges for same-type positive covered extensions, each shared with at most one more face. Thus for $l\ge2$ use $e\le\binom l2+l[ y>l]$ and signed bound $\min(e,\binom l2,\lfloor3l/2\rfloor)-L$. Insert into PA6 and compare the two integer moments in smallgap in deficit.py.

## FD3 Adjacency deficit

Keep $p,s,y,a,h,\eta$ from FC3–4. Write near as one or zero for near or far respectively and take $a=2-\mathrm{near}$. Let $n_X$ count covered neighbors with $f_*=\sum(4-n_X),f=\min(f_*,2y)$. For graph faces in a near pair each exterior point supplying only an unmatched contact loses at least one neighbor. A nongraph face with three covered neighbors has both centers among its three exterior points and a full match, missing all unmatched faces. Hence unmatched contact count $u_X\le\min(2,4-n_X)$ and $f\ge\max(2,p-s)$. For far pairs FC1 and cross-edge locations give $p\le2+2y$.

Use FC2 with cross budget $4y-f$ replacing the relaxed FC3 start by $y+C-\epsilon$ and first slope by half that start. Coordinates of the two column images on the remainder cancel except for single contacts. Total squares are at most $f$ and each column at most $\min(y,f)$. Double counting the common face only relaxes this. Far pairs give $V_0\le(f+4)/s$. Near pairs have Gram at least $\operatorname{diag}(p-1,s-1)$, so inverse order allocates to the smaller denominator first. The FC3 concave vertex bounds covered residual cost by $ps/(p+s)$, hence
$$
V_0\le\min(y,f)/(s-1)+(f-y)_+/(p-1)+ps/((p+s)(s-1)).
$$
Also $\operatorname{tr}QW\le-h(p-s)/(ps)$. In the following alternatives use the first for near pairs and the second for far pairs. The single-ridge quotient loses $\rho=h/s$ with cross squares bounded by $V_1=(\min(y,f)+(s\text{ or }2))/s-\rho^2$ respectively. Keep both FC4 tests, replacing the second by $\eta<A-\rho+V_1/(s-E-\rho)$ only for positive denominator. The projection function increases $f$ one at a time from its lower bound and stops at the first value not ruled out, so no monotonicity assumption is needed.

## FD4 Negative cliques

Switch $j$ faces of one upper face to $2I-J$. A fully negative clique is immediate. Outside neighbors have one point outside that upper face and at most two contacts. With clique projection trace $t$ interpolate the exterior integer spectral bounds to obtain
$j<2t+\beta(4-t)-6+2\sqrt{2(m-j)t(1-t/4)}$,
where $\beta$ interpolates the binomial coefficients. The polynomial part is the maximum of $-t,-1,t-3,2t-6$, at most two. Hence $(j-2)^2<8(m-j)$. Alternatively substitute $t=2+2u$ and maximize each term by Cauchy to bound the right side by $\max(-1+2\sqrt{1+2(m-j)},-2+2\sqrt{4+2(m-j)})$. The same bounds hold for smaller forced negative cliques.

When both clique types have size at most $L$, adjacent pairs have at most $2(L-2)$ common neighbors and nonadjacent pairs four. Counting ordered two-step paths gives $4e^2\le n(2e(2L-7)+4n(n-1))$. If an $L$-clique exists also use the deletion bound $\binom L2+2(n-L)+D(n-L,L)$ and take the minimum with the positive quadratic root. Otherwise use $D(n,L-1)$, maximizing over both branches. The edge routine uses integer square root and for $n\le L$ a complete graph. If $e>D(n,q)$ with positive cliques capped by $q$, the smallest $j>q$ allowing $e\le D(n,j)$ forces negative clique size at least $j$. Choose $j$ of these. Their internal edges have at most $n-j$ positive extensions altogether since triangles within the upper face are negative. Thus further cap internal positives by $\lfloor((q-2)(e-\binom j2)+n-j)/3\rfloor$. Negatives number at least $\binom j3$ and minimum eigenvalue is at most $2-j$.

## FD5 Concave envelope

Put $T=m+6$. Removing two ridge rows bounds the next pair sum by $y+C-\epsilon$ through interlacing. Use lower prefix bounds $p,p+s+\eta$. Include zero, $(4,T)$ and any available third-prefix bound. Actual prefixes are concave and dominate the least concave majorant. Construct it by taking the largest slope to a future point and joining the furthest maximizer, recursively. Subsequent slopes cannot increase and every chord is necessary. The powers routine checks integrality and nonnegativity after scaling slopes by 960. The fourth value exceeds three and total strictly exceeds $T$. By convexity and prefix domination, both power sums strictly exceed the corresponding power sums of these slopes. Deduct $p^j+s^j$ and denote the results $D_j$.

Let $Y$ contain $e$ edges. Bound internal positives $H$ by RG2 and FD4 and total triangles below by $L$ from SM3 and FD4. Bound the signed internal and two-clique extension sum $G$ via DS2 breakpoints with capacity $2e$ and budget $(s-2)e$ since each residual edge ridge has original degree at most $s$. Also cap by $H-\binom j3+2e$. Write $B_X$ for covered degree plus signed triangles with two covered faces. Moment increments are at most $9y-2f+2e$ and $y+6(e+G+\sum B_X)$ respectively.

For a far pair DS3 bounds covered excesses by eight and six and $B_X\le3$. Hence require
$w=9y-2f+2e+8-D_2>0,\ D_3-19y-6-6(e+G)<w^{3/2}$.
For a near pair let $t$ count matches. AS3 gives covered excesses $2t-h,-h+6(1-h)t$. AS4 reserves $(t-3)_+$ positive and $(t-1)_+$ negative units beyond the leading four, so baseline squares are at least $2t-4$ and cubes at least minus two. Nongraph faces satisfy $B_X\le1$. Graph faces with $j$ exterior points providing complete matches satisfy $n_X=2j+u_X$. Each side contributes at most one, hence $B_X\le2+j$. Thus $4-B_X\ge u_X$ and $2(4-B_X)\ge4-n_X+u_X$, with another unit in the first for nongraph faces. Put $2L_*=\max(12,2(p-s)+4,f+p-s)$, bounding total loss below by $L_*$. NS2 requires
$w=9y-2f+2e+4-h-D_2>0,\ D_3-25y-6s(1-h)-1+6L_*-6(e+G)<(w+1)^{3/2}$.

## FD6 Sizes 80 through 138

deficit.py uses actual $m$ with $2\le s\le p\le\lfloor m/2\rfloor$ and all possible placements and overlaps (none far). Reject near $y<2$ or far $p>2y+2$. Use the best applicable PA7 and FD2 margins since $s\le69$. Projection eliminates 249293 groups. For the remaining 3810 the data routine tests edge counts descending under FD4 with $L=\max(s,\min(y,H_{\max}(138)))$. Once square slack is nonpositive it only decreases. Scale by $960^2,960^3$. Negative cube differences remain candidates. Square only nonnegative differences. None survive.

## FP1 Third clique

In $Y$ take maximum ridge degree $q$ with clique $V$ leaving $z=y-q$ faces, of which $k$ have two clique neighbors. For near pairs mark the first clique's unmatched noncommon faces, at least $p-s$. At distance two mark $R+x$ with $x\notin S$, at least $p-2$. Further apart mark all. All must meet $Y$. Take components of $Y$ meeting the first clique and merge by overlaps among all external points relative to $R$. Each group uses at most size plus one external points. In the component of $V$ save another $k$ by adding $V$ and its double neighbors first, since those are inside the union. If that component was omitted we already saved at least $k$ faces.

When near or at distance two, a group with only marked labels misses the second clique's noncommon faces. At distance two it lacks two points. When near it lacks the second center and would need a matching leaf. Thus this group and its labels give the forbidden proper-part block of FD1. Further apart any group meeting the second clique must contain all but at most one point of $S\setminus R$. At most one such group exists and may gain one label. Apply FD1 to all others. Hence $p\le y-k+(s\text{ or }2)$. Also $e\le\binom q2+\binom z2+z+k$. For $q\ge4$ the third clique has at most $q$ edges to each designated clique apart from faces containing its ridge (at most four far, matching near). At most $s-q$ covered faces contain this ridge so $f\ge q(2+q-s)$, unchanged by truncation at $2y$.

## FP2 Initial deficit

The compression of $N$ on the two column images is at least $(s-L)I$. When far the off-diagonal is at most $4/\sqrt{ps}$ and also two. When near without overlap use matching norm one. With near overlap put $j=1+t$ and $G=B^\top B$. By FC3, $B^\top(N-sI)B$ has diagonal $p(p-s),0$ and off-diagonal $p-j$. Adding $G$ gives determinant at least $ps(p-s+1)-p^2\ge0$. For $p>s$ completing squares also yields $-(p-1)^2/[p(p-s)]$. Divide by $s-1$ and take the minimum loss with one for $L$. Use compression loss $(s-L)\delta$ to replace FD3's first denominator by $s-L-E$. Adding the third clique constant to both columns bounds the third prefix below by $p+s+q-h(p+s-2h)/(ps-h)$ via FC3 and disjoint supports. Round the deduction up to multiples of $1/80$.

For $q\ge4$ the gap routine tests larger margins on mesh $1/40$ through one. Increase the certified lower bound only if all three types pass the exact PA1 averaging test individually. The second eigenvalue is still above two, sufficient for tail spectra. Bisection proposes candidates only and assumes no interval property. Keep the original lower bound on $f$.

## FP3 Two levels of signs

Write $P(l,H,a,b)=\max_{0\le t\le H}[t-(l-t)_++\min(a,b-3t)]$ as in DS2. The groups routine uses positive clique cap $q$, FD4's negative cap (using 79) and forced negative size $j$ or zero if absent. Enumerate edge counts from $\binom q2$ to the smaller global and deletion bounds. For $q=1$ there are none. Set $u=\binom q2,K=\binom q3,J=\binom j3$. Reject positive cap $H<K$. Third-clique edges admit no other internal positive extension and at most $\min(2,s-q)$ outside. Other edges admit at most $\min(q,s-2)$ altogether. Thus
$$
G\le K+u\min(2,s-q)-J+
P((L_0-K-J)_+,H-K,2(e-u),\min(q,s-2)(e-u)).
$$
where $L_0$ is the total minimum and $J$ must be deducted before charging remaining negatives.

When $q\ge4,z\le18$ choose a maximum clique of size $b$ among the $z$ remaining faces in second. Their edge count $e'$ lies between $\binom b2$ and the deletion bound, with none for $b=1$. Define $u',K'$ similarly and use $H',L'$ without forcing negatives. Positive extensions of clique edges to the three earlier cliques are capped at $\min(3,s-b,2+q-b)$ since the third admits at most one subject to internal degree. Other edges have total cap $\min(b+1,s-2)$. Thus bound this part by
$K'+u'\min(3,s-b,2+q-b)+P((L'-K')_+,H'-K',3(e'-u'),\min(b+1,s-2)(e'-u'))$.
Cross edges $x=e-u-e'$ give at most $2x-(x-z)_+$ since double contacts produce negative triangles. At $b=q$ the full ridge cannot extend to the third clique, leaving only a matching or four edges, hence $x\le2z-b$. Maximize for each $e'+x$ and add internal third-clique and first-two extension contributions. Take the minimum with the previous bound.

## FP4 Global moment test

For $m\le79$ the full routine in param.py tests the entire family. Enumerate maximum negative clique $j\ge2$ subject to both FD4 bounds, $L=\max(p,j)$, and $E$ between the larger clique edge count and the minimum of the global and two deletion bounds. Replace $2L-7$ in FD4's two-step inequality by $p+j-7$. Bound positives $A$ using FD4's maximum-negative correction and cap by nonedge inclusion-exclusion less $K=\binom j3$. The signed sum is at most $A-\max(K,L_0-A)$. Jensen and minimum value at most $2-j$ require
$w=4(m+2E)-(m+6)^2>4(j-2)^2$,
$v=(m+6)^3-16(m+6E+6(A-\max(K,L_0-A)))<2w^{3/2}$.
If no admissible integer choice exists, discard the pair $(m,p)$. This whole-family bound uses no 49-face result.

## FP5 Sizes 50 through 79

The candidates routine in param.py applies FP1, FP4, FD3 and FP2 over $1\le q\le\min(y,s)$. FP1 and two required nongraph faces for near pairs exclude $y=0$. Filter first with the FP3 maximum edge count and mean squares. Recompute margin, projection bound and prefix power differences and apply FD5 individually. A forced negative clique of size $j$ also requires positive extra tail squares and budget strictly above $(j-2)^2-\mathrm{near}$ since at most one negative unit overlaps in the near case. No candidates remain.

## FS1 Distant pairs

By PA2 at most four ridges admit double extensions. Count only those with both covered extensions present. Each has internal degree at most $b=\min(q,s-2)$ and each face contains at most one. The number of such faces satisfies $c\le\min(y,4b)$, hence $\sum B_X\le2y+c$. By convexity at most $J=\lfloor c/b\rfloor\binom b2+\binom{c\bmod b}2$ edges admit both extensions, using zero for zero degree. For $q\ge2$ therefore cap $G$ also by $P(L_0,H_0,e+J,(s-2)e)$. If $c=y$ adjacent faces on distinct double ridges must be of form $Facx,Fbcx$ with identical marker $x$. The existing covered face $Fabc$ makes a negative triangle with them. At most one positive extension remains so their net contribution is nonpositive. Also cap by $H_0+2J$. Use FD5 with cube difference increased by $6(y-c)$. The far routine enumerates all $c$.

## FS2 Three contacts

In $Y$ let $g$ faces be graph and $l$ nongraph. For $l=2$ minimum degree four requires three graph neighbors per nongraph face. For $l=2,3$ when all attain three, cross columns are triangle boundaries killed by the graph boundary $H$ as in PA3. Use Graph on $(\ker H)^\perp$. In the remaining block raise negative units to zero, giving square trace at most $l^2+6l$. For $j=1,2,3$ selected terms $\sqrt{j(l^2+6l)}\le l+6-\binom{4-j}2$ follows by squaring individually. For four terms at least three graph faces suffice. With zero use Graph. Thus $l\ge3$ and for $l=3$ there are fewer than nine internal mixed edges.

In the graph edge set let the largest star have $r$ edges, leaving $x=g-r$ with $u=\binom r2$ adjacencies inside the star. Each edge has at most $2(r-1)$ neighbors and cross adjacencies number at most $\min(2x,r(r-1))$. Thus remaining adjacencies are bounded recursively by $a'=\min(g(r-1)-u,\min(2x,r(r-1))+\mathrm{lines}(x,r))$. Maximize $u+a'$ in lines. The star contributes at most $\binom r3+u\min(2,s-r)$. Remaining adjacency endpoint degrees are at most $\min(r,x+1)$. Count internal positive extensions with weight one third and covered extensions up to two with combined cap $s-2$, giving another $\lfloor a'\min(r+4,x+5,s+2,3(s-2))/3\rfloor$. Alternatively maximize $\binom i3+\binom i2\min(2,s-i)$ divided by $i$ over vertex degrees $i$ and multiply by degree sum $2g$. The graph routine returns separate adjacency and triangle bounds $A,X$.

In the nongraph block each edge has at most one positive graph extension. As in FP3 let maximum clique $r$ give $u,K$ with edge count $b$, obtaining
$K+u\min(1,s-r)+P((L_0-K)_+,H_0-K,b-u,\min(r-1,s-2)(b-u))$.
For each $b$ the outside routine maximizes over feasible $r$ to obtain $Y_b$. Unless entirely graph the third clique has at most one graph face, so $l<q-1$ forces graph star size $q$ and $g<q$ forces nongraph clique size at least $q-1$.

## FS3 Combined loss

Internal mixed edges number at least $c=(e-A-b)_+$ and at most $l\min(3,g)$. Suppose $t$ nongraph faces have three covered neighbors. These require the common face and a matched pair so $t>0$ forces $h=1$. They have no residual graph neighbors or unmatched contacts, hence $c\le3(l-t),p-s\le2(y-t)$. Nongraph faces have at most three covered neighbors even including residual graph contacts, and those short of full covered degree have at most two covered contacts. For a forced graph third clique the center has at most $s-q$ covered extensions and each leaf at most two. Hence $f_*$ is at least
$F=\max(f,l+c,2l-t+[l<q-1]q(q+2-s)_+)$.

Write total loss $\sum(4-B_X)$. Use FD5 on graph faces. Nongraph faces satisfy $B_X=n_X-\binom{n_X}2$ so each loses at least three, at least $u_X+1$ and twice its loss is at least $4-n_X+u_X+2$. At full three contacts these improve by one, three and five respectively. Twice total loss is at least $L(0)$ with $L(k)=\max(6l+2t+2k,2(p-s+l+3t),F+p-s+2l+5t+2k)$.

Alternatively transfer each uncounted negative triangle on one nongraph and two graph faces into the loss. With $c_X$ residual graph neighbors, net of $c_X$ the loss becomes $4-d_X+\binom{d_X}2$ where $d_X=n_X+c_X\le3$. The same three general bounds hold because $u_X\le n_X$ and unmatched count is at most two. At least $k=(c-2(l-t))_+$ faces have $c_X=3$ improving the first and third by one and two. Thus $6G$ minus six times loss is bounded by
$\min(6G-3L(0),6(X+Y_b-c)-3L(k))$.
The latter counts only all-graph triangles and those with at least two nongraph faces.

With a common face adjoin it to the matching subblock. Sum-zero directions give units of both signs with multiplicity matching size minus one. Antisymmetric constants yield matching size plus one. The other two-block has diagonal matching size minus one and one and cross magnitude the square root of twice matching size. Its spectrum is matching size plus one and minus one. Thus FD5 gains a baseline square and loses a baseline cube while keeping the covered cube term $-h$. This relaxation also holds for zero matches. Use $w=9y-2F+2e+4-2h-D_2$ and subtract the preceding minimum from $D_3-25y-6s(1-h)-1-6e$ for the cube difference, comparing with $(w+1)^{3/2}$ and requiring FP5's negative-clique test.

## K4 Rank four

four.py uses FP5's generator for five through 49 faces followed by FS1 or FS2–3. There are 125 far records, 98 near without a common face and 15525 near with one, including 156 added by the PA5 correction. The legal integer ranges leave none by assertion. At most four faces follow by G1 and trace. Together FC4, FD6 and FP5 give all of rank four. Run with assertions enabled.
