# Cut compression and continuous recursion

Write $C_i=\binom i2$.

## CA1 The small side

Let $a=|A|$, let $I,e$ count internal and crossing edges, and let $x,v$ be the trace and trace of the square of the principal projection block on $A$. Use $B$ from SC1. Interpolation on the other proper subfamily shows that $a+B-x$ is strictly smaller than the off-diagonal contribution on $A$ plus twice the crossing contribution. Center at $x/a$ and apply Cauchy twice, first to the two blocks and then to the resulting sum. Since $(v-x^2/a)+(x-v)=x(1-x/a)$,
$$(a+B-x)^2<(2I+4e)x(1-x/a).$$
The factor on the left before squaring is nonnegative, so $x=0,a$ are impossible. For $x\le1$, subtracting $4a(k-1)x(1-x/a)$ on the left gives $(a-kx)^2$. For $x\ge1$ the interpolation remainder $\{x\}(1-\{x\})\le x(x-1)$ gives $B-x\ge(k-1)x-x^2$. When $a\le k-1$, AM–GM applied to $a$ and $x(k-1-x)$ gives $e+I/2>a(k-1)$, since $a(k-1-x)\ge(a-x)(k-1)$. Thus $e>a(k-2)-a^2/4$.

## CA2 Two large sides

Suppose both sizes are at least $s\ge k$ and $k\ge10$. Let $x$ be the smaller trace and $h=k-2$. For $x\ge6$ the crossing threshold of SC1 at $y=1$ is at least $x(k-x)-1/4\ge143x(k-x)/144$. Thus $e>(143/144)^2\,3k(k-6)/2>h^2$ (the difference and its derivative are positive from $k=12$ onward).

For $x\le6$, $k<20$, take $p$ equal to the size on the smaller-trace side capped at $\max(2h,17)$, and $l=\min(7,\max\{j:C_j\le p\})$. On $i\le x\le i+1$ with $i<l$, take both types of threshold $Z$ in SC1. Use $V=x-x^2/k$ for the first and $V=x-d^2-(x-d)^2/(k-1)$ for the others, enlarging the range of $d$ to $[x/l,\min(1,x)]$. For $i\ge l$ use $y=1$. The program compcut.py checks $Z\ge0$ and $Z^2\ge[4h^2-(2h-p)_+^2]V$ on each piece. Only $k=10,p=14,15,16,i=4$ require the first inequality of CA1. The actual side size equals $p$ there, and $2I\le p(p-1),4e\le256$ give a contradiction.

## CA3 Large ranks

For $k\ge20$, $x\le6$, cap the smaller-trace side size at $2h$ to get $p$. Set $\alpha=p/h$, $t=1/h\le1/18$, $l=6$. We show that the SC1 threshold divided by $h$ is nonnegative and its square is at least $(4\alpha-\alpha^2)V$. For $x\le1$ the first type is $\alpha+x(1-\alpha/6-3t/2)\ge\alpha+x(1-\alpha/4)$, sufficient by AM–GM. For the other types with $0<x\le1$ put $z=d/x$ in its actual interval $[1/(j+1),1/j]$. The bound is $\alpha+Mx$ with $M=1-\alpha z+t(1-j+C_{j+1}z)$. The condition $M+\alpha z^2\ge1-\alpha/4$ reduces to $\alpha(z-1/2)^2+t(1-j+C_{j+1}z)\ge0$. Check at $\alpha=1$ and both endpoints for $t$. The bound is positive and subtracting the target from its square, with $V$ replaced by $x-z^2x^2$, gives an upward quadratic with nonpositive discriminant.

For $1\le x\le6$ write the bound as $A+\alpha(1-D)$, where $A=x+tE$. In the first case $D=x/6$, $E=C_{i+1}+(1-i-5/2)x$. Otherwise $D=d$, $E=C_{i+1}+(1-i-j)x+C_{j+1}d$. Expand
$$A^2/4+A(1-D)-V=B_0+t[(x/2+1-D)E+Z(t)]+t^2E^2/4.$$
Here $B_0=x^2/12$, $Z=x^2/(1+2t)$ in the first case, and $B_0=(x/2-d)^2$, $Z=(x-d)^2/(1+t)$ otherwise. Drop the last term and substitute $Z(1/18)$ to get an affine lower bound in $t$. At zero the claim is immediate. At the other endpoint check nonnegativity and $A\ge0$ cell by cell. Thus the bound is nonnegative and the squared difference in $\alpha$ has discriminant $4V[4V-4A(1-D)-A^2]\le0$ and leading coefficient $(1-D)^2+V$. The degenerate case is immediate.

## CA4 Computational certificate

The routine compcut.check recovers a bivariate quadratic from six values. It checks all vertices and interior edge minima, then the interior stationary point if the Hessian is invertible. A singular Hessian at an interior minimum gives a null direction reaching the boundary at equal value. Degenerate quadrilaterals handle intervals. All calculations use Fraction. The log logs/compcut.json records the ten ranks and the large-rank branch. Every nontrivial cut therefore satisfies $e>h^2-(2h-s)_+^2/4$ with $s$ the smaller size, using CA1 directly for $s\le k-1$. In particular if both sizes are at least $k-1$, then $e>2(k-1)^2/3$ by CA1 at $s=k-1$ and the bound $k(3k-8)/4$ at $s\ge k$.

## CA5 Continuous layers

For $k\ge10$ and any selection of distinct cuts between successive layers in a single layering as in SC2, each with at least $k-1$ faces on either side, put $g_j=j(k-j)$ and interpolate $G(j)=g_j$ linearly. We prove
$$\sum_i 1/e_i<B_k^*=\mathrm{chain}(k)=\frac3{(k-1)^2}+\sum_{j=1}^{k-2}\frac1{g_jg_{j+1}}.$$
Write $x_i$ for the suffix trace and $\phi_i$ for the squared Frobenius norm of the projection block between layers $i-1$ and $i$. Indeed, DV1 gives $2\sqrt{e_i\phi_i}>\max(k-1,G(x_i))$ on these cuts. Allow all real ratios in SC2. Finiteness follows by fixing the preceding variable at one and all earlier variables at zero. For $\phi>0$ the quadratic coefficient must be negative, since otherwise the nonzero linear term allows unbounded growth. Let $a$ be the subsequent value, $x$ the tail trace and $b$ the present value. Completing the square gives $b=x+\phi+\phi^2/(x-a-\phi)$, equivalently $\phi=(x-a)(b-x)/(b-a)$. At $\phi=0$ we have $b=x\ge a$. The intervals $[a,b]$ thus have disjoint interiors.

Put $W=1/G^2$ on $[1/2,k-1/2]$ and $1/(k-1)^2$ outside. For an interior interval take an upper supporting line $L$ to $G$ at $x$. The integral is at least $(b-a)/(L(a)L(b))\ge4\phi/G(x)^2$, since $(b-x)L(a)+(x-a)L(b)=(b-a)G(x)$. At a crossing of an endpoint assume by symmetry $a\le1/2$. CA4 and DV1 give $(k-1)^2/e<\min(3/2,4\phi)\le\min(3/2,b-a)$. For $b\le1$ integrate directly. For $1\le b\le2$ use $G(t)\le(k-1)t$ to bound the normalized integral below by $5/2-a-1/b\ge b-a$. For larger $b$ integrate only to two. The sum of the reciprocal cut sizes is strictly below chain(k), as the two ends each contribute $3/[2(k-1)^2]$ and the middle unit integrals are those of SH1. For the $D-2$ intermediate cuts at distance $D$, Hölder and AM–GM on adjacent layers give $\mathrm{chain}(k)v^2>(D-2)^3$.
