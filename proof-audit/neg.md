# Negative clique coverage

## PN1 Number of columns

Cut rows S represent $S+v$ and columns X omit the cut vertex, with nonzero entry precisely at $S\subset X$. Delete rows whose $S=R$ is selected and columns of original degree plus one exceeding $Dk$ with $D=1+Y_0/2+12/K+.001$. Pad remaining M with zeros. Row and column degrees are at most $Ek$ and $Dk$. Cover by the original first k ridges. If $n=2k$ columns could be deleted they would have more than $n(Dk-1)$ incidences.

Repeatedly remove all remaining columns containing a fixed ridge whenever at least eight exist, whether the ridge indexes a row or not. Suppose b groups have u columns and maximum size m, leaving p columns. Within a group removing the common row eliminates repeats. Later columns omit some point of an earlier ridge. To share a row they must include all but one of its points plus the early completion point, so can repeat with at most two earlier columns per group. Deduplication between groups or with remaining columns loses at most $2nb$, and common rows cost at most u.

Each covering ridge omitting v covers at most one further row per group. For $I+v$ with I outside the common ridge at most one column contains I, costing at most two. Otherwise each column costs at most one further row. For each I charge the largest such group separately, at most $km$ overall. Pair the others with this largest group. Two common ridges share at most one I so their total cost is at most $(b-1)u$ when nonempty. Thus total group losses are bounded by $u+2nb+2kb+km+(b-1)u\le ku+4n$ using $u-m\ge8(b-1)$. The bound also holds without groups.

Two remaining columns repeat at most once. Covering ridges omitting v occur at most seven times. For $I+v$ view additional pairs on columns containing I as graph edges, maximum degree $\Delta\le7$, edge count f and disjoint pair count q. Disjoint pairs intersect exactly in I, cannot repeat a row and can be deducted without reuse from $\binom p2$. For $\Delta\ge4$ use $q\ge(f-\Delta)(\Delta-2)$, otherwise $q\ge f(f-5)/2$. Both give $2f-q\le14$. Thus remaining loss is at most $kp+7n$ and distinct uncovered rows exceed $n((D-1)k-12)>Y_0k^2$ contradicting PC7. Fewer than $lk,\ l=2$ columns are deleted.

## PN2 Repeated counts

Containments between selected R and deleted columns divided by $k^2$ number at most
$$I=\min(l/K+r^2/2,r/K+l\sqrt{r/K}).$$
The first bound counts once per column then charges pairs of R without repetition. For the second, the sum of squared containment counts per R minus their total is at most $(lk)^2$. Solve by Cauchy. Intersection block O of deleted rows and columns is exactly the positive-negative clique overlap to subtract once. Two rows share at most one column and conversely. Hence $\|OO^\top\|_F^2\le k^2(r^2+l^2+I)$, bounding the diagonal by column pairs and the total count. Cap singular values at $\sqrt k$. By $(x-1)_+\le27x^4/256$ with maximum ratio at 4/3 and $\|P_{BA}\|\le1/2$ by squaring via $P_{BB}-P_{BB}^2$, the error divided by k is at most $27(r^2+l^2+I)/(512\sqrt K)$.

## PN3 Negative cliques

Each deleted X gives a negative clique in $X+v$ of size $s>Dk$ with restricted oriented boundary c. Write $f=(N+s-2)c,\ \alpha=Z^\top c,\ n=\|\alpha\|^2$. The internal block is $2I-cc^\top$ so f vanishes inside. A ridge in the union contributes a nonzero coefficient only if occurring on exactly one clique face and then contributes a unit sign. Hence $n\le hk$ and the internal one-norm of $Z\alpha$ is at most n. An outside face with a neighbor meets the union in a ridge, giving the corresponding signed sum of modulus at most one, equal to $Z\alpha$ there if selected. Other covered faces with error must add a point of the union to a selected ridge not contained therein, at most three choices per ridge. Thus
$$\|f-Z\alpha\|^2/k^2\le\zeta+3h/K+hn/k,\qquad\sum_X n\le lk^2(w+I/l).$$
The last bound holds since any active ridge omitting v lies in X.

