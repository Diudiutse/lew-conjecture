# Joint exchange and projection bounds

Use the G3 extremal family and the shifted matrix $N$. Here $k\ge6$. Write $NV=V\Lambda$ for its top $k$ orthonormal eigenvectors and $P=VV^*$. Select the first at most $k$ ridges of degree exceeding $sk$, $s>1$. Write $h=tk$ for their number, $y$ for the number of uncovered faces and $\sigma$ for the trace of $P$ on covered faces.

## JE1 Deleting one face

Let $w=V_X$, $\alpha=ww^*$ and $E=w\Lambda w^*$. If $\alpha=1$ the coordinate vector lies in the top space, contradicting G3 since its Rayleigh quotient is one. After deleting the row the Gram matrix is $I-w^*w$ and the quadratic form is $\Lambda-\Lambda w^*w-w^*w\Lambda+w^*w$. Multiply on the left by the inverse $I+w^*w/(1-\alpha)$ and take the trace. This subtracts $(E-\alpha)/(1-\alpha)$ from the old trace. The proper-subfamily allowance is smaller by one, hence $E>1$. Put $\mu=E/\alpha$. The off-diagonal squared norm of the projection column is $\alpha-\alpha^2$. By Cauchy the neighbor count is at least $\alpha(\mu-1)^2/(1-\alpha)>\mu-1$.

## JE2 Exchanging a vertex

Fix $x\notin X$ and orient all faces in $D=X+x$ as in its boundary. For an eigenvector $v$ let $\beta$ sum the coordinates on the $b$ existing neighbors containing $x$, and let $L$ be the signed coordinate sum over the other neighbors. Write $L'$ for the part where adjoining $x$ to the shared ridge gives an existing face. Then $\beta=L-(\lambda-1)v_X$. For every candidate in $D$ other than $X$, let $w_i$ be its signed sum over outside faces containing $x$. The sum of the $w_i$ is zero by the boundary-square identity, since $X$ has no such neighbors. The equations on existing candidates give
$$\sum_{\rm existing}w_i=(\lambda+b-2)\beta+bv_X+L',$$
as outside faces lacking $x$ connect along the same ridge with opposite sign. A new face replacing $X$ retains the negative signs to existing candidates. Each replacement loses $L$ at old neighbors lacking $x$, with a further loss $L-L'$ summed over replacements along matching ridges. Summing the row changes applied to $v$ gives
$$(\lambda-2)(\lambda+b-1)v_X-(\lambda+r)L.$$
By extremality every change has nonpositive trace against the old projection. Row and column changes contribute equally. Put $\nu=w\Lambda^2w^*/\alpha$. If the $d$ neighbors without $x$ have total projection diagonal $S$, Cauchy gives
$$\sqrt{dS}\ge\frac{\sqrt\alpha(\nu+(b-3)\mu-2(b-1))}{\sqrt{\nu+2r\mu+r^2}}.$$
For $1\le b\le r+1$ the right side is positive and increasing in $\nu$, since the derivative has sign $\nu+(4r+3-b)\mu+2r^2+2(b-1)>0$. Substituting $\nu\ge\mu^2$ and $\alpha>1/\mu$ yields a strict lower bound $(\mu-2)(\mu+b-1)/(\sqrt\mu(\mu+r))$. In particular $d\ge1$.

## JE3 Weighted counting

Follow the connected order of DO1, prioritizing available ridge groups. Let $\ell$ count noninitial single faces $X$ causing a first loss of some $x$. An old neighbor contains $x$. The first representative has size $r$ or $r+1$, and later ridge groups lose at most two each. Thus $\ell\ge r-2h+2$ for $h>0$, and $\ell=r+1$ otherwise. Count all neighbors in $d$ without imposing an order. Only later faces can contribute. A ridge group is added after first contact before the next single face, hence contributes to only one $X$, at most twice. After a residual face $Y$ first contributes to $X$, the next lost vertex it can contribute to must be the unique vertex in $X-Y$. If $Y$ itself causes a first loss, that vertex must be reserved for $Y$. The initial group contributes nothing. Thus
$$\ell\le y,\qquad \ell\le\sum d\le D=2(y+h-1)-\ell.$$
Weight by projection diagonals. A covered face occurs at most once, other faces at most twice and first-loss faces at most once. For $u=\sum1/\mu$ this gives $u\le k-\sigma$, $\sum S\le2k-\sigma-u$ and $\sum\sqrt{dS}\le\sqrt{D(2k-\sigma-u)}$.

