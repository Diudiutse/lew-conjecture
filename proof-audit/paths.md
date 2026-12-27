# Path matrices before truncation

## PW1 Residual degrees

Use $t=1/K$ and $L=M/\sqrt k$. Denote row and column degrees by $R_S,D_X$, uncovered neighbor counts by $\rho_S,\delta_X$, and uncovered counts on the two sides by $y_A,y_B$, with sum $y$. In upper bounds use right rectangle endpoints for positive occurrences of $r,w$ and left endpoints for negative ones. Each retained row shares at most one column with each $R$. Covered neighbors of column $X$ come from selected groups $I+v$. On $X$ draw the edges $X\setminus I$ for $I\subset X$. If $c$ components contain edges, at most $wk+c$ vertices are nonisolated. Pick one edge per such component. Edges from distinct components are disjoint, so the union of the corresponding pair of $I$'s uniquely determines $X$. Define
$$J_X=(D_X-\delta_X-wk-1)_+/k,\ U_S=(R_S/k-r-t)_+,\ V_X=(D_X/k-w-2t-J_X)_+.$$
Since $\sum c(c-1)\le(wk)^2$, we get $\|J\|_F\le w$. The entries of $kU,kV$ are bounded by $(\rho-1)_+,(\delta-1)_+$ respectively. Also $U\le a=E-t-r_-,V\le b=D-2t-w_-$.

## PW2 Counting four steps

Walk four steps from an uncovered column $X$ to an uncovered column without immediate reversal. At distance two there are at most four intermediate columns. At distance one the three columns must be $X,X-p+j,X-i+j$ since otherwise two moves use the same row. If the last row $T=X-\{p,i\}+j$ is uncovered, $T$ allows two orders. If it contains a selected $I$ with $I\subset X$, the deleted pair is fixed and the first row degree allows at most $Ek$ choices per order. Otherwise $j$ is fixed and there are at most six ordered pairs from three vertices. Thus the count per start is at most
$$A=4y_A+2y_B+2Ewk^2.$$
Reverse the roles for uncovered rows. Distance two is analogous. At distance one the rows must be $F+p,F+x,F+z$ or the columns coincide. An uncovered last column gives two orders. If covered by $R$, then $R$ differs from the last two rows and must contain $x,z$. Given $R$ and the first row, the two outside points can be exchanged and $p$ has two choices. This gives at most $B=4y_B+2y_A+4rk$. Both bounds are at most $4(Y_0+E)k^2$ by PC10.

Join uncovered columns sharing a retained row. The degree sum is $d=\sum\rho(\rho-1)$. Two-step walks using one row number at most $Ekd$ and the other walks have already been counted. Therefore $d^2\le y_A(Ekd+Ay_A)$. Applying the same argument to uncovered rows yields
$$\sum \rho(\rho-1)\le c_0ky_A,\quad\sum\delta(\delta-1)\le c_0ky_B,\quad c_0=(E+\sqrt{E^2+16(Y_0+E)})/2.$$
Let $O_A,O_B$ denote off-diagonal squared sums of $U^{1/2}LL^\top U^{1/2},V^{1/2}L^\top LV^{1/2}$. The common intermediate vertex is unique. PW1 gives enough choices at each end after excluding that vertex, so
$$O_A+O_B\le(y_A A+y_B B)/k^4\le\zeta(4\zeta+2Ew+4rt).$$

## PW3 Three-step matchings

Put $T=MM^\top M-RM-MD+M$, where $R,D$ are degree diagonals. Subtract both immediate reversals and restore their intersection. Each remaining path starts at $S$, adds $x$, deletes $p$ and adds $z$, with $p\in S$ and distinct $x,z$ outside $S$. Order the two possibilities by $S-p,p,x,z$. Only the terminal column reverses orientation. Hence entries have modulus at most one and endpoints determine at most two paths. Choose uncovered neighbors on each side of a middle incidence excluding reversals. This gives $\sum_{S\subset X}U_SV_X\le2y_A y_B/k^2$ over retained incidences.

Assign each covered column or row to one $R$ or $I$. Fix a row $S$ and column group $R$. At distance one, adding the missing point of $R$ first would use a deleted row. Thus the other point of the column must be added first, giving at most the row degree many choices. At distance two the extension point in $S$ has at most two choices. Thus there are at most $\max(2,R_S)\le Ek$. For fixed column $X$ and row group $I$ with $I\subset X$, the first addition has two choices and the second row is determined. Its degree gives a bound $2Ek$. At distance one the row extension point in $X$ has at most three choices.

