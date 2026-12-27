# Critical ridge degree

## CI1 Critical two-step count

Under G3, K1–5 and P267 leave ranks six through 267. Suppose maximum ridge degree at most k. Let $M=N-I$ have second through fourth traces x,y,z with face degree square sum $D_2$ and ordered nonedges $n=m(m-1)-x$. On each ordered edge count other cells in the same row and column as r,c with totals P,C. Sign gives $y=P-C$. Common neighbor counts l on ordered nonedges sum to $U=D_2-x-P-C$. The sum V of squared signed two-step counts satisfies $2U+V\le8n$ since for l zero through four the squares are at most 0,1,4,1,0 by checkerboard signs. Intermediate cells occupy at most two columns with at least $l-2$ same-column pairs. Each such pair forces the nonadjacent endpoint to contain its ridge with at most $k-2$ choices outside the pair. Hence $U\le\min(4n,2n+(k-2)C/2)$. Expanding diagonal and adjacent terms $D_2+\sum(r-c)^2$ and substituting $V\le8n-2U,r\le k-2$ gives
$$z\le2x+8n-D_2+kP+2C+\sum(c^2-2rc).$$

## CI2 Small negative cliques

When maximum common-union clique size $h\le k+1$ use $c\le K=k-1$. Write $\Phi=(k-2)x-P,\Psi=\sum c(c-1)$. At each center sort row lengths s decreasingly and let T count cells from row three onward. Column lengths b are at most k. Their contribution satisfies $\sum b(b-1)(b-2)\le kKT$ since at most two cells per column belong to the first two rows. The center contributes $\sum s(K-s)\ge (K-s_3)T$ to $\Phi$. For $s_3\le5K/6$ this suffices. Otherwise center degree d satisfies $d\ge3s_3,\ T\le d-2s_3$. The ratio $(d-2K)^2/(d-2s_3)$ increases in d so evaluate at the minimum. With $u=s_3/K$ use $6(1-u)+3(3u-2)^2/u\ge2\sqrt{252}-30>1$ to obtain
$$\Psi\le6k\Phi+3k\sum(d-2K)^2.$$

## CI3 Quadratic trace

Choose $\delta\in(0,1)$ satisfying $J=4+2/k-((3k+1)/2+1/k)\delta+\delta^2/4=0$. Put
$$B=4k+8-\delta,\ v=B/2+k-5-1/K,\ t=B+2k-7-v,$$
$$a=1+v+2t/k,\ D=8+4v+4t/k,\ E=k+B+v+2t/k.$$
For each k critical.eq checks opposite signs for J at the endpoints and affine bounds $v,t>0,a>3k,E>8k,D<12k+20$. Since $\sum rc\ge(k-2)C-K\Phi$, adding By in CI1 permits coefficient $-v-t$ on C with additional $\Psi+2K\Phi$. For v and t respectively use $C\ge D_2-x-P-4n,\ C\ge2(D_2-x-P-2n)/k$ to obtain $(1+a)x+Dn-aD_2+E(k-2)x+\Psi-(E-2K)\Phi$. Apply CI2 to absorb deficit and variance about twice K, giving
$$(1+a-D+E(k-2)-4Ka)x+Dm(m-1)+4K^2am.$$

On failure the first k values of M average above $b=m/k+(k-3)/2$. Apply Jensen to $f(u)=(u+2)(u+B/2-2)$ then Cauchy for squares to obtain
$$kf(b)^2<z+By+(B^2/4+2B-8)x+m(B-4)^2.$$
The x coefficient combines to J. Let $Q=kf(b)^2-m(B-4)^2-Dm(m-1)-4K^2am$ and $m_0=k(k+1)/2$. The routine critical.eq tests identities of degree at most two at three distinct parameters, including the combined coefficient and $Q(m_0)=2m_0KJ,Q'(m_0)=2KJ$. Put $w=(m-m_0)/k,R=k+1,S=k+B/2-3$. The remainder is $kw^2[(R+S+w)^2+2RS-kD]$, nonnegative by $w\ge-R/2,S>3k$ and the upper bound on D, a contradiction.

## CI4 Large negative cliques

For $h\ge k+2$ Inv2 forces $m<3k^2$ since otherwise the first value exceeds $b\ge m/k$ contradicting the inverse bound. On a negative clique $N\preceq2I$ and a whole-family clique is immediate. Write u for clique projection trace and interpolate the rest at $k-u$. Cross squares are at most $2(m-h)$, projection cross squares at most $u(1-u/k)$. Residual interpolation error at most $u/2$ gives
$$h<2\sqrt{2(m-h)u(1-u/k)}-u(k-3-u/2)\le2(m-h)/(k-3),$$
where for $k\ge6$ one may relax the negative term to $-(k-3)u(1-u/k)$ and complete squares. Put $H=2m/(k-1),B=H+3k$. Use $c\le H-2$ in CI1 and add $Hy+3ky$, using $y\le4n-D_2+x+2P$ for the second term, to obtain
$$z+By\le(2+3k)x+(8+12k)n-(1+3k)D_2+(7k+H)P.$$
For $m\le k^2$ the sum of r over ordered edges within the largest negative clique is at most $2(m-h)$ since each outside face touches at most two clique faces. On substituting $P=(k-2)x-\Phi$ deduct at least
$$L=(7k-H)((k-2)(k+2)(k+1)-2(m-k-2)).$$
and otherwise zero. Insert CI3's Jensen bound and $D_2\ge x^2/m$ and complete squares in x. Failure requires negativity of the expression in critical.poly where A is the combined x coefficient.

## CI5 Critical degree

For fixed required integer rank the CI4 expression in $m/k^2$ has degree at most five with A at most quadratic. Split at $[0,1/2],[1/2,1],[1,3]$ and use no deduction in the last interval. The critical.check routine evaluates each piece at six equally spaced points including endpoints, solving for quintic Bernstein coefficients by rational elimination. The three minimum coefficients in logs/critical.json are respectively $501450789,167875401,1311181473$ divided by 95000. Since basis functions are nonnegative and sum to one, no failure occurs. With CI3 this proves maximum ridge degree at least $k+1$ in the required first-failure range without classifying equality.
