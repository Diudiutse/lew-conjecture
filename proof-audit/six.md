# Covers at the first failure and rank six

## SX1 Keeping the covered diagonal

In PC4 notation take the first at most $k$ ridges of degree strictly above $sk$, $t=h/k$ and $v=n_{\rm out}/k^2$. Use $W=N-BB^*$. UN3 bounds the covered block by $hI$. Repeat the PC5 trace-difference estimate. Centering only requires $\operatorname{tr}(WS)\le0$ since within each ridge clique off-diagonals vanish and diagonals are nonpositive. For each normalized ridge column only its own diagonal terms are additional on its support. Their absolute numerators sum to at most $h-1$, increasing the squared cost by at most $h^3/\sigma$. Thus $\|WV\|_F^2\le k^2[t^2(1+1/s)+\ell/s]$. By $\sqrt{t[t^2(1+1/s)+\ell/s]}\le t\sqrt{1+1/s}+\ell/(2s)$ the $H$ of PC5 becomes $H_0=(1+2M_0\sqrt{1+1/s})/\sqrt k$ without increasing the single-contact coefficient. The first PC6 residual bound needs no residual size floor. Repetition costs at most $W_*=\binom h2/k^2$. Summing gives
$$R\le W_*+s(1-t)+tH_0\sqrt u+(t-s)a-(1-b\sqrt{p-x})v+c_0\ell+2\sqrt{(2tv-\ell)x}.$$
Here $b$ is $b_s$ from PC6 and $R$ the shifted excess divided by $k^2$.

## SX2 Initial certificate

Take $s\ge1+2/k,\theta>2/k,c_0\theta\le1,(1-b)\theta>2t$. Assume $v\ge v_*$. Complete the square as in PC7 without the $2/k$ correction. Write $x=n\beta(1-\beta)$ with $a\ge n\beta,\sqrt{p-x}\le1-\beta$. Use $\theta x+(2tv-\ell)/\theta$ for the crossing term. Substitute the lower limit for $v$, then increase $-bv_*\beta$ to $-nbv_*\beta$. The quadratic maximum is at most $J=(\theta+t-s-bv_*)_+^2/(4\theta)$ and $n\le1-tu$. Thus
$$R\le W_*+s(1-t)+J+t w(H_0-Jw)-(1-b-2t/\theta)v_*,$$
where $w=\min(1/2,H_0/(2J))$, taking one half for zero $J$. The six.initial routine rounds radicals upward to $10^{-10}$. Increasing $b$ before square completion is valid. For $k=6,s=3$ take the residual caps 120, 115, 110, 105, 99, 93, 88 each increased by one and divided by 36 as hypothetical floors. In increasing order of $h$ take $100\theta=34,388,412,430,473,523,528$. Each bound is strictly below $5/12$.

## SX3 Principal compression

At general first rank $k$ take $h\le k$ cliques in order of arrival with floors $f_1\ge\cdots\ge f_h>0$ and remainder $n>0$. Choose $f_i$ faces per clique and orient for constant-vector compression. The compression is diagonal $f$ plus zero-diagonal $J$. A later face has at most two earlier contacts per clique, with cancellation for two, giving $|J_{ij}|\le\sqrt{f_j/f_i}\le1$ when $i<j$. For the positive-part compression spectrum $\gamma$ the second and third powers sum to at most
$$H_2=\sum f_i^2+h(h-1),\quad H_3=\sum f_i^3+3(h-1)\sum f_i+6\binom h3+h(h-1-f_h)_+^3.$$
by expansion and row sums to restore the negative spectrum. Both bounds vanish for no cliques. The top $h$ positive-part values $\theta$ of the old principal block dominate $\gamma$. Subtract padded $\theta$ from the new first $k$ values, obtaining nonnegative $\eta$ of sum strictly greater than $n+\binom k2-\binom h2$. Power increments are nondecreasing in the base, so use $\gamma$ in place of $\theta$. Sorted prefixes of $\eta+\gamma$ dominate those of $f$ by diagonal projection and the total exceeds $\tau=\sum f_i+n+\binom k2-\binom h2$. Keep leading $f$ terms above the remaining mean, then distribute the tail equally. By prefix concavity this vector is weakly majorized and has strictly smaller power sums $M_j$ (increase the total slightly before comparison). Full equalization is also allowed.

## SX4 Positive and negative tails

UN3 bounds old eigenvalue $h+1$ by $h$. After removing $h$ outer products each row in $t$ ridges has diagonal $1-t$ and at most $2(h-t)$ remaining neighbors. Thus old negative magnitudes are bounded by $c=2(h-1)_+$. Discard at most $k-h$ further old positive terms and put $B_j=M_j-H_j-(k-h)h^j$. The new head minus old head power increment strictly exceeds $B_j$. Interlace the remaining positive and negative tails separately, padding missing terms with zeros. New magnitudes are no smaller. For full trace increments $I_j$ we have $w=I_2-B_2>0$. A negative square increment $u$ costs at most $(u+c^2)^{3/2}-c^3$ in cubes by monotonicity in the old magnitude. This function is convex and vanishes at zero, so $B_3-I_3+c^3<(w+c^2)^{3/2}$. For $r\le U$ new magnitude $x\le U$, old magnitude $y\le c$, and the loss ratio $x+y^2/(x+y)$ has nonnegative partial derivatives. Thus also $AI_3+BI_2>AB_3+BB_2$ with $A=U+c,B=UA+c^2$.

