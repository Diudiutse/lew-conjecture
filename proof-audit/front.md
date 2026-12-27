# Ranks 37–41 and projection refinements

## FM7 Incidence weights

Use the three-ridge case of BA8, requiring new ridges at $j=1,2$ to meet the original threshold and be adjacent. Give each ridge the sum of reciprocal incidence degrees of its missing vertices. The total weight equals the number of incident vertices. A weight above $3/2$ requires three missing vertices $a,b,c$ with $a$ incident only to that ridge. Use $a,b$ to find a neighboring ridge $Q$. It restores $a$ and still misses $b,c$. Apply the construction again to $b,c$ to find a third ridge. At least one of $b,c$ has incidence degree at least three, so the original weight is at most $11/6$. If $Q$ also had an exclusive vertex, the third ridge would have to restore the exclusive vertex of whichever ridge it neighbors and would still miss $b,c$, impossible. Assign each exception to one such nonexceptional $Q$. The missing pairs for each $Q$ are distinct, so at most three occur. For one or two exceptions $Q$ has weight at most $4/3$ and the group average is at most $5/3$. For three, each of the three vertices missed by $Q$ has incidence degree at least three, so $Q$ weighs at most one and each exception at most $5/3$. Thus at least three fifths as many ridges as vertices are required. Add the respective mutually containing ridges for vertices with no incidence.

## FM8 Ten intervals

Here $[a]=\lfloor ak/50\rfloor$. After FM1, ridge.py splits each rank into two ranges at dimensions 82, 87, 93, 100 and 102 respectively for $k=37,\ldots,41$. The first range starts at $\lfloor21k/10\rfloor+1$, the second immediately after the split. The two $v_2$ thresholds are $(2k-15)^2$ multiplied by $1/12$ or $3/32$, rounded down and decreased by one. Recompute $v_3,v_4$ and all steps with exchange, starting with 5 or 7, then 7 and 9 points. For the link use the three denominator sequences of FM5 for two, three and four terms respectively. Recompute the principal clique branch at degree at least 400. For the exterior split the initial range through [235] at [145], then exclude $d<B$ through [610]. From $T=J_1+B$ take denominators $(5,16/5)$ and $(4,3,2)$ for two and three terms. In the second group from 1200 raise the three-term loss to $J_3-20$. The first step uses $67/20$ and when missed take all upper bounds. If the first remainder is at most 600 change the first step to two and then take three and two. For first remainder at least 600 and second at most 310 the second step necessarily reaches $21/10$, and the last uses two. Otherwise use $5/2,8/5$. The tail routine computes a lower bound at each first missed position. After 2500 split at exterior degree 400 as in FM3. Use four compression ranges via FM7 and FM2, cut at [145], [235] and [850]. With $n$ surviving vertices after the exception budget, retain $\lceil3n/5\rceil-2$ ridges. In the last range at least $\lceil n/3\rceil-2$ can use degree threshold $\min_{1\le i\le3}\lfloor([850]-J_i)/i\rfloor$. The compression calls subtract three from each degree threshold. The log logs/ridge.json excludes through dimensions 87, 96, 101, 106 and 110 respectively.

## FM9 Two cliques

In BA5 take $j=2$ for $k=39,40$. For $x\le6$ the right side is at least $(k-6)\phi+2(k-6)-1$ since $(k-6)z^2/2+(2k-1)(2-z)\ge2(k-6)$. For $6\le x\le9$ set $v=2-z$. The right side is at least $(k-8)x+(2k-1)v$. Since $(2k-1)(x-2)\ge(k-8)x$ and $\phi\le x-2+2v$, squaring and eliminating $v$ gives $e>(k-8)^2x^2/(4(x-2))\ge9(k-8)^2/4$. For $x\ge9$ use the final branch of BA5. All three lower bounds exceed $4\cdot513$ or $4\cdot538$ respectively.

## FM10 Three intervals