## PN4 Projection onto negative cliques

Set $G=Z^\top Z,\gamma=(G+(s-2)I)^{-1}\alpha,z=Z\gamma$. Gram row sums give $G\succeq(e-h)kI$. For $f_0=1/(2\sqrt{D-2/K})$ use $\|z\|\le f_0\sqrt{n/k}$ by maximizing $\sqrt x/(x+s-2)$ and $\|\gamma\|_1\le\sqrt{hn/k}/(e+D-h-2/K)$. On covered faces W has diagonal magnitude at most hk and clique off-diagonals vanish. Outside a clique at most two neighbors per clique remain, giving norm at most $3hk$. On uncovered faces each coordinate of $WZ_i$ has magnitude at most one. Hence
$$\|Wz\|/k\le B\sqrt{n/k},\quad B^2=(3hf_0)^2+h\zeta/(e+D-h-2/K)^2.$$
Project $(N+s-2)(c-z)=f-Z\alpha-Wz$ onto P where the left operator has lower bound $k\Delta,\Delta=D+1-3/K$. Take the Euclidean norm across X. PN3 with $a_0=w+I/l$ gives
$$\sum_X\|Pc\|^2\le lkH_-^2,\quad H_-=\sqrt{\zeta+3h/K+ha_0}/\Delta+\sqrt{a_0}(f_0+B/\Delta).$$
Each column's cross term comes from $-cc^\top$, so deleted columns contribute one-way trace at most $v_1+H_-\sqrt{lk v_1}$ with $v_1$ the sum of P diagonals on deleted columns. Subtract the center before Cauchy. Its square contributes exactly $v_1$.

## PN5 Common support

Write selected ridges as R or $I'+v$ with normalized column matrices $V_A,V_B$. Before normalization $MZ_R$ on retained row S can arise only through $S\cup R$. The two candidate rows in $M^\top Z_{I'+v}$ cancel when both occur by negative triangle signs. Outputs have magnitude at most one.

Two R at distance two have at most four common neighbor rows and farther pairs none. At distance one write $F+i,F+j$. Common neighbors within the union require the same column so number at most $Dk$. Others are $F+x$ requiring two columns adding x, hence at most the lesser degree. Two I' at distance two allow only the union column and farther pairs none. At distance one common columns add x to their union. At most $Ek$ use the union row. Others require two rows adding x and are limited by the lesser degree. Thus common counts divided by the product of degrees are at most $c/k$ with $c=(e+D)/e^2,(e+E)/e^2$ respectively.

