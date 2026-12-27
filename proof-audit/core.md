# Core reduction and small families

## CQ1 Truncated square cost

Let $\phi(x)=(x-c)_+^2-(x-c-2u)_+^2$ with $u>0$. Diagonalizing a positive contraction in the eigenbasis of symmetric $N$ by discarding off-diagonals preserves positive contraction and decreases square trace. Maximizing each parabola gives $\Phi(N)=\operatorname{tr}\phi(N)$ equal to $4u$ times the maximum of $\operatorname{tr}Q(N-cI)-u\operatorname{tr}Q^2$. Optimizing by two blocks costs at most $2\|C\|_F^2$ extra after multiplication by $4u$ by completing cross squares.

The costs routine in core.py increases face count, then clique cap at fixed count. Cap one is edgeless. With a clique of size $s$ delete it to leave $z=n-s$, cross squares at most $2z$. The two possible spectra are $s,0^{s-1}$ and $2-s,2^{s-1}$. Add the remainder bound and $4z$ to each cost. By FD4's edge bound at cap $s$ use at most $e=\min(D(n,s),\binom s2+2z+D(z,s))$ edges giving total cost at most $2e+n(1-c)^2$. For a positive clique additionally subtract $(s-c-2u)_+^2$ by interlacing, for a negative one subtract $(c+s-2)_+^2$ since $\phi$ also discards the negative half-axis of the full square. Take the smaller bound per branch then maximize with the recursive case omitting $s$-cliques. The program uses $4u=1,\ldots,80$ and $4c=-32,-30,\ldots,8$ with costs scaled by sixteen. For $n\le48$ all intermediate magnitudes stay below $10^8$, within signed 64-bit range.

## CQ2 Graph truncation

Fix a core with $g$ graph and $n$ exterior faces. A rank $k$ projection has exterior trace $f$ and exterior compression square trace $T$. Write graph boundary $H$, $M=H^\top H$ and graph block $M-I$. Each column of cross matrix $C$ restricts a triangle boundary to present edges by PA3. All three vanish under $H$ and one or two edges give squared image two. Thus $\|C\|_F^2+\|HC\|_F^2/2\le3n$. Graph bounds the contribution of $M$ at trace $t=k-f$ by $g+\beta(t)+t$. Raising each eigenvalue by $\delta_i=(\eta-\lambda_i)_+$ with $\eta=(t+1)/2$ preserves this bound. Indeed if weight $z$ lies above threshold the remaining cost is $\eta(t-z)$ and the convex function $\beta(t)+t$ has secant slope from zero to $t$ at least $\eta$. For $t=0$ this is immediate.

In this basis each cross projection row has squared norm bounded by the graph diagonal weight and total $f-T$. Complete squares per row using $v+\delta_i$. The $\delta_i$ part is paid by the spectral increase. For $v\ge2$ use $(v+\delta_i)(1+\lambda_i/2)\ge v+\eta$ to bound graph plus cross by $g+\beta(t)+v(f-T)+3n/(v+\eta)$.

## CQ3 Short intervals

Put $d=\min(n,k)$ so $T\ge f^2/d$. CQ1–2 with $v\ge\max(2,u)$ reduce to
$$
(c+v)f+(u-v)f^2/d+\Phi(N_A)/(4u)-n+3n/(v+\eta)\le\binom k2-\beta(k-f).
$$
On each unit interval the right side is affine. Replace the concave quadratic at left by its midpoint tangent, leaving a convex comparison needing only endpoints. The cover routine proposes parameters numerically but accepts only quarter integers, verifying signs and magnitudes and using Fraction and CQ1 integer costs at endpoints. Bisect unsuccessful intervals for every $1\le n<a_0$. Zero faces follow by Graph. For ranks five through twelve $a_0$ takes $8,11,16,21,27,33,40,49$ respectively, with $28,46,86,134,200,276,375,513$ passing intervals. Only the required short ranges are used.

## CQ4 Two tangents