The extra39.py program checks rank 39 in dimensions 102–105, rank 40 in 107–110 and rank 41 in 111–115. Follow FM8 with $A=\lfloor9u/10\rfloor$, exchange exceptions $(13,10,9)$ or $(16,10,12)$ and successive denominator cutoffs 6, 5, 4, 3. Fix large-ridge threshold $B$. Other ridges contribute at most $B-1$ (also at most $2j$ when nonadjacent). Use FM9 for two-ridge cuts at the first two ranks. From 1200 first use FM8. From 2500 for exterior degree at least 400 take the three FM6 divisions at 800 and 400, changing the final loss to $J_3-19$. All pass in logs/extra39.json.

## AT1 Average neighbor count

Let $a_i$ be degrees in the ridge graph. In UB2 distance two permits adding only one of two difference vertices, so use two positions. Bound mean degree divided by $k$ by $\alpha=\min(x,2W/l)$ (use $x$ for $l=0$). Put $\delta=(\tau-\epsilon)_+$, $D_0=\alpha x+2\epsilon(\delta-\alpha)$. Since $a_i^2\le kxa_i$ and $s'+x-2\epsilon>0$, divide each covered column by its degree and average. Use
$$D=\min(\delta+\delta^2/s,\alpha+D_0/s),\qquad L_0=\min(\delta(\delta+s_+),\alpha s_++D_0).$$
The normalized Gram deviation in TRQ4 can use mean degree. Replace $x$ by $\alpha$ in the deviation term, retaining $x$ for the least eigenvalue.

Before eliminating $z$, replace $D$ by $D+d_1/(st)$. Set $\gamma=\sqrt{\alpha\epsilon}/s$, $c=(1+\gamma/2)/\sqrt k$, $Z=D+\alpha/3$. An alternative UB4 bound on $f+m\theta$ is
$$\alpha\epsilon/s+\max_{w\ge0}(2c\sqrt{Z+w}-2sw/\theta),$$
since the actual $w=d_1/(st)$, with zero cost for no ridges. The maximum occurs at $((c\theta/(2s))^2-Z)_+$. Upper bounds may be used for the positive coefficients first. Compare the complete pair with TRQ4 and UB3 and take the smaller.

