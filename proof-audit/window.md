# Links and projections at intermediate ranks

## WN1 Basic links

The program low36.py starts at the maximum of 24 and one above the BA3 value band.pars(k)[0]. Modes 0 and 2 cover ranks 24–36 and mode 1 covers only 22–25. Apply them in order 0, 1, 2. Here $[a]=\lfloor ak/100\rfloor$, $u=\lfloor(k-1)^2/2\rfloor+1$, and the principal link degree $b\ge k+1$. In BA4 the one-ridge budgets for removing candidates deficient in $A$ are 1, 3, 2, respectively. Take $A$ equal to $u$ times $1/2,3/4,2/3$ rounded down. The denominators give the bad-point caps. Mode 0 uses BA5 with two and three ridges and three and five points. Mode 1 uses two ridges and three points only. Mode 2 uses FM4 with two and three ridges and five and seven points. Total budgets are 7, 5, 12. Surviving vertices retain at least $A,v$ and where applicable $w$ faces after greedy clique removal. Mode 0 uses BA6 with denominators 5, 4, 3 for two and three terms, mode 1 uses 3, 2 for two terms and mode 2 computes prefixes separately by FM5. Use BA1 for endpoints. The check routine verifies $N$. At every breakpoint profile checks that all differences down to the tail are at least the tail value. Sorting then only increases prefixes.

Each candidate omission count $t$ starts at [165], or [200] in mode 2. Modes 0 and 1 exclude through [205]. Through [515] the outside routine excludes $c=t-d$ above its cap. Otherwise exterior degree is at least $d_0$, $c\le\mathrm{cap}\le d_0-4$. Later finite ranges similarly give degree at least $B$ and $c\le J$. Mode 2 first excludes $d<B$, then uses two remainders $J,U$. The last finite endpoint is at least $\max(B+J,2B+U)$. Above it $d<B$ also meets both remainders. Thus compare the case reaching both using BA6 in the first two modes and FM5 in the last. For large $t$ and first degree at most 300 or 400 in the last mode, verify the twofold deficit at $T$ and subsequent slope with a local leading cap. Otherwise recompute the link. Thus one or two ridges cover up to budgets $J,U$. Use BA7 for the early single-ridge classes and BA8 with cuts for the others.

Let $n$ be the lower endpoint less budget and $m=\lceil2n/3\rceil$. For minimum omission below [1500] use the earliest class to retain $m-1$ ridges containing the chosen point, including the principal ridge. If every omission is at least [1500], each point misses a large ridge of degree at least $\min([1500]-J,\lfloor([1500]-U)/2\rfloor)$ even in a finite range. If a point misses only one large ridge, choose it. Remove one and include the principal ridge, retaining $m$. Otherwise there are at least $2n$ incidences and at most two per ridge. Remove two and add one to retain $n-1\ge m$. Both choices retain at least $\lceil n/2\rceil-1$ ridges meeting the stronger threshold. These ridges may also belong to the first selection. As in FM2, low36.py takes the larger of the two lower bounds at each spectral position. The new choice still has $t\ge[1500]$ and this range needs no upper endpoint. Subtract two from each degree as in FM2. Thirty lines in logs/low36.json give the remaining starting dimensions 27, 30, 37, 40, 43, 47, 51, 53, 59, 63, 65, 71, 74, 76, 78 for ranks 22–36.

## WN2 Simultaneous exchanges

For each bad vertex choose a type $q\le Q$ separately. The table includes the principal ridge. With fewer than $q$ use the actual number by monotonic thresholds. The initial remainder is at most $v_q$. With $j$ ridges selected, counting the principal ridge as the first, the original remainder is at most $v_q+\binom{q-1}2-\binom{q-j}2$, since FM4 loses at most the remaining count minus one per step. Define $C_j(d)$ as the maximum of this bound plus $(q-j)d$ over $q\ge j$. With outside neighbor floor $W$ take $a=\lfloor W/(W-C_j(2j))\rfloor$. At most $a$ points lack an exchangeable adjacent ridge (including $q=j$). Otherwise retained points all belong to the selected ridge intersection. Each outside neighbor face can lack at most one such vertex and thus contains at least $a$ among $a+1$, contradicting $(a+1)C_j(2j)<aW$. If $l$ vertices satisfy $lC_j(2k-1)<(l-1)W$, some available neighboring ridge covers at least $2k$ faces outside the cliques. Exchange in the largest by FM4, losing at most one more vertex. Work backward from zero at the last stage, adding $a+1$ each time. Total budget is one less than the required first-stage $l$. Different vertices may use different types.

## WN3 Four supplementary intervals

