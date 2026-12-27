# Ordered covers at large rank

## PC1 Signed fourth trace

Take $M=N-I$ with $x$ ordered adjacent pairs and $L=m(m-1)$. Over ordered nonadjacent distinct endpoints write $U$ for the sum of common-neighbor counts, $V$ for the sum of squared signed two-step sums and $I$ for the sum of numbers of unordered adjacent pairs among common neighbors. Adjacent intermediate faces form triangles of opposite signs with the endpoints. Conversely, taking one extension of each sign on an edge gives nonadjacent endpoints $T+k,T-t+ij$ with intermediates $T+i,T+j$. Thus $I$ equals the sum over ordered edges of the product of the two extension counts. Swapping intermediates and swapping endpoints cancel the corresponding factors of two.

For the positive ridge cliques and negative upper-face cliques take their signed vectors times $\sqrt{(s-2)_+}$ as columns of $B,H$, with squared norm $r(s)=s(s-2)_+$. In the squared sum of $M^2$ the diagonal gives $x+U+\sum_s s(s-1)(s-2)$. Each adjacent pair contributes the squared difference of the extension counts, so
$$\operatorname{tr}M^4=x+U+V-2I+\sum_s(r(s)^2+r(s)).$$
Each column Gram has off-diagonal squared sum at most $U$. Indeed, when positive cliques intersect at a face the two rows have $s-1,t-1$ neighbors. Choosing distinct extension points gives at least $(s-2)_+(t-2)_+$ ordered two-step paths, and the path determines both rows. Exchange rows and columns for negative cliques.

## PC2 Two errors

Let $p_i$ be decreasing ridge degrees, $t_i=(p_i-1)_+$, and take positive eigenpairs $\lambda_a,u_a$ of $M$. Define $F=M_+^2-BB^\top$ and
$$R=\sum_{a,i}(\lambda_a-t_i)^2|u_a^\top B_i|^2.$$
Extend the sum to all eigenvectors. Inside the clique the residual vanishes. Outside, only single contacts contribute $p_i-2$, paid by paths through that contact to the other $p_i-1$ clique faces. The endpoints cannot be adjacent. Fix the ordered endpoints and the terminal difference point retained in the four cells of Inv2. If both candidates are present the contact is no longer single. Thus $R\le2(L-x)$.

Since $z_+^2\ge2tz-t^2+\mathbf1_{z>0}(z-t)^2$ for $t\ge0$ and the clique Rayleigh quotient is $t_i$, we get $\operatorname{tr}(M_+^2BB^\top)\ge R+\sum_i(r(p_i)^2+r(p_i))$. Use $-M$ for the negative cliques. Expand the sum of squared errors, apply PC1 and drop the negative-clique error and nonnegative remainder to obtain
$$\|F\|_F^2+2R\le x+3U+V-2I\le x+10(L-x).$$
For the last step pivcover.py checks all sixteen supports of four cells with checkerboard signs from Inv2.

## PC3 Integrating two thresholds

Take $y>x'\ge\sigma>0$. In decreasing pairing the number of indices with $\lambda_a>y,t_a\le x'$ equals the positive part of the difference of the two exceedance counts. The part of the high eigenspace orthogonal to all columns with $t_i>x'$ has at least this dimension. Diagonalize the compression of $F$ there. In a unit direction with value $\mu$, the squared projections onto low columns sum to at least $(y^2-\mu)_+$. Adding $\min(\sigma^2,(\mu-y^2+\sigma^2)_+)$ gives at least $\sigma^2$. On summation extend the low-column terms to the full high eigenspace and use interlacing to replace compressed values in the truncated terms by eigenvalues $\nu$ of $F$.

