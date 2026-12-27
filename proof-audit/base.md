# Preliminaries and rank two

Let $m$ count distinct faces of size $d$, let a ridge be a set of size $d-1$, and call two distinct faces adjacent when they share a ridge. A ridge degree is the number of faces containing the ridge. For equal-sized sets A and B their distance is $|A\setminus B|$. A near pair has distance one and a far pair distance at least two. Juxtaposition of a set and letters denotes adjoining the indicated points. Unless indicated otherwise $I$ denotes the identity, $J$ the all-ones matrix and $x_+=\max(x,0)$. A triangle is positive or negative according to the product of its three edge signs.

On an orthonormal $j$-frame the trace is bounded by the sum of the first $j$ eigenvalues. In the eigenbasis the projection diagonal lies in $[0,1]$ and sums to $j$, so filling the largest eigenvalues first maximizes the trace. Write $S_j(A)=\sum_{i=1}^j\lambda_i(A)$ and $T_j(A)=\sum_{i=1}^j\max(0,\lambda_i(A))$ in descending spectral order. Pad with zero coordinates when comparing positive sums. For nonintegral trace bounds let $\beta$ interpolate $\binom j2$ linearly between consecutive integers.

## G1 Positive spectra

For face size $d$, take the oriented boundary matrix $D$ with faces as columns and ridges as rows. The left operator is $DD^\top$. The matrix $D$ has $d$ unit signs per column. Two columns share at most one occupied row, precisely when the intersection is a ridge. Hence $N=D^\top D-(d-1)I$ has diagonal one and signed unit entries on adjacent pairs. Reversing row orientations has no effect, and reversing columns gives sign conjugation. On positive eigenspaces $D$ and $D^\top$ are inverse up to a scalar, preserving multiplicity. Each left prefix term is bounded by $d-1$ plus the corresponding positive shifted term, padded with zeros. Conversely, if $T_j>m+\binom j2$ and $q$ positive terms contribute, then $1\le q\le\operatorname{rank}D$ and the first $q$ terms on the left exceed $m+(d-1)q+\binom q2$. Taking downward closure of any family only changes zero rows. The empty family is immediate.

## G2 Coning

Put the new common vertex first. Deleting it gives a private row for each column, while the remaining rows reproduce the old boundary with opposite sign. Adding the identity to the Gram matrix leaves the shifted matrix unchanged. At singletons the empty row index produces the all-ones matrix. Any earlier failure in reduced dimension would lift by adding back the same number of vertices and shortening by G1.

## G3 First failure

At fixed dimension minimize failing rank, then family size, then maximize the sum. Relabeling uses at most $dm$ vertices so these choices exist. Subtract the previous prefix bound to get $\max(0,\lambda_k)>k-1$, hence $S_k=T_k$. Every proper subfamily satisfies the bounds through $k$. In a disconnected family distribute the selected positive terms among blocks with counts $k_i$. Summing their bounds leaves slack at least $\sum_{i<j}k_i k_j\ge0$, impossible. G2 preserves all choices.

## G4 Maximum excess

Independently of the choice in G3, minimize the number of faces among counterexamples at fixed face size. Some $S_j-m-\binom j2$ is positive by G1. Choose the first maximizer $k$, setting $S_0=0$. The trace $m$ gives $k<m$. Strict backward and weak forward comparisons give $\lambda_k>k-1,\lambda_{k+1}\le k$. Proper subfamilies satisfy all bounds. The forward comparison is specific to this choice.

## K1 Rank one

Reading the equation at a coordinate of greatest modulus gives $|\lambda|\le m$.

## Sign Signed triangles

Encode neighbors of $X$ by cells exchanging $i$ for $j$. Adjacency means a common row or column. Rows share a ridge and give positive triangles. Columns belong to one upper face, whose induced orientations make all three edges negative by boundary cancellation. A nonadjacent pair at distance two exchanges two elements and thus has at most four intermediates.

## Inv1 Local resolvent

Let $M=N-I$ have largest eigenvalue $\lambda$ and maximum ridge degree $p$. Suppose $\lambda(\lambda-p+2)>2(m-1)$. Since $\lambda\le m-1$, we have $\lambda(\lambda-p+1)>m-1$ and $\lambda>p-1$. Normalize a coordinate of maximum modulus to one and switch the $a$ incident signs positive. The neighbor block $H$ is the sum of row-indicator outer products minus their column analogues, so $H\preceq(p-1)I$. Put $w=(tI-H)^{-1}\mathbf1$ for $t\ge\lambda$ and set $A_i=1+\sum_j w_{ij}$, $B_j=\sum_i w_{ij}$ over occupied cells only. Then $tw_{ij}=A_i-B_j$. At a first zero $A_i=0$ descending from infinity, $(t+c_j)B_j=\sum_i A_i$ gives $B_j\ge0$ for column length $c_j$. Also $(t-r_i)A_i=t-\sum_j B_j$ yields $A_i\le t/(t-p+1)$ for row length $r_i$. Thus $\sum_j B_j\le a/(t-p+1)<t$, contradicting the zero row equation. Continuity and the same identities put all $A_i,B_j$ in $[0,t/(t-p+1)]$.

## Inv2 Four-cell cancellation

Assign missing cells $(A_i-B_j)/t$, of modulus at most $1/(t-p+1)$. The four signs toward a distance-two face alternate. In the completed family the far face makes a negative triangle with a common row and a positive one with a common column. Hence a full rectangle cancels, three cells give minus the missing contribution and two or fewer obey the triangle bound. Set $t=\lambda$ and multiply the neighbor equation by $w^\top$. The left side is the neighbor sum $\lambda$ and the right side is at most $(a+2(m-1-a))/(\lambda-p+1)$. Since $a\ge\lambda$ this contradicts Inv1's supposition.

