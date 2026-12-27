# Independent rank-twelve checks

## V12A Variable parameter

For $N\ge9,\delta\ge\max(9,r-1),x\ge\delta,0\le y\le N$ take
$$p=\min(\delta,4N/9,(N+\delta-y-2)/2),\quad S=N-2p,\quad D=S+x,\quad a=x+1,\quad b=(N-p)^2/(ND),\quad F=(a-y)^2+4by,\quad q=\sqrt F.$$
For fixed $y$, $S\ge1$, $D\ge\max(a,y+2)$, $b\le1$, and $b(0,y)\le25/9$. Since $(S+\delta)(S+\delta+1-y)\ge3y$ and $b(0,y)\le1+\delta$, apply the CY3 directional compression and convexity in $x$.

On the varying segment put $T=N-p,z=x-p$, so $D=T+z$. Differentiation gives $b_y=bz/(TD)$, $b_{yy}=(N-x)^2/(2ND^3)$ and $b_{xy}=b(N-x)/(TD^2)$. Write $w=yb_y/b\le2$, also $w\le z/T$. Expand
$$F(1-q_y^2)/(4b)=a-b-w(y-a+2b)-bw^2.$$
For $y\le a$ the lower bound is $a-9b\ge0$. For $y>a$ the two deductions after $a-b$ sum to at most $z+(z-z^2)/T+z^2/T^2\le x$ since $T\ge5$ and for $z<2$ the expression is below three, while for $z\ge2$ the last two terms sum to at most zero. Thus $|q_y|\le1$ and $q q_{yy}=1-q_y^2+4b_y+2yb_{yy}\ge0$. At the breakpoint the added slope $yb_y/q$ is nonnegative.

For $\Phi=(a+y+q)/2$, multiply the mixed derivative by $q^3/b$ to get
$$-a-y-\frac{a(a-y)+2by}{D}+\frac yT\left[\frac{(N-x)F}{D^2}+\frac{z(y-a+2by/D)}{D}\right].$$
The first part corresponds to fixed parameters. For $y\le a$ use $F\le a^2$ to bound the second part by $y+4b$. For $y>a$ put $t=a/y$, so $z/T\le t$. The second part is at most $y(1-t)^2+4b+yt(1-t)+2b\le y$. Thus the derivative is nonpositive on both pieces. CY3 sorting, reverse pairing and blockwise convex interpolation still apply. Lowering $\delta$ or rounding $p$ downward can only decrease $p$ and increase $b$. Round at breakpoints only, interpolating with the continuous function.

## V12B Distance between two ridges

At most $v\le409$ faces lie outside two ridges of full degree at least 37. Ridge distance at least 17 forces face distance at least 16. Use R19B layers with the two cliques alone at zero and sixteen. Truncate all other distances from the first clique at fifteen. Write $B=B_{12}^*=39587/914760$ as in CA5. For the fifteen intervening sizes $a_i$ put $w=a_1+a_{15}$. The end cuts have sizes at most $2a_1,2a_{15}$, so they consume at least $2/w$ of the reciprocal sum. Put $q_i$ equal to the sum of reciprocals of adjacent layer sizes. Multiply MS4 by middle-layer size and sum. The fourteen internal cuts satisfy $\sum q_i e_i\le v+52$, $\sum1/q_i\le(2v-w)/4$. Indeed the two extreme layers cost at most their own sizes by the product bound, and each of the thirteen others adds at most four to its size. Hölder and Cauchy give
$$14^3\le\left(\sum 1/e_i\right)\left(\sum\sqrt{e_i}\right)^2
\le\left(\sum 1/e_i\right)\left(\sum q_i e_i\right)\left(\sum1/q_i\right),$$
hence
$$2\cdot14^3<(B-2/w)(v-w/2)(v+52).$$
The first two factors have product at most $(\sqrt{Bv}-1)^2<11$ since $B>2/w$, $w\le v$ and hence $2<Bv\le409B<18$. But $11\cdot461<5488$, a contradiction.