The mixed.py program takes ranks 37, 36, 32, 31 for dimensions 88–93, 78–89, 65–67 and 63–65 respectively. Use four WN2 types and budgets 19, 19, 17, 17. The greedy link floors are $b+A,A,v_2,v_3,v_4$, $A=v_1+1$. Follow FM10 changing rank-31 three-term denominators to $9/2,7/2,3$. Hereafter $[a]=\lfloor ak/50\rfloor$. Take exterior $B=94,89,67,65$, controlling unadded neighbors by $B-1$. The FM9 derivation applies to 32–37 and the code compares each row. For rank 31 the two-ridge $H$ gives $r+2H\le307$. At $x\le5$ BA5 gives right side at least $25\phi+50$: $25z^2/2+61(2-z)\ge50$, with an extra half in the original $x$ coefficient, using $25.5z^2/2-1$ at the minimum. Hence $e>1250$. For 5–9 use three subintervals with $a\le28-x/2-1/x$. Eliminate $2-z$ as in FM9, using that $x^2/(x-2)$ increases. For $x\ge9$ use BA5.

For the exterior use FM10. Beyond 2500 take cutoffs 400, 425, 480, 480 with leading caps 450, 475, 500, 500 by direct inv substitution (425 needs only 450) and derivative below one third. In the strengthened three-term branch use the FM6 split at 800 and 400. The last two ranks require only $J_3-20$. Compress by FM7 and from [850] or [450] at the final two ranks use each interval's left endpoint for a further threshold. All pass in logs/mixed.json.

## WN4 Coordinates

In AT8 the vector $z+w/(k\rho)$ vanishes at $X$, since $X$ is uncovered and $f$ and the error columns vanish there. The coordinate of $p$ is $\sqrt\alpha$ and that of $b$ is zero. Separating this coordinate replaces $1-\xi^2$ by $1-\xi^2-\alpha$ even for negative inner product with $b$. At exceptional face $X-i+j$ the restricted clique error comes from $J+w$ where $J$ contains the lost point and $w$ lies outside $\Omega$. Adjacency requires $w=j,J\subset\Omega-i$. These ridges form a clique of at most $kx+1$, so in $D$ use $\min(A_2,(x+\epsilon)/(s-\epsilon-x))$ instead of $A_2$. JE1 gives $\alpha>1/\mu$, allowing subtraction of $c(1-\bar u)$ inside the radical multiplied by $Q$, where $c=\epsilon/g$. The norm bound is still available. For tangents use positive upper estimates $p_0,p_1$ for the roots at $Z_0$ and $1-Z_0-c$. With nonnegative slope substitute $Z\le Z_0+c\bar u$ and maximize the term in $\bar u$ at its endpoints with coefficient $Dc/(2p_0)-\sqrt g/4$.

## WN5 Near-contact counts

Let $D_i$ consist of residual faces lacking exactly one vertex of selected ridge $i$. Put $p=\sum |D_i|/(hy)$, zero for vanishing denominator. Each ridge and residual face have at most two contacts, possible only on $D_i$. Thus single-neighbor fraction $q\le p$. The crossing square divided by $k^3$ is at most $(2p-q)\tau v$ and single-neighbor mass at most $\min(q_+,p_+)\tau v$. Reserve a fraction $\mu$ of the crossing term with this deduction and divide the completion cost by $1-\mu$ from the remaining Cauchy coefficient. Thus $\mathrm{cross}=2p_+-\mu q_-$. For $\mu>0$ omit AT1 joint optimization.

When $p_->0$, start in the component of a largest $D_i$. Every lost vertex belongs to that ridge. A face in $D_i$ has only one available loss and if it causes a first loss the point is already used and the face cannot be exceptional. Thus total exceptions are at most $(2-p_-)y+2(h-\text{initial component size})-\ell$. For both $V$ and LS use initial size at least one, or the full set when connected. For $p_-=0$ use AT6.

## WN6 Endpoints

The programs near.py, nearB.py and nearC.py exclude ranks 27–37 starting respectively at 57, 59, 62, 64, 66, 68, 71, 74, 76, 90, 94. At rank 36 split $q$ in halves for the first six ranges with $\mu=2/5$ on the upper half. For 27–35 subdivide $p$ equally according to count per spectral interval. Otherwise use AT9. Since $v<V$ and $k^2v$ is integral, for a nonintegral scaled cap use its floor divided by $k^2$ plus a positive amount. Check strict inequalities separately on every box. All near logs pass. WN1, WN3 and FM8 cover the lower ranges, excluding ranks 31–37.

## WN7 Group cuts