In the last three UB4 terms fix $n>0,w=\sqrt{(p'-\xi)/n}$. Since $\xi\le a'p'/n$, $p'\le nw$. Its coefficient $\theta+s'-t$ is positive, so substitute $nw$. Set $q=1-w$ to obtain $n(Xq-\theta q^2)+bv\sqrt n(1-q)$ with $X=\theta+t-s'$. For a negative bracket use $q=0$ instead, otherwise use $n=C$. The maximum is $bv\sqrt C+(\sqrt C X-bv)_+^2/(4\theta)$ since $X<\theta$. The zero case $n=0$ is immediate. Check monotonicity and all four corners before substitution.

## AT2 Individual faces

In UB6 the two groups of adjacent ridges induce at most two components. Their spanning trees use at most $a$ edges, hence at most $a+2$ ridges contribute. Use $(x+2\epsilon)/(s-\epsilon-x)$ on the residual side. In UB5 the sum of $a_i$ over $I_0$ is at most $\min(ah_0,a(a+1))$. Thus replace $U_0^2$ by $A_2(2\tau\epsilon A_2+\min(xu,x(x+\epsilon)))$. For a covered face outside $\Omega$ with nonzero $f_0$, the three possible additions to its outside ridge still have to cross the two classes of UB5, so there are at most $2h$ such faces. In $\langle z,w\rangle=-\langle z,E\rangle$ a single ridge contributes zero. Restricted cliques from distinct ridges require adjacent ridges and the same added outside vertex. The absolute cross term is at most $\min(m_i',m_j')$. After multiplying by coefficients the total per $i$ is at most $a/m_i'$. Use $I=\min(AU_0,xA_2)$ for the inner product divided by $k$. Thus replace $gAU_0$ by $gI$ in UB5. Since $I\le AG$, monotonicity is unchanged.

## AT3 Negative triangles

Put $H=V^\top V=I+R$, $Q=VH^{-1/2}$ and $M=Q^\top W'Q$. Then $\operatorname{tr}(RV^\top W'V)\le0$. Indeed, orient intersecting ridges positively at the unique intersection face. Its residual diagonal is nonpositive, internal edges through it cancel, and any remaining adjacent pair must add the same outside vertex. All three faces lie in one simplex boundary and the sign product is negative. Since $H$ commutes with $R$,
$$\operatorname{tr}RM\le-\operatorname{tr}R^2M\le2kWc/s^2,\qquad c=\min(2\delta,\sqrt{\tau L_0/(s-x)})$$
by BA4 absolute row sums and the covered norm. As $\operatorname{tr}HM\ge-2kW/s$, we have $-\operatorname{tr}M\le2kW(1+c/s)/s$. Furthermore
$$\|ksQR+W'Q\|_F^2/k^2\le A_0^2+2W(1+2c/s),\qquad A_0^2=\tau(v^*+L_0)/(s-x).$$
Now $Q^\top ZZ^\top Q=\sqrt H\operatorname{diag}(m_i)\sqrt H\succeq ksH$. Repeat TRQ3 with these trace and square bounds to update $\Delta$ and the denominator. The two orthonormal bases need not agree.

## AT4 Initial component

The largest component size $m$ satisfies $\lceil h/(h-a)\rceil\le m\le a+1$. Total degree is at most $ma$, since each component of size $b$ has $b(b-1)\le m(b-1)$. Starting there makes all $m$ ridges contribute no exceptions. For a lower bound $m_*$ on $m$ replace $4\tau\epsilon$ in UB6 by $4(\tau-m_*/k)\epsilon$ and $-\epsilon^2$ in TRQ5 by $-\max(1,m_*)\epsilon^2$. For $h=0$ retain the first-face deduction. On rectangles with $h>0$ use $\lceil\tau/(\tau-x_-)\rceil$ since the ratio decreases with $h$ and increases with $a$.

## AT5 Certified upper bounds

The program average.py follows TRQ6 integer boxes. After failure subdivide $\beta$, then $h,a$. When fixed, recompute for each $m$. For fixed $h$, $\beta h$ is integral and the right child starts at the next integer. Use only zero if $h=0$. The propose routine suggests parameters. AT1's four actual corners are checked rationally. In logs/average.json the first excluded dimension for ranks 13–40 is limits minus three (minus four from rank 37). Rank 41 gives $r<116$ directly. AT3 and AT4 apply to 41 as well. The caps for ranks 37–41 are 104, 106, 108, 110, 115. FM8 and FM10 therefore exclude 40 and 41.

## AT6 Designated ridges

Fix $\Omega$ attaining $\beta h$ and write $p=h-\beta h$. In UB1 if all internal ridges are designated, each outside ridge has at most two cross-class occurrences. Repetitions are at most $\binom p2+\beta h+2p$. With more internal ridges the old three-term expression decreases in their number and gives this bound at $\beta h+1$. Replace $3-2\beta_-$ by $2-\beta_-$ in the second term of $W_0$. Internal extensions of designated ridges are identical or adjacent, so add these components before the first singleton. Choose between this and AT4 by the greater initial ridge count, using the same choice for $V,L$.

After removing internal row outer products in $\Omega$, the absolute row sum of Gram minus degree diagonal is at most $p+1$. A designated internal ridge loses one and has at most $p$ terms to other ridges. Other internal ridges lose at most two and outside $\Omega$ do not intersect designated ridges. An outside ridge shares faces with at most two designated ones. Use $s-\min(x,\tau(1-\beta_-)+\epsilon)$ in both AT3 norm denominators. Outside $\Omega$ a residual face can have single neighbors on only $a+2$ designated ridges by AT2. Inside there are at most $\mathrm{cap}+2$ faces for the established dimension cap. In the numerator of $A_0^2$ take the minimum of $\tau v^*$ and $(\tau(1-\beta_-)+x+2\epsilon)v^*+\tau\beta_-(\mathrm{cap}+2)\epsilon^2$ for the single-neighbor term.

## AT7 Interior loss

For arbitrary $\Omega$ set $z=h_0/k,b=\min(u,x+\epsilon)$. In the covered region at most $2(h-h_0)$ entries of $f_0$ outside $\Omega$ are nonzero. Inside, the squared norm divided by $k^2$ is at most $\min(z^2,x(x+\epsilon)+\epsilon z)$. Add the two contributions after division by $k^2$ and subtract $2\tau\epsilon$. The two expressions meet at $x+\epsilon$, convex on the left and decreasing on the right, so the remainder is at most $\max(0,b^2-2\epsilon b)$. Since $E$ vanishes in $\Omega$, the crossing divided by $k^2$ is at most $\min(2\sqrt{2\tau\epsilon}U_0,4\tau\epsilon A_2)$, using the coordinate bound $A_2$ in the latter. At rank 39 couple.py uses cap 108 and only TRQ5. Thirteen newtable ranges give $r<106$. The first thirteen lines of logs/couple.json contradict FM10.

## AT8 Joint directions

At first-loss face $X$ set $\alpha=P_{XX}$, $p=Pe_X/\sqrt\alpha$, $\mu=p^\top Np$. Let $d>0$ count exceptional neighbors and $b$ be their signed $N$-row vector divided by $\sqrt d$. Put $\xi=\langle p,b\rangle_+$. Then $(N-2I)e_X=\sqrt d\,b-c_Xc$. Since $X$ is uncovered, selected ridges inside $\Omega$ contain the lost vertex. At exceptional coordinates $z=0$ and $f_0=f$. The only neighbors there in $\Omega$ are $X$ and possibly another face on the same ridge. In the latter case they cancel. Otherwise the sign is $c_XN_{XY}$. Thus $c_XN_{XY}w_Y\ge-A_2$.

For $H$ of UB5 take $t=\|(P-H)p\|$, so $t^2\le\min(1,(\mu/(kg)-1)/4)$ since $(\lambda-kg)^2/\lambda^2\le(\lambda-kg)/(4kg)$. Put $u=1-kg/\mu$, $y=\sqrt{\mu/(kg)}$. For $y\le\sqrt5$ we have $y-1-(y^2-1)/4-u/4=(y-1)^2(2y+1-y^2)/(4y^2)\ge0$. Beyond this, $y-2-u/4$ is positive and increasing. The increment of $(\mu-2)/\sqrt\mu$ above its base value is therefore at least $\sqrt{kg}(t^2+u/4)$.

Write $Pc=P(z+w/(k\rho))-(P-H)w/(k\rho)$. Resolve the first term along $b$. Its contribution is at most $A_2\sqrt d\,\xi/(kg)+\sqrt{A_2+2I/g+G^2/g^2}\sqrt{1-\xi^2}$, using only the norm for negative inner product. The second contributes at most $tG/g$. Use the strict lower bound of JE1, divide by $\sqrt k$ and complete the square with $-\sqrt g\,t^2$. The left side becomes $w_c+\sqrt g\,u/4$, where $w_c=(g-2\epsilon-\epsilon G^2/(4g^2))/\sqrt g$. Average with $Z$ the mean of $\xi^2$, $\bar u$ the mean of $u$, and $b_0$ a lower bound on $\ell/k$. Cauchy gives
$$w_c<D\sqrt Z+Q\sqrt{1-Z}-\sqrt g\,\bar u/4,\quad D=(1+\epsilon A_2/g)\sqrt{2V/b_0},\quad Q^2=\epsilon(A_2+2I/g+G^2/g^2).$$
Since $\xi^2\le S_X$, TRQ5 gives $Z\le L/b_0-\epsilon/g+\epsilon\bar u/g$. First use $\sqrt{D^2+Q^2}$. Also, when $Z_0=L/b_0-\epsilon/g$ lies between zero and one, take positive upper approximations $p_0,p_1$ to the two roots there and their respective tangent bounds $(p+x/p)/2$. Substitute the upper bound for $Z$ only if the combined slope is nonnegative. Maximize the $\bar u$ term at zero or one.

## AT9 Joint certificate

In couple.py set cap one below the first excluded dimension of AT5 at each rank, and take candidates one above the upper array. Rank 39 uses only AT7. For 13–38 try TRQ5 then AT8 on each box, accepting either independently. All pass in logs/couple.json. Rank 38 gives $r\le96$, contradicting $r\ge97$ from FM8. For ranks 13–37 the successive dimension caps are 65, 65, 66, 66, 67, 69, 70, 70, 72, 74, 75, 77, 78, 80, 81, 83, 85, 87, 89, 91, 93, 95, 96, 98, 97.