## V12C Intersection vertices

Let $d\le16$ be ridge distance, $h=r-d$. Choose a most frequent vertex in the intersection. The first clique has $b\ge37$, the second has $p\ge36$ assigned faces, and $z$ link faces remain. Use level from NN5 with $h$ vertices. At $d\le2$ also use the MS3 column for $r-2$ vertices minus $t$, negative on the infinite tail. For $d\ge3$ both first layers have at least 61 faces outside the union, overlapping only at $d=3$ and then in at most nine faces by choosing two vertices from each difference set. At $d\ge5,6,7,8$ respectively include the second layer on one side and the other, then the third layer on one side and the other. Indeed intersection of layers $i,j$ implies $d\le1+i+j$. Edges from layer $i$ back to layer $i-1$ are bounded by $i(i+1)$ times layer size and each cut has at least 85 edges. Thus the added floors are 15, 15, 8, 8. Every layer-$i$ face contains at least $h-i$ intersection points. Divide incidence sum by $h$. For each $d$ take the greater of this bound and level, then minimize over $d$.

At $r=28,t=35,36$ use 113. For $4\le d\le14$, $122\cdot13/14$ suffices. For larger distances use 181 from MS3 less $t$. At $d\le2$ take 26 points including the chosen point, and at $d=3$ take 25. Separate the first layer as in NN1 using cut caps $Lw,2(L+1)n_2$ with $L=4,5$. In the first case $w\ge22$ since the cut exceeds 84. In the second if $z\le112$, level gives at least 101 link faces beyond common faces, so at most eleven faces outside the cliques contain the entire intersection. Hence $w\ge113-11$. The link12.weight routine minimizes over $w$ from 22 or 100 through 400, taking roots at scale 10,000 with lower cubic checks. The lower routine also verifies all $w$ caps are at most 400.

## V12D Spectral profiles

With only one potentially large ridge choose its most frequent vertex. The link12.lower routine takes $L=2,w\ge61,h=r$ and for fixed $t$ also uses the last MS3 column minus $t$. Other ridge degrees and exterior degree are at most 36. Following RXI1 for $a\ge100$ the derivative of $H-b$ in $a$ is at most $2/\sqrt{1017}$, and that of $Z$ at most $2/34+1/36$. Even the first plus four times the second is below one, permitting five terms. With exactly two large ridges LR3 bounds the third term by $J=2+\rho(H(z,36)-2,2(z+r-1))$. The first two terms exceed $b,p$ respectively by at most $3+2(z-1)/38$ and $1+2(z-1)/38+1+(z+r-1)/36$, using $p\le b$ and $H\ge p$. For the first two minus $s$ take $D=5+4(z-1)/38+(z+r-1)/36-z$. Since $J'\le4/34$, $D+4J$ still decreases. For the first term minus $s$ substitute $b=37,p=36,z=Z$. In both cases intersect all LL5 prefix tangents with these caps. Check at each breakpoint that the minimum difference equals the tangent parameter, then sort and round upward. With fixed exterior $d$ take $N=r+t+\min(t-d,\lfloor t/L\rfloor-1)$. From $t=73$ allow a common degree cap 36. From $t=150$ use cost 150 and infinite $N$. Use CY3 at lower dimensions and V12A from $r=29$, where $\delta=r-1+\max(0,\lfloor x_{\min}\rfloor-1)$ ensures endpoint parameters do not exceed those common to adjacent whole segments.

## V12E Negative cliques and the fourth trace

After selecting $h$ cliques consider any negative clique of size $s$ among $n$ remaining faces. If $l$ selected ridges lie inside its simplex, at most $2l$ internal faces are covered. Complete the square with principal block $2I-J$ and internal crossing. For projection trace $u$ this costs at most $2u+2l$. The remaining crossing square is at most $2(n-s+3(h-l))$ since outside extensions of internal ridges cannot touch the remaining negative clique and each outside ridge has at most three possible additions. The squared projection crossing is at most $u(1-u/12)$. Apply the CI negative-clique deletion comparison and subtract the proper-block bound to get $s<2l+2(n-s+3(h-l))/9$, hence $11s<2n+18h$. For $h=0$ with empty complement the allowance is still nonnegative.