Integrate over this region with factor two. The left side is $\sigma^2\sum_a(\lambda_a-\max(\sigma,t_a))_+^2$ and the low-column terms on the right total at most $R$. For positive $\nu$ put $e=\nu/\sigma^2$. Slicing the truncated term by height gives
$$\sigma^4\int_0^{\min(1,e)}(\sqrt{1+e-u}-1)^2\,du.$$
For $e\le1$ the integral is at most $e^3/12$. Otherwise it equals $e+3/2-4((e+1)^{3/2}-e^{3/2})/3$. Substitute $v=\sqrt{e+1}-\sqrt e\in(0,0.42)$. Multiplying the difference between $7e^2/80$ and the integral by $3840v^4$ yields the degree-eight polynomial of pivcover.integral. On 42 intervals the program reconstructs the local polynomial from nine distinct values using forward differences and falling factorials. The degree-eight Bernstein coefficient at index $j$ for $x^i$ is $\binom ji/\binom8i$. The minimum coefficient in logs/pivcover.json is $156043983/10^9$. Hence the contribution is at most $7\nu^2/80$, and PC2 gives
$$R+\frac7{80}\|F\|_F^2\le\frac{66}{80}R+\frac7{80}(x+10(L-x))\le\frac{101}{40}L,$$
using $R\le2(L-x)$. Since $L\le m^2$ and $1.59^2>101/40$, this bounds the Euclidean norm of the positive parts of the sorted differences. Take $\sigma=\tau-1$. Cauchy yields, for any positive contraction $Q$ with diagonal $w_i$ in the decreasing eigenbasis of $N$,
$$\operatorname{tr}(QN)\le\sum_i w_i\max(\tau,p_i)+1.59m\|Q\|_F/(\tau-1).$$

## PC4 Truncated projection

Take the first $h=tk\le k$ ridges with degrees at least $\sigma=\max(sk,\text{maximum residual degree})$, $s\ge1$, with $\sigma=sk$ if $t<1$. Write $B$ for their column matrix, $V$ for the normalized columns and $S=VV^\top,T=\min(S,I),Q=(I-T)P(I-T)$. Divide the traces on covered and residual blocks by $k$ to get $a,p$, and the squared crossing norm by $k$ to get $x$. Put $n=a+p,z_0=1-n,u=\min(1/4,z_0/t)$, with $u=0$ for $t=0$. We have $0\le z_0\le t$ by $kz_0=\operatorname{tr}P(2T-T^2)$. Factor $Q=LL^\top$. The column Grams of the two row blocks sum to at most the identity. In the eigenbasis of the first Gram their diagonal entries $a_i,p_i$ satisfy
$$kx=\sum a_ip_i\le\sum a_ip_i/(a_i+p_i)\le kap/n$$
by Cauchy at the last step, skipping zero terms. The residual block has squared trace moment at most $k(p-x)$.

The normalized Gram eigenvalue deviations $\delta$ sum to zero and their squares sum to at most $h^2/\sigma^2$. The positive eigenvalues of $S-2T+T^2$ occur only at positive deviations and equal them. Projection weights there sum to at most $kz_0$. Thus its projection trace is at most $(h/\sigma)\min(\sqrt{kz_0},\sqrt h/2)$. By $BB^\top\succeq\sigma S$ the loss is at least $\sigma k(n+t-1)_+-h\sqrt{ku}$, using also nonnegativity of the loss itself.

## PC5 Charging single contacts

For a residual family of size $vk^2$ raise covered diagonals of $N-BB^\top$ to zero, obtaining $W$. Its trace product with $S$ vanishes. Put $M_0=1+1/(2s\sqrt k)$. Then
$$\operatorname{tr}((P-Q)W)=\langle WT^{1/2},(2I-T)PT^{1/2}\rangle\le2M_0\sqrt{hu}\|WV\|_F.$$
Direct Cauchy gives a multiplier $2\sqrt{kz_0}$. Alternatively use $P-I/2$ to get $\sqrt h$ plus half the trace product of $W$ with $2T-T^2-S$. In the eigenbasis of $S$ the latter coefficients after division by $\sqrt{1+\delta}$ have modulus at most $|\delta|$. Zero eigenvalues contribute nothing. The additional multiplier $h/(2\sigma)$ therefore suffices.

Let $\ell k^3$ count pairs of a residual face and selected clique with exactly one neighbor. There are at most $(2tv-\ell)k^3$ crossing edges. By H6 and the zero covered diagonal, $\|WV\|_F^2\le h(h-1)+\ell k^2/s$. Thus the displayed trace divided by $k^2$ is at most $2M_0t\sqrt{u/k}+c_0\ell$, where $c_0=M_0/(2s\sqrt k)$, using $\sqrt t\le1,\sqrt{t(t^2+\ell/s)}\le t+\ell/(2s)$. The covering deficit $\Delta=\binom h2+|U|-\|B\|_F^2$ is at least the number of far pairs. Near-pair matchings give upper spectral bound $h$ and each far pair has at most four edges. The covered trace is therefore at most $hka+\sqrt{8\Delta k(a-x)}\le hka+\Delta+2k(a-x)$. Use Cauchy across blocks.