For uncovered outputs sum reciprocal degrees of nonzero contributions by coordinate with total U. Coordinate sums have sum of squares at most $U/(ek)+p^2kc$ with p bounding r or w. Thus $U^2\le\zeta k^2(U/(ek)+p^2kc)$. For covered outputs count by $(R,I')$. Since R rows were deleted, nesting allows $R+x$ to use only $I'+x$ and each normalized direction costs at most one. Otherwise at most one column and two rows give at most $2/(ek)$ each. The nested pair count divided by $k^2$ is at most $J=\min(rw,w/K+r\sqrt{w/K})$ by PN2's square argument. Thus total normalized output squares in each direction divided by $k^2$ are at most
$$L=J+2rw/(eK)+d+\sqrt{d^2+p^2c\zeta/K},\quad d=\zeta/(2eK).$$

## PN6 Angular correction

Cap singular values of M at $b_0\sqrt k,\ b_0\ge b_*>1$ to obtain $M_0$. Output norms can only decrease. Let H equal the retained coordinate projection on the relevant side minus $M_0^\top M_0/(b_0^2 k)$ or its transposed counterpart, with $0\le H\le I$. PN5 gives respective lower bounds v for $\operatorname{tr}(V^\top HV)/k$:
$$[r(1-1/(eK))-I/e-L_A/b_*^2]_+,\quad [w-J/e-L_B/b_*^2]_+.$$
On the first side remove at most one center per ridge and deleted columns. On the second remove deleted rows. Use lower coefficients for gains and upper ones for losses.

For n columns $n\le kp$, PC12 gives $\|QV\|_F\le c\sqrt n,\ c=(A+R)/(g\sqrt{eK})$. Thus $\|H^{1/2}PV\|_F/\sqrt k$ is at least zero and $\sqrt v-c\sqrt p$. Under $2c^2\le1$ it is also at least
$$(1-c^2)\sqrt v-c\sqrt{(1-c^2)(p-v)}.$$
For positive n and v put $x=V/\sqrt n,\ t=\|Qx\|_F,\ u=\langle x,Hx\rangle$. Then $Px-(1-t^2)x$ is perpendicular to x with norm $t\sqrt{1-t^2}$, while $Hx-ux$ has norm at most $\sqrt{u-u^2}$. Lower-bound output by $\langle Hx,Px\rangle/\sqrt u$ and use $nu\ge kv$ and monotonicity on the t interval. Zero cases are immediate. Write B for the maximum of these three bounds. As $V^\top V-I$ is traceless its positive trace is at most half its Frobenius norm times $\sqrt n$, hence at most $n^{3/2}/(2ek)$. Pair with $PHP\le I$ to obtain $\operatorname{tr}(PH)/k\ge[B^2-p^{3/2}/(2e\sqrt K)]_+$, written $D_A,D_B$ respectively.

## PN7 Total trace after truncation

Assume truncation error at most $(C'-b_0)\sqrt{kab}$. Let $O_0$ be the PN2 truncation supported on deleted rows and columns. Split the rows in $P=UU^\top$ between sides. The absolute cross pairing of $M_0-O_0$ with the two U blocks divided by $b_0\sqrt{kab}$ is at most each of
$$\sqrt{1-\delta v_1/a-kD_A/a},\quad
\sqrt{(1-\delta v_1/a)(1-kD_B/b)},\quad \delta=1-b_0^{-2}.$$
For the first, use A input and add squares since outputs are orthogonal. For the second use $\sqrt{(a-v_1)(b-u_1-kD_B)}$ for M and $\sqrt{v_1u_1}/b_0$ for O, then Cauchy, where $u_1$ is deleted-row trace. Divide by $\sqrt{ab}$.

Put $p(x)=1-\sqrt{(1-x)_+}$. The first bound saves $\delta v_1/(2a)+p(kD_A/a)$, the second $\delta v_1/(2a)+kD_B/(2b)$. Weight by $a/k,b/k$ and use that $p(x)/x$ increases on the unit interval to save beyond the common linear term at least $d=p(D_A)+D_B/2$. Put $\rho=q_0/F_0$, $x_0=\rho F_0/K,\ x_1=\rho/2,\ s=.06$. By PV1, $q=\rho(k-1)/2$. Since $k\ge K=268$ and $F_0=(K-1)/2$, monotonicity gives $x_0=\rho(1-1/K)/2\le q/k=\rho(1-1/k)/2\le x_1<s$ using $q_0=51/4$. When $a/k\le s$ use $d_A=\max(d,p(D_A/s),D_B/(2(1-x_0)))$ and when $b/k\le s$ use $d_B=\max(d,p(D_A/(1-x_0)),D_B/(2s))$ by choosing the stronger comparison.

The linear deduction coefficient on $v_1$ is therefore at least $(b_*-1/b_*)\sqrt{kb/a}/2$. Bound the radical below by $\sqrt{q_0}$ generally and $\sqrt{K(1-s)/s}$ for small A. Subtract one to get J, required positive. Completing squares in PN4 leaves at most $lkH_-^2/(4J)$. Let W denote this divided by k plus the PC13 and PN2 bounds. The total cross trace divided by $\sqrt{kab}$ is at most $C'-b_*d+W/\sqrt{Ks(1-s)}$ in the middle region. At either end substitute the corresponding subscript on d and corresponding J, changing the denominator to $\sqrt{q_0(1-x_1)}$ by $ab/k\ge q(1-q/k)$. This conclusion is conditional on the truncation estimate.