## JE4 Two projection estimates

Take $k-1\le g\le\lambda_k\le H$ allowing infinite $H$. Put
$$m_0=\lfloor sk\rfloor+1,\quad n=m_0-h+1,\quad L=y+(h-1)^2+(h-1)m_0,\quad A=\sqrt{h/n},\quad B=\sqrt{y+3h+h^2}+(h/n)\sqrt L,$$
with $L=0$ for $h=0$. Let $Z$ contain the selected signed ridge columns of degrees $m_i$ and $G=Z^*Z$. In SV4's column bound each uncovered row adds at most one since two contacts cancel. Thus $\|(N-ZZ^*)Z_i\|^2\le L_i=y+(h-1)^2+(h-1)m_i$. The off-diagonal entries of $G$ have modulus at most one, hence $G\succeq\operatorname{diag}(m_i-h+1)\succeq(n/m_0)\operatorname{diag}(m_i)$. For $Q=ZG^{-1/2}$ the residual squared norm is at most $(m_0/n)\sum L_i/m_i\le hL/n$. Diagonalize $G$ and project $NQ-QG$ to the low space. For $H<n$ each column norm bounds the low projection norm times $n-H$. Since $Q$ is supported on covered faces,
$$\sigma\ge T=\max(0,h-hL/[n(n-H)^2])\quad(H<n),\qquad T=0\quad(H\ge n).$$

Let $c$ be the boundary sign vector on all $q\ge2$ existing faces in $D$ and $f=(N+(q-2)I)c$. Inside $D$, $f=0$. Outside, contacts require a shared ridge and double contacts cancel. Only selected ridges inside $D$ can have nonzero entries of $b=Z^*c$, of modulus at most one. On outside faces containing such a ridge $Zb=f$. A selected ridge outside $D$ whose extension touches the clique has at least $r-1$ vertices in $D$, leaving at most three completions. Inside $D$ the absolute sum of $Zb$ is at most $h$, so $\|f-Zb\|^2\le y+3h+h^2$. Solve $(G+(q-2)I)\gamma=b$. The row of maximum modulus gives $\|\gamma\|_\infty\le1/n$, then each row gives $|\gamma_i|\le m_0/(nm_i)$. For $z=Z\gamma$ we have $\|z\|^2\le\gamma^*b\le h/n$ and $\|(N-ZZ^*)z\|\le h\sqrt L/n$. Projecting $(N+(q-2)I)(c-z)=f-Zb-(N-ZZ^*)z$ gives
$$\|Pc\|\le A+B/(g+q-2).$$
For $h=0$ simply use $z=0$.

## JE5 Continuous comparisons

Put $a=1/\mu$. In JE2, $\mu+b-1>2\mu-2-d$ and the coefficient of $d$ is at most $1/(2\sqrt r)$. Also $(N-2I)e_X$ projects to a vector of length at least $\sqrt\alpha(\mu-2)$ and decomposes into the negative clique sign vector with a global sign and the signed exceptional neighbors. In JE4, $1/(g+q-2)-1/(g+\mu-2)\le d/[g(2g-2)]$. Thus define
$$f_1(a)=\frac{2(1-2a)(1-a)}{\sqrt a(1+ra)},\qquad f_2(a)=\frac{1-2a}{\sqrt a}-A-\frac{Ba}{1+(g-2)a}.$$
For each first loss with $q=b+1$ these estimates give $f_1(a)<\sqrt{dS}+d/(2\sqrt r)$ and $f_2(a)<\sqrt{dS}+Bd/[g(2g-2)]$, using Cauchy on the $d$ exceptional projections. The first function is a product of positive decreasing convex functions and $-a/(1+(g-2)a)$ in the second is also decreasing and convex. For $\ell>0$, Jensen and JE3 with $a=u/\ell$ give
$$\ell f_1(a)<\sqrt{D(2k-T-u)}+D/(2\sqrt r),\qquad
\ell f_2(a)<\sqrt{D(2k-T-u)}+BD/[g(2g-2)].$$
Fix relaxed $y,T$ and multiply both sides by $\sqrt u$. The left sides do not increase, and the right sides do not decrease since $u\le k-T$. Use $u=\min(k-T,\ell/g)$. As $\ell$ increases, $u$ does not decrease while $a=u/\ell,D$ do not increase. On the left use $r\le\ell+c_0$, where here $c_0=2h-2$ if $h>0$ and $c_0=-1$ otherwise, by JE3. Then $\ell/(1+(\ell+c_0)a)$ does not decrease since $1+c_0a>0$. Use the lower limit for $r$ on the right, applying the second test only when its left side starts nonnegative. It suffices to check minimum $\ell$.