For the pair of groups $S=I+i,X=R+j$, if nested, $S\ne R$ and only $j$ can be added first. The middle column $I+i+j$ allows at most two orders. If covered, its covering ridge cannot contain $I$, since that would delete a path row. Its union with $I$ therefore determines the middle column. This gives at most $2(y+k)$ entries. If one point of $I$ lies outside $R$, remove the partial matching $i=j$. The rest has $i\in R$ or $j$ equal to that outside point, so two rows and one column give at most $4Ek$ entries. If two points lie outside, $j$ must be one of them and $i$ has at most three choices in $R$. Larger distances give none. The combined matching matrix has operator norm at most $k\sqrt{rw}$ by block Cauchy since each block norm is at most one.

## PW4 Three-step totals

After removing matchings there are at most $2E^2k^2$ entries per group pair since $E^2>Y_0+E+t$ and $4Ek+6\le2E^2 k^2$ (valid from 1.77). Thus the four blocks have total squared sum at most $(y_A+Erk^2)(y_B+2Ewk^2)$. Taking a square root and dividing by $k^2$ gives at most $(Y_0+E(1+w))/2$.

Alternatively, for uncovered rows to each column group use $\sum \max(2,R_S)\le(rk+2)y_B+\sqrt{c_0 k y_Ay_B}$ by PW2 and $\rho\le1+\sqrt{\rho(\rho-1)}$. In reverse use $2Ek$ per row group and uncovered column. PN5 bounds the number of nested group pairs by $J_0k^2$. Use $4Ek$ entries for each other pair. Put $A_1=r(r+2t)$ and bound $(y_A/k^2+A_1)(y_B/k^2+2Ew)$ by the square of half the sum. The squared sum after removing matchings divided by $k^4$ is at most
$$B_2=(\zeta+A_1+2Ew)^2/4+r\zeta\sqrt{c_0t}/2+2(\zeta+t)J_0+4Erwt.$$
Take the smaller norm bound and add $\sqrt{rwt}$. This bounds the Euclidean norm of the top $k$ singular values of $T$ divided by $k^2$ by $B_*$. PW3 also bounds the full squared row sums by $y_A+Erk^2$ and column sums by $y_B+2Ewk^2$. Control the squared sums of $U,V$ by PW2 and apply Cauchy to get
$$(\|UT\|_F+\|TV\|_F)/k^2\le D_*=\sqrt{c_0t\zeta(\zeta+E(r+2w))}.$$

## PW5 Joint Gram estimate

Take $p=.38\min(Ea/b,Db/a)$, $g_A=pb/(Ea),g_B=pa/(Db)$. Put $F_A=(L^\top UL+pV-EaI)_+$, defining $F_B$ by exchanging sides and $E,D$. Let $Z=I-pV/(Ea)$, so $I\ge Z\ge(1-g_A)I$. Before congruence by its square root take the positive part, which gives an upper bound by eigenvalue monotonicity. Interchange the Gram factors. It suffices to bound $(U^{1/2}LZ^{-1}L^\top U^{1/2}-EaI)_+$. The off-diagonal squared sum is at most $O_A/(1-g_A)^2$ by uniqueness of the common column. The original diagonal is at most $Ea$, and its increment at most
$$\frac{pU_S}{Ea(1-g_A)k}\sum_{X\sim S}V_X.$$
On squaring and summing use $U_S^2\le a^2$ and uniqueness of a common row for distinct columns. For repeated columns use $U_S^2V_X^2\le abU_SV_X$ and PW3. This gives
$$\|F_A\|_F^2\le[O_A+(p/E)^2(O_B+b\zeta^2/(2a))]/(1-g_A)^2.$$
Exchange sides for the second bound. Add both, estimating the two $O$ terms by the larger coefficient times their sum bound from PW2. Multiply by $2t$ and take the square root to define $\epsilon$.

## PW6 Tangent line