Following NX4 cap positive and negative cliques by $p,H$ in the residual block. Put $F(x)=x^2+Bx/2+c$. For $B\ge H+v$, or for $p\ge2,B\ge H+v-2(p-2),p+B+v\ge2(H-2)$, the per-edge negative-clique term $w(w-B+v+2-2u)\le2(H-2)(p-2-u)$ is absorbed by the positive-clique deficit (directly nonpositive in the first case). For each row neighbor count $j$ use $Aj-(1+v)j^2\le A^2/(4+4v)$ where $A=(p+B+v)(p-2)-6-3v+B^2/4+2c$. Thus
$$\operatorname{tr}F(Y-I)^2\le L=n[c^2+(8+4v)(n-1)+A^2/(4+4v)].$$

## V12F Covered block comparison

Take $c=0,a>0,t=1+a-F(a)/(4a+B)$. The tangent to $F^2$ at $a$ gives $\operatorname{tr}(Y-tI)_+\le L/(F(a)(4a+B))$. In the covered block $X$ the $h$th eigenvalue is at least $b=f-h+1$ by MP1 compression of assigned subcliques. Later values are at most $h$ (zero for one clique). Take $\gamma=t-h>0$, using $t$ for one clique. For the projection block $Q$ on the covered side, crossing costs at most $2hn/\gamma+\gamma\operatorname{tr}(Q-Q^2)$. In the eigenbasis of $X$ use $\operatorname{tr}Q^2\ge\sum Q_{ii}^2$. Later terms are nonpositive and for leading terms complete the square in $1-Q_{ii}$. Thus
$$n+66-C_h<(12-h)t+h(t+\gamma-b)_+^2/(4\gamma)+2hn/\gamma+L/(F(a)(4a+B)).$$
The fourthcut routine in twelve.js rounds upward at scale sixteen with $a=8,\ldots,60$ and $f$ capped at 37. For $h=0$ instead use Jensen at $(n+54)/12$, multiply $F$ by 288 and use large integers in the final step. The row refinement has at least twelve neighbors, square difference $(1-12x)^2$ and coefficient 20736.

## V12G First-loss mass

Take $l$ first-loss faces and put $u=\sum1/\mu_X$, $P_1=\sum Pe_Xe_X^\top P/E_X$. JE1 gives $0\preceq P_1\preceq P$ with strict upper bound on the image of $P$. Since $N$ and $P$ commute, $\operatorname{tr}P_1=u$ and $\operatorname{tr}NP_1=l$. The remainder $P-P_1$ has trace $12-u$ and energy above $m+66-l$. In a common eigenbasis of $N,P$ use only diagonal weights. At $h=0$ set $S=m+66$. If $u\ge12l/S$, Jensen on the two groups makes $\operatorname{tr}4F(N-I)^2$ strictly greater than the weighted value of $x\mapsto4F(x-1)^2$ at $l/u,(S-l)/(12-u)$ with weights $u,12-u$. The larger argument increases with $u$ and ordered tangent slopes guarantee nondecrease of the weighted sum. Otherwise use $S/12$ directly, since $F^2$ is convex increasing on the nonnegative axis.

For $h=0,1$, JE3 may use a subset, which only decreases the counts. Unselected first-loss faces remain available in the remainder. Take $D=2(y+h-1)-l$, $A=h/\sqrt b$, $B=\sqrt{y+4h}+h\sqrt y/b$, omitting terms involving $b$ when $h=0$. Drop the covered trace floor and take $g=11$ to obtain
$$(l-2u)\sqrt{l/u}<lA+lBu/(l+9u)+\sqrt{D(24-u)}+BD/220.$$
After multiplication by $\sqrt u$ the left decreases and the right increases. The mass12.py program bisects at scale 10,000, rounding left roots down and right roots up at millionths. Only excluded endpoints are used as lower bounds on $u$.