## SX5 Deducting cliques and the last batch

Add a clique of $p$ faces after $h$ cliques. At most $u$ old cliques contain extensions of the new ridge. JM2 works in every rank. Old neighbors plus the signed triangle count with two old faces contribute at most $h^2$ per new face. A clique with an extension permits at most $2p$ crossing edges, otherwise at most $\max(p,\min(4,2p))$. A positive triangle with two new faces requires an old extension. The take routine therefore deducts $p^2+4pu+2(h-u)\max(p,\min(4,2p))$ for squares and $p^3+6ph^2+6u\binom p2$ for cubes. The old $c$ stays fixed. For any last batch of $m$ faces and $e$ edges the increments are at most $(1+4h)m+2e,(1+6h^2)m+6(e+G)$ with $G$ from JM3 or zero for no edges. The reject routine uses the right endpoint for linear edge terms, interval bounds for triangles and refines to singletons if needed. Put $S=3600$. For residual rank $d$ in price, $d^2$ divides $S$. The square budget $x$ is a multiple of $S/d$. The take routine subtracts multiples of $S$ only. Thus in reject, $w+Sc^2$ is a multiple of $S/d$. After cubing and dividing by $S$ the coefficient $S^2/d^3$ is integral, ensuring exact division.

## SX6 Six-clique cover

Use SX2 caps in six.cover. For $h=6$, H8 places the sixth degree between 19 and 71. Take that degree for both $d,H$. Otherwise set $d=19,H=18$. Clique $i$ has at least $d-i+1$ faces. For remainders above targets 120, 115, 108, 87, 55, 26, 6 enumerate maximum residual degree $p\le\min(n,H)$ and test the fully equalized nonlinear SX4 bound directly and after one deduction. Use $u=\min(h,H-p)$. A direct pass covers all smaller $p$. With six large ridges and $n\le6$ an isolated ridge has degree at most $6+10$ by LT5. Otherwise the near graph has at most three components and DO1 implies $r\le13$, also impossible in this range.

The search requires at least 44 faces after six cliques. After $h$ there must be at least $50-h$, and if $h<6$, $p\le n-49+h$. Use the lesser of $p$ and the preceding floor as the new floor. Update the unselected full degree cap to $\min(H,h+p)$. Retain both earlier deductions and fresh compression at each step. After six cliques allow one additional deduction for testing only. The 0 0 line of logs/six.json exhausts the cases. DO1 gives $r\le53$. For early full coverage DO1 gives $r\le10$ directly.

## SX7 First losses and a forest

In dimension at least $R$ use DO1 to choose the earliest $l=R-2h+2$ first-loss singleton faces. At $h=0$ start with one face and take another $l=R+1$. Put $v=n-l$. Group first-loss faces $X$ by $D_X=X+x_X$, forming negative cliques. If earlier $X$ neighbors later $Y$, the difference $X-Y$ consists only of $x_Y$. Across groups $Y$ lacks $x_X$. If $Y$ has two earlier neighbors $X,Z$ in this order outside its group, $X$ contains $x_Z$ while $Y$ does not, contradicting that the only difference is $x_Y$. Hence crossing edges form a forest. Restoring the signed column outer products of each group can only increase top prefixes. The old block is unchanged and the loss block becomes twice identity plus forest adjacency. The square increment is at most $v^2+6l-2+2lv+4hn$ and must still strictly exceed $B_2$. Intermediate deductions of earlier tests left the loss block untouched, so this applies there too.

## SX8 Two orders of addition

Either use SX5 for the whole batch or add the $v$ faces before the successive loss faces. DO2 bounds total exceptions by $d=2(v+h-1)$. With no ridges the initial face is never exceptional, so still subtract two. For ordinary and exceptional counts $b,e$ per face the edge count plus signed triangle sum is at most $b-\binom b2+2e+(D-1)e/2$ with $D=\min(v+2h,d,p+h-1)$. Each exception pairs positively with at most one ordinary neighbor. The same ridge occurs at most once per old clique and at most $D-1$ other exceptional positive extensions occur (zero contribution if $e=0$). For total ordinary count $z$, Cauchy bounds the later combined increment by
$$B(l+2d)+A[l+3(D+3)d]+(9A+2B)z-3Az^2/l.$$
The last two terms total at most $l(9A+2B)^2/(12A)$.

## K6 All ranges

FT6 excludes $r\le15$ and SX6 gives cap 53. Starting at 16, six.search takes successive right endpoints 17, 21, 30, 36, 44, 48, 51, 53. At each step $n\ge R-2h+2$ with at least $R-2h$ left after deduction. CI5 gives first degree at least seven. The price routine uses SX3 equal tails with denominators dividing 3600. The test routine uses SX7 and SX8, recursing over JM3 intervals and multiplying by $12A$ to clear denominators. A seventh clique permits only deduction, never a seven-clique compression at rank six. The depth counts for all eight ranges in logs/six.json agree with the original table, including 718, 3250, 9831, 17922, 6595, 421, 0 for 16–17. This proves the rank-six bound.