## R2a Contact with a largest clique

Minimize counterexample size at fixed dimension. For $m\le3$ use trace and the minimum eigenvalue bound $2-m$, using K1 for a singleton. Edgeless families are immediate. Switch a largest ridge clique $U$ of size $p\ge2$ to all ones. The remainder $Y$ has size $y>0$ since a single clique works. An outside neighbor misses one ridge point and offers at most two completing points. If a clique face has no external neighbor, write $A$ for its deletion and $b$ for its adjacency column. Then $A-bb^\top$ has zero clique block. With cross block $C$ and $T=y+1$, $TN_Y+C^\top C$ has diagonal at most $T+2$ and absolute off-diagonal at most $T+1$. Indeed two adjacent outside faces can form a positive triangle with at most one clique face since the two distinct ridges share at most one face. Negative contributions number at most two. The absolute row sum is bounded by $T^2$. Completing squares gives $\lambda_{\max}(A-bb^\top)\le T$. Choose a frame $(v,0),(\sqrt{1-a}w,\sqrt a)$ with orthonormal old vectors. Bound the cross term by $1-a+a(b^\top w)^2$ and use $(b^\top w)^2\le p-1-(b^\top v)^2$. The total trace is at most $1+(1-a)S_2(A)+a(p-1+T)\le m+1$ by minimality. Thus every clique face has an outside neighbor and $p\le2y$.

## R2b Deleting a face

Transpose row $i$ of the leading two-frame to get $v$, with $q=\|v\|^2$ and $w=v^\top\Lambda v$. For $q=1$ use the coordinate axis and an orthogonal vector to bound trace by $1+m-1$. Otherwise deletion gives Gram matrix $I-vv^\top$ with inverse $I+vv^\top/(1-q)$. Tracing its product with $\Lambda-vv^\top\Lambda-\Lambda vv^\top+vv^\top$ gives loss $(w-q)/(1-q)$. Minimality requires loss greater than one, hence $w>1$. K1 gives $\lambda_2(N)>1$, so the diagonal of the square is at least $\lambda_2 w$. Solving Inv2 gives $2\lambda_1(N)\le p+\sqrt{p^2+4p+8y-4}$, with left side exceeding $p+y+1$. Hence $(y-3)^2<(p+2)^2$ and $y\le p+4$. Substitution yields $\lambda_1<p+3$ and $\deg i+1>\lambda_2>y-2$. Each outside face misses at most three internal neighbors. A nonadjacent pair has at least $y-6$ common internal neighbors, so in the noncomplete case $y\le10$.

## R2c Complete remainder

On the complete simplex on $n$ vertices the two adjacent boundary Gram operators sum to $nI$ by diagonal counting and boundary cancellation. Compression yields $\lambda_1(N)\le n-d+1$. By R2a, $y\ge2$. A complete remainder either shares a ridge or lies within $d+1$ vertices by the cell description. In the latter case take $y\ge3$. At most one maximum-ridge point lies outside that set. Every completing point lies inside, since each clique face meets an adjacent outside face missing a ridge point. Thus $n\le d+2$ and $m\ge5$ exclude failure.

For a common ridge, $p\ge y$. With $a$ cross edges the second moment is $p^2+y^2+2a$. Failure forces the leading square sum above $p^2+(y+1)^2$ for $p>y$ or $(2y+1)^2/2$ for $p=y$ since the leading term is at least $p$. Thus $a>y$. The ridges have distance at most two. At distance two, both sides must add opposing difference points to meet. Thus $p=y=2$, every face has a cross neighbor and $n\le d+1$. At distance one the cross edges apart from the union face form a matching. Thus that face occurs, $y+1\le p\le y+1$, the matching saturates and $n=d+y$. Both vertex bounds exclude failure.

## R2d Moment test

Let $r$ and $e$ count internal nonedges and edges. Each nonedge has at most four common neighbors, so $r\ge\max(1,y-5)$. Nonedges exclude between $r(y-2)-\binom r2$ and $r(y-2)$ triples, giving triangle upper and lower bounds $H,L$. Internal positive triangles number $t$ with $3t\le(p-2)e$. Positive triangles using one clique face number at most $\min(e,(p-2)e-3t)$. At least $(L-t)_+$ internal triangles are negative. Triangles with two clique faces are negative, so each outside face contributes at most one cross edge net of these triangles. Expanding gives upper bounds $X=p^2+y+2e+4y$ for the second moment and $Z=p^3+7y+6e+6[t-(L-t)_++\min(e,(p-2)e-3t)]$ for the third. Set $a=\max(p,(p+y+1)/2),b=p+y+1-a$. By convexity at fixed sum and the leading bound $p$, failure forces both leading power sums strictly above those of $a,b$. The tail cube sum is bounded below by minus the $3/2$ power of its square sum. Hence $X-a^2-b^2>0$ and $a^3+b^3-Z<(X-a^2-b^2)^{3/2}$.

## C2 Integer breakpoints

[two.py](two.py) scans $2\le y\le10,2\le p\le20,0\le e<\binom y2$ subject to R2a, R2b and R2d. For $0\le t\le\min(H,\lfloor(p-2)e/3\rfloor)$, $Z$ changes slope only at $L,(p-3)e/3$. Test endpoints and adjacent integers at each breakpoint. Of 1970 cases, 471 have positive square slack. All corresponding cube deficits are nonnegative and the minimum squared deficit minus cubed slack is 44. Between successive breakpoints the function is affine, so the two boundary integers of each nonempty piece suffice. No relaxation of the integer domain is needed.

## K2 Rank two

R2c handles complete remainders and R2d with C2 excludes all others. Apply G1 and K1 to include truncated prefixes.