Assume $k<m$ and put $c=\binom k2,S=m+c$. If $km^2\le S^2$ the second moment suffices. Otherwise $N-I$ is traceless with square trace at most $m(m-1)$. If the $k$-th value is below one, the final $m-k+1$ have total deficit at least their count times this deficit. Cauchy on both groups bounds the $k$-th value below by $1-\sqrt{(k-1)(m-1)/(m-k+1)}$. The trial routine verifies this is at least $-k$. With leading value at least the largest positive clique size $p$ use tangents at $x=\max(p,S/k)$ and $a=(S-x)/(k-1)$. Both are at least $k/2$, so the cube remainder $(z-a)^2(z+2a)$ is nonnegative and the first slope is at least as large as the other slope. Failure forces both prefix moments above $A=x^2+(k-1)a^2,B=x^3+(k-1)a^3$.

The $n=m-k$ tail terms sum to less than $-c$ with squares below $W=m+2E-A$ for $E$ total edges. Thus $W>\max(c^2/n,(j-2)^2)$ where $j$ is maximum negative clique size. Negative magnitudes are at most $\sqrt W$. If $W<c^2$ any negative magnitude $b<c$ requires $b^2+(c-b)^2/(n-1)<W$ (impossible for $n=1$), hence is at most $M=(c+\sqrt{(n-1)(nW-c^2)})/n$. Multiply the corresponding bound by $W$ to control negative cube loss. For $V=B-m-6(E+\tau)$ trial directly tests $V<\sqrt W W$ or $nV-cW<\sqrt{(n-1)(nW-c^2)}W$ by signs then squaring, without approximate cutoffs.

## CQ5 Near and distant moments

Opposite cliques share at most two faces so $p+j\le m+2$. A single clique is immediate. Repeat FP4 edge and triangle filters. Remove positive clique $U$ leaving $y=m-p\ge a_0$ by CQ3 with $e$ internal edges and $\ell$ cross edges. Apart from internal clique positives, three times the positive count is at most $(p-2)e+2\min(e,\lfloor(p-2)\ell/2\rfloor)$ since each cross positive uses one residual and two cross edges and each residual edge allows at most one positive clique extension.

Let $t$ faces be near, grouped by missing point with group cap $q=\min(t,y-a_0)$ since a group together with the clique has a core. Let $z=y-t$ be far faces with internal edges $a$, mixed $d$, same-group $b$ and intergroup $h$. Then $a\le D(z,\max(p,j)),d\le z\min(6,t,2q)$. Bound $b$ by filling groups to $q$ then taking the remaining group's edges. For an equal label pair $w$ near faces and $v$ clique neighbors form a negative clique, so $w+v\le j$ and $\sum wv=\ell$ give $2h\le(j-1)t-\ell$. Enumerate $a,d$ maximizing $b$ and minimizing $h$.

Sum the same-group internal, clique extension, far internal and mixed positive bounds
$$
\lfloor(\min(q,p)-2)_+ b/3\rfloor+\min(b,\lfloor(p-2)\ell/2\rfloor)+\lfloor(p-2)a/3\rfloor+
\min(\lfloor(p-2)d/2\rfloor,\lfloor d/2\rfloor+2a).
$$
since an intergroup ridge has only two near completions, mixed positive triangles use two mixed edges, a mixed-edge ridge permits at most one further near face and a far edge at most two near completions. Negatives number at least
$\max(0,d-2z,2d-6z)+(\ell-t)_++(2h-(j-1)(2t-\ell))_++(L(z,a)-\lfloor(p-2)a/3\rfloor)_+$.
The four disjoint terms count SM3 same-group doubles, double clique contacts, intergroup common-label pairs with common clique neighbors and pure far negatives. The third uses $\sum(2-v)\binom w2\le(j-1)\sum(2-v)w$. Increasing $b$ and decreasing $h$ only relax the bound.

## CQ6 Small families

core.py enumerates $k<m\le19,25,31,38,46,53,62,73$ respectively for $k=5,\ldots,12$. For each $p,j$ let $E$ range from the minimum required by both clique edge counts and tail square tests to the FP4 deletion bound. Recover $e$ from $\ell$ and maximize the CQ5 signed sum in near over near counts, far edges and mixed edges. CQ4 leaves no survivors. Calls entering near number $1845,5918,5877,6566,14602,13139,40850,77406$ respectively. These checks do not assume the ranks being proved. Smaller families follow by trace.
