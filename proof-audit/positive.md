# Positive clique coverage

## PC8 Lower bound on the cross trace

Let A omit the cut vertex and B contain it. Both blocks are nonempty proper families and thus satisfy all required integer prefix bounds. Each compressed projection has trace at most its block size, so no larger rank is needed. Interpolate by Ky Fan at projection traces $a,b$. Each interpolation error for $\binom x2$ is at most $1/8$, hence the one-way cross trace satisfies $2T>ab-1/4$. PV10 gives $a+b=k,\ a,b>q\ge51/4$. Concavity yields $ab/k\ge u=(51/4)(1-51/(4K))$ with $K=268$. Thus
$$T/\sqrt{kab}>(1-1/(4Ku))\sqrt u/2\ge907200185327411/520710000000000=C.$$
The final comparison is in pivcover.py.

## PC9 Degree in position $k+1$

Set $E_H=15137567/6700000$. With $j=17$ direct arithmetic gives $E_H>2+2/(j-1)+(2j+2)/K$. Suppose $k+1$ ridges exceed $E_H k$. Connect ridges differing by one point, writing degrees $d_i$. Remove from each clique its $l_i\le d_i$ faces containing another selected ridge, leaving $p_i>E_H k-l_i>k$. Switch signs according to ridge incidence and compress to normalized constants per group. Diagonals are $p_i$. Distance-two groups require adding an element of the opposing difference on each side, giving at most four pairs. Thus entries at distance at least two have absolute row sum at most four. At distance one only equal additions contribute, with magnitude at most one.

First group edges by fixed intersection with at least $j$ selected ridges containing it. Orient by intersection, individual difference and completion, changing only group-wide signs. Adding identity gives the Gram matrix of normalized completion indicators. Edge groups are disjoint, giving total lower bound $-kI/(j-1)$. Next group remaining edges by fixed union containing at least $j$ selected ridges and let $b_i$ count removed incident edges. Loss is at most diagonal $b_i$. Each vertex meets at most $k/(j-1)$ large unions, each giving at most one nonprivate face. Other nonprivate faces use distinct neighbors outside $b_i$. Hence $l_i+b_i\le d_i+k/(j-1)$.

For a remaining edge $iu$ original common neighbors contain the intersection or lie inside the union. Thus $d_i+d_u\le k+1+2(j-2)$. The unsigned remaining adjacency plus original degree diagonal applied to $\max(1,d_i)$ is coordinatewise at most $(k+2j-3)\max(1,d_i)$. This bounds the absolute quadratic loss including original degree diagonal. Combining gives compression minimum above $E_H k-4-2k/(j-1)-(k+2j-3)>k$, contradicting the extremal spectral bound.

## PC10 Threshold choice

Order by decreasing degree with fixed ties. If at most $j=\lfloor2k/5\rfloor$ exceed $1.77k$ take them with threshold 1.77. Otherwise if at least $j$ exceed $2.11k$ take the first $k$ of them, or all if fewer. When fewer, use 2.11, otherwise use the smaller of the kth degree divided by k and $E_H$. In remaining cases take the first j with threshold jth degree divided by k. By PC9 selected degrees are at least threshold times k and others at most that amount. Let counts omitting and containing the cut vertex be $rk,wk$ respectively with $t=r+w$. As $0.39<j/k\le0.4$, use lower endpoint 2.11 when the sum of rectangle lower ends exceeds 0.4 and 1.77 otherwise. At upper-end sum at least one use $E_H$, else at least 0.39 use 2.11 and otherwise 1.77. Subdivide closed intervals as needed, writing endpoints $e,E$. PC7 bounds unhit count divided by $k^2$ by $Y_0+E(1-t)$ since each discarded top-k ridge costs at most $Ek$. Minimize with the local bound and denote by $\zeta$.

## PC11 A single column