For the first at most $k$ singular triples $(s,u,v)$ of $L$ put $q=u^\top Uu+v^\top Vv,j=v^\top Jv,e'=v^\top F_Av+u^\top F_Bu$. Then $\|j\|_2\le w,\|e'\|_2\le\sqrt k\epsilon$ by summing squared diagonal entries in orthonormal bases. PW5 gives $(s^2+p)q\le H+e', H=Ea+Db$. PW1 and PW3 with $G=r_++w_++3t$ give
$$s(s^2-G-q)\le |u^\top Tv|/k^{3/2}+sj.$$
Set $\tau=.82,\theta=.765,J'=(a+b)/(\tau(2-\tau)),x=\sqrt{1-q/J'}$. The bilinear term divided by $k^{3/2}$ is at most $xm+d$, where
$$m^2=(a\|Tv\|^2+b\|T^\top u\|^2)/((a+b)k^3),\quad d=\tau|u^\top(UT+TV)v|/((a+b)k^{3/2}).$$
Indeed, apply $I-\tau U/a,I-\tau V/b$ to $u,v$ respectively. The average of the squared norms with weights $a,b$ is at most $x^2$. Apply Cauchy. By PW4 the Euclidean norms of the lists $m,d$ are at most $\sqrt k$ times $B_*,\tau D_* /(a+b)$ respectively.

Let $\phi(s)=s^3-Gs-Hs/(s^2+p)$ and take its tangent at $c$ of slope $l$ and root $z$. Require $1<b_*\le z<c,b_*^2\ge\max(p,E,D),3(b_*^2+p)^2>H,l>w_+$. Then for $s\ge b_*$ we have $\phi''\ge6s-2Hs/(s^2+p)^2>0$. For $s>z$ the tangent gives
$$l(s-z)\le xm+d+sj+e'b_* /(b_*^2+p).$$
We can replace $x$ by $\theta$ provided $l^2\le32\theta^2J'(G+J'),27(lz)^2\ge4(G+(1-\theta^2)J'+l)^3$. Indeed, for $x>\theta$ put $A=G+J'(1-x^2)+lx/\theta$. Then $3xA'-2A=-4J'x^2+lx/\theta-2(G+J')\le0$, so $4A^3/x^2$ is maximized at $\theta$. Consequently $s^3-As+lxz/\theta\ge0$ since the minimum on the positive axis occurs at $\sqrt{A/3}$. Substitute into the initial inequality involving $q$ and multiply by $\theta/x$.

Alternatively the unweighted bilinear term has Euclidean norm at most $\sqrt k B_*$. For $\xi=(s-z)_+$ write $sj=zj+\xi j$ on positive entries. Thus if
$$\phi(c)>\min(B_*,\theta B_*+\tau D_* /(a+b))+\epsilon b_* /(b_*^2+p)+zw_+\sqrt t+(c-z)w_+,$$
then $(l-w_+)\|\xi\|_2<(l-w_+)(c-z)\sqrt k$. Truncating $M$ at $z\sqrt k$ gives an error whose first $k$ singular values have Euclidean norm less than $(c-z)k$. The rank of $P_{BA}$ is at most $k$ and its squared Frobenius norm is $\operatorname{tr}(P_{AA}-P_{AA}^2)\le a_{\rm tr}b_{\rm tr}/k$ since both traces sum to $k$. The trace singular-value inequality therefore establishes the hypothesis of PN7 with $C'=c,b_0=z$.

## PW7 Independent interval test

The program cut267.py recursively quarters the closed unit square, skipping only when the lower endpoints sum to more than one. Generate thresholds by PC10 and bisect closed intervals as needed to depth eight, accepting only when both children pass. For a lower square root scale the radicand by $10^{24}$ and divide the integer square root by $10^{12}$. For an upper root add one last-place unit. The uncovered routine computes the PC7 local cap at the two endpoints and three parameters. In PW5, $X,Z$ are coefficients of the two off-diagonal quantities. Floating-point bisection merely proposes $c$, followed by exact verification of all PW6 conditions. Iterate PC12 six times rounding upward. Apply PN6 and PN7 in three intervals, checking strict inequality against the rational PC8 target. Acceptance uses integers or rationals throughout. The initial tangent search floor 1.75 was too high near the origin. Lowering it to 1.31 succeeded. The log logs/cut267.json records 1,012 rectangles, 1,269 threshold subintervals and smallest side length 1/512. This test chooses its own tangents and subdivision.

## P267 Rank cutoff

If the extremal rank in PV1 were at least 268, the PV10 and PC8 lower bounds would contradict PW7. Thus every fixed dimension admitting a failure admits one of rank at most 267. Its first failing rank is therefore at most 267. The argument does not treat every larger rank separately.