## V12H Only the first clique

Let $b$ bound the first degree $a_0$ below. The crossing matrix $C$ has squared sum at most $2y$. For the normalized constant vector $z$ on clique one, MP1 sign cancellation gives $\|C^\top z\|^2\le y/b$. With $\theta>3$, completing the square costs $\theta I+(3-\theta)zz^\top$ on the first side and residual trace at most $2y/\theta+(1/3-1/\theta)y/b$. Use $P-P_1$ with threshold $\theta$. The first-side positive part is $(a_0+3-\theta)_+$, giving
$$y+66-l+\min(\theta-3,b)<(12-u)\theta+y(6b-3+\theta)/(3b\theta)+\operatorname{tr}(Y-\theta I)_+.$$
Use V12E with $H=\lfloor(2y+17)/11\rfloor$. The tangent to $4F(x-1)^2$ at $x>4$ with intercept $\theta=g/d>3$ bounds the residual positive part by $4L/d$. In code poly is $2F$, $d$ the derivative of its square, the variable L represents $4L$ times $16(1+v)$ and the crossing fee has clearing factor $3bg$.

## V12I Exchange certificate

Over a whole interval use $l=\min(69,R+1-h)$ without increasing it for each dimension. The program mass12.py tests V12G,H over $l\le y\le434-12h$. For dimensions 37–38, 39–41, 42–45, 46–50 the two initial counts give excluded residual degree caps $(14,10),(16,11),(17,13),(20,15)$. For the 42 range, the initially entered 18 failed at $y=159$ and was corrected to 17 after checking the table. In 66–113 both counts exclude through 36. In 51–54, 55–59, 60–65 the first ridge degree is at least 25, 28, 33. With no initial cliques, taking the first gives $y\le434-b$. With one use $b=37,y\le422$. At every $y$ retest the largest $q$ outside the applicable interval in twelveC.jobs directly as a cap, with no search monotonicity needed. The log logs/mass12.json passes.

## V12J Component tree

Remove components with fewer than twelve assigned faces, retaining $q$ groups. Total ridges are at most $T=a+q$ and at most $11(c-q)$ faces are deleted, where $c=h-a$. Connect groups by increasing minimum face distances. If edges shorter than $t$ leave $m_t$ groups then the tree has $m_t-1$ edges of length at least $t$. For $m_t\ge j$ the minimum-ridge side has $i\le T/j$ ridges with total at most $T$. Both sides have at least twelve faces. Thus the outside count $n'$ must meet the MS3 distance floor, the strict MC1 integer-root bound and the minimum of MS5 over $i\le T/j$. Cap $t$ at twelve for $t\ge12$ except in MC1. A tree edge of length at least $R$ already exhausts the common-vertex allowance when counted through $R$. Otherwise the sum of lengths plus one per edge is $2(q-1)+\sum_{t=2}^R(m_t-1)$. Adding groups along the tree and deducting internal loss $a-g$ and this sum yields an intersection floor. The twelve.tree routine counts all surviving $t$ at $j=2,\ldots,q$, bounding that sum above. The need routine scans $n'$ from its elementary floor through 181, subtracts the deletion cap and minimizes over $q$. If all groups are large fix $q=c$. For $U>54$ use only the elementary floor. The first clique is retained since first degree is at least thirteen and its extensions are assigned first.

## V12K Link certificate