## JE6 Residual certificate

The cover routine of jex.py uses SX2 and searches afresh for $\theta=i/4$ and $v$. Floating point only suggests inputs, which Fraction rechecks. Integer square roots enclose radicals to $10^{-12}$. For uniform $k\ge K$ increase $H,b$ to their bounds at $K$ before square completion, likewise $c_0$, and decrease the target to its value at $K$. The duplication cost is $t^2/2$. Before maximizing, fix $\beta,w$. The dependence on $t$ is convex since the rest is affine, so test both ends. For fixed rank also subtract $t/(2k)$.

## JE7 Finite ranges

The finite routine takes $r$ one above the tabulated bound, rounds the residual cap $y$ down and stops when $D<\ell$ or $y<\ell$. Otherwise test the entire interval first, then $[k-1,n]$ and $[n,\infty)$, bisecting the former. Round $T$ down, $A,B$ and right-hand radicals up. Divide positive terms on the left by upper roots and the $D$ term by a lower root. Either reversed weak inequality excludes. The first 69 lines of logs/jex.json terminate. For ranks 6–21 the successive dimension caps are 57, 65, 75, 84, 93, 104, 113, 118, 125, 129, 134, 138, 142, 144, 146, 149. For ranks 22–24, 25–30, 31–39, 40–49, 50–59, 60–74 the strict ratio bounds are 8, 7, 6, 5.5, 5, 4.75.

## JE8 Infinite ranges

Put $\epsilon=1/K$, $t=h/k\in[a,\tau]$, $y\le vk^2$, $g=kG$ and $H=kH_0$. Since $h\le k$, $(h-1)m_0\le hsk$. Thus $n/k\ge s-\tau$, $L/k^2\le L_0=v+\tau(s+\tau)$, $A\le A_0=\sqrt{\tau/(s-\tau)}$ and
$$B/k\le B_0=\sqrt{v+\tau^2+3\tau\epsilon}+\tau\sqrt{L_0}/(s-\tau).$$
For $H_0<s-\tau$ take $T/k\ge T_0=a\max(0,1-\epsilon L_0/[(s-\tau)(s-\tau-H_0)^2])$, otherwise take zero. Termwise $f_2(1/g)\ge\sqrt{k}w$, with
$$w=(G-2\epsilon)/\sqrt G-(A_0+B_0/(2G-2\epsilon))/\sqrt K.$$
Drop $u$ in JE3 and use $D\le2k^2(v+\tau\epsilon)$. Divide the summed inequality by $k^{3/2}$ and rearrange using $w>0$. Adding $2\tau$ yields
$$r/k\le 2\tau+\frac{\sqrt{2(v+\tau\epsilon)(2-T_0)}+B_0(v+\tau\epsilon)/[G(G-\epsilon)\sqrt K]}{w}.$$
For $\ell=0$ this holds directly. The onward routine checks $96\cdot88$ closed cells per group with $T_0=0$ for the unbounded final cell. The last six log lines give upper ratios 4.54298, 4.26336, 3.97107, 3.82488, 3.67146 and 3.58756 starting at $K=75,100,150,200,300,400$, respectively. Only ranks through 267 are needed.