In BA5 replace $z$ by the sum of the first $j$ eigenvalues of the projection compression on the covered side. Ky Fan only increases its trace bound. Pad to $k$ and square by two groups to obtain $\phi\le Q=x-z^2/j-(x-z)^2/(k-j)$. Retaining interpolation on $x\in[i,i+1]$ gives
$$2\sqrt{e\phi}>F=(k-i-1-R)x+(2k-j+1)(j-z)+\binom{i+1}2-\binom j2.$$
Normally use $R=2(j-1)$. The first two exchanged ridges are adjacent. After row subtraction the intersection face is isolated with diagonal $-1$ and only the matching of identical additions remains, permitting $R=1$. For three ridges UN3 gives three. The split routine checks positivity at both endpoints with $z=\min(j,x)$, then verifies $F^2-8jwQ\ge0$ throughout the rectangle. The quadratic matrix has positive first entry and determinant. Test the four corners, interior edge stationary points and interior stationary point. Thus outside neighbors number at least $w+1$.

## WN8 Omitting two vertices

A ridge of degree $p\ge2k$ has $n$ outside neighboring faces. Of these $c$ contain both designated vertices outside the ridge and $d$ contain neither. If each omission count is at most $h$, then $n\le2h+c-d$, $c\le r$. In XC1 let $s$ count single neighbors and put $q=s/p$. Then $\sum x_i=2n-s-q$. Double-neighbor columns have opposite signs and are unchanged by zero-sum projection. We claim that $x_1+x_2\ge n+c-d-s$. Here we use $n\ge 2c$. Indeed, in the first-failure family LL2 gives $n\ge1+\lfloor(k-1)^2/2\rfloor$ for $p\ge k$. In the applications of this two-vertex estimate the lower windows at ranks 15 through 21 have $r\le 40$, and those at ranks 22 through 30 have $r\le63$. Thus $2c\le2r\le n$ in both ranges. The argument below also applies when the lower windows use $k\le p<2k$ and check the final square separately.

Call a designated vertex available if adjoining it to the ridge gives a face of the clique. There are $n+c-d$ designated occurrences among the neighboring faces. When both vertices are available, a single neighbor contains at most one of them. The trace on the two designated coordinates of the projected crossing Gram matrix on the clique side therefore receives at least $n+c-d-s$ from the double neighbors alone. Ky Fan gives the claim. When neither is available no double neighbor contains a designated vertex, and no single neighbor contains both, so the right hand side is nonpositive.

Suppose just one vertex is available, at coordinate $a$. Let $D$ count double neighbors containing it. A double neighbor uses two available vertices, while all $c$ faces containing both designated vertices are single neighbors. Thus $n+c-d-s\le D+c$. Put $\eta=1-1/p$. Project the coordinate vector $e_a$ off the constants and divide by $\sqrt\eta$. Each of the $D$ difference columns has squared inner product $1/\eta$ with this unit vector, and each of the $c$ single columns has squared inner product $\eta$. Consequently $x_1\ge D+c\eta$. The full trace is at least $n\eta+D$ since a double column contributes two. Averaging the other $p-1$ eigenvalues, including zero, gives

$$
\begin{aligned}
x_1+x_2
&\ge \frac{p-2}{p-1}x_1+\frac{\sum_i x_i}{p-1}\\
&\ge \frac{(p-2)(D+c\eta)+n\eta+D}{p-1}\\
&=D+c+\frac{n-2c}{p}\ge D+c .
\end{aligned}
$$

This proves the claim in all three cases. Set $z=7$ (five at rank 22), $\alpha=(2z-2)/(2z+j)$. Subtracting $(z-1)^2+\alpha(x-z(z+j))$ from $(f-1)^2$ leaves $(1-\alpha)(f-z)^2$. Apply this to the first two terms to obtain
$$H\sum_{i<k}f_i+2q\le2n+k-1-2(z-1)^2-\alpha(n+c-d-2z(z+j)),$$
using $\alpha+1/p\le1$. Enlarge $n$ first and then $c-d$ to $r$. For each $j$ pair checks the right side is at most $k(k-1)$ and $H(p-j)-1-2n/k\ge H^2/2$. Since $Hf_k\le1+2n/k$ and $2H\sqrt{qw(1-w)}\le2q+H^2w/2$, the nonnegative remaining constant in XC1 gives a contradiction.

## WN9 Tangent on the infinite range

Take $T=k-1,L=T+R,a=k-x,b=T-y$, where $x,y$ are directional quotients of positive parts. The infinite-support $\psi$ of LL4 at dimension $R$ satisfies
$$(\psi-T)^2+(a+b-1)(\psi-T)+ab-L=0.$$
Then $\psi<T$ exactly for $a,b>0$ and $ab>L$ (then $a+b>1$ and $x<T$ follows from $b\le T<L$). Orthogonally diagonalize the link-side Gram in the top $k$-space. Both sets of directions are orthogonal and can be completed. G3 forces $\psi>T$ for every actual direction, permitting changes where $\psi<T$.