## PC6 Ordering the residual spectrum

Suppose at least $Y_0k^2$ faces lie outside the original top $k$ ridges. Take $(1+t)/2\le T'\le s$. For the residual trace divided by $k^2$ minus the principal loss from PC4, use PC3 at $\tau=\sigma$ to bound this difference by
$$s(1-t-a)+b_s v\sqrt{p-x},\quad b_s=1.59/[(s-1/k)\sqrt k].$$
since $p-(n+t-1)_+\le1-t-a$ and $\sigma>sk$ implies $t=1$. Alternatively take $\tau=T'k$, obtaining $T'(1-t-a)+v-Y_0+b_{T'}v\sqrt{p-x}$. For $1-t-a\le0$ this follows from the first bound. Otherwise $h<k$, and weights beyond $k(1-t-a)$ can be paid at rate $sk$ from the loss. The top $j\le k-h$ residual degrees sum to at most the sum of original degrees from $h+1$ to $h+j$, itself at most $(v-Y_0)k^2+hj+\binom j2$. Each old clique contributes at most once per new ridge, and the newly covered union and repetitions are counted separately. Hence among the first $k-h$ residual degrees the total excess above $T'k$ is at most $(v-Y_0)k^2$.

Take the convex mixture $S=(1-z)s+zT',b=(1-z)b_s+zb_{T'}$ and put $H=(1+2M_0)/\sqrt k$. Combining PC4, PC5 and the row trace gives an upper bound for the normalized excess $R=(\operatorname{tr}(PN)-m)/k^2$ of
$$t^2/2+S(1-t)+tH\sqrt u+(t-S)a+2(a-x)/k-(1-z-b\sqrt{p-x})v-zY_0+c_0\ell+2\sqrt{(2tv-\ell)x}.$$

## PC7 Global and local caps

Choose nonnegative $\alpha\le1/2$ with $\alpha(1-\alpha)=x/n$, taking zero for $n=0$. PC4 gives $a\ge n\alpha,\sqrt{p-x}\le1-\alpha$. Provided $c_0\theta\le1,S\ge t+2/k,\theta(1-z-b)\ge2t$, bound the last PC6 term by $(2tv-\ell)/\theta+\theta x$ and discard the nonpositive $\ell$ term and $-2x/k$. Substitute $v=Y_0$ and relax $-bY_0\alpha$ to $-nbY_0\alpha$. Maximization over $\alpha$ gives
$$R\le t^2/2+S(1-t)+tH\sqrt u+(1-tu)J-(1-b-2t/\theta)Y_0,\quad J=(\theta+t-S+2/k-bY_0)_+^2/(4\theta).$$
Before maximization, with $\alpha,u$ fixed, the quadratic coefficient in $t$ is at least $1/2-u\alpha$ (replace a negative bracket by zero). Thus test just the endpoints. The endpoint optimum is $\sqrt u=\min(1/2,H/(2J))$, taking one half for $J=0$. At $k=268,s=1.95,Y_0=1.26$, pivcover.cover uses 64 intervals with $T'$ equal to half of one plus the right endpoint. It uses rational upper bounds and records $100z$. All endpoint values are strictly below $267/536$. For larger $k$ first increase the error terms in PC6 to their starting values, giving the same contradiction with $R>F/k$. Fewer than $1.26k^2$ faces lie outside the first $k$ ridges.

For a local selection threshold in $[e,E]$ and $t<1$ take only $z=0$ in PC6. Retain $v$, drop its negative correction, use upper bounds for $H,b_s$ at $k=268,s=e$ and $\sqrt u\le1/2$. For admissible $\theta$,
$$v<\frac{t^2/2+E(1-t)+tH/2+(\theta+t-e+2/268)^2/(4\theta)-267/536}{1-b_e-2t/\theta}$$
with positive denominator. Take the greater endpoint value since the numerator is convex and the denominator positive affine.
