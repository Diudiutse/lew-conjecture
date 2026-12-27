# Three separated ridges

## SR1 Main-block increments

Pad the principal block $A$ and full matrix $W$ with zeros. Suppose the first two principal values are bounded above by $a,b$ and the minimum is at least $-c$. Let $L>a$ with the leading full eigenvalue at most $L$. If the positive first two sum exceeds $L$ both values are positive. Write $s=L-a,D=(s-a)_+$. Fixing principal first value $\alpha$, the full leading power sum strictly exceeds the one at total $L$ and first value $\max(\alpha,L/2)$. Subtracting $\alpha^j+b^j$ gives a nonincreasing function, so substitution of $a$ gives strict gain over
$$G_2=s^2-D^2/2-b^2,\qquad G_3=s^3-3LD^2/4-b^3.$$
Match positive principal tail values from the front and negative values from the back by interlacing. Absolute values cannot decrease. For total moment increments $I_j$ we have $w=I_2-G_2>0$. The tail cube loss is at most that of assigning all new squares to one negative term of modulus $c$ because $(u+r)^{3/2}-u^{3/2}$ increases in $u$ and is convex from zero in $r$. Necessarily
$$G_3-I_3+c^3<(w+c^2)^{3/2}.$$

## SR2 Three ridges without a core

Assume three ridges have no common core. Set $\nu=0$ for at least two near pairs, otherwise one. Let $H$ denote the covered block after subtracting three rows, and $Y$ the remaining $y$ faces. UN3 and RU1 bound the top by $2+\nu$. Multiple-coverage rows have absolute sum at most three. A singly covered row keeps at most one neighbor per near clique and two per far clique, giving lower bound $-3-\nu$.

For residual face $X$ write each contacted ridge $X-D_i+a_i$ with $D_i$ a two-set. Neighbors are $X-t+a_i$ for $t\in D_i$. Positive triangles require equal deletions and different external points. A near pair with distinct external points has identical $D_i$. Thus with a connected near graph and all three cliques contacted the three points cannot be distinct. Some near pair has the same external point or the $D_i$ propagate and give a common core. Its two-sets meet once, leaving at most five neighbors. If two external points occur, one occurs only once, giving at most two positive triangles. For $\nu=1$ there are at most six neighbors, with at most two positives per near pair and one per far pair, thus at most four. The cross column $C$ has square norm at most $5+\nu$ and $1+3C^\top C+3C^\top HC\le28+15\nu$ by the nonpositive diagonal.

In $Y$ choose a largest positive clique $V$ of size $p$ leaving $Z$ of size $z$. The augmented principal block $W_0$ has top at most $p+3$ by UN3. Subtracting the fourth row bounds the second by four and the minimum below by minus six. For $\nu=0,p\ge5$ a fourth ridge adjacent to an old one makes the four connected and bounds the second by three. Still assuming $\nu=0,p\ge5$, if the fourth ridge is far from all three old ridges, each old clique meets at most two new faces with at most two contacts each. The cross square sum is at most twelve, and $(p+11/4-2)(11/4)\ge12$ gives improved top bound $p+11/4$. Remaining columns gain at most two neighbors, with cancellation for two, so new within-clique terms and column squares together cost at most six. Mixed positive triangles with old cliques number at most four for $\nu=0$ or five for $\nu=1$, since otherwise all three two-sets would equal the new one and force a common core. The augmented caps are $7+\nu,58+21\nu$.

## SR3 Mixed pairs

For $n$ faces in $Y$ or $Z$ write $e$ for edges and $r$ for nonedges. An edge ridge has at most three old covered extensions. With three, the selected ridges replace one element of this ridge by distinct new points. Near pairs force the same removed element, impossible for $\nu=0$. For $\nu=1$ fix a far pair. Their common adjacent ridges consist of their intersection and one point from each difference, at most four choices. Thus total old extensions are at most $K=2e+\nu\min(e,4\binom p2)$.

For the triangle lower bound $l$ take zero, the complete count minus $(n-2)r$ and the bound summing endpoint degrees minus $n$ over edges then applying the degree-square inequality. For positive upper bound $h$ use the complete count, nonedge inclusion-exclusion adding $\binom r2$ and at most $\min(n,p)-2$ positive extensions per edge. When $n>p$ each positive triangle has at least $n-p$ faces off its ridge, each missing at least one adjacency to it. Each endpoint of a nonedge belongs to at most $(n-2)(p-2)/2$ positive triangles, hence $h\le r(n-2)(p-2)/(n-p)$. In $Y$ use signed upper bound $2h-\max(l,h)+K$. In $Z$ with $t$ internal positive triangles the extensions into $V$ number at most $e$ and together with $3t$ at most $(p-2)e$, giving
$$\max_{0\le t\le h}\left(2t-\max(l,t)+\min(K+e,(p+\nu)e-3t)\right).$$
The slope before the final minimum switches is one or two and afterwards negative. Thus sep3.py tests adjacent integers at the switch clipped to the range.