Let $Z$ collect the transposed selected boundary rows, with degrees $s_i=ku_i$. Put $W=N-ZZ^\top$ and let $h$ be the lesser of one and the rectangle upper-end sum. Inside clique i only nonpositive diagonal remains in W with absolute sum at most $tk$. An exterior face meets at most two clique faces. If both contacts remain their signed sum cancels because the three faces sharing the same union form a negative triangle. On another clique exterior output can arise only from adjacent pairs exclusive on both sides, since other edges were deleted. By PC9 at most $\max(s_i,4)=s_i$ occur. Thus
$$\|WZ_i\|^2/k^2\le h^2+tu_i+\min(\zeta,Y_0+E(1-t))\le A^2u_i/e,\quad A^2=h^2+\min(he+\zeta,Y_0+E).$$
For the last step multiply by $e/u_i$ and use $e\le E$.

## PC12 Two column classes

Let $Q=I-P,\ g=e-1,\ b_i=(Z^\top Z-\operatorname{diag}s)_{:i}$ and $R_*=\max_i\|QZb_i\|/k$, zero for an empty selection. Inverting $(s_i-N)QZ_i=-Q(WZ_i+Zb_i)$ on Q gives
$$\|QZ_i\|\le (A\sqrt{u_i/e}+R_*)/(u_i-1).$$
The right side decreases with $u_i$. Entries of $b_i$ have magnitude at most one. Summing using $u_i=e$ gives $R_*\le h(A+R_*)/g$. Alternatively apply Gram row bound $(6+h)k$ for columns with $u_i\le6$ and bound remaining columns individually by $L(x)=(A\sqrt{6/e}+x)/5$ with $x=R_*$. Squared norms are subadditive under horizontal concatenation so $R_*\le T(R_*)=\sqrt{h(6+h+hL(R_*)^2)}$. The rectangle test $T(5)<5$ gives $R_*<5$ by decreasing ratio. For $g>h$ also minimize with $hA/(g-h)$.

Any bound R may be reduced to the smaller of itself and $T(R)$. With $zk$ high columns use the corresponding Euclidean norm of $b_i$ for low columns and sum directly over high ones to obtain $\sqrt{(h-z)(6+h)}+zL(R)$. Its maximum for $4hL^2\le6+h$ is $\sqrt{h(6+h)}$ and otherwise $hL+(6+h)/(4L)$. Both $T(R)$ and this maximum are nondecreasing in $R\ge0$, the latter because it is a maximum over $0\le z\le h$ of nondecreasing functions. Thus if $R\ge R_*$, the minimum $x$ of these two bounds and $R$ still bounds $R_*$. The same reasoning permits upward rounding of the square roots in $A$, $L$ and the two bounds, since the maximum is nondecreasing in $L$ even across the branch threshold. Let $x$ now denote the minimum computed with these upward bounds. In each of the six rounds in cut267.py the next bound is $(\lfloor10^{12}x\rfloor+1)/10^{12}\ge x$. Induction therefore preserves the upper bound in every round.

## PC13 Overlap integral

A selected positive clique crossing the cut comes only from a ridge omitting the cut vertex. Each has a unique center in B with mutually orthogonal signed coordinate vectors $v_i$. Write $R_i=(s_i-N)^{-1}$ on Q and zero on P. Then
$$v_i^\top P(Z_i-v_i)=1-v_i^\top Pv_i+v_i^\top R_i(WZ_i+Zb_i).$$
Since $v_i^\top WZ_i\le0$ subtract $I/(2(s_i-k))$ from $R_i$ for the W term, giving upper bound $A/(2g)$. Treat the overlap terms jointly. Let V collect centers, B the corresponding $b_i$ columns, and $D_\tau=\operatorname{diag}(\exp(-s_i\tau))$ restricted to crossing cliques. Their sum is
$$\int_0^\infty\operatorname{tr}(D_\tau V^\top\exp(\tau N)QZ B)\,d\tau.$$
The product through QZ has Frobenius norm at most $\exp(-gk\tau)\sqrt{hk}(A+R)/g$ and B has Frobenius norm at most $k\sqrt{hr}$. Pairing directly and integrating bounds the positive one-way trace divided by k by
$$(1+A/(2g))r+h(A+R)\sqrt r/(g^2\sqrt k).$$
This needs no further rank saving on B or QZ and no assumption $g>h$.