For each $r=21,\ldots,36$, link12.py rechecks $O,L$ by two-dimensional inertia, scanning $O\le t<150$, $d=1,\ldots,\min(36,t)$. From $t=73$ first try the common degree cap. At 150 the infinite tail must pass even without a finite support bound. For fixed $d$ the exterior support is at most $r+t+\min(t-d,\lfloor t/L\rfloor-1)$ since the largest clique's component has at least $d$ faces. Use each V12D link profile. For $r\le28$ take fixed CY3 parameters. From $r=29$ use V12A increasing $\delta$ by the positive part of the floored last link term minus one. Both sides use decreasing prefixes. Read the exterior profile in reverse at scale $W$. The integer square root of $\lfloor x\rfloor$ plus one exceeds $\sqrt x$. The log logs/link12.json passes. The second-degree-at-most-36 branch covers the whole range and the exactly-two-degrees-at-least-37 branch covers through dimension 33.

## V12L Upper and lower recursion

CI5 and H8 give $s_1\ge13,s_{12}\le143$. For $h=0,\ldots,12$ the SX2 residual caps 434, 422, 409, 396, 382, 367, 352, 336, 320, 304, 287, 269, 251 use parameters 17, 345, 368, 377, 392, 414, 424, 447, 451, 446, 452, 462, 462 as checked by twelveA.py. Initially choose every ridge of full degree at least 37 among the first twelve. At $h<12$ others have degree at most 36. With twelve loop over last degree 37–143. Use assigned floors $d-\min(i,a)$ from K11. With zero initial cliques FSZ2 gives $96p>4n+720$, V12E gives $H\le\lfloor(2n-1)/11\rfloor$, and TK1 uses scale 288 at $(n+54)/12$, row correction coefficient 20736 and neighbor floor twelve. V12F applies for one through four cliques.

In twelve.js update ancestor budgets by RXI2–4 with V12J component loss. When $R\le30$ or $R\ge51$ split mergers by activity. From $R=51$ enable the cubic. Batch reselection requires $h<12,p\le36$. Combined bounds require $p\le36,c\le6$ (four from $R=37$). A full initial twelve has $c=22$ and omits the combination. The main recursion throws an error if thirteen cliques remain unresolved. Key bounds are $h,a,g\le13,c\le22,p\le143$, residual count at most 434, fourth-moment cache $b\le37$, tree $y\le181$. The initial budget total is at most $434+132+12\cdot143$, with cube times 25200 below $3.1\cdot10^{14}$. Each cubic deduction is at most $143^3+6(12\cdot10153+144\cdot143+12\cdot143)$, still safe after thirteen deductions. Critical products and sums use safe-integer assertions and the final fourth-moment step uses BigInt.

In logs/twelveA.json the ranges 21, 22–23, 24–28, 29–30, 31–33 start from three cliques and 34–36 from two, with omissions covered by V12K. The ranges 76–85, 86–97 and 98–113 start from two cliques with omissions covered by V12I.

## V12M Middle ranges

The file logs/twelveC.json checks eight ranges. In 37–50 at $h=0,1$ apply V12I low-degree exclusions only initially. Descendants still descend to one. In 66–75 start at two cliques. For additional noninitial branches in 51–65 take the first clique, then for each V12I interval $[u,v]$, residual cap $Y$ and first-degree floor $b$, select greedily until new coverage drops below $u$ or twelve cliques occur. For $h\ge2$ the remainder satisfies $n\le Y-(h-1)u$. With fewer than twelve use assigned floors $(\max(b,u),u,\ldots,u)$ and subsequent $p\le u-1$. With twelve loop over last value $d=u,\ldots,v$, replacing $u$ by $d$ in the vector and using $p\le d$ subsequently. Also cap full degrees by the minimum of 36, $v+1$ and $h$ plus the cap on $p$, since each old clique takes at most one face. Use the lesser of the last floor and 37 for the correction without assuming full degree 37. Capping $g$ at four or clearing it in the combined recursion only relaxes the test. At $R<37$ split mergers again for $2\le h<8$. No unresolved leaf remains in any range.

## K12 Conclusion

Fix the original dimension. K11 and G3 force a failure at rank twelve to be the first one. Removing common vertices preserves extremality. D20 and JE7 give $21\le r\le113$. V12K, V12L and V12M exclude every interval without invoking D21 or any higher all-rank dimension bound.