For $a\ge b$ (exchange otherwise) replace the function there by $T+P$ with $P=a(L-ab)/D$, $D=a^2-a+L$. Implicit differentiation gives first-order agreement at $ab=L$. Then $P_b=-a^2/D$, $P_a=(L^2-2Lab+(b-L)a^2)/D^2<0$, $P_{ab}=-a(2L-a)/D^2<0$, $P_{bb}=0$, and
$$P_{aa}D^3/2=(L-b)a^3+3Lba^2-3L^2a+L^2(1-b).$$
The coefficient of $b$ is $a^2(3L-a)-L^2>0$. Substituting $b=L/a$ gives $L(a^2-L)D/a\ge0$. Since
$$P(a,b)-P(b,a)=(a-b)(L-ab)^2/(D(a)D(b)),$$
the switch at equality chooses the larger branch. Own-coordinate derivatives jump up while the partial derivative jumps down as the other variable increases. Joined to LL4 this gives separate convexity, monotonicity and reverse-pairing maximality. Increments are bounded by coordinate increments since the function eventually returns to $\psi$. BA1 leading compensation and interpolation both apply. The angle routine rounds deductions down at scale $W$, preserving upper bounds.

## WN10 Missing-ridge classes

Take $m=\lceil3n/5\rceil$ ridges by FM7 and choose a point minimizing $t$, the number of faces omitting the point, among the surviving candidates. Thus a lower bound on this $t$ holds for every candidate when forming the stronger threshold. Only after this choice do we count the large ridges missing the point. When only one counted ridge is missing remove one and include the principal ridge, retaining $m$, likewise $\lceil n/3\rceil$ at the stronger threshold. For two or three omissions the point is outside the early one-ridge class, so $t\ge[235]$. At least two large ridges lack the point and retain exterior degree at least $B-1$. At least one differs from the exterior maximum ridge and shares at most one face with it. Thus the remainder is at least $B-2$. Use $m-2$ ridges. For rank 22 dimension 38 fix 24 candidates. If exactly eight high ridges meet the stronger threshold, their missing triples partition the candidates. Choose two vertices per group and add an adjacent ridge, which still misses at least two in that group. It is not high and cannot be reused across groups. Thus at least sixteen ridges occur. Otherwise at least fifteen occur with at least nine high.

## WN11 Eight link rows

Follow rows in split.py with three WN2 types and WN7. For rank 30 use two- and three-ridge outside-neighbor floors 294, 170 and budget fourteen. Compute the other bounds rowwise. Use ordinary cuts for additions and WN8 for a single ridge at ranks 28 and 27. Follow WN3 to [610]. For two-level prefixes from $T=J_1+B$ use $(18/5,3),(4,3,2)$, changing at 1200 to $(5/2,3)$ and FM8's $J_3-20$. The cutoffs are 400, 800, 1200, 1900. From 1900 with exterior degree at most 600 the head starts at most 630 with remainders 640, 10. Otherwise link principal degree is at least 600. Beyond 10000 exterior degree at most 3000 gives 3800, 700, otherwise principal degree at least 3000. At rank 27 additionally split 1200–1900 according to remainder at least 500, with principal degree at least 700 if missed. Beyond 1900 with exterior degree at least 600 first go to 3000, then split according to remainder at least 600. If missed, principal degree is at least 2400. Use BA1 for finite endpoints and WN9 on ordinary infinite ranges. Apply WN10 with high threshold from [450]. The log logs/split.json excludes ranks 27–30 through 56, 58, 61, 63, meeting WN6.

## WN12 Thirteen link rows

The short.py program follows the rank-27 branch of WN11. For ranks 25, 24 exchange with strengthened WN7 and test additions with its ordinary version. Use link denominators for link prefixes and split the exterior at 400 and 1200 into three groups, all using FM5. In FM2 retain equality for perfect squares, taking the ceiling of the square root as loss. Subdivide uniformly to [375], [400], [500], [2200], [4000]. Raise the threshold from [400] at rank 26 and [375] otherwise. The log logs/short.json excludes 24–26 through 45, 49, 52.

## WN13 Twelve link rows

The bottom.py program follows WN12, normally needing only the second prefix beyond $T$. Retain rational values. At rank 22 from 400, if the first remainder is at most one third of total size, first degree reaches the $3/2$ threshold. Take first cost two, then $231/100$. Otherwise the first remainder is at least 134, permitting FM5 with $12/5,171/100$. Both give at least $9283/200$. In dimension 38 separate four ranges starting at 400, 800, 1200, 1900, splitting by exterior degree 280, 280, 500, 850 respectively. For larger degrees raise the principal link degree. For smaller ones check two terms at that exterior degree and the left endpoint. Check both high-threshold alternatives of WN10. The log logs/bottom.json excludes rank 22 through dimension 38 and rank 23 through 41.
