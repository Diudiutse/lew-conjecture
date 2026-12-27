# Rank five and angle bounds

## AN1 Local support

With $t$ outside faces of maximum ridge degree $d$ put $N=r+2t-d$. As in LK2 take $X=D_L^\top D_L,Y=D_Y^\top D_Y,C=J^\top D_Y,K=(I-JJ^\top)D_Y$. Join outside faces sharing at least $r-1$ points. The largest ridge clique lies in one component using $r+d$ points. Every new face adds at most two. Other components have at most $t-d$ faces, so starting with any one their unions also use at most $N$ points. Different components have disjoint supports in $K$ and after a further full boundary operation. By LK2 and boundary cancellation, $D_L C$ is the full boundary applied to $-K$, so
$$C^\top(I+X/N)C\preceq Y,\qquad \lambda_1(Y)\le r+t\le N.$$

## AN2 Variance and pairing

Put $x\ge0,0\le y\le N,a=1+x,b=N/(N+x),c=b/(N+x),q=\sqrt{(a-y)^2+4by}$. Differentiating $q$ gives
$$1-q_x^2=4y[b+c(a-y)-c^2y]/q^2,\quad 1-q_y^2=4b(a-b)/q^2.$$
The first bracket is smallest at $y=N$, where scaling by $(N+x)^2/b$ gives $(N+x)(1+2x)-bN\ge0$. Also $qq_{xx}=1-q_x^2+2yb''$ and $qq_{yy}=1-q_y^2$. Thus $\Psi=(a+y+q)/2$ is separately convex and nondecreasing. Its mixed partial is
$$-b[a+y+(a(a-y)+2by)/(N+x)]/q^3<0$$
since $N+x\ge a$.

Take unit directions $\xi,\eta$ with $y=\eta^\top Y\eta$. Use the spectral weights of $\xi$ to let $Z$ take eigenvalues of $X$. By AN1 and weighted Cauchy the cross square is at most $y\,\mathbb E b(Z)$. Applying $|q_x|\le1$ to $Z$ and an independent copy gives $\operatorname{Var}q(Z,y)\le\operatorname{Var} Z$. Expanding,
$$(\mathbb E q)^2\ge (1+\mathbb E Z-y)^2+4y\,\mathbb E b(Z).$$
Thus the two-direction compression top is bounded by $\mathbb E\Psi(Z,y)$. Decompose the five-space as in LK2, completing the first-side directions to an orthonormal basis. The spectral weights, given by the squared moduli of the coordinates in an eigenbasis, form a doubly stochastic matrix. Permutation decomposition gives the upper bound on the largest five paired oppositely to the other side. Apply LK2 prefix dominance on both sides and LK4 endpoint reduction. Substituting $x=u+r-1,y=v+r$, each doubled centered term is
$$u+v+\sqrt{(u-v)^2+4(v+r)N/(N+u+r-1)}.$$
The pays routine in angles.py tests all endpoint pairs in each group, trying all endpoints in LK2's aggregate formula if needed. Scale roots by $W$, floor their squares, take integer square roots and add one. Compute dimensions separately and skip this exclusion if either side lacks five dimensions.

## AN3 Near vertex choice

Let the first two degrees be $b$ and $D$ with overlap $e$. When near take core $F$. At the first of the next three greedy ridges omitting $F$ choose its missing core point. Earlier cliques contain that point so maximum link degree is $b$. If from $v$ faces the step covers $u\ge2$, maximum exterior degree is $u-1$ or $u$ since at most one extension includes the point. Exterior size ranges from $\max(8,d)$ to $v$ by LI3. The nearcut routine tries every degree and count. If the core persists then $v-u\ge21$. Thus keep every unresolved first omission in order. Declare contradiction only if all earlier possibilities were excluded and this step forces an omission.

## AN4 Distant vertex choice

For far pairs split at a point of the first ridge outside the second. Exterior degree lies among $D-1,D$ and link degree equals $b$. Reversing the ridges makes the latter exactly $D$ since the first ridge cannot occur. Maximize extra faces containing the point, at least five since each of XC1's nine near faces contains at least one of any two chosen points. By LT5 if $b>n+4,z+6,w+8$ respectively then one later ridge among the first three, four or five must be near the first, giving at least $p,q,l$ extra faces respectively. For any later group size $v$ with $b>y-v+4$ the first two and that ridge alone force it near the first. Any two first-exclusive points meet each face of these groups so the extra count is at least half their combined sizes rounded up. The outside routine tests sizes from $\max(8,d)$ through $D+y$ less this minimum.

If $q\ge3,b>p+z+4,D>\max(p+z+2,n+4)$ the third ridge must be near both and the fourth near the first. Write the first pair $Kab,Kcd$ and the third $Kac$. If the fourth contains $a,c$ it must delete one point of $K$ and add $c$ since it differs from the third. Then the first and fourth differences from the second both equal $\{a,b\}$, giving $D\le p+z+2$ by LT5. Thus at least one of $a,c$ misses the fourth ridge. Split there in the appropriate direction. At least $p$ extra faces occur, and the other large clique and fourth each have at least size minus one exterior faces. Exclude both directions. For $o_3=2$ one may use the first direction with at least $p$ extra. For $o_3=1$ require both directions.

After RF3 count $c$ single contacts to the first clique among $y$ faces when restoring the first clique. The second has at most four cross edges and squared output at most two by double-contact cancellation. RF1 uses upper endpoint zero, cross $2y+4-c$, output square $2+c$ and baseline $19/2$. The larger root $(1+\sqrt{1+16(2y+4-c)})/4$ is additionally capped by $w+5$. The fee1 routine enumerates $c$ and excludes when the three costs total at most one half.

## AN5 Eight faces

Connected $h$ ridges have at least $c=r-h+1$ common points. If $c\ge1$ there are $v\ge8$ remaining faces. For $c\ge2$ those common points occur at most $c(v-8)$ times in the remainder, and each contacting face needs at least $c-1$ of them. Thus subtract from $2hv$ at least
$$D_0=2h\max(0,v-\lfloor c(v-8)/(c-1)\rfloor).$$
using the larger of this and DO4's cross deduction. If the first three and all five are connected the fourth or fifth neighbors the first three, giving four connected ridges with a common point. Thus $n-l\ge8$ by $q\ge l$.

For $n<21$ the first three lack a core. If the first two are near, the third has at most one extension in their faces since those contain the intersection core. Whether or not the first two are near, if both neighbor the third a positive triangle in DL2 between the two near groups using another ridge requires both to remove the same point from the new ridge, forcing a core. Set this mix contribution to zero.

## K5 Rank five

At fixed original dimension take a minimal counterexample. After common-point reduction DL4 and LK5 leave dimensions four and five. The wide5.py check covers all $41\le m\le115$ without intermediate numerical reductions to 80 or 60. Use the DL4 degree ranges allowing zero $w$, testing every second degree in unresolved intervals. When individual degrees and overlap are known apply Y25 and LT4. The choices routine in angles.py tries
$$\max(10,D,41-t)\le b\le\min(t-1,115-t),\qquad t=y+D-e,$$
and for far pairs also the $y+2$ restriction. Keep all degrees surviving AN3 and AN4, the first giving the new lower bound. At the third step compare directions again for every surviving degree by component count. Apply AN5's common-point restrictions to connected prefixes including singletons. Apply the three-clique constraint only within reach when the component count is known. Otherwise follow DL4. Direct degree checks enter 76654 and 40030 groups respectively with 472986 and 194438 distinct angle keys. All are excluded. Logs wide4run.json and wide5run.json record wide5.run(4) and wide5.run(5). Return by G1.