## SR4 Two terms without a core

Put $L=y+15/2+\nu$. UN3 bounds the top below this. Insert the two pairs of caps $u,v$ from SR2 in $I_2\le n(1+2u)+2e,I_3\le nv+6(e+G)$ with $G$ from SR3 by expanding according to one, two or three remaining faces. For edgeless $Y$ the upper bound $2a^2+(11+2\nu)y-L^2/2$ for square slack has negative global maximum. Otherwise failure forces the leading value above $L/2$. Eliminate $H$ and use Inv2 and cross square sum at most $6y$ to obtain
$$L< p+\sqrt{p^2+4p+8z-4}+24.$$
Thus for $z-16.5$ positive, squaring gives $(z-20.5)^2<p^2+4p+144<(p+13)^2$ and in every case $z\le p+33$.

For $z<80$ run $p=\max(2,z-33),\ldots,z+6$ first on the augmented block and return to the original if needed. For $p\ge z+6$ the augmented $D=0$, $s=L-a$ is unchanged, $K$ saturates and $3t\le(z-2)e$ ensures the second mixed constraint is slack. Hence the endpoint covers the infinite tail. Each class in logs/sep3.json has 2570 cases of which 25 and 20 respectively return to the original block. For $z\ge80$ set $j=(z-p)_+\le33$ and use $a=p+3,b=4$. We have $D\le j+3$ and when $D\ne0$, $L<2z+12$. Expanding with $6G\le[2(z-2-j)+6(3+\nu)]e$ gives
$$w\le5z+(j+3)^2/2,\quad G_3-I_3\ge4.5z^2+jz(z-1)-79z-3(2z+12)(j+3)^2/4.$$
The second right side divided by $z^2$ increases. Adding 36 to the first, raising to $3/2$ and dividing by $z^2$ gives a decreasing function. The program checks the initial point for all 34 cases, giving $T_2(W)\le L$.

## SR5 Third degree without a core

Repetitions count designated ridges on each covered face in excess of one. At most one near pair gives at most one repetition. Three near pairs without common core lie in one face, also giving at most two repetitions. Thus $\Delta\ge1+\nu$. A fourth ridge cannot decrease the deficit. At initial deficit one the old near graph is connected, so the new ridge cannot meet the old three in distinct faces by SR3. Hence $\Delta_4\ge2$. H10 gives $y_4\le174$, and UN3 permits gap two in H13–14. At fourth degree at least 59, H6 yields $V=(12\cdot59+4\cdot184)/56,A=12/59^2,D=14$ and requires $2<V/D+DA/4$ by the square-root tangent and completing squares. The program rules this out. Thus $y\le232$.

To interpolate SR4 to trace $2+\delta$ use bounds $L+(35+6\nu)(t-2)$ for ranks $t=3,4,5$. For $\nu=1$ apply H13 with $a=(t-1)/3,x=t/3$. The completion needs only $l\le t$ and sep3.py checks the quadratic maximum. For $\nu=0$ use H4 with $q=5,w=2$ from SR2–3 and covered top at most two. For $f\le1/2$ completing squares gives $2(t-f)+10f$. For larger trace use $l\le t$. Write $\gamma=t-f,r+v=f$ to obtain
$$2\gamma+(2t-2)r+2\sqrt{10tr\gamma}\le K(t-v),$$
with $K=8.6,10.7,12.7$ by a two-by-two determinant. Relaxing the last term quadratically as in H13 gives constant $\binom t2+2t+Kt$ plus $(u+t-K)^2/[4(u/t-2)]$ with $u=4(2t+5)/3$. The program verifies all three values.

At third degree at least 73 apply H6 with $S=73,A=6/S^2$ and $V$ numerators $6S+3(4+232)$ and $2S+3(4+232)+12$ over $S-2$. The latter uses at most two ordered near pairs and at most two contacts for each other pair. Replacing the crude lower endpoint by SR2 gives loss slope $D=S-40-7\nu$. By $\Delta\ge1+\nu$ this requires $1/2<V/D+DA/4$. The program contradicts both cases.
